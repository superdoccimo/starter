# Repository Guidelines

## Project Structure & Module Organization
The repo is intentionally small so agents can ramp quickly. `scripts/scorecard_cli.py` contains the Evidence Scorecard logic and is the only executable module today. Supporting assets live in `data/` (indicator schema JSON), `templates/` (YouTube/blog markdown skeletons and JSON-LD snippets), and `docs/ROADMAP.md` (milestones). Keep schema edits in `data/` and marketing copy in `templates/`; add any new automation scripts beside the existing CLI to keep discovery simple.

## Build, Test, and Development Commands
- `python3 scripts/scorecard_cli.py --title "Example" --source-type social --provenance unknown --reply-behavior ignores_questions`: runs the scorecard end to end; great for smoke tests after modifications.
- `python3 -m venv .venv && source .venv/bin/activate`: optional virtualenv before installing future deps.
- `python3 -m pip install -r requirements.txt` (add the file if new libraries are introduced) keeps runtime parity across agents.
Document any new command you add in `README.md` so other contributors inherit the workflow immediately.

## Coding Style & Naming Conventions
Python follows PEP 8: 4-space indents, snake_case variables, and lowercase-with-hyphen CLI flags (`--source-type`). Store tunable weights or schema defaults in module-level dicts for easy inspection. Format JSON output with `json.dumps(..., indent=2, ensure_ascii=False)` to preserve international characters in templates.

## Testing Guidelines
There is no automated suite yet, so rely on scenario-driven CLI runs. Pair every behavioral change with a saved sample input/output block in the PR description or in `docs/` for traceability. When you add tests, mirror the CLI arguments as fixtures and prefer `pytest` for its terse parametrization.

## Commit & Pull Request Guidelines
Write imperative, scope-prefixed commits (`scorecard: allow signed media weighting`). Reference issue IDs when available and summarize both motivation and result. Every PR should include: purpose, manual verification steps (commands above), any schema or template diffs, and screenshots when UI-facing collateral is affected. Keep changesets narrow so agents can review quickly; split doc-only updates from logic changes when possible.

## Security & Configuration Tips
Treat `data/indicators.schema.json` as the contract for downstream automation—validate additions before shipping. Do not embed API keys or PII in templates. If experimenting with new integrations, gate credentials via environment variables and document them in a `.env.example` rather than committing secrets.
