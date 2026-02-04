"""测试套件健康检查主文件"""

import re
import time
import pytest
from pathlib import Path
from typing import Tuple, Optional

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

from .config import (
    EXAMPLES_DIR, TEST_CATEGORIES, SKIPPED_FILES,
    KNOWN_ISSUES, MIN_PASS_RATE, REPORT_DIR,
    REPORT_ENABLED, SAVE_LATEST_REPORT, SAVE_TIMESTAMPED_REPORT
)
from .reporter import HealthReport, TestResult, CategorySummary


def extract_example_blocks(file_path: Path) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """从示例文件提取规则ID、输入和期望输出"""
    content = file_path.read_text(encoding='utf-8')

    rule_match = re.search(r'rule:\s*(\S+)', content)
    rule_id = rule_match.group(1) if rule_match else None

    # 修复：支持 ``` markdown 或 ```markdown 或 ``` (无语言标记)
    # 匹配 ## 输入示例 后面的代码块，内容直到下一个 ```
    input_match = re.search(
        r'## 输入示例.*?```\s*(?:markdown)?\s*\n(.*?)```',
        content,
        re.DOTALL
    )
    input_content = input_match.group(1) if input_match else None

    # 修复：支持 ``` 或 ```markdown
    # 匹配 ## 输出示例 后面的代码块，内容直到下一个 ```
    output_match = re.search(
        r'## 输出示例.*?```\s*(?:markdown)?\s*\n(.*?)```',
        content,
        re.DOTALL
    )
    expected_output = output_match.group(1) if output_match else None

    return rule_id, input_content, expected_output


@pytest.fixture(scope="module")
def engine() -> FormatEngine:
    """创建格式化引擎（模块级，复用）"""
    engine = FormatEngine()
    register_all_rules(engine)
    return engine


def test_suite_health_check(engine: FormatEngine, request):
    """测试套件健康检查 - 不在失败时抛异常（除非低于阈值）"""

    # 获取 pytest 选项（使用默认值处理不存在的情况）
    try:
        report_dir = request.config.getoption("--report-dir")
    except ValueError:
        report_dir = None

    try:
        report_only = request.config.getoption("--report-only")
    except ValueError:
        report_only = False

    start_time = time.time()
    report = HealthReport()

    # 按类别测试
    for category in TEST_CATEGORIES:
        category_summary = CategorySummary(category=category)
        category_dir = EXAMPLES_DIR / category

        if not category_dir.exists():
            continue

        for file_path in category_dir.glob("*.md"):
            rel_path = file_path.relative_to(EXAMPLES_DIR)
            str_rel_path = str(rel_path)

            # 跳过指定文件
            if str_rel_path in SKIPPED_FILES:
                continue

            # 提取测试数据
            rule_id, input_content, expected = extract_example_blocks(file_path)

            if not all([rule_id, input_content, expected]):
                continue

            # 运行格式化
            result = engine.format(input_content, enabled_rules=[rule_id])
            passed = (result.formatted == expected)

            # 记录结果
            test_result = TestResult(
                file=file_path,
                category=category,
                rule_id=rule_id,
                passed=passed,
                expected=expected,
                actual=result.formatted,
            )

            category_summary.total += 1
            report.total_tests += 1

            if passed:
                category_summary.passed += 1
                report.total_passed += 1
            else:
                category_summary.failed += 1
                report.total_failed += 1
                category_summary.failures.append(test_result)

                # 检查是否是已知问题
                if str_rel_path in KNOWN_ISSUES:
                    test_result.diff = f"[已知问题] {KNOWN_ISSUES[str_rel_path]}"

        # 计算通过率
        if category_summary.total > 0:
            category_summary.pass_rate = category_summary.passed / category_summary.total

        report.categories[category] = category_summary

    # 计算总体通过率
    if report.total_tests > 0:
        report.overall_pass_rate = report.total_passed / report.total_tests

    # 记录执行时间
    end_time = time.time()
    report.set_execution_time(end_time - start_time)

    # 打印报告
    report.print_report()

    # 保存报告
    if REPORT_ENABLED:
        save_report(report, custom_report_dir=report_dir)

    # CI 检查：低于阈值才失败（除非 report_only 为 True）
    if not report_only and report.overall_pass_rate < MIN_PASS_RATE:
        pytest.fail(
            f"测试套件健康检查失败: 通过率 {report.overall_pass_rate:.1%} "
            f"低于阈值 {MIN_PASS_RATE:.1%}"
        )


def save_report(report: HealthReport, custom_report_dir: str = None):
    """保存报告到文件"""
    # 确定报告目录
    output_dir = Path(custom_report_dir) if custom_report_dir else REPORT_DIR
    output_dir.mkdir(parents=True, exist_ok=True)

    # 生成时间戳
    timestamp = report.timestamp.replace(":", "-").replace(".", "-")

    # 保存 JSON 报告
    if SAVE_TIMESTAMPED_REPORT:
        json_path = output_dir / f"health_check_{timestamp}.json"
        report.save_json(json_path)
        print(f"\n📄 JSON 报告已保存到: {json_path}")

    if SAVE_LATEST_REPORT:
        latest_json_path = output_dir / "health_check_latest.json"
        report.save_json(latest_json_path)

    # 保存 Markdown 报告
    if SAVE_TIMESTAMPED_REPORT:
        md_path = output_dir / f"health_check_{timestamp}.md"
        report.save_markdown(md_path)
        print(f"📄 Markdown 报告已保存到: {md_path}")

    if SAVE_LATEST_REPORT:
        latest_md_path = output_dir / "health_check_latest.md"
        report.save_markdown(latest_md_path)
        print(f"📄 最新 Markdown 报告已保存到: {latest_md_path}")
