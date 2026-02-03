"""
Command-line interface for the markdown formatter.
"""

import sys
from pathlib import Path
from typing import List, Optional

import click

from . import FormatEngine
from .core.models import RuleOptions
from .exporters import export_json, export_markdown, export_sarif
from .presets.definitions import PRESET_META, get_available_presets, get_preset, register_all_rules


@click.group()
def cli() -> None:
    """Markdown Formatter - Format and lint markdown files."""
    pass


@cli.command()
@click.argument("files", nargs=-1, type=click.Path(exists=True))
@click.option(
    "--preset",
    "-p",
    default="standard",
    type=click.Choice(get_available_presets(), case_sensitive=False),
    help="Preset configuration to use",
)
@click.option(
    "--check",
    "-c",
    is_flag=True,
    help="Check without modifying files (exit with non-zero on changes)",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Output file (default: overwrite input)",
)
@click.option(
    "--format",
    "-f",
    "output_format",
    type=click.Choice(["markdown", "json", "sarif"], case_sensitive=False),
    default="markdown",
    help="Output format for report",
)
@click.option(
    "--enable",
    "-e",
    multiple=True,
    help="Enable specific rules (overrides preset)",
)
@click.option(
    "--disable",
    "-d",
    multiple=True,
    help="Disable specific rules",
)
@click.option(
    "--toc-style",
    type=click.Choice(["simple", "numbered"], case_sensitive=False),
    default=None,
    help="TOC style (simple or numbered)",
)
@click.option(
    "--toc-depth",
    type=int,
    default=None,
    help="Max TOC depth (default: 3)",
)
@click.option(
    "--no-toc",
    is_flag=True,
    help="Disable TOC generation",
)
def format(
    files: tuple,
    preset: str,
    check: bool,
    output: Optional[str],
    output_format: str,
    enable: tuple,
    disable: tuple,
    toc_style: Optional[str],
    toc_depth: Optional[int],
    no_toc: bool,
) -> None:
    """
    Format markdown files.

    Examples:

        markdown-formatter format document.md

        markdown-formatter format paper.md --preset ieee

        markdown-formatter format doc.md --check --preset apa

        markdown-formatter format doc.md --format json --output report.json
    """
    if not files:
        click.echo("Error: No files specified", err=True)
        sys.exit(1)

    # Create engine and register rules
    engine = FormatEngine()
    register_all_rules(engine)

    # Get preset configuration
    config = get_preset(preset)

    # Override with explicit enable/disable
    if enable:
        config["enabled_rules"] = list(enable)
    if disable:
        # Remove disabled rules from enabled list
        enabled = set(config.get("enabled_rules", []))
        enabled -= set(disable)
        config["enabled_rules"] = list(enabled)

    # Handle TOC options
    if no_toc:
        # Disable TOC generation
        enabled = set(config.get("enabled_rules", []))
        enabled.discard("heading-toc")
        config["enabled_rules"] = list(enabled)
    elif toc_style or toc_depth is not None:
        # Update TOC configuration
        if toc_style:
            config["toc_style"] = toc_style
        if toc_depth is not None:
            config["toc_max_depth"] = toc_depth

    # Process files
    exit_code = 0
    for file_path in files:
        path = Path(file_path)

        # Read content
        try:
            content = path.read_text(encoding="utf-8")
        except Exception as e:
            click.echo(f"Error reading {file_path}: {e}", err=True)
            exit_code = 1
            continue

        # Format
        result = engine.format(content, **config)

        # Generate output
        if output_format == "json":
            report = export_json(result)
        elif output_format == "sarif":
            report = export_sarif(result)
        else:
            report = export_markdown(result)

        # Write output
        if check:
            if result.has_changes or result.lint_results:
                click.echo(f"--- {file_path} ---")
                click.echo(report)
                if result.has_changes:
                    exit_code = 1
            else:
                click.echo(f"{file_path}: OK")
        else:
            if output:
                # Write to separate output file
                out_path = Path(output)
                try:
                    out_path.write_text(result.formatted, encoding="utf-8")
                    click.echo(f"Formatted: {file_path} -> {output}")
                except Exception as e:
                    click.echo(f"Error writing {output}: {e}", err=True)
                    exit_code = 1
            else:
                # Write report to stdout, update file in-place
                if output_format != "markdown":
                    click.echo(f"--- {file_path} ---")
                    click.echo(report)

                try:
                    path.write_text(result.formatted, encoding="utf-8")
                    if output_format == "markdown" and not result.has_changes and not result.lint_results:
                        click.echo(f"{file_path}: No changes")
                except Exception as e:
                    click.echo(f"Error writing {file_path}: {e}", err=True)
                    exit_code = 1

    sys.exit(exit_code)


@cli.command("list-rules")
def list_rules() -> None:
    """List all available rules."""
    # Create engine and register rules
    engine = FormatEngine()
    register_all_rules(engine)

    rules = engine.get_rules()

    # Group by category
    by_category = {}
    for rule in rules:
        cat = rule.category.value
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(rule)

    # Display
    click.echo("Available Rules:\n")
    for category, rules_list in sorted(by_category.items()):
        click.echo(f"{category.upper()}:")
        for rule in sorted(rules_list, key=lambda r: r.id):
            enabled = "enabled" if rule.enabled else "disabled"
            click.echo(f"  {rule.id:25} ({enabled}) - {rule.description}")
        click.echo("")


@cli.command("list-presets")
def list_presets_cmd() -> None:
    """List all available presets."""
    click.echo("Available Presets:\n")
    for name, meta in PRESET_META.items():
        click.echo(f"{meta['label']:10} ({name})")
        click.echo(f"  Description: {meta['description']}")
        click.echo(f"  Rules: {meta['rules_count']}")
        click.echo("")


@cli.command()
@click.argument("content")
@click.option(
    "--preset",
    "-p",
    default="standard",
    type=click.Choice(get_available_presets(), case_sensitive=False),
    help="Preset configuration to use",
)
def echo(content: str, preset: str) -> None:
    """
    Format content from command line and print result.

    Example:

        markdown-formatter echo "# Hello   World" --preset standard
    """
    engine = FormatEngine()
    register_all_rules(engine)

    config = get_preset(preset)
    result = engine.format(content, **config)

    click.echo(result.formatted)


if __name__ == "__main__":
    cli()
