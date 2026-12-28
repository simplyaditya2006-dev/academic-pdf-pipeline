---
name: academic-pdf-studio
description: Universal cross-AI skill (Claude, ChatGPT/GPT, Gemini, Cursor, Codex, Composio) for zero-defect, print-grade A4 academic study-PDF creation. Enforces source grounding, Flag-Only OCR auditing, Hallmark + Unslop design discipline, single-engine Chromium + Playwright + Paged.js rendering (via GitHub Actions, Google Colab, or local CLI), rapid visual revision loops, and hard pre-export approval gates.
---

# Academic PDF Studio (Universal Portable Skill)

Use this single skill in **any AI host** (Claude, ChatGPT/GPT, Gemini, Cursor, Codex, or any MCP-enabled agent) to turn raw academic PDFs/notes into print-grade, zero-defect A4 Portrait study PDFs with 1:1 preview-to-PDF parity.

## 1. Plug-and-Play Access Contract (Give Access -> Start Immediately)
When loaded in any AI host, inspect available tools and adapt automatically:
- **Source Input:** Source PDF(s) via direct upload, NotebookLM, or GitHub.
- **Render Engine Repo:** `simplyaditya2006-dev/academic-pdf-pipeline` (`scripts/render_and_audit.py`, `templates/tokens.css`, GitHub Actions Chromium CI, `notebooks/build_pdf_colab.ipynb`).
- **Optional Tracking:** Notion workspace for Coverage Ledger & Flag-Only OCR Audit DB.
- **Host Adaptation:**
  - *GitHub MCP/API available:* Commit HTML/CSS to repo and verify live GitHub Actions Chromium CI (`exit 0`).
  - *Local CLI available (Claude Code, Cursor, Codex, Antigravity):* Run `python scripts/render_and_audit.py <html_file> --out-dir build --check-only`.
  - *Chat-only host (Claude Web, ChatGPT Web, Gemini Web without MCP):* Produce complete HTML/CSS + hand off to the 1-click Google Colab notebook. Never fabricate preview results.

## 2. Engine Guarantee (No Substandard Engines)
- **Primary Engine:** **Chromium + Playwright + Paged.js** served over local `127.0.0.1` HTTP with deterministic `await window.PagedPolyfill.preview()`, real webfont verification (`document.fonts`), bottom-gap `fill_ratio` monitoring, and `pypdf` A4 verification.
- **Banned for Styled HTML Study PDFs:** `wkhtmltopdf`, `WeasyPrint`, `ReportLab`, `FPDF`, `jsPDF`.
- **Escape-Hatch Engine:** On explicit request for pure dense math/research papers, switch to **Typst** or **LaTeX (Tectonic)**.

## 3. Non-Negotiable Quality & Honesty Gates (Fail-Closed)
1. **Intake Count Check:** Verify expected vs. received pages; never fabricate missing content.
2. **Three-State Reporting:** Label every check `VERIFIED`, `WARNING`, or `UNTESTED`.
3. **Flag, Don't Fix:** Log source OCR typos/glitches in Audit Flags (`Flagged Only`); never silently alter source text.
4. **100% Completeness Gate:** Run `scripts/verify_completeness.py` before preview; zero `TODO`/`TBD`/placeholders.
5. **Hallmark + Unslop Floor:** All colours/fonts strictly in `:root` tokens (`templates/tokens.css`); real print webfonts loaded (`Newsreader`, `Plus Jakarta Sans`, `JetBrains Mono`, `Kalam` accents only); body `>= 9.5pt`, nothing `< 8pt`; `overflow-x: clip`; zero gradients/shadows/nested cards/dynamic JS charts.
6. **Hard Approval Gate:** Export final A4 Portrait PDF (`--export-pdf`) ONLY after explicit user approval of Chromium PNG screenshots (`build/pages/page-XX.png`).

## 4. What If the User Dislikes the PDF / Preview? (Rapid Revision Loop)
Read `references/engine-and-revision.md` for full rules:
1. **Look/Vibe:** Flip `<html data-theme="editorial | notebook | latex">` or tweak `:root` tokens in `templates/tokens.css` (zero content rewrite).
2. **Page Breaks / Bottom Gaps:** Read `fill_ratio` in `audit_report.json` and tune only the flagged section breaks or diagram sizing.
3. **Content/Diagrams:** Edit only the requested section's Hinglish notes or inline SVG.
4. **Re-audit & Re-approve:** Re-run Chromium `--check-only` (~35s in CI/Colab) and inspect updated PNGs before exporting final PDF.

## 5. Reference Modules
- `PORTABLE_SETUP.md` — 1-minute install guide for Claude, ChatGPT/GPT, Gemini, Cursor, Codex, and Composio.
- `references/design-floor.md` — Hallmark + Unslop + 3-Layer Identity tokens.
- `references/engine-and-revision.md` — Single-engine guarantee, font lock, gap detection, and revision loop.
