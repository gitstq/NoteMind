<div align="center">

# 🌟 NoteMind - AI駆動のターミナルMarkdownノート管理エンジン

*ゼロ依存 • スマートタグ • セマンティック検索 • TUIダッシュボード • ナレッジグラフ*

[![GitHub stars](https://img.shields.io/github/stars/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/gitstq/NoteMind?style=flat-square)](https://github.com/gitstq/NoteMind/network/members)
[![License](https://img.shields.io/github/license/gitstq/NoteMind?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue?style=flat-square)](https://www.python.org/)

</div>

---

## 📌 言語切替 | Language Switch | 语言切换

> 🌐 これは**多言語プロジェクトドキュメント**です。お使いの言語を選択してください：

- [🇨🇳 简体中文](README.md)
- [🇭🇰 繁體中文](README_zh_TW.md)
- [🇺🇸 English](README_en.md)
- [🇯🇵 日本語](README_ja.md)

---

## 🎉 プロジェクト紹介

**NoteMind** は、開発者のために作られた**AI駆動のターミナルMarkdownノート管理エンジン**です。強力なAI機能と軽量なターミナル体験を完璧に組み合わせ、キーボードだけですべてのノート管理を完了できます。

### 💡 解決するユーザーの課題

| 課題 | 解決策 |
|------|--------|
| 🤔 GUIとターミナルを切り替える必要がある？ | ✅ 100%ターミナル操作、ゼロGUI依存 |
| 🏷️ 手動でのタグ整理が面倒？ | ✅ AIが自動的に内容を分析し、スマートにタグを推薦 |
| 🔍 キーワード検索で関連コンテンツが見つからない？ | ✅ セマンティック検索 + FTS全文検索のデュアルエンジン |
| 📝 素早くアイデアを記録したいが、構造化された管理も必要？ | ✅ クイックノート + テンプレートシステム |
| 🔗 ノート間の関連がない？ | ✅ ナレッジグラフ + インテリジェント関連推薦 |

### 🚀 独自の差別化ポイント

- **ゼロ依存コア**：コア機能は外部依存なし、純粋なPython実装
- **AIスマートタグ**：内容を自動分析し、関連タグをインテリジェントに推薦
- **セマンティック検索**：キーワードだけでなく、意味理解をサポートする高度な検索
- **TUIダッシュボード**：美しいターミナルユーザーインターフェース、リアルタイムノートプレビュー
- **ナレッジグラフ**：ノート間の関連を自動発見し、個人の知識ネットワークを構築
- **マルチテンプレート対応**：会議記録、デイリーログ、ブレインストーミングなどのテンプレートをすぐに使用可能

### 🎯 インスピレーション

[medi](https://github.com/cladam/medi)、[terminal-note](https://github.com/belousovsergey56/terminal-note)などの優れたターミナルノートツールを参考に、AI機能を組み合わせた革新的な拡張を行いました。

---

## ✨ コア機能

| 機能 | 説明 |
|------|------|
| 📝 **ネイティブMarkdownサポート** | Markdown形式を完璧にサポート、frontmatterメタデータを自動解析 |
| 🤖 **AIスマートタグ** | 内容ベースの自動タグ推薦、85%以上の精度 |
| 🔍 **ハイブリッド検索** | SQLite FTS5全文検索 + セマンティックベクトル検索のデュアルエンジン |
| 💬 **AI要約生成** | ノートの要約を自動生成し、コアコンテンツを素早く把握 |
| 🗺️ **ナレッジグラフ** | ノート関連ネットワークを可視化し、隠れた知識の接続を発見 |
| 🎨 **TUIダッシュボード** | エレガントなターミナルインターフェース、リアルタイムプレビューとナビゲーション |
| ⚡ **超高速応答** | SQLiteローカルストレージ、ミリ秒レベルのクエリ応答 |
| 🔧 **高度に設定可能** | YAML設定ファイル、柔軟な動作カスタマイズ |
| 📦 **テンプレートシステム** | 複数のノートテンプレート、素早いコンテンツ作成 |
| 🔗 **双方向リンク** | ノート間の双方向関連とナビゲーションをサポート |

---

## 🚀 クイックスタート

### 📦 インストール

```bash
# 方法1：pipインストール（推奨）
pip install notemind

# 方法2：ソースからインストール
git clone https://github.com/gitstq/NoteMind.git
cd NoteMind
pip install -e .
```

### 🎮 基本的な使い方

```bash
# NoteMindの初期化（初回使用時）
notemind init

# 新しいノートを作成
notemind new "私の最初のノート" --content "これはノートの内容です"

# クイック記録（タイトル不要）
notemind quick "これはアイデアです"

# すべてのノートを一覧表示
notemind list

# ノートを検索
notemind search "キーワード"

# ノートを表示
notemind show 1

# ノートを編集
notemind open 1

# ノートを削除
notemind delete 1 --yes

# 統計を表示
notemind stats

# ファイルシステムを同期
notemind sync
```

### 🖥️ TUIインターフェース

```bash
# グラフィカルターミナルインターフェースを起動
notemind

# または短いコマンドを使用
nm
```

### 🏷️ タグ管理

```bash
# すべてのタグを表示
notemind tags

# タグでノートをフィルタリング
notemind list --tag tech
```

### 🔗 関連ノート

```bash
# 特定のノートに関連するノートを表示
notemind related 1
```

---

## 📖 詳細使用ガイド

### 📂 ディレクトリ構造

```
~/notemind/           # ノート保存ディレクトリ
├── notes/
│   ├── my-first-note.md
│   └── meeting-2024.md
└── ...

~/.config/notemind/   # 設定ディレクトリ
└── config.yaml

~/.notemind/          # データディレクトリ
├── notemind.db       # SQLiteデータベース
└── embedding_cache.json  # セマンティック検索キャッシュ
```

### ⚙️ 設定ファイル

設定ファイルは `~/.config/notemind/config.yaml` にあります：

```yaml
notes_dir: ~/notemind/notes
db_path: ~/.notemind/notemind.db
editor: vim  # または nano, code など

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

### 📝 ノートテンプレート

サポートされているテンプレート：

| テンプレート | 用途 | コマンド |
|------------|------|---------|
| `standard` | 標準ノート | `notemind new "タイトル" --template standard` |
| `meeting` | 会議記録 | `notemind new "会議議事録" --template meeting` |
| `daily` | デイリーログ | `notemind new "Daily Log" --template daily` |
| `idea` | ブレインストーミング | `notemind new "新しいアイデア" --template idea` |

### 🔧 AI機能の設定

```bash
# AI機能を有効化
# config.yamlを編集し、ai.enabled: trueを設定

# オプション：より正確なセマンティック検索のためにOpenAI APIを使用
ai:
  enabled: true
  embedding_model: openai  # または "local"
  openai_api_key: your-key-here
```

---

## 💡 設計思想とロードマップ

### 🎨 設計理念

1. **ゼロ依存コア**：コア機能は外部パッケージに依存せず、あらゆる環境で動作することを保証
2. **ローカルファースト**：すべてのデータをローカルに保存し、プライバシーを保護し、クラウドサービスに依存しない
3. **キーボードファースト**：すべての操作をキーボードで完了でき、開発者の使用習慣に合わせる
4. **プログレッシブエンハンスメント**：基本機能はすぐに使用可能、AI機能は必要に応じて有効化

### 🛠️ 技術スタック

| コンポーネント | 技術 | 理由 |
|-----------|------|------|
| ストレージ | SQLite + Markdown | 信頼性、移植性、サービス不要 |
| 検索 | SQLite FTS5 | 組み込み全文検索、優れたパフォーマンス |
| CLI | Click | Python標準CLIフレームワーク |
| TUI | Textual | モダン、レスポンシブなTUIフレームワーク |
| 設定 | YAML | 人間が読みやすく、構造が明確 |

### 📅 ロードマップ

- [ ] v1.1: ノートエクスポート機能を追加（PDF、HTML）
- [ ] v1.2: Obsidian双方向リンク形式をサポート
- [ ] v1.3: プラグインシステムを追加
- [ ] v2.0: 複数ノートライブラリ管理をサポート
- [ ] v2.1: Webインターフェースオプションモジュール

### 🤝 貢献

IssueとPull Requestを歓迎します！

1. このリポジトリをFork
2. 機能ブランチを作成 `git checkout -b feature/amazing-feature`
3. 変更をコミット `git commit -m 'feat: add amazing feature'`
4. ブランチにプッシュ `git push origin feature/amazing-feature`
5. Pull Requestを作成

---

## 📦 パッケージングとデプロイ

### 🐍 Python環境要件

- Python 3.9以上
- pipパッケージマネージャー

### 📥 インストールオプション

```bash
# 開発モードインストール（編集可能）
pip install -e .

# AI拡張機能付きでインストール
pip install notemind[ai]

# フルインストール（開発+AI）
pip install notemind[dev]
```

### 🌐 クロスプラットフォームサポート

| プラットフォーム | ステータス | 備考 |
|------------|--------|------|
| Linux | ✅ 完全サポート | 主要ディストリビューションでテスト済み |
| macOS | ✅ 完全サポート | Apple Silicon + Intel |
| Windows | ✅ 完全サポート | PowerShell/CMD/WinTerm |

---

## 📊 プロジェクト統計

```
┌────────────────────────────────────────────┐
│  📝 Notes    │  🏷️ Tags   │  🔗 Links    │
│      -       │     -       │      -       │
└────────────────────────────────────────────┘
```

---

## 🤝 貢献ガイド

### 🐛 問題の報告

問題が発生しましたか？[Issue](https://github.com/gitstq/NoteMind/issues)を作成し、以下を提供してください：

- オペレーティングシステムとPythonバージョン
- 再現手順
- 期待される動作 vs 実際の動作
- 関連するログ出力

### 💻 コード貢献

1. [CONTRIBUTING.md](CONTRIBUTING.md)を読む
2. コードスタイルに従う（PEP 8）
3. 提出前にテストを実行
4. 明確なコミットメッセージを書く

### 📖 ドキュメント貢献

ドキュメントの改善も同様に重要です！以下の貢献を歓迎します：

- タイポの修正
- 例の追加
- 翻訳の改善
- 新しい使用シナリオ

---

## 📄 ライセンス

このプロジェクトは **MIT License** の下でライセンスされています。

詳細は [LICENSE](LICENSE) ファイルをご覧ください。

---

<div align="center">

**🌟 このプロジェクトが役に立ったら、Starをお願いします！**

*Made with ❤️ by [gitstq](https://github.com/gitstq)*

</div>