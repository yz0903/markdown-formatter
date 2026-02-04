"""测试所有示例文件的格式化结果

这是一个简化的测试入口，实际的健康检查逻辑在 test_suite/health_check.py
"""

import pytest
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules
from tests.test_suite.health_check import test_suite_health_check


@pytest.fixture(scope="module")
def engine() -> FormatEngine:
    """创建格式化引擎（模块级，复用）"""
    engine = FormatEngine()
    register_all_rules(engine)
    return engine


class TestExamples:
    """测试示例文件 - 简化版入口"""

    def test_all_examples(self, engine, request):
        """运行测试套件健康检查"""
        # 直接调用健康检查函数
        test_suite_health_check(engine, request)
