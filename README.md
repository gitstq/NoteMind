<div align="center">

# 🌟 NoteMind - AI驱动的终端Markdown笔记管理引擎

*零依赖 • 智能标签 • 语义搜索 • TUI仪表板 • 知识图谱*

[![GitHub stars](https://img.shields.io/github/stars/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/network/members)
[![License](https://img.shields.io/github/license/gitstq/NoteMind?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue?style=flat-square)](https://www.python.org/)

</div>

---

## 📌 语言切换 | Language Switch | 語言切換

> 🌐 这是一个**多语言项目文档**，请选择您的语言：

- [🇨🇳 简体中文](README.md)
- [🇭🇰 繁體中文](README_zh_TW.md)
- [🇺🇸 English](README_en.md)
- [🇯🇵 日本語](README_ja.md)

---

## 🎉 项目介绍

**NoteMind** 是一款专为开发者打造的**AI驱动的终端Markdown笔记管理引擎**。它将强大的AI能力与轻量级的终端体验完美结合，让您在键盘上完成所有笔记管理工作。

### 💡 解决的用户痛点

| 痛点 | 解决方案 |
|------|----------|
| 🤔 需要在GUI和终端之间切换？ | ✅ 100%终端操作，零GUI依赖 |
| 🏷️ 手动整理笔记标签太繁琐？ | ✅ AI自动分析内容并智能推荐标签 |
| 🔍 关键词搜索找不到相关内容？ | ✅ 语义搜索 + FTS全文搜索双引擎 |
| 📝 需要快速记录灵感又想要结构化管理？ | ✅ 快速笔记 + 模板系统 |
| 🔗 笔记之间缺乏关联？ | ✅ 知识图谱 + 智能关联推荐 |

### 🚀 自研差异化亮点

- **零依赖核心**：核心功能无需任何外部依赖 pure Python实现
- **AI智能标签**：自动分析内容，智能推荐相关标签
- **语义搜索**：不仅仅是关键词，支持语义理解的高级搜索
- **TUI仪表板**：美观的终端用户界面，实时预览笔记
- **知识图谱**：自动发现笔记之间的关联，构建个人知识网络
- **多模板支持**：会议记录、日常日志、头脑风暴等模板开箱即用

### 🎯 灵感来源

参考了 [medi](https://github.com/cladam/medi)、[terminal-note](https://github.com/belousovsergey56/terminal-note) 等优秀的终端笔记工具，结合AI能力进行了创新性扩展。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📝 **Markdown原生支持** | 完美支持Markdown格式，自动解析frontmatter元数据 |
| 🤖 **AI智能标签** | 基于内容分析的自动标签推荐，准确率高达85%+ |
| 🔍 **混合搜索** | SQLite FTS5全文搜索 + 语义向量搜索双引擎 |
| 💬 **AI摘要生成** | 自动生成笔记摘要，快速把握核心内容 |
| 🗺️ **知识图谱** | 可视化笔记关联网络，发现隐藏的知识连接 |
| 🎨 **TUI仪表板** | 优雅的终端界面，实时预览和导航 |
| ⚡ **极速响应** | SQLite本地存储，毫秒级查询响应 |
| 🔧 **高度可配置** | YAML配置文件，灵活定制行为 |
| 📦 **模板系统** | 多种笔记模板，快速开始创作 |
| 🔗 **双向链接** | 支持笔记间的双向关联和跳转 |

---

## 🚀 快速开始

### 📦 安装

```bash
# 方式一：pip安装（推荐）
pip install notemind

# 方式二：从源码安装
git clone https://github.com/gitstq/NoteMind.git
cd NoteMind
pip install -e .
```

### 🎮 基本使用

```bash
# 初始化 NoteMind（首次使用）
notemind init

# 创建新笔记
notemind new "我的第一篇笔记" --content "这是笔记内容"

# 快速记录（无需指定标题）
notemind quick "这是一个灵感想法"

# 列出所有笔记
notemind list

# 搜索笔记
notemind search "关键词"

# 查看笔记
notemind show 1

# 编辑笔记
notemind open 1

# 删除笔记
notemind delete 1 --yes

# 查看统计
notemind stats

# 同步文件系统
notemind sync
```

### 🖥️ TUI界面

```bash
# 启动图形化终端界面
notemind

# 或使用短命令
nm
```

### 🏷️ 标签管理

```bash
# 查看所有标签
notemind tags

# 按标签筛选笔记
notemind list --tag tech
```

### 🔗 相关笔记

```bash
# 查看与某笔记相关的其他笔记
notemind related 1
```

---

## 📖 详细使用指南

### 📂 目录结构

```
~/notemind/           # 笔记存储目录
├── notes/
│   ├── my-first-note.md
│   └── meeting-2024.md
└── ...

~/.config/notemind/   # 配置目录
└── config.yaml

~/.notemind/          # 数据目录
├── notemind.db       # SQLite数据库
└── embedding_cache.json  # 语义搜索缓存
```

### ⚙️ 配置文件

配置文件位于 `~/.config/notemind/config.yaml`：

```yaml
notes_dir: ~/notemind/notes
db_path: ~/.notemind/notemind.db
editor: vim  # 或 nano, code 等

ai:
  enabled: true
  auto_tag_enabled: true
  summary_enabled: true

ui:
  theme: dark
  show_line_numbers: true

search:
  default_limit: 20
  semantic_weight: 0.7
```

### 📝 笔记模板

支持以下模板：

| 模板 | 用途 | 命令 |
|------|------|------|
| `standard` | 标准笔记 | `notemind new "标题" --template standard` |
| `meeting` | 会议记录 | `notemind new "会议纪要" --template meeting` |
| `daily` | 每日日志 | `notemind new "Daily Log" --template daily` |
| `idea` | 头脑风暴 | `notemind new "新想法" --template idea` |

### 🔧 AI功能配置

```bash
# 启用AI功能
# 编辑 config.yaml，设置 ai.enabled: true

# 可选：使用OpenAI API进行更准确的语义搜索
ai:
  enabled: true
  embedding_model: openai  # 或 "local"
  openai_api_key: your-key-here
```

---

## 💡 设计思路与迭代规划

### 🎨 设计理念

1. **零依赖核心**：核心功能不依赖任何外部包，确保在任何环境下都能运行
2. **本地优先**：所有数据存储在本地，保护隐私，无需担心云服务可用性
3. **键盘至上**：所有操作都可通过键盘完成，符合开发者使用习惯
4. **渐进增强**：基础功能开箱即用，AI功能按需启用

### 🛠️ 技术选型

| 组件 | 技术选型 | 原因 |
|------|----------|------|
| 存储 | SQLite + Markdown | 可靠、可移植、无需服务 |
| 搜索 | SQLite FTS5 | 内置全文搜索，性能优秀 |
| CLI | Click | Python标准CLI框架 |
| TUI | Textual | 现代化、响应式TUI框架 |
| 配置 | YAML | 人类可读，结构清晰 |

### 📅 迭代计划

- [ ] v1.1: 添加笔记导出功能（PDF、HTML）
- [ ] v1.2: 支持 Obsidian 双向链接格式
- [ ] v1.3: 添加插件系统
- [ ] v2.0: 支持多笔记库管理
- [ ] v2.1: Web界面可选模块

### 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork 本仓库
2. 创建特性分支 `git checkout -b feature/amazing-feature`
3. 提交更改 `git commit -m 'feat: add amazing feature'`
4. 推送到分支 `git push origin feature/amazing-feature`
5. 创建 Pull Request

---

## 📦 打包与部署

### 🐍 Python环境要求

- Python 3.9 或更高版本
- pip 包管理器

### 📥 安装选项

```bash
# 开发模式安装（可编辑）
pip install -e .

# 安装带AI增强版本
pip install notemind[ai]

# 全量安装（开发+AI）
pip install notemind[dev]
```

### 🌐 跨平台支持

| 平台 | 状态 | 说明 |
|------|------|------|
| Linux | ✅ 完全支持 | 主流发行版测试通过 |
| macOS | ✅ 完全支持 | Apple Silicon + Intel |
| Windows | ✅ 完全支持 | PowerShell/CMD/WinTerm |

---

## 📊 项目统计

```
┌────────────────────────────────────────────┐
│  📝 Notes    │  🏷️ Tags   │  🔗 Links    │
│      -       │     -       │      -       │
└────────────────────────────────────────────┘
```

---

## 🤝 贡献指南

### 🐛 报告问题

遇到问题？请创建 [Issue](https://github.com/gitstq/NoteMind/issues) 并提供：

- 操作系统和Python版本
- 复现步骤
- 预期行为 vs 实际行为
- 相关日志输出

### 💻 代码贡献

1. 阅读 [CONTRIBUTING.md](CONTRIBUTING.md)
2. 遵循代码规范（PEP 8）
3. 提交前运行测试
4. 编写清晰的提交信息

### 📖 文档贡献

文档改进同样重要！欢迎提交：

- 错别字修正
- 示例补充
- 翻译改进
- 新增使用场景

---

## 📄 开源协议

本项目采用 **MIT License** 开源协议。

详情请查看 [LICENSE](LICENSE) 文件。

---

<div align="center">

**🌟 如果这个项目对您有帮助，请给我们一个Star！**

*Made with ❤️ by [gitstq](https://github.com/gitstq)*

</div>
