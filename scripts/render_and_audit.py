#!/usr/bin/env python3
"""
Single-Engine Chromium + Playwright + Paged.js Renderer & Fail-Closed Auditor (v3.1).
- Local 127.0.0.1 HTTP server (eliminates file:// CORS blank-page bugs)
- Deterministic window.PagedPolyfill.preview() await (no race conditions)
- Real webfont verification via document.fonts (catches ugly Linux font fallback)
- Per-page overflow, clipping, blank-page, font-floor (>=8pt), and STRICT bottom-gap fill_ratio audit
- 1:1 preview PNG to A4 Portrait vector PDF parity verified via pypdf
"""
import argparse
import functools
import http.server
import json
import socketserver
import sys
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader

PAGEDJS_CDN = "https://unpkg.com/pagedjs/dist/paged.polyfill.js"
A4_WIDTH_PT = 595.28
A4_HEIGHT_PT = 841.89
PT_TOLERANCE = 3.0


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_local_server(root_dir: Path):
    handler = functools.partial(QuietHandler, directory=str(root_dir))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def audit_and_render(
    html_path: Path,
    out_dir: Path,
    export_pdf: bool = False,
    pdf_path: Path | None = None,
    inject_pagedjs: bool = True,
    offline_strict: bool = False,
    pagedjs_local: Path | None = None,
) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    html_abs = html_path.resolve()
    if not html_abs.exists():
        print(f"ERROR: HTML file not found: {html_abs}", file=sys.stderr)
        return 2

    serve_root = html_abs.parent
    rel_url_path = html_abs.name
    html_text = html_abs.read_text(encoding="utf-8", errors="replace")
    already_loads_pagedjs = "paged.polyfill" in html_text or "pagedjs" in html_text.lower()

    report = {
        "html": str(html_abs),
        "engine": "chromium-playwright-pagedjs-v3.1",
        "theme": "default",
        "loaded_fonts": [],
        "pagedjs_already_in_html": already_loads_pagedjs,
        "pagedjs_injected_by_runner": False,
        "console_errors": [],
        "failed_requests": [],
        "page_count": 0,
        "pages": [],
        "font_floor_violations": [],
        "critical_issues": [],
        "warnings": [],
        "pdf_verification": None,
        "passed": False,
    }

    httpd, port = start_local_server(serve_root)
    target_url = f"http://127.0.0.1:{port}/{rel_url_path}"

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1240, "height": 1754}, device_scale_factor=2)
            page = context.new_page()

            if offline_strict:
                def block_external(route):
                    url = route.request.url
                    if url.startswith(f"http://127.0.0.1:{port}/") or url.startswith("data:") or url.startswith("blob:"):
                        route.continue_()
                    else:
                        report["failed_requests"].append({"url": url, "reason": "blocked_by_offline_strict"})
                        route.abort()
                page.route("**/*", block_external)

            page.on("console", lambda msg: report["console_errors"].append(msg.text) if msg.type == "error" else None)
            page.on("requestfailed", lambda req: report["failed_requests"].append({"url": req.url, "reason": str(req.failure)}))

            if inject_pagedjs and not already_loads_pagedjs:
                page.add_init_script("window.PagedConfig = { auto: false };")

            page.goto(target_url, wait_until="networkidle")

            page.evaluate("""async () => {
                await document.fonts.ready;
                const imgs = Array.from(document.images || []);
                await Promise.all(imgs.map(img => img.complete ? Promise.resolve() : new Promise(r => { img.onload = r; img.onerror = r; })));
            }""")

            if inject_pagedjs and not already_loads_pagedjs:
                if pagedjs_local and pagedjs_local.exists():
                    page.add_script_tag(path=str(pagedjs_local.resolve()))
                    report["pagedjs_injected_by_runner"] = True
                elif not offline_strict:
                    page.add_script_tag(url=PAGEDJS_CDN)
                    report["pagedjs_injected_by_runner"] = True
                else:
                    report["warnings"].append("offline_strict enabled without local paged.polyfill.js; using native CSS print pagination.")

                if report["pagedjs_injected_by_runner"]:
                    page.evaluate("""async () => {
                        if (window.PagedPolyfill && typeof window.PagedPolyfill.preview === 'function') {
                            await window.PagedPolyfill.preview();
                        }
                        await document.fonts.ready;
                    }""")
                    page.wait_for_selector(".pagedjs_page", timeout=25000)
                    page.wait_for_timeout(400)
            elif already_loads_pagedjs:
                page.wait_for_timeout(1500)

            audit_data = page.evaluate("""() => {
                const theme = document.documentElement.getAttribute('data-theme') || 'editorial';
                const loadedFonts = Array.from(document.fonts)
                    .filter(f => f.status === 'loaded')
                    .map(f => `${f.family.replace(/['"]/g, '')}:${f.weight}`);
                const uniqueFonts = Array.from(new Set(loadedFonts));

                const pagedNodes = Array.from(document.querySelectorAll('.pagedjs_page'));
                const sheetNodes = pagedNodes.length > 0 ? pagedNodes : Array.from(document.querySelectorAll('.a4-page, section.page'));
                const usesPaged = pagedNodes.length > 0;
                const pages = [];

                const targets = sheetNodes.length > 0 ? sheetNodes : [document.body];
                targets.forEach((node, idx) => {
                    const area = usesPaged ? (node.querySelector('.pagedjs_page_content') || node) : node;
                    const rect = area.getBoundingClientRect();
                    const horizOverflow = Math.round(area.scrollWidth - area.clientWidth);
                    const vertOverflow = Math.round(area.scrollHeight - area.clientHeight);
                    const text = (area.innerText || '').trim();
                    const words = text ? text.split(/\\s+/).length : 0;
                    const svgs = area.querySelectorAll('svg').length;
                    const imgs = area.querySelectorAll('img').length;

                    let maxBottom = rect.top;
                    area.querySelectorAll('h1, h2, h3, p, table, pre, figure, img, svg, .callout, li, .two-col-grid').forEach(el => {
                        const r = el.getBoundingClientRect();
                        if (r.height > 0 && r.bottom > maxBottom) maxBottom = r.bottom;
                    });
                    const usedHeight = Math.max(0, maxBottom - rect.top);
                    const fillRatio = rect.height > 0 ? +(Math.min(1.0, usedHeight / rect.height)).toFixed(2) : 0;

                    const clippedChildren = [];
                    area.querySelectorAll('table, pre, figure, img, svg, .callout').forEach(el => {
                        const r = el.getBoundingClientRect();
                        if (r.width > 0 && (r.right > rect.right + 2 || r.bottom > rect.bottom + 2)) {
                            clippedChildren.push({
                                tag: el.tagName.toLowerCase(),
                                cls: el.className ? String(el.className).slice(0, 60) : '',
                                rightOverflowPx: Math.round(r.right - rect.right),
                                bottomOverflowPx: Math.round(r.bottom - rect.bottom)
                            });
                        }
                    });

                    pages.push({
                        page_number: idx + 1,
                        width_px: Math.round(rect.width),
                        height_px: Math.round(rect.height),
                        horizontal_overflow_px: horizOverflow,
                        vertical_overflow_px: vertOverflow,
                        fill_ratio: fillRatio,
                        word_count: words,
                        svg_count: svgs,
                        img_count: imgs,
                        is_blank: words < 5 && svgs === 0 && imgs === 0,
                        is_low_content: words < 25 && svgs === 0 && imgs === 0,
                        clipped_children: clippedChildren
                    });
                });

                const fontViolations = [];
                document.querySelectorAll('p, li, td, th, .callout, .badge').forEach(el => {
                    const txt = (el.innerText || '').trim();
                    if (!txt) return;
                    const fsPx = parseFloat(getComputedStyle(el).fontSize || '13.33');
                    const fsPt = +(fsPx * 0.75).toFixed(2);
                    if (fsPt < 8.0) {
                        fontViolations.push({ tag: el.tagName.toLowerCase(), font_pt: fsPt, sample: txt.slice(0, 40) });
                    }
                });

                const dynamicCharts = ['echarts', 'Chart', 'Plotly', 'd3'].filter(k => typeof window[k] !== 'undefined');
                return { theme, uniqueFonts, usesPaged, pageCount: pages.length, pages, dynamicCharts, fontViolations: fontViolations.slice(0, 15) };
            }""")

            report["theme"] = audit_data["theme"]
            report["loaded_fonts"] = audit_data["uniqueFonts"]
            report["page_count"] = audit_data["pageCount"]
            report["pages"] = audit_data["pages"]
            report["font_floor_violations"] = audit_data["fontViolations"]

            if not offline_strict and len(report["loaded_fonts"]) == 0:
                report["warnings"].append("No custom webfonts loaded (fell back to system fonts).")

            if audit_data["dynamicCharts"]:
                report["critical_issues"].append(f"Dynamic JS charting libraries detected: {audit_data['dynamicCharts']}.")
            if audit_data["fontViolations"]:
                report["critical_issues"].append(f"{len(audit_data['fontViolations'])} element(s) violate minimum 8pt font floor.")

            total_pages = len(audit_data["pages"])
            for pg in audit_data["pages"]:
                pno = pg["page_number"]
                if pg["horizontal_overflow_px"] > 2:
                    report["critical_issues"].append(f"Page {pno}: horizontal overflow ({pg['horizontal_overflow_px']}px)")
                if pg["vertical_overflow_px"] > 2 and audit_data["usesPaged"]:
                    report["critical_issues"].append(f"Page {pno}: vertical overflow ({pg['vertical_overflow_px']}px)")
                if pg["is_blank"]:
                    report["critical_issues"].append(f"Page {pno}: blank page detected")
                elif pg["is_low_content"]:
                    report["warnings"].append(f"Page {pno}: low content ({pg['word_count']} words) - check pagination split")
                # Strict non-final page bottom-gap guard
                if total_pages > 1 and pno < total_pages:
                    if pg["fill_ratio"] < 0.65:
                        report["critical_issues"].append(f"Page {pno}: severe bottom gap detected (fill_ratio={pg['fill_ratio']} < 0.65)")
                    elif pg["fill_ratio"] < 0.78:
                        report["warnings"].append(f"Page {pno}: moderate bottom gap (fill_ratio={pg['fill_ratio']} < 0.78)")
                if pg["clipped_children"]:
                    report["critical_issues"].append(f"Page {pno}: {len(pg['clipped_children'])} clipped child element(s)")

            if audit_data["usesPaged"]:
                locators = page.locator(".pagedjs_page")
                for i in range(locators.count()):
                    locators.nth(i).screenshot(path=str(pages_dir / f"page-{i+1:02d}.png"))
            else:
                page.screenshot(path=str(pages_dir / "page-01-full.png"), full_page=True)

            report["passed"] = len(report["critical_issues"]) == 0 and len(report["console_errors"]) == 0

            if export_pdf:
                if not report["passed"]:
                    report["pdf_verification"] = {"blocked": True, "reason": "Critical audit failures blocked PDF export."}
                else:
                    target_pdf = pdf_path or (out_dir / f"{html_abs.stem}.pdf")
                    page.emulate_media(media="print")
                    page.pdf(
                        path=str(target_pdf),
                        format="A4",
                        print_background=True,
                        prefer_css_page_size=True,
                    )
                    reader = PdfReader(str(target_pdf))
                    pdf_pages = []
                    dim_ok = True
                    selectable_chars = 0
                    for idx, p_obj in enumerate(reader.pages):
                        w = float(p_obj.mediabox.width)
                        h = float(p_obj.mediabox.height)
                        txt_len = len((p_obj.extract_text() or "").strip())
                        selectable_chars += txt_len
                        is_a4 = abs(w - A4_WIDTH_PT) <= PT_TOLERANCE and abs(h - A4_HEIGHT_PT) <= PT_TOLERANCE
                        if not is_a4:
                            dim_ok = False
                        pdf_pages.append({"page": idx + 1, "width_pt": round(w, 2), "height_pt": round(h, 2), "is_a4_portrait": is_a4, "chars": txt_len})
                    report["pdf_verification"] = {
                        "pdf_path": str(target_pdf),
                        "pdf_page_count": len(reader.pages),
                        "matches_preview_pages": len(reader.pages) == report["page_count"],
                        "all_pages_a4_portrait": dim_ok,
                        "total_selectable_chars": selectable_chars,
                        "pages": pdf_pages,
                    }
                    if not dim_ok:
                        report["critical_issues"].append("Exported PDF has non-A4 Portrait page dimensions.")
                        report["passed"] = False
                    if len(reader.pages) != report["page_count"]:
                        report["critical_issues"].append(f"Preview/PDF page count mismatch: preview={report['page_count']}, pdf={len(reader.pages)}")
                        report["passed"] = False

            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    report_path = out_dir / "audit_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({
        "passed": report["passed"],
        "theme": report["theme"],
        "loaded_fonts": report["loaded_fonts"],
        "page_count": report["page_count"],
        "pages_summary": [{"p": p["page_number"], "fill": p["fill_ratio"], "words": p["word_count"], "ovf_x": p["horizontal_overflow_px"], "ovf_y": p["vertical_overflow_px"]} for p in report["pages"]],
        "critical_issues": report["critical_issues"],
        "warnings": report["warnings"],
        "console_errors": report["console_errors"],
        "report_path": str(report_path),
        "pdf_verification": report["pdf_verification"],
    }, indent=2))
    return 0 if report["passed"] else 2


def main():
    parser = argparse.ArgumentParser(description="Single-Engine Chromium + Paged.js Auditor & PDF Exporter")
    parser.add_argument("html", type=Path, help="Input HTML master file")
    parser.add_argument("--out-dir", type=Path, default=Path("build"), help="Output directory for screenshots, report, and PDF")
    parser.add_argument("--check-only", action="store_true", help="Run preview screenshots & audit without exporting PDF")
    parser.add_argument("--export-pdf", action="store_true", help="Export final A4 PDF only if all critical audit gates pass")
    parser.add_argument("--pdf-out", type=Path, default=None, help="Optional custom output PDF path")
    parser.add_argument("--no-pagedjs", action="store_true", help="Disable automatic Paged.js injection")
    parser.add_argument("--offline-strict", action="store_true", help="Block external network requests during render")
    parser.add_argument("--pagedjs-local", type=Path, default=None, help="Path to local paged.polyfill.js for offline-strict runs")
    args = parser.parse_args()

    do_export = args.export_pdf and not args.check_only
    code = audit_and_render(
        html_path=args.html,
        out_dir=args.out_dir,
        export_pdf=do_export,
        pdf_path=args.pdf_out,
        inject_pagedjs=not args.no_pagedjs,
        offline_strict=args.offline_strict,
        pagedjs_local=args.pagedjs_local,
    )
    sys.exit(code)


if __name__ == "__main__":
    main()
