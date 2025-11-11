<!--
DO NOT MIX LANGUAGES IN SECTIONS.
Edit JP only under "## 日本語", EN only under "## English".
Keep headings and order mirrored. UTF-8 only.
-->

# Tech-over-Gold Starter

[🇯🇵 日本語](#日本語) | [🇺🇸 English](#english)

![Built with ChatGPT](https://img.shields.io/badge/Built%20with-ChatGPT-10a37f.svg)
![Assisted by Codex](https://img.shields.io/badge/Assisted%20by-Codex-6f42c1.svg)
![MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![CI](https://github.com/superdoccimo/starter/actions/workflows/ci.yml/badge.svg)

---

## 日本語

本リポジトリは **ChatGPT（“Chappie”）** と **Codex** の支援を受けて作成しました。設計・最終判断・責任は **mamu** にあります。

**これは何？**  
アイデアを“再現可能なツール”へ落とし込むスターターです。
- **Evidence Scorecard（CLI）**：投稿や記事をプロビナンス×再現性でスコア化
- **コンテンツ・テンプレ**：YouTube/ブログ + JSON-LD（Article/FAQ/Breadcrumb）
- **意思決定チェック**：金→テクノロジーへの配分切替の条件表
- **ロードマップ**：手動 → 半自動（WordPress/Strapi/Next.js/Sheets）

**クイックスタート**
```bash
python3 scripts/scorecard_cli.py \
  --title "Example claim" \
  --source-type social \
  --provenance unknown \
  --independent-corroboration 1 \
  --reply-behavior ignores_questions
```

**構成**

`scripts/scorecard_cli.py`：スコアカードCLI  
`templates/`：YouTube/ブログ用テンプレとJSON-LD  
`docs/ROADMAP.md`：拡張計画  
`data/indicators.schema.json`：指標スキーマ

**ライセンス**

MIT

---

## English

Built by mamu, with assistance from ChatGPT (“Chappie”) and Codex. Design decisions and responsibility remain with the author.

**What is this?**  
A pragmatic starter to turn ideas into repeatable tools:
- Evidence Scorecard (CLI): provenance × reproducibility scoring
- Content templates: YouTube/Blog + JSON-LD (Article/FAQ/Breadcrumb)
- Decision checklists: when to rotate from gold to technology
- Roadmap: manual → semi-automations (WordPress/Strapi/Next.js/Sheets)

**Quickstart**
```bash
python3 scripts/scorecard_cli.py \
  --title "Example claim" \
  --source-type social \
  --provenance unknown \
  --independent-corroboration 1 \
  --reply-behavior ignores_questions
```

**Structure**

`scripts/scorecard_cli.py` — CLI tool  
`templates/` — YouTube & Blog templates + JSON-LD  
`docs/ROADMAP.md` — milestones  
`data/indicators.schema.json` — schema for signals

**License**

MIT
