# Design Floor Reference (Hallmark + Unslop + 3-Layer Identity)

## 1. Three-Layer Identity System
1. **Global Layer (All Units):** A4 Portrait (`210mm x 297mm`), body `10pt` (strict floor `>= 9.5pt`, nothing `< 8pt`), Honesty Protocol badges (`Source`, `Simplified explanation`, `Flagged`), semantic callouts (`MCQ Trap` amber, `Confusion Area` blue, `Flagged` red), selectable text + vector SVG.
2. **Unit Layer:** Content-driven palette & header motif declared exclusively in `:root` inside `templates/tokens.css` with 3 switchable themes (`editorial`, `notebook`, `latex`).
3. **Topic Layer:** Alternate across Editorial prose, Three-line academic tables, Inline SVG concept diagrams, and Handwritten margin notes (`Kalam` restricted strictly to headings/annotations). Never repeat one rigid layout for more than 3 consecutive pages.

## 2. Hallmark Floor (`Nutlope/hallmark`)
- Every colour and font goes through `:root` tokens; no literal hex values past the token block.
- `overflow-x: clip` on `html` and `body` (never `overflow: hidden` or `100vw`).
- `minmax(0, 1fr)` on image-bearing grids; `overflow-wrap: break-word; min-width: 0` on headings.
- Never invent metrics, testimonials, or placeholder counts.
- Never use uppercase tracked eyebrows, middle-dot meta strings, decorative status dots, purple-to-blue gradients, or nested cards.

## 3. Unslop Craft (`heydamir/unslop`)
- Keep page chrome quiet (hairline rules, restrained borders, clean spacing).
- Focus visual richness into 1–2 intentional content moments per page (diagram or table).
- Make every spacing, typography, and colour choice deliberate.
