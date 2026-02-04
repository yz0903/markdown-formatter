"""测试套件配置"""

from pathlib import Path
from typing import Dict, List

# 测试数据目录
EXAMPLES_DIR = Path(__file__).parent.parent.parent / "examples"

# 要测试的类别
TEST_CATEGORIES = [
    "basic",
    "heading",
    "list",
    "blockquote",
    "code",
    "writing",
    "academic",
    "presets",
]

# 跳过的文件（例如：不是规则示例的文件）
SKIPPED_FILES = {
    "real-world/01_technical_blog_post.md",  # 真实场景，无标准答案
    "real-world/02_api_documentation.md",
    "real-world/03_readme_file.md",
    "real-world/04_research_paper.md",
    "real-world/05_course_notes.md",
    "advanced/01_custom_rules.md",
    "advanced/02_python_api_usage.md",
    "advanced/03_ci_integration.md",
    "advanced/04_batch_processing.md",
}

# 已知问题（预期失败，但记录在案）
KNOWN_ISSUES: Dict[str, str] = {
    # 添加其他已知问题
}

# CI 健康阈值（低于此阈值才失败）
MIN_PASS_RATE = 0.70  # 70% 通过率

# 报告配置
REPORT_DIR = Path(__file__).parent.parent.parent / "reports"
REPORT_ENABLED = True  # 是否启用报告生成
SAVE_LATEST_REPORT = True  # 是否保存为 latest
SAVE_TIMESTAMPED_REPORT = True  # 是否保存带时间戳的报告
