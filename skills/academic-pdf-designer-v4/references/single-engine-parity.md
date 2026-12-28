# Single-Engine 1:1 Parity Technical Reference

## 1. Mandatory Stack
- **Renderer:** Chromium via Playwright (`playwright.sync_api`)
- **Pagination:** Paged.js (`paged.polyfill.js`) injected once by `scripts/render_and_audit.py`
- **Transport:** Local `127.0.0.1` HTTP server (prevents Chromium `file://` CORS failure when Paged.js fetches external CSS/fonts)
- **PDF Inspector:** `pypdf` (verifies A4 Portrait `595.28 x 841.89 pt`, page count match, and selectable text length)

## 2. Failure Modes Prevented by `render_and_audit.py`
| Defect | Root Cause | Built-in Guard |
| :--- | :--- | :--- |
| Blank Page 1 | Paged.js CSS `fetch()` blocked on `file://` CORS | Local `127.0.0.1` HTTP server |
| Doubled pages | Paged.js loaded in both HTML and runner | Auto-detect `pagedjs` in HTML; never double-inject |
| Unfinished pagination | Fixed `sleep()` before Paged.js finishes | `window.PagedConfig = { auto: false }` + `await window.PagedPolyfill.preview()` |
| Broken charts | Dynamic JS libs (Chart.js/ECharts/D3/Plotly) | Runtime check flags global chart objects as critical failure |
| Overflow / Clipped boxes | Wide tables/pre/SVG exceeding A4 printable box | Per-page DOM bounding-box audit; exit code `2` blocks export |
| Tiny unreadable text | Sub-8pt table cells or footnotes | Computed `fontSize` scan fails on `< 8pt` |
| Preview vs PDF drift | Exporting from a different engine | Same Chromium page context captures PNGs and prints PDF (`preferCSSPageSize: true`) |
