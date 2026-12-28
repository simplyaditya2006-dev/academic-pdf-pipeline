# Single-Engine Guarantee & Visual Revision Protocol

## 1. Why Chromium + Playwright + Paged.js (And Not Cheap Engines)
- **Chromium (Blink + Skia)** is the exact engine inside Google Chrome: full CSS Grid/Flexbox, crisp vector SVG diagrams, real OpenType/Google Fonts, and native vector PDF output.
- **Banned engines:** `wkhtmltopdf` (outdated WebKit), `WeasyPrint` (CSS Grid/font quirks & no browser preview parity), `ReportLab`/`FPDF`/`jsPDF` (manual coordinate hacks that break layouts).
- **Escape hatch:** If the user explicitly wants pure academic math/journal typesetting without rich web layouts, switch to **Typst** or **LaTeX (Tectonic)**.

## 2. Automated Defect Guards in `scripts/render_and_audit.py` (v3)
| Defect | Root Cause | Built-in Automated Guard |
| :--- | :--- | :--- |
| Blank Page 1 | Paged.js CSS `fetch()` blocked on `file://` CORS | Local `127.0.0.1` HTTP server |
| Ugly Linux System Fonts | Missing desktop fonts on Ubuntu/Colab | Loads Google Fonts (`Newsreader`, `Plus Jakarta Sans`, `JetBrains Mono`, `Kalam`) & audits `document.fonts` |
| Excessive Bottom Gaps | Bad page break pushing blocks early | Computes per-page `fill_ratio` and flags non-final pages `< 0.45` |
| Doubled Pages | Duplicate Paged.js load | Auto-detects existing Paged.js; never double-injects |
| Overflow / Clipped Boxes | Wide tables/pre/SVG | Per-page DOM bounding-box audit; exit code `2` blocks export |
| Sub-8pt Text | Tiny footnotes/table cells | Computed `fontSize` scan fails on `< 8pt` |
| Preview vs. PDF Drift | Exporting from a different engine | Same Chromium page captures PNGs and exports A4 PDF (`preferCSSPageSize: true`) + `pypdf` parity check |

## 3. Rapid Revision Loop ("Agar PDF Pasand Nahi Aaya Toh?")
1. **Change Visual Style in 10 Seconds:** Flip `<html data-theme="editorial">` to `notebook` (warm cream study notes) or `latex` (classic academic monochrome), or edit `:root` spacing/colors in `templates/tokens.css`.
2. **Fix Specific Page Breaks / Gaps:** Inspect `pages_summary[].fill` in `audit_report.json` and tune only that section's CSS break rules — never rewrite approved content.
3. **Re-Verify Before Export:** Re-run Chromium `--check-only` (~35 seconds via GitHub Actions or Colab), review updated PNG screenshots, and export final PDF only after explicit approval.
