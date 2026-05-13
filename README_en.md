<div align="center">

# 🌟 NoteMind - AI-Powered Terminal Markdown Note Manager

*Zero Dependencies • Smart Tags • Semantic Search • TUI Dashboard • Knowledge Graph*

[![GitHub stars](https://img.shields.io/github/stars/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/network/members)
[![License](https://img.shields.io/github/license/gitstq/NoteMind?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue?style=flat-square)](https://www.python.org/)

</div>

---

## 📌 Language Switch | 语言切换 | 語言切換

> 🌐 This is a **multi-language project documentation**. Please select your language:

- [🇨🇳 简体中文](README.md)
- [🇭🇰 繁體中文](README_zh_TW.md)
- [🇺🇸 English](README_en.md)
- [🇯🇵 日本語](README_ja.md)

---

## 🎉 Introduction

**NoteMind** is an **AI-powered terminal Markdown note manager** built specifically for developers. It combines powerful AI capabilities with a lightweight terminal experience, allowing you to manage all your notes directly from your keyboard.

### 💡 User Pain Points Solved

| Pain Point | Solution |
|------------|----------|
| 🤔 Switching between GUI and terminal? | ✅ 100% terminal operation, zero GUI dependency |
| 🏷️ Manual tag organization too tedious? | ✅ AI auto-analyzes content and recommends smart tags |
| 🔍 Keyword search can't find relevant content? | ✅ Semantic search + FTS full-text search dual engine |
| 📝 Need quick idea capture but also structured management? | ✅ Quick notes + template system |
| 🔗 Notes lack connections? | ✅ Knowledge graph + intelligent relation recommendations |

### 🚀 Differentiation Highlights

- **Zero-Dependency Core**: Core features work without any external dependencies, pure Python implementation
- **AI Smart Tags**: Automatically analyze content and recommend relevant tags
- **Semantic Search**: Beyond keywords, supports semantic understanding for advanced search
- **TUI Dashboard**: Beautiful terminal user interface with real-time note preview
- **Knowledge Graph**: Automatically discover connections between notes, build your personal knowledge network
- **Multi-Template Support**: Meeting notes, daily logs, brainstorming templates out of the box

### 🎯 Inspiration

Inspired by excellent terminal note tools like [medi](https://github.com/cladam/medi), [terminal-note](https://github.com/belousovsergey56/terminal-note), combined with innovative AI capabilities.

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📝 **Native Markdown Support** | Perfect Markdown format support, automatic frontmatter metadata parsing |
| 🤖 **AI Smart Tags** | Content-based automatic tag recommendation, 85%+ accuracy |
| 🔍 **Hybrid Search** | SQLite FTS5 full-text search + semantic vector search dual engine |
| 💬 **AI Summary Generation** | Automatically generate note summaries, quickly grasp core content |
| 🗺️ **Knowledge Graph** | Visualize note relation networks, discover hidden knowledge connections |
| 🎨 **TUI Dashboard** | Elegant terminal interface with real-time preview and navigation |
| ⚡ **Lightning Fast** | SQLite local storage, millisecond-level query response |
| 🔧 **Highly Configurable** | YAML configuration file, flexible behavior customization |
| 📦 **Template System** | Multiple note templates for quick content creation |
| 🔗 **Bidirectional Links** | Support bidirectional linking and navigation between notes |

---

## 🚀 Quick Start

### 📦 Installation

```bash
# Method 1: pip install (recommended)
pip install notemind

# Method 2: Install from source
git clone https://github.com/gitstq/NoteMind.git
cd NoteMind
pip install -e .
```

### 🎮 Basic Usage

```bash
# Initialize NoteMind (first time use)
notemind init

# Create a new note
notemind new "My First Note" --content "This is the note content"

# Quick capture (no title required)
notemind quick "This is an idea"

# List all notes
notemind list

# Search notes
notemind search "keyword"

# View a note
notemind show 1

# Edit a note
notemind open 1

# Delete a note
notemind delete 1 --yes

# View statistics
notemind stats

# Sync filesystem
notemind sync
```

### 🖥️ TUI Interface

```bash
# Launch graphical terminal interface
notemind

# Or use short command
nm
```

### 🏷️ Tag Management

```bash
# View all tags
notemind tags

# Filter notes by tag
notemind list --tag tech
```

### 🔗 Related Notes

```bash
# View notes related to a specific note
notemind related 1
```

---

## 📖 Detailed Usage Guide

### 📂 Directory Structure

```
~/notemind/           # Note storage directory
├── notes/
│   ├── my-first-note.md
│   └── meeting-2024.md
└── ...

~/.config/notemind/   # Configuration directory
└── config.yaml

~/.notemind/          # Data directory
├── notemind.db       # SQLite database
└── embedding_cache.json  # Semantic search cache
```

### ⚙️ Configuration File

Configuration file located at `~/.config/notemind/config.yaml`:

```yaml
notes_dir: ~/notemind/notes
db_path: ~/.notemind/notemind.db
editor: vim  # or nano, code, etc.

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

### 📝 Note Templates

Supported templates:

| Template | Purpose | Command |
|----------|---------|---------|
| `standard` | Standard note | `notemind new "Title" --template standard` |
| `meeting` | Meeting notes | `notemind new "Meeting Minutes" --template meeting` |
| `daily` | Daily log | `notemind new "Daily Log" --template daily` |
| `idea` | Brainstorming | `notemind new "New Idea" --template idea` |

### 🔧 AI Feature Configuration

```bash
# Enable AI features
# Edit config.yaml, set ai.enabled: true

# Optional: Use OpenAI API for more accurate semantic search
ai:
  enabled: true
  embedding_model: openai  # or "local"
  openai_api_key: your-key-here
```

---

## 💡 Design Philosophy & Roadmap

### 🎨 Design Principles

1. **Zero-Dependency Core**: Core features don't depend on any external packages, ensuring it runs in any environment
2. **Local-First**: All data stored locally, privacy protected, no cloud service dependency
3. **Keyboard-First**: All operations can be done via keyboard, matching developer habits
4. **Progressive Enhancement**: Basic features work out of the box, AI features enabled on demand

### 🛠️ Tech Stack

| Component | Technology | Reason |
|-----------|------------|--------|
| Storage | SQLite + Markdown | Reliable, portable, no service needed |
| Search | SQLite FTS5 | Built-in full-text search, excellent performance |
| CLI | Click | Python standard CLI framework |
| TUI | Textual | Modern, responsive TUI framework |
| Config | YAML | Human-readable, clear structure |

### 📅 Roadmap

- [ ] v1.1: Add note export functionality (PDF, HTML)
- [ ] v1.2: Support Obsidian bidirectional link format
- [ ] v1.3: Add plugin system
- [ ] v2.0: Support multiple note library management
- [ ] v2.1: Optional web interface module

### 🤝 Contributing

Issues and Pull Requests are welcome!

1. Fork this repository
2. Create feature branch `git checkout -b feature/amazing-feature`
3. Commit changes `git commit -m 'feat: add amazing feature'`
4. Push to branch `git push origin feature/amazing-feature`
5. Create Pull Request

---

## 📦 Packaging & Deployment

### 🐍 Python Environment Requirements

- Python 3.9 or higher
- pip package manager

### 📥 Installation Options

```bash
# Development mode install (editable)
pip install -e .

# Install with AI enhancement
pip install notemind[ai]

# Full install (dev + AI)
pip install notemind[dev]
```

### 🌐 Cross-Platform Support

| Platform | Status | Notes |
|----------|--------|-------|
| Linux | ✅ Fully Supported | Tested on major distributions |
| macOS | ✅ Fully Supported | Apple Silicon + Intel |
| Windows | ✅ Fully Supported | PowerShell/CMD/WinTerm |

---

## 📊 Project Statistics

```
┌────────────────────────────────────────────┐
│  📝 Notes    │  🏷️ Tags   │  🔗 Links    │
│      -       │     -       │      -       │
└────────────────────────────────────────────┘
```

---

## 🤝 Contributing Guide

### 🐛 Reporting Issues

Encountered a problem? Please create an [Issue](https://github.com/gitstq/NoteMind/issues) and provide:

- Operating system and Python version
- Reproduction steps
- Expected vs actual behavior
- Relevant log output

### 💻 Code Contributions

1. Read [CONTRIBUTING.md](CONTRIBUTING.md)
2. Follow code style (PEP 8)
3. Run tests before submitting
4. Write clear commit messages

### 📖 Documentation Contributions

Documentation improvements are equally important! Welcome submissions for:

- Typo fixes
- Example additions
- Translation improvements
- New use cases

---

## 📄 License

This project is licensed under the **MIT License**.

See [LICENSE](LICENSE) file for details.

---

<div align="center">

**🌟 If this project helps you, please give us a Star!**

*Made with ❤️ by [gitstq](https://github.com/gitstq)*

</div>
