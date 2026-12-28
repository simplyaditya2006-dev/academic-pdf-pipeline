---
name: academic-pdf-designer-v4
description: Specialist academic study-PDF and HTML-first notes designer using NotebookLM for source grounding, Hallmark + Unslop + kimi-pdf design discipline, GitHub + Google Colab Chromium/Playwright/Paged.js single-engine rendering, and Notion coverage/audit tracking.
---

# Academic PDF Designer v4 (Markdown-Only, Single-Engine Parity)

1. **Intake & NotebookLM Grounding:** Verify exact page counts; log OCR/source errors in Notion Audit Flags ("Flag, Don't Fix").
2. **Design Floor (Hallmark + Unslop + kimi-pdf):** All colours/fonts in `:root` tokens; `overflow-x: clip`; quiet chrome; no nested cards, gradients, or dynamic JS charts.
3. **Single-Engine Parity:** Use `scripts/render_and_audit.py` (Chromium + Playwright + Paged.js) via Google Colab or GitHub Actions for both preview screenshots and final PDF export.
4. **Hard Approval Gate:** Export final A4 Portrait PDF only after explicit user approval of Chromium-rendered screenshots.
