"""批量检查和格式化 Markdown 文件"""
import os
import sys
import json
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

def check_file(filepath, engine, preset):
    """检查单个文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        result = engine.format(content, **preset)

        return {
            'file': str(filepath),
            'has_changes': result.has_changes,
            'applied_rules': result.applied_rules,
            'changed_lines': result.changed_lines,
            'lint_count': len(result.lint_results),
            'lint_results': [
                {
                    'rule_id': r.rule_id,
                    'line': r.line,
                    'column': r.column,
                    'message': r.message,
                    'severity': r.severity
                }
                for r in result.lint_results
            ]
        }
    except Exception as e:
        return {
            'file': str(filepath),
            'error': str(e)
        }

def format_file(filepath, engine, preset, dry_run=False):
    """格式化单个文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        result = engine.format(content, **preset)

        if not dry_run and result.has_changes:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(result.formatted)

        return {
            'file': str(filepath),
            'has_changes': result.has_changes,
            'applied_rules': result.applied_rules,
            'changed_lines': result.changed_lines
        }
    except Exception as e:
        return {
            'file': str(filepath),
            'error': str(e)
        }

def main():
    # 初始化引擎
    engine = FormatEngine()
    register_all_rules(engine)
    preset = get_preset('strict')

    # 获取所有文件
    input_dir = Path('examples/parsed_output_full')
    md_files = sorted(input_dir.glob('input_*.md'))

    print(f"找到 {len(md_files)} 个 Markdown 文件")
    print("=" * 60)

    # 步骤1: 检查所有文件
    print("\n[1/3] 检查文件中...")
    check_results = []
    for i, filepath in enumerate(md_files, 1):
        if i % 50 == 0:
            print(f"  进度: {i}/{len(md_files)}")
        result = check_file(filepath, engine, preset)
        check_results.append(result)

    # 保存检查报告
    with open('examples/check_report.json', 'w', encoding='utf-8') as f:
        json.dump(check_results, f, ensure_ascii=False, indent=2)

    # 统计问题
    files_with_changes = sum(1 for r in check_results if r.get('has_changes'))
    files_with_lint = sum(1 for r in check_results if r.get('lint_count', 0) > 0)
    total_lint = sum(r.get('lint_count', 0) for r in check_results)
    all_rules = set()
    for r in check_results:
        all_rules.update(r.get('applied_rules', []))

    print(f"\n检查完成！")
    print(f"  - 有格式问题的文件: {files_with_changes}/{len(md_files)}")
    print(f"  - 有 Lint 问题的文件: {files_with_lint}/{len(md_files)}")
    print(f"  - 总 Lint 问题数: {total_lint}")
    print(f"  - 应用的规则: {', '.join(sorted(all_rules))}")
    print(f"  - 报告已保存到: examples/check_report.json")

    # 步骤2: 格式化修复
    print("\n[2/3] 格式化修复中...")
    format_results = []
    for i, filepath in enumerate(md_files, 1):
        if i % 50 == 0:
            print(f"  进度: {i}/{len(md_files)}")
        result = format_file(filepath, engine, preset, dry_run=False)
        format_results.append(result)

    fixed_count = sum(1 for r in format_results if r.get('has_changes'))
    print(f"\n格式化完成！修复了 {fixed_count} 个文件")

    # 步骤3: 导出最终报告
    print("\n[3/3] 导出报告中...")

    final_report = {
        'summary': {
            'total_files': len(md_files),
            'files_with_changes': files_with_changes,
            'files_with_lint': files_with_lint,
            'total_lint_issues': total_lint,
            'files_fixed': fixed_count,
            'rules_applied': sorted(all_rules)
        },
        'check_results': check_results,
        'format_results': format_results
    }

    with open('examples/final_report.json', 'w', encoding='utf-8') as f:
        json.dump(final_report, f, ensure_ascii=False, indent=2)

    print(f"最终报告已保存到: examples/final_report.json")
    print("\n" + "=" * 60)
    print("全部完成！")

if __name__ == '__main__':
    main()
