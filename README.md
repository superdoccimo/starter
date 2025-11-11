# Tech-over-Gold Starter

![Built with ChatGPT](https://img.shields.io/badge/Built%20with-ChatGPT-10a37f.svg)
![Assisted by Codex](https://img.shields.io/badge/Assisted%20by-Codex-6f42c1.svg)
![MIT](https://img.shields.io/badge/License-MIT-blue.svg)

本リポジトリは ChatGPT（“Chappie”） と Codex の支援を受けて作成しました。設計・最終判断・責任は mamu にあります。

A pragmatic starter kit to **turn ideas into repeatable tools**. It ships with:
- **Evidence Scorecard (CLI)**: score claims (posts, articles, videos) by provenance & reproducibility.
- **Content Templates**: YouTube description, blog skeletons with JSON-LD, FAQ, Breadcrumb.
- **Decision Checklists**: Conditions to shift exposure from gold to technology (your “stone theory”).
- **Roadmap**: From manual use → semi-auto pipelines (WordPress/Strapi/Next.js/Sheets).

> Philosophy: *Short/medium = macro and data; Long = technology’s learning curves.*

## Quickstart

```bash
python3 scripts/scorecard_cli.py --title "Example claim"   --source-type "social"   --has-primary-source false   --independent-corroboration 1   --provenance "unknown"   --media-signed false   --reply-behavior "ignores_questions"
```

Outputs a JSON score and a human-readable verdict.

## Structure
- `scripts/scorecard_cli.py` — the CLI tool.
- `templates/` — YouTube & Blog templates (+ JSON-LD blocks).
- `docs/ROADMAP.md` — milestones and integration hints.
- `data/indicators.schema.json` — schema for signals; extend as needed.

## License
MIT
