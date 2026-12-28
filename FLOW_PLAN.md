# Master Flow Plan — Zero-Defect Academic PDF Studio

```
[Source PDF (40p)]
       │
       ▼
Phase 1: NotebookLM Grounding ──► Notion (Coverage Ledger 1.0–1.12 + Flag-Only OCR DB)
       │
       ▼
Phase 2: Skill v4 + DESIGN_PLAN.md Lock (3-Layer Identity + Hallmark/Unslop Tokens)
       │
       ▼
Phase 3: Complete Semantic HTML Master (1.0–1.12) ──► verify_completeness.py (Exit 0)
       │
       ▼
Phase 4: Single-Engine Chromium Audit (GitHub Actions CI / Google Colab --check-only)
         • Local HTTP + deterministic Paged.js preview
         • 0px overflow, 0 blank pages, 0 clipped children, >=8pt floor
         • Generates build/pages/page-XX.png + build/audit_report.json
       │
       ▼ (Visual Review by User -> Explicit "APPROVE")
Phase 5: Final A4 Portrait PDF Export (--export-pdf on exact same Chromium engine)
         • pypdf A4 dimensions (595.28 x 841.89 pt) + page-count parity + selectable text
         • Final PDF delivered & Notion Ledger marked HTML Approved = True
```

## Phase Responsibilities & Verification Gates

| Phase | Owner / Tool | Deliverable | Pass Gate (Fail-Closed) |
| :--- | :--- | :--- | :--- |
| **Phase 1: Intake & Grounding** | NotebookLM + Notion | Mapped `1.0–1.12` Coverage Ledger + Flag-Only OCR Audit table | Exact page count verified; 0 silent OCR edits |
| **Phase 2: Design Lock** | Skill v4 (`DESIGN_PLAN.md` + `tokens.css`) | 3-Layer Identity & `:root` CSS tokens | Zero inline hex/fonts; Hallmark + Unslop floor met |
| **Phase 3: HTML Authoring** | Gemini + GitHub (`units/unit1/index.html`) | Complete Hinglish study notes + inline SVGs + 3-line tables | `verify_completeness.py` returns `passed: true` |
| **Phase 4: Chromium Preview & Audit** | GitHub Actions CI or Google Colab | `build/pages/page-XX.png` + `build/audit_report.json` | CI green (`exit 0`), 0 critical issues |
| **Phase 5: Approved PDF Export** | Same Chromium engine + `pypdf` | Final A4 Portrait vector PDF | User explicit approval + `matches_preview_pages: true` |
