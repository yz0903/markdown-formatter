"""
Tests for preset configurations.
"""

import pytest
from markdown_formatter.presets.definitions import (
    PRESETS,
    PRESET_META,
    get_available_presets,
    get_preset,
)


def test_list_presets_returns_all() -> None:
    """Test list_presets returns all preset names."""
    presets = get_available_presets()

    assert isinstance(presets, list)
    assert "standard" in presets
    assert "ieee" in presets
    assert "apa" in presets


def test_get_preset_returns_config() -> None:
    """Test get_preset returns configuration."""
    preset = get_preset("standard")

    assert "enabled_rules" in preset
    assert isinstance(preset["enabled_rules"], list)


def test_get_preset_ieee_has_correct_style() -> None:
    """Test IEEE preset has correct citation style."""
    preset = get_preset("ieee")

    assert preset["citation_style"] == "ieee"


def test_get_preset_apa_has_correct_style() -> None:
    """Test APA preset has correct citation style."""
    preset = get_preset("apa")

    assert preset["citation_style"] == "apa"


def test_get_preset_invalid_raises_keyerror() -> None:
    """Test get_preset raises KeyError for invalid preset."""
    with pytest.raises(KeyError):
        get_preset("invalid_preset")


def test_preset_meta_has_counts() -> None:
    """Test PRESET_META has rule counts."""
    for name, meta in PRESET_META.items():
        assert "rules_count" in meta
        assert meta["rules_count"] == len(PRESETS[name]["enabled_rules"])
