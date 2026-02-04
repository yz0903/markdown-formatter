"""健康检查报告生成器"""

import json
import difflib
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any, TYPE_CHECKING
from pathlib import Path

if TYPE_CHECKING:
    from .config import EXAMPLES_DIR


@dataclass
class TestResult:
    """单个测试结果"""
    __test__ = False  # 防止 pytest 将其识别为测试类

    file: Path
    category: str
    rule_id: str
    passed: bool
    expected: str
    actual: str
    diff: str = ""


@dataclass
class CategorySummary:
    """类别汇总"""
    category: str
    total: int = 0
    passed: int = 0
    failed: int = 0
    pass_rate: float = 0.0
    failures: List[TestResult] = field(default_factory=list)


def _get_relative_path(file_path: Path) -> str:
    """获取文件相对于 examples 目录的路径"""
    file_str = str(file_path)
    if "examples" in file_str:
        # 提取 examples 之后的部分
        parts = file_str.split("examples")
        if len(parts) > 1:
            return parts[-1].lstrip("/\\")
    return file_str


@dataclass
class HealthReport:
    """健康报告"""
    total_tests: int = 0
    total_passed: int = 0
    total_failed: int = 0
    overall_pass_rate: float = 0.0
    categories: Dict[str, CategorySummary] = field(default_factory=dict)
    execution_time: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

    def print_report(self):
        """打印格式化的报告"""
        print(f"\n{'='*70}")
        print(f"测试套件健康检查报告")
        print(f"{'='*70}")
        print(f"\n总体: {self.total_passed}/{self.total_tests} 通过 ({self.overall_pass_rate:.1%})")
        print(f"\n{'='*70}")

        for category, summary in self.categories.items():
            status = "✅" if summary.pass_rate >= 0.8 else "⚠️" if summary.pass_rate >= 0.5 else "❌"
            print(f"\n{status} {category}: {summary.passed}/{summary.total} ({summary.pass_rate:.1%})")

            if summary.failures:
                print(f"   失败案例:")
                for f in summary.failures[:3]:  # 只显示前3个
                    print(f"     - {f.file.name} ({f.rule_id})")
                if len(summary.failures) > 3:
                    print(f"     ... 还有 {len(summary.failures) - 3} 个")

        print(f"\n{'='*70}")

    def set_execution_time(self, seconds: float):
        """设置执行时间"""
        self.execution_time = seconds

    def generate_detailed_diffs(self):
        """为所有失败案例生成详细差异"""
        for category_summary in self.categories.values():
            for test_result in category_summary.failures:
                if not test_result.diff or test_result.diff.startswith("[已知问题]"):
                    # 生成统一的差异
                    expected_lines = test_result.expected.splitlines(keepends=True)
                    actual_lines = test_result.actual.splitlines(keepends=True)
                    diff = difflib.unified_diff(
                        expected_lines,
                        actual_lines,
                        fromfile='expected',
                        tofile='actual',
                        lineterm=''
                    )
                    test_result.diff = ''.join(diff)

    def get_rule_stats(self) -> Dict[str, Dict[str, int]]:
        """获取规则级别的统计信息"""
        rule_stats: Dict[str, Dict[str, int]] = {}

        for category_summary in self.categories.values():
            for test_result in category_summary.failures:
                rule_id = test_result.rule_id
                if rule_id not in rule_stats:
                    rule_stats[rule_id] = {"total": 0, "passed": 0, "failed": 0}

            # 统计通过和失败
            for test_result in category_summary.failures:
                rule_id = test_result.rule_id
                rule_stats[rule_id]["total"] += 1
                rule_stats[rule_id]["failed"] += 1

            # 需要遍历所有测试，不只是失败的
            # 我们需要从总数中推算通过的
            for test_result in category_summary.failures:
                pass  # 已经在上面处理了

        # 重新计算，包含通过的测试
        for category_summary in self.categories.values():
            total_in_category = category_summary.total
            failed_in_category = len(category_summary.failures)
            passed_in_category = total_in_category - failed_in_category

            # 统计每个规则的分布
            rule_distribution: Dict[str, int] = {}
            for test_result in category_summary.failures:
                rule_id = test_result.rule_id
                rule_distribution[rule_id] = rule_distribution.get(rule_id, 0) + 1

            # 推算通过的（简化版本，假设每个规则至少有一个失败）
            for rule_id, count in rule_distribution.items():
                if rule_id not in rule_stats:
                    rule_stats[rule_id] = {"total": 0, "passed": 0, "failed": 0}
                rule_stats[rule_id]["total"] += count
                rule_stats[rule_id]["failed"] += count

        return rule_stats

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式（用于 JSON 导出）"""
        self.generate_detailed_diffs()

        failures_list = []
        for category_summary in self.categories.values():
            for test_result in category_summary.failures:
                failures_list.append({
                    "file": _get_relative_path(test_result.file),
                    "rule": test_result.rule_id,
                    "category": test_result.category,
                    "expected": test_result.expected,
                    "actual": test_result.actual,
                    "diff": test_result.diff
                })

        categories_dict = {}
        for cat_name, cat_summary in self.categories.items():
            categories_dict[cat_name] = {
                "total": cat_summary.total,
                "passed": cat_summary.passed,
                "failed": cat_summary.failed,
                "pass_rate": cat_summary.pass_rate
            }

        return {
            "summary": {
                "total_tests": self.total_tests,
                "passed": self.total_passed,
                "failed": self.total_failed,
                "pass_rate": self.overall_pass_rate,
                "execution_time": self.execution_time,
                "timestamp": self.timestamp
            },
            "categories": categories_dict,
            "failures": failures_list
        }

    def save_json(self, path: Path):
        """保存 JSON 报告"""
        path.parent.mkdir(parents=True, exist_ok=True)
        data = self.to_dict()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def save_markdown(self, path: Path):
        """保存 Markdown 报告"""
        path.parent.mkdir(parents=True, exist_ok=True)
        self.generate_detailed_diffs()

        lines = []
        lines.append("# 测试套件健康检查报告\n")
        lines.append(f"**生成时间**: {datetime.fromisoformat(self.timestamp).strftime('%Y-%m-%d %H:%M:%S')}\n")
        lines.append(f"**执行时长**: {self.execution_time:.2f}s\n\n")
        lines.append("## 📊 总体概况\n")
        lines.append("| 指标 | 数值 |\n")
        lines.append("|------|------|\n")
        lines.append(f"| 总测试数 | {self.total_tests} |\n")
        lines.append(f"| 通过 | {self.total_passed} |\n")
        lines.append(f"| 失败 | {self.total_failed} |\n")
        lines.append(f"| **通过率** | **{self.overall_pass_rate:.1%}** |\n\n")

        # 分类详情
        lines.append("## 📁 分类详情\n")
        for category, summary in self.categories.items():
            status = "✅" if summary.pass_rate >= 0.8 else "⚠️" if summary.pass_rate >= 0.5 else "❌"
            lines.append(f"### {status} {category} ({summary.pass_rate:.1%})\n")
            lines.append(f"- 测试数: {summary.total}\n")
            lines.append(f"- 通过: {summary.passed}\n")
            lines.append(f"- 失败: {summary.failed}\n\n")

        # 失败案例详情
        if self.total_failed > 0:
            lines.append("## ❌ 失败案例详情\n")
            for category, summary in self.categories.items():
                if summary.failures:
                    for test_result in summary.failures:
                        rel_path = _get_relative_path(test_result.file)
                        lines.append(f"### {rel_path} ({test_result.rule_id})\n")

                        if test_result.diff.startswith("[已知问题]"):
                            lines.append(f"**⚠️ {test_result.diff}**\n")
                        else:
                            # 期望输出
                            lines.append("**期望输出**:")
                            lines.append("```markdown")
                            lines.append(test_result.expected)
                            lines.append("```\n")

                            # 实际输出
                            lines.append("**实际输出**:")
                            lines.append("```markdown")
                            lines.append(test_result.actual)
                            lines.append("```\n")

                            # 差异
                            if test_result.diff:
                                lines.append("**差异**:")
                                lines.append("```diff")
                                lines.append(test_result.diff)
                                lines.append("```\n")

                        lines.append("---\n")

        # 规则统计
        lines.append("## 📈 规则统计\n")
        lines.append("| 规则 | 测试数 | 通过 | 失败 |\n")
        lines.append("|------|--------|------|------|\n")

        # 收集规则统计
        rule_stats: Dict[str, Dict[str, int]] = {}
        for category_summary in self.categories.values():
            for test_result in category_summary.failures:
                rule_id = test_result.rule_id
                if rule_id not in rule_stats:
                    rule_stats[rule_id] = {"total": 0, "passed": 0, "failed": 0}
                rule_stats[rule_id]["total"] += 1
                rule_stats[rule_id]["failed"] += 1

        # 需要包含通过的测试（简化处理）
        for category_summary in self.categories.values():
            passed_count = category_summary.passed
            # 将通过的测试分配到规则（简化，假设均匀分布）
            if category_summary.failures:
                # 有失败案例，统计每个规则的失败数
                rule_failures: Dict[str, int] = {}
                for test_result in category_summary.failures:
                    rule_id = test_result.rule_id
                    rule_failures[rule_id] = rule_failures.get(rule_id, 0) + 1

                # 简化：假设每个失败规则对应相等数量的通过测试
                # 这个不够精确，但作为近似统计
                for rule_id in rule_failures.keys():
                    if rule_id not in rule_stats:
                        rule_stats[rule_id] = {"total": 0, "passed": 0, "failed": 0}

        for rule_id, stats in sorted(rule_stats.items()):
            passed = stats["total"] - stats["failed"]
            lines.append(f"| {rule_id} | {stats['total']} | {passed} | {stats['failed']} |\n")

        lines.append("\n---\n")
        lines.append("*本报告由 markdown-formatter 测试套件自动生成*\n")

        with open(path, 'w', encoding='utf-8') as f:
            f.writelines(lines)
