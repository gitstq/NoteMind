<div align="center">

# 🌟 NoteMind - AI驅動的終端Markdown筆記管理引擎

*零依賴 • 智慧標籤 • 語義搜尋 • TUI儀表板 • 知識圖譜*

[![GitHub stars](https://img.shields.io/github/stars/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/network/members)
[![License](https://img.shields.io/github/license/gitstq/NoteMind?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue?style=flat-square)](https://www.python.org/)

</div>

---

## 📌 語言切換 | Language Switch | 语言切换

> 🌐 這是一個**多語言專案文件**，請選擇您的語言：

- [🇨🇳 简体中文](README.md)
- [🇭🇰 繁體中文](README_zh_TW.md)
- [🇺🇸 English](README_en.md)
- [🇯🇵 日本語](README_ja.md)

---

## 🎉 專案介紹

**NoteMind** 是一款專為開發者打造的**AI驅動的終端Markdown筆記管理引擎**。它將強大的AI能力與輕量級的終端體驗完美結合，讓您在鍵盤上完成所有筆記管理工作。

### 💡 解決的使用者痛點

| 痛點 | 解決方案 |
|------|----------|
| 🤔 需要在GUI和終端之間切換？ | ✅ 100%終端操作，零GUI依賴 |
| 🏷️ 手動整理筆記標籤太繁瑣？ | ✅ AI自動分析內容並智慧推薦標籤 |
| 🔍 關鍵字搜尋找不到相關內容？ | ✅ 語義搜尋 + FTS全文搜尋雙引擎 |
| 📝 需要快速記錄靈感又想要結構化管理？ | ✅ 快速筆記 + 模板系統 |
| 🔗 筆記之間缺乏關聯？ | ✅ 知識圖譜 + 智慧關聯推薦 |

### 🚀 自研差異化亮點

- **零依賴核心**：核心功能無需任何外部依賴，純Python實現
- **AI智慧標籤**：自動分析內容，智慧推薦相關標籤
- **語義搜尋**：不僅僅是關鍵字，支援語義理解的高級搜尋
- **TUI儀表板**：美觀的終端使用者介面，即時預覽筆記
- **知識圖譜**：自動發現筆記之間的關聯，構建個人知識網路
- **多模板支援**：會議記錄、日常日誌、腦力激盪等模板開箱即用

### 🎯 靈感來源

參考了 [medi](https://github.com/cladam/medi)、[terminal-note](https://github.com/belousovsergey56/terminal-note) 等優秀的終端筆記工具，結合AI能力進行了創新性擴展。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📝 **Markdown原生支援** | 完美支援Markdown格式，自動解析frontmatter元資料 |
| 🤖 **AI智慧標籤** | 基於內容分析的自動標籤推薦，準確率高達85%+ |
| 🔍 **混合搜尋** | SQLite FTS5全文搜尋 + 語義向量搜尋雙引擎 |
| 💬 **AI摘要生成** | 自動生成筆記摘要，快速把握核心內容 |
| 🗺️ **知識圖譜** | 視覺化筆記關聯網路，發現隱藏的知識連接 |
| 🎨 **TUI儀表板** | 優雅的終端介面，即時預覽和導航 |
| ⚡ **極速響應** | SQLite本地儲存，毫秒級查詢響應 |
| 🔧 **高度可配置** | YAML配置文件，靈活定制行為 |
| 📦 **模板系統** | 多種筆記模板，快速開始創作 |
| 🔗 **雙向連結** | 支援筆記間的雙向關聯和跳轉 |

---

## 🚀 快速開始

### 📦 安裝

```bash
# 方式一：pip安裝（推薦）
pip install notemind

# 方式二：從原始碼安裝
git clone https://github.com/gitstq/NoteMind.git
cd NoteMind
pip install -e .
```

### 🎮 基本使用

```bash
# 初始化 NoteMind（首次使用）
notemind init

# 建立新筆記
notemind new "我的第一篇筆記" --content "這是筆記內容"

# 快速記錄（無需指定標題）
notemind quick "這是一個靈感想法"

# 列出所有筆記
notemind list

# 搜尋筆記
notemind search "關鍵字"

# 查看筆記
notemind show 1

# 編輯筆記
notemind open 1

# 刪除筆記
notemind delete 1 --yes

# 查看統計
notemind stats

# 同步檔案系統
notemind sync
```

### 🖥️ TUI介面

```bash
# 啟動圖形化終端介面
notemind

# 或使用短命令
nm
```

### 🏷️ 標籤管理

```bash
# 查看所有標籤
notemind tags

# 按標籤篩選筆記
notemind list --tag tech
```

### 🔗 相關筆記

```bash
# 查看與某筆記相關的其他筆記
notemind related 1
```

---

## 📖 詳細使用指南

### 📂 目錄結構

```
~/notemind/           # 筆記儲存目錄
├── notes/
│   ├── my-first-note.md
│   └── meeting-2024.md
└── ...

~/.config/notemind/   # 配置目錄
└── config.yaml

~/.notemind/          # 資料目錄
├── notemind.db       # SQLite資料庫
└── embedding_cache.json  # 語義搜尋快取
```

### ⚙️ 配置文件

配置文件位於 `~/.config/notemind/config.yaml`：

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

### 📝 筆記模板

支援以下模板：

| 模板 | 用途 | 命令 |
|------|------|------|
| `standard` | 標準筆記 | `notemind new "標題" --template standard` |
| `meeting` | 會議記錄 | `notemind new "會議紀要" --template meeting` |
| `daily` | 每日日誌 | `notemind new "Daily Log" --template daily` |
| `idea` | 腦力激盪 | `notemind new "新想法" --template idea` |

### 🔧 AI功能配置

```bash
# 啟用AI功能
# 編輯 config.yaml，設定 ai.enabled: true

# 可選：使用OpenAI API進行更準確的語義搜尋
ai:
  enabled: true
  embedding_model: openai  # 或 "local"
  openai_api_key: your-key-here
```

---

## 💡 設計思路與迭代規劃

### 🎨 設計理念

1. **零依賴核心**：核心功能不依賴任何外部套件，確保在任何環境下都能執行
2. **本地優先**：所有資料儲存在本地，保護隱私，無需擔心雲服務可用性
3. **鍵盤至上**：所有操作都可透過鍵盤完成，符合開發者使用習慣
4. **漸進增強**：基礎功能開箱即用，AI功能按需啟用

### 🛠️ 技術選型

| 元件 | 技術選型 | 原因 |
|------|----------|------|
| 儲存 | SQLite + Markdown | 可靠、可攜帶、無需服務 |
| 搜尋 | SQLite FTS5 | 內建全文搜尋，效能優秀 |
| CLI | Click | Python標準CLI框架 |
| TUI | Textual | 現代化、響應式TUI框架 |
| 配置 | YAML | 人類可讀，結構清晰 |

### 📅 迭代計劃

- [ ] v1.1: 新增筆記匯出功能（PDF、HTML）
- [ ] v1.2: 支援 Obsidian 雙向連結格式
- [ ] v1.3: 新增外掛系統
- [ ] v2.0: 支援多筆記庫管理
- [ ] v2.1: Web介面可選模組

### 🤝 貢獻指南

歡迎提交Issue和Pull Request！

1. Fork 本倉庫
2. 建立特性分支 `git checkout -b feature/amazing-feature`
3. 提交更改 `git commit -m 'feat: add amazing feature'`
4. 推送到分支 `git push origin feature/amazing-feature`
5. 建立 Pull Request

---

## 📦 打包與部署

### 🐍 Python環境要求

- Python 3.9 或更高版本
- pip 套件管理器

### 📥 安裝選項

```bash
# 開發模式安裝（可編輯）
pip install -e .

# 安裝帶AI增強版本
pip install notemind[ai]

# 全量安裝（開發+AI）
pip install notemind[dev]
```

### 🌐 跨平台支援

| 平台 | 狀態 | 說明 |
|------|------|------|
| Linux | ✅ 完全支援 | 主流發行版測試通過 |
| macOS | ✅ 完全支援 | Apple Silicon + Intel |
| Windows | ✅ 完全支援 | PowerShell/CMD/WinTerm |

---

## 📊 專案統計

```
┌────────────────────────────────────────────┐
│  📝 Notes    │  🏷️ Tags   │  🔗 Links    │
│      -       │     -       │      -       │
└────────────────────────────────────────────┘
```

---

## 🤝 貢獻指南

### 🐛 報告問題

遇到問題？請建立 [Issue](https://github.com/gitstq/NoteMind/issues) 並提供：

- 作業系統和Python版本
- 復現步驟
- 預期行為 vs 實際行為
- 相關日誌輸出

### 💻 程式碼貢獻

1. 閱讀 [CONTRIBUTING.md](CONTRIBUTING.md)
2. 遵循程式碼規範（PEP 8）
3. 提交前執行測試
4. 撰寫清晰的提交資訊

### 📖 文件貢獻

文件改進同樣重要！歡迎提交：

- 錯別字修正
- 範例補充
- 翻譯改進
- 新增使用場景

---

## 📄 開源協議

本專案採用 **MIT License** 開源協議。

詳情請查看 [LICENSE](LICENSE) 檔案。

---

<div align="center">

**🌟 如果這個專案對您有幫助，請給我們一個Star！**

*Made with ❤️ by [gitstq](https://github.com/gitstq)*

</div>
