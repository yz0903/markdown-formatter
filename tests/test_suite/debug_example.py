"""单个示例调试工具"""

import re
from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules


def debug_example(file_path: str):
    """调试单个示例文件，显示详细差异"""

    path = Path(file_path)
    content = path.read_text(encoding='utf-8')

    # 提取
    rule_match = re.search(r'rule:\s*(\S+)', content)
    rule_id = rule_match.group(1) if rule_match else "未知"

    input_match = re.search(r'## 输入示例.*?```markdown\n(.*?)```', content, re.DOTALL)
    input_content = input_match.group(1) if input_match else ""

    output_match = re.search(r'## 输出示例.*?```markdown\n(.*?)```', content, re.DOTALL)
    expected = output_match.group(1) if output_match else ""

    # 格式化
    engine = FormatEngine()
    register_all_rules(engine)
    result = engine.format(input_content, enabled_rules=[rule_id])

    # 显示差异
    print(f"\n{'='*70}")
    print(f"文件: {file_path}")
    print(f"规则: {rule_id}")
    print(f"{'='*70}")

    if result.formatted == expected:
        print("\n✅ 通过")
    else:
        print("\n❌ 失败")
        print(f"\n期望输出:\n{repr(expected)}")
        print(f"\n实际输出:\n{repr(result.formatted)}")

        # 显示逐行差异
        print(f"\n逐行对比:")
        expected_lines = expected.splitlines(keepends=True)
        actual_lines = result.formatted.splitlines(keepends=True)

        import difflib
        diff = difflib.unified_diff(
            expected_lines, actual_lines,
            fromfile="期望", tofile="实际", lineterm=""
        )
        print("".join(diff))


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("用法: python -m tests.test_suite.debug_example <example-file.md>")
    else:
        debug_example(sys.argv[1])
