# DESIGN_PLAN.md — Unit 1: Generative AI Fundamentals

## 1. Three-Layer Identity System
- **Global Layer:** A4 Portrait (`210mm x 297mm`), body floor `10pt` (strict minimum `9.5pt`, nothing `< 8pt`), Honesty Protocol labels (`Source`, `Simplified explanation`, `Flagged`), semantic MCQ Trap (amber) & Confusion Area (blue), selectable text + vector SVG.
- **Unit Layer (Generative AI Fundamentals):** Editorial ink (`#161b22`) on crisp paper (`#ffffff`), calm cobalt accent (`#1d4ed8`), zero purple-to-blue gradients, zero shadowed cards.
- **Topic Layer:** Adaptive alternation across Editorial prose, Three-line comparison tables, Inline SVG diagrams, and Handwritten notebook annotations (`Kalam` restricted strictly to display/annotation accents).

## 2. Single-Engine 1:1 Parity Contract
- **Engine:** Chromium via Playwright + Paged.js (run via Google Colab notebook or GitHub Actions CI).
- **Double-Load Guard:** `scripts/render_and_audit.py` automatically detects existing Paged.js references and prevents duplicate injection.
- **Fail-Closed Export:** `--export-pdf` is blocked (exit code `2`) if any page has overflow (`>2px`), blank page, clipped children, console error, or dynamic JS charting library.
- **Approval Gate:** Final PDF export runs only after explicit approval of `build/pages/page-XX.png`.
