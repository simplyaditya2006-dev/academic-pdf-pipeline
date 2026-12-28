# Academic PDF Pipeline (Chromium + Playwright + Paged.js)

Zero-defect, 1:1 parity HTML-to-A4-PDF publishing pipeline powered by a single universal cross-AI skill (**Claude, ChatGPT/GPT, Gemini, Cursor, Codex, Composio**).

## Universal Portable Skill (One Skill Everywhere)
- **Skill Entry:** `skills/academic-pdf-studio/SKILL.md`
- **Setup for Claude / ChatGPT / Gemini / Cursor:** `skills/academic-pdf-studio/PORTABLE_SETUP.md`
- **Master 5-Phase Flow:** `FLOW_PLAN.md`

## Engine & Visual Quality Guarantees
- **Single Rendering Engine:** Chromium via Playwright + Paged.js (`scripts/render_and_audit.py` v3) over local `127.0.0.1` HTTP.
- **Verified Real Print Typography:** `Newsreader`, `Plus Jakarta Sans`, `JetBrains Mono`, and `Kalam` (accents only), verified via `document.fonts`.
- **3 Instant Themes:** Switch `<html data-theme="editorial | notebook | latex">` in `templates/tokens.css` without rewriting notes.
- **Zero Local Install (Google Colab):** Open Google Colab -> **File -> Open notebook -> GitHub** -> `simplyaditya2006-dev/academic-pdf-pipeline` -> `notebooks/build_pdf_colab.ipynb`.
- **Automated Cloud CI (GitHub Actions):** `.github/workflows/pdf-audit.yml` runs completeness + Chromium audit on every push and uploads `build/pages/page-XX.png` + `build/audit_report.json`.
