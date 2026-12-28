# Academic PDF Pipeline (Chromium + Playwright + Paged.js)

Zero-defect, 1:1 parity HTML-to-A4-PDF publishing pipeline for **Unit 1: Generative AI Fundamentals** and future academic units.

## Architecture
- **Single Rendering Engine:** Chromium via Playwright + Paged.js (`scripts/render_and_audit.py`)
- **Zero Local Install (Google Colab):** Open Google Colab -> **File -> Open notebook -> GitHub** -> search `simplyaditya2006-dev/academic-pdf-pipeline` -> open `notebooks/build_pdf_colab.ipynb` and click **Run All**.
- **Automated Cloud CI (GitHub Actions):** `.github/workflows/pdf-audit.yml` runs Chromium checks on every push or manual workflow run and uploads `build/pages/page-XX.png` + `build/audit_report.json` as downloadable artifacts.
- **Design Floor:** `templates/tokens.css` implements Hallmark + Unslop `:root` token discipline and print-native A4 Portrait typography.
- **Clean Skill Spec:** `skills/academic-pdf-designer-v4/SKILL.md` (Markdown-only spec).

## Local / Antigravity / Colab CLI
```bash
# 1. Preview & Fail-Closed Audit (generates build/pages/page-XX.png & build/audit_report.json)
python scripts/render_and_audit.py templates/unit1_starter.html --out-dir build --check-only

# 2. Export Final A4 Portrait PDF (only after preview approval)
python scripts/render_and_audit.py templates/unit1_starter.html --out-dir build --export-pdf
```
