"""Pytest 配置和自定义选项"""


def pytest_addoption(parser):
    """添加自定义 pytest 选项"""
    parser.addoption(
        "--report-dir",
        action="store",
        default=None,
        help="指定报告输出目录"
    )
    parser.addoption(
        "--report-only",
        action="store_true",
        default=False,
        help="只生成报告，不因低通过率失败"
    )
