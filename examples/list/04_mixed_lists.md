---
rule: mixed-lists
category: list
type: example
difficulty: intermediate
description: 混合列表类型的处理
tags: [list, formatting, mixed]
---

# 混合列表示例

## 规则说明

此示例展示文档中同时包含无序列表、有序列表、任务列表时，格式化规则如何处理。

## 输入示例 (格式化前)

```markdown
# 项目文档

## 功能列表

主要功能：
* 功能一
- 功能二
+ 功能三

次要功能：
1. 功能 A
2. 功能 B
3. 功能 C

## 任务清单

待办任务：
* [ ] 编写文档
- [x] 编写代码
+ [ ] 测试功能

详细步骤：
1. 需求分析
2. 设计方案
* 实现功能
- 编写测试
+ 部署上线
```

## 输出示例 (格式化后)

```markdown
# 项目文档

## 功能列表

主要功能：
* 功能一
- 功能二
+ 功能三

次要功能：
1. 功能 A
2. 功能 B
3. 功能 C

## 任务清单

待办任务：
* [ ] 编写文档
- [x] 编写代码
+ [ ] 测试功能

详细步骤：
1. 需求分析
2. 设计方案
* 实现功能
- 编写测试
+ 部署上线
```## 应用的修复

| 位置 | 原始内容 | 修复后 | 修复规则 |
|------|---------|--------|---------|
| 第 6-8 行 | `*`, `-`, `+` 混用 | 全部改为 `-` | list-marker-style |
| 第 11-13 行 | 有序列表 | 保持不变 | - |
| 第 20-22 行 | `* [ ]`, `- [x]`, `+ [ ]` 混用 | 全部改为 `-` | list-marker-style |
| 第 25-29 行 | 有序 + 无序混合 | 仅统一无序部分 | list-marker-style |

## 使用方法

### CLI

```bash
# 标准格式化
markdown-formatter format example.md --preset documentation

# 检查模式
markdown-formatter format example.md --check

# 自定义列表标记
markdown-formatter format example.md --list-marker "*"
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

## 列表类型对照表

| 类型 | 标记 | 是否被修改 | 说明 |
|------|------|-----------|------|
| 无序列表 | `-`, `*`, `+` | 是 | 统一为配置的标记 |
| 有序列表 | `1.`, `2.`, `3.` | 否 | 保持原样 |
| 任务列表 | `- [ ]`, `- [x]` | 部分修改 | 仅修改标记部分 |
| 定义列表 | `: ` 分隔 | 否 | 不处理 |

## 混合模式示例

### 模式 1：无序 + 有序

```markdown
# 输入
- 无序项一
- 无序项二
  1. 有序子项一
  2. 有序子项二
- 无序项三

# 输出
- 无序项一
- 无序项二
  1. 有序子项一
  2. 有序子项二
- 无序项三
```

### 模式 2：任务列表

```markdown
# 输入
* [ ] 未完成
- [x] 已完成
+ [ ] 未完成

# 输出
- [ ] 未完成
- [x] 已完成
- [ ] 未完成
```

### 模式 3：描述列表

```markdown
# 输入
- **术语一**: 定义一
- **术语二**: 定义二

# 输出（保持不变）
- **术语一**: 定义一
- **术语二**: 定义二
```

## 复杂混合场景

### 场景：技术文档

```markdown
# API 文档

## 端点列表

主要端点：

- `GET /users` - 获取用户列表
- `POST /users` - 创建用户
- `PUT /users/:id` - 更新用户
- `DELETE /users/:id` - 删除用户

## 使用步骤

1. 注册账户
2. 获取 API Key
3. 调用端点
   - 认证请求
   - 发送数据
   - 处理响应
4. 解析结果

## 开发计划

本周任务：

- [ ] 设计 API
- [x] 编写文档
- [ ] 添加测试
- [ ] 部署服务

详细步骤：

1. 确定需求
2. 设计接口
3. 实现功能
4. 编写文档
5. 测试验证
6. 发布上线
```

### 格式化后

```markdown
# API 文档

## 端点列表

主要端点：

- `GET /users` - 获取用户列表
- `POST /users` - 创建用户
- `PUT /users/:id` - 更新用户
- `DELETE /users/:id` - 删除用户

## 使用步骤

1. 注册账户
2. 获取 API Key
3. 调用端点
  - 认证请求
  - 发送数据
  - 处理响应
4. 解析结果

## 开发计划

本周任务：

- [ ] 设计 API
- [x] 编写文档
- [ ] 添加测试
- [ ] 部署服务

详细步骤：

1. 确定需求
2. 设计接口
3. 实现功能
4. 编写文档
5. 测试验证
6. 发布上线
```

## 相关规则

- [list-marker-style](../list/01_list_marker_style.md) - 统一列表标记
- [list-indent](../list/02_list_indent.md) - 列表缩进
- [nested-lists](../list/03_nested_lists.md) - 嵌套列表

## 注意事项

- **有序列表不受影响**: 数字列表保持原样
- **任务列表的 checkbox**: `[ ]` 和 `[x]` 会被保留
- **缩进统一**: 所有列表使用相同的缩进规则
- **空行保留**: 不同列表之间的空行会被保留

## 技术细节

- **list-marker-style 规则**:
  - 仅匹配 `*`, `+`, `-` 开头的无序列表
  - 不影响 `1.` 开头的有序列表
  - 不影响 `- [` 开头的任务列表（标记部分会被统一）

- **list-indent 规则**:
  - 基于层级计算缩进
  - 适用于所有类型的列表

## 最佳实践

1. **无序列表**: 使用 `-`（最通用）
2. **有序列表**: 用于步骤、优先级等有顺序的内容
3. **任务列表**: 用于待办事项、检查清单
4. **嵌套规则**:
   - 顶层使用无序列表
   - 子列表可以用有序列表表示步骤
   - 避免混合时超过 3 层
5. **空行规则**: 不同列表之间用空行分隔

## 常见模式

### 步骤说明

```markdown
## 安装指南

前置要求：

- Node.js 16+
- npm 或 yarn
- Git

安装步骤：

1. 克隆仓库
2. 安装依赖
   - npm install
   - 或 yarn install
3. 配置环境
4. 启动服务

```

### 功能对比

```markdown
## 功能对比

| 特性 | 社区版 | 专业版 |
|------|--------|--------|
| 用户数 | 5 | 无限 |
| 存储 | 1GB | 100GB |

功能清单：

- 基础功能
  - 用户管理
  - 数据同步
- 高级功能（仅专业版）
  - API 访问
  - 团队协作
  - 高级分析
```

## 编辑器快捷键

### VS Code

- `Ctrl/Cmd + Shift + ]`: 增加缩进
- `Ctrl/Cmd + Shift + [`: 减少缩进
- `Alt + Up/Down`: 移动列表项
- `Ctrl/Cmd + /`: 切换注释

## 验证检查表

- [ ] 无序列表标记统一（推荐 `-`）
- [ ] 有序列表保持不变
- [ ] 任务列表 checkbox 保持不变
- [ ] 嵌套列表缩进正确（每层 2 空格）
- [ ] 不同列表之间有空行分隔
- [ ] 列表内容换行后正确对齐
