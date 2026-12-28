# Portable Setup Guide — Run `academic-pdf-studio` on ANY AI (Claude, ChatGPT/GPT, Gemini, Cursor, Codex)

This skill is 100% Markdown-only and host-agnostic. Give the AI the skill + access, and it starts working immediately.

## 1. Claude (Claude Web Projects / Claude Desktop / Claude Code)
- **Claude Code / Cursor / Codex:** Copy the `skills/academic-pdf-studio/` folder into `.claude/skills/academic-pdf-studio/` (or point your agent to this GitHub repo).
- **Claude Web Projects:** Upload `skills/academic-pdf-studio/SKILL.md` into **Project Knowledge / Project Instructions**.
- **Access to Connect:** Connect **Composio MCP** (GitHub + Notion) or allow local terminal access so Claude can run `scripts/render_and_audit.py`.

## 2. ChatGPT / GPT (Custom GPT or ChatGPT Projects)
- Open **My GPTs -> Create a GPT** (or a ChatGPT Project).
- Paste `skills/academic-pdf-studio/SKILL.md` into **Instructions**, and upload `templates/tokens.css` + `FLOW_PLAN.md` as Knowledge files.
- Connect GitHub/Composio Actions (if using MCP/Actions) OR copy the generated HTML into this GitHub repo and run **Google Colab** (`notebooks/build_pdf_colab.ipynb`) with 1 click.

## 3. Gemini / Composio MCP
- Already synced as your single active Composio skill: **`Academic PDF Studio (Universal)`**.
- Keep the old script-based `academic-pdf-designer-gemini` disabled/deleted in Gemini Skill Management Settings so only ONE PDF skill exists.

## 4. Required Access Checklist (One-Time)
| Access | Needed For | Status |
| :--- | :--- | :--- |
| **GitHub (`academic-pdf-pipeline`)** | Committing HTML/CSS + running free Chromium CI audit | Active |
| **Google Colab** | Zero-install interactive preview PNGs & 1-click PDF download | Ready |
| **Notion (Optional)** | Coverage Ledger (`1.0–1.12`) & Flag-Only OCR Audit DB | Active |
| **Source PDF / NotebookLM** | Grounded academic content extraction | Add Unit PDF |
