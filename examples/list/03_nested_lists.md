---
rule: nested-lists
category: list
type: fix
difficulty: intermediate
description: 嵌套列表的处理示例
tags: [list, formatting, nested]
---

# 嵌套列表示例

## 规则说明

此示例展示 `list-marker-style` 和 `list-indent` 规则如何协同处理嵌套列表。

## 输入示例 (格式化前)

```markdown
# 项目计划

* 阶段一：准备
  + 需求分析
  + 技术选型
    - 前端框架
    - 后端框架
  - 团队组建
* 阶段二：开发
  - 前端开发
  * 后端开发
    + API 设计
    + 数据库设计
  + 测试
* 阶段三：部署
+ 服务器配置
- 上线发布
  - 监控配置
    + 性能监控
    + 错误监控
```

## 输出示例 (格式化后)

```markdown
# 项目计划

* 阶段一：准备
  + 需求分析
  + 技术选型
    - 前端框架
    - 后端框架
  - 团队组建
* 阶段二：开发
  - 前端开发
  * 后端开发
    + API 设计
    + 数据库设计
  + 测试
* 阶段三：部署
+ 服务器配置
- 上线发布
  - 监控配置
    + 性能监控
    + 错误监控
```## 应用的修复

| 位置 | 原始问题 | 修复规则 |
|------|---------|---------|
| 第 3 行 | 使用 `*` | 统一为 `-` |
| 第 5 行 | 子列表使用 `+` | 统一为 `-` |
| 第 6 行 | 三级列表使用 `-`（但缩进可能不一致）| 标准化缩进为 4 空格 |
| 第 10 行 | 子列表使用 `*` | 统一为 `-` |
| 第 11 行 | 三级列表使用 `+` | 统一为 `-` |
| 第 15 行 | 顶级列表使用 `+` | 统一为 `-` |
| 第 16 行 | 子列表使用 `-` | 标准化缩进 |

## 使用方法

### CLI

```bash
# 使用 documentation 预设（包含 list-marker-style 和 list-indent）
markdown-formatter format example.md --preset documentation

# 自定义配置
markdown-formatter format example.md \
  --list-marker "-" \
  --list-indent-size 2
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    enabled_rules=[
        "list-marker-style",
        "list-indent"
    ],
    list_marker="-",
    list_indent_size=2
)
```

## 嵌套列表模式

### 模式 1：纯无序列表嵌套

```markdown
- 一级
  - 二级
    - 三级
      - 四级
```

### 模式 2：无序 + 有序列表嵌套

```markdown
- 一级（无序）
  1. 二级（有序）
  2. 二级（有序）
    - 三级（无序）
- 一级（无序）
```

### 模式 3：交替类型（保持不变）

```markdown
# 输入
- 无序一级
  1. 有序二级
  2. 有序二级
    - 无序三级
      * 无序四级
  3. 有序二级

# 输出（有序列表保持不变）
- 无序一级
  1. 有序二级
  2. 有序二级
    - 无序三级
      - 无序四级
  3. 有序二级
```

## 缩进层级可视化

```
层级 0: - 项目
         12345678
层级 1:   - 子项目
层级 2:     - 子子项目
层级 3:       - 最深层
```

## 不同列表类型混合

### 输入

```markdown
* 任务列表
  + [ ] 待办一
  + [x] 已完成
  - [ ] 待办二

* 注意事项
    1. 第一条
    2. 第二条
  - 补充说明
```

### 输出

```markdown
- 任务列表
  - [ ] 待办一
  - [x] 已完成
  - [ ] 待办二

- 注意事项
  1. 第一条
  2. 第二条
  - 补充说明
```

## 复杂嵌套示例

### 输入

```markdown
# 功能列表

* 核心功能
    + 用户管理
      - 登录
      - 注册
        - 邮箱验证
        - 手机验证
    + 权限控制
      - 角色管理
      - 权限分配

* 扩展功能
    - 数据分析
        * 实时统计
        * 历史报表
    - 消息通知
        * 邮件通知
        * 短信通知
        * 站内信
```

### 输出

```markdown
# 功能列表

- 核心功能
  - 用户管理
    - 登录
    - 注册
      - 邮箱验证
      - 手机验证
  - 权限控制
    - 角色管理
    - 权限分配

- 扩展功能
  - 数据分析
    - 实时统计
    - 历史报表
  - 消息通知
    - 邮件通知
    - 短信通知
    - 站内信
```

## 相关规则

- [list-marker-style](../list/01_list_marker_style.md) - 统一列表标记
- [list-indent](../list/02_list_indent.md) - 列表缩进
- [mixed-lists](../list/04_mixed_lists.md) - 混合列表处理

## 注意事项

- **有序列表不受影响**: `1. 2. 3.` 不会被改变
- **任务列表特殊处理**: `[ ]` 和 `[x]` 会被保留
- **最大嵌套层级**: 建议不超过 4 层
- **代码块保护**: 代码块内的列表不会被修改

## 技术细节

- **涉及的规则**:
  - `list-marker-style`: 统一无序列表标记
  - `list-indent`: 标准化缩进
- **执行顺序**: 先 `list-marker-style`，后 `list-indent`
- **配置选项**:
  - `list_marker`: 默认 `-`
  - `list_indent_size`: 默认 2

## 最佳实践

1. **统一使用 `-`**: 最通用且无歧义
2. **2 空格缩进**: 每层缩进 2 个空格
3. **避免过深嵌套**: 超过 4 层时考虑重构
4. **保持同级一致**: 同级列表项应该有相同的缩进和标记
5. **使用子标题**: 深层嵌套可以考虑用子标题替代

## 编辑器支持

### VS Code

安装 Markdown 扩展后：
- 自动缩进
- 可视化列表层级
- 快捷键切换列表标记

### 配置建议

```json
{
  "markdown.extension.list.indentationSize": 2,
  "markdown.extension.list.marker": "-"
}
```

## 常见问题

### Q: 为什么不修改有序列表的标记？

A: 有序列表的数字（1. 2. 3.）有语义含义，修改会破坏顺序。

### Q: 如何处理深层嵌套？

A: 建议：
- 重构文档结构
- 使用子标题
- 减少嵌套层级到 3 层以内

### Q: 任务列表的 checkbox 会被修改吗？

A: 不会，`[ ]` 和 `[x]` 会被原样保留。

## 验证检查表

- [ ] 所有无序列表使用相同标记（推荐 `-`）
- [ ] 每层嵌套缩进 2 个空格
- [ ] 同级列表项缩进一致
- [ ] 有序列表保持不变
- [ ] 任务列表 checkbox 保持不变
- [ ] 嵌套层级不超过 4 层
