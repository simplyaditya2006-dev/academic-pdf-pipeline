# DESIGN_PLAN.md — Unit 1: Cost Accounting (Introduction)

## 1. Source Grounding (Phase 1)
- **Source File:** `Unit 1 - Introduction.pdf` (39 pages, grounded in NotebookLM).
- **Coverage Scope:** Sections `1.0` through `1.11` (including `1.2.1`, `1.2.2`, `1.5.1`, `1.5.2`, all 5 Check Your Progress sets / 17 questions, 7 Useful Books, and 6 Terminal Questions).
- **Flag-Only OCR Policy:** Source PDF glitches (`1.0 ОВЈЕСTIVES` on p. 4, `ess.` on p. 19/24) are logged strictly as `Flagged Only` and never silently fabricated.

## 2. Three-Layer Identity System (Phase 2)
- **Global Layer:** A4 Portrait (`210mm x 297mm`), body `9.8pt` (strict floor `>= 9.5pt`, nothing `< 8pt`), Honesty Protocol badges (`Source`, `Simplified explanation`, `Flagged`), semantic callouts (`MCQ Trap` amber, `Confusion Area` blue, `Flagged` red), selectable text + vector inline SVG.
- **Unit Layer (Cost Accounting — Editorial v5):** Warm editorial ink (`#111318`) on crisp paper (`#ffffff`), calm slate-cobalt accent (`#1e40af`), warm stone diagram canvas (`#f6f5f1`), 3 switchable themes (`editorial`, `notebook`, `latex`) strictly inside `:root` tokens. Zero gradients, zero drop shadows, zero nested cards.
- **Topic Layer:** Alternating Editorial prose, Booktabs three-line tables (row-paginated), Orthogonal inline SVG diagrams (8px grid), and `Kalam` margin callouts.

## 3. Single-Engine 1:1 Parity Contract (Phase 4 & 5)
- **Engine:** Chromium + Playwright + Paged.js (`scripts/render_and_audit.py`) via GitHub Actions CI (`pdf-audit.yml`) or Google Colab.
- **Fail-Closed Gates:** `verify_completeness.py` (Exit 0), `0px` overflow, `0` blank pages, `0` clipped boxes, real webfonts loaded (`document.fonts`), non-final `fill_ratio >= 0.65`.
- **Approval Gate:** `--export-pdf` runs ONLY after explicit user review of `build/pages/page-XX.png`.
