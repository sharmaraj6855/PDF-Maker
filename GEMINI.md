---
description: Standard formatting, semantic keyword highlighting, single-line heading alignment, content borders, and 3D visual rules scoped strictly to all existing, ongoing, and future files inside the output/ folder.
---

# PowerPoint Presentation Standard (`output/` Folder Only)

> [!IMPORTANT]
> **STRICT FOLDER SCOPE (`output/` ONLY)**: Apply all rules below automatically to **every existing, ongoing, and future file and subfolder inside `f:\PDF Maker\output\` ONLY** (without skipping any slide or file). **Do NOT apply these folder-specific presentation/document rules to files outside `output/`.**

1. **Keyword & Phrase Highlighting (RED & Harmonious Professional Colors)**:
   - Highlight important keywords, key phrases, core definitions, critical formulas, key numerical results, and real-life examples using **high-contrast RED** (`#C41414` on light backgrounds; `#FF7676` on dark navy backgrounds) alongside **suitable harmonious accent colors** from the academic palette to make slides visually appealing, scannable, and attractive:
     - **Crimson Red (`#C41414` / `#FF7676`)**: Core formulas, critical warnings/limitations, exact numerical outputs, key distinctions.
     - **Deep Royal Teal (`#0B6E73` / `#5EEAD4`)**: Core mechanisms, processes, learning rules, architectures, algorithms.
     - **Cobalt Blue (`#0369A1` / `#7DD3FC`)**: Data structures, variables, layers, symbols, software frameworks.
     - **Emerald Green (`#15803D` / `#6EE7B7`)**: Advantages, solutions, optimal paths, goal states, YES/positive answers.
     - **Royal Violet / Warm Amber (`#6D28D9` / `#B45309` on light; `#C4B5FD` / `#FCD34D` on dark)**: Real-life stories, analogies, historical milestones, exam tips.
   - Highlight **only important words and short phrases** — never full sentences.
   - Choose colors that maintain crisp contrast against the card background and never touch code-editor syntax runs.

2. **Preserve Content, Design, Font Style, and Font Size**:
   - Keep the existing content, layout structure, and slide design clean and unchanged when refining decks.
   - **Do not change the font style or font size** (`Cambria` across all text, titles, tables, diagrams, footers, and code panels unless explicitly instructed otherwise).
   - **Do not increase or decrease font size** during refinement passes.

3. **Heading & Subheading Alignment, Single-Line Fit & Effective Header Usage**:
   - Use the header area of **every slide** effectively to display clear, meaningful topic headings and section pill badges (`left = 0.55"`, `top = 0.18"`) for quick student understanding.
   - Fix heading alignment across **every slide** (Cover, Table of Contents, Content slides, and Closing slide).
   - Ensure **all slide headings AND subheadings** — including long titles (e.g., `"Examples of Intelligent Agents & Self-Driving Walk-Through"`) — fit neatly on a **single line** without wrapping and **without changing the font size**.
   - Keep slide titles consistently positioned (`left = 0.55"`, `top = 0.46"`, `width = 10.50"`, `height = 0.63"`, top header band flush-left aligned with section pills and divider rules, `0"` left/right text margin, `LEFT` aligned, vertically `MIDDLE` anchored) alongside crisp top-right logo placement (`soelogo.png` at `left = 11.00"`, `top = 0.18"`, `width = 1.95"`) so wide single-line titles never wrap or overlap the logo, and align inner card headings cleanly with card bullets beneath them.

4. **Complete Coverage & Institutional Branding**:
   - Apply formatting, highlights, alignment checks, and speaker notes across **every slide without skipping any slide**.
   - Maintain School of Engineering (`soelogo.png`), subtle centered `watermark.png`, `Presented by: Mr. Rajkumar Sharma` on Cover, `RKS` in footer, clean Cambria SVG diagrams and real-life examples where helpful, and export updated slides to `slides_pdf/` alongside `.pptx`.

5. **Content Borders & Visual Framing (Add Where Needed, Avoid Clutter)**:
   - Place clean, purposeful borders (`RoundedRectangle`, `0.035` corner radius, crisp `1.25–1.50 pt` accent border in Navy `#0F294A` / Teal `#0D7377`, soft `#F8FAFC` or pastel fill, generous inner text padding) around distinct multi-bullet content columns, definitions, formulas, worked examples, code blocks, and standalone diagram panels/charts so slides stay structured and easy to scan.
   - Use crisp `0.75 pt` `#CBD5E1` cell gridlines on data tables (`1.40–1.50 pt` `#0F294A` on puzzle/matrix grids) so white cells never blend into the slide background.
   - **Avoid unnecessary borders**: do NOT box single-line lead-in sentences (`height <= 0.65"`), brief callout captions, small diagram labels, footer strips, watermark images, or already-bordered card containers.

6. **3D-Style Visuals & Cool Professional Color Palette**:
   - Render all SVG diagrams, flowcharts, and vector cover illustrations in an attractive **3D visual style** using cool, harmonious academic palettes (Deep Navy `#0F294A`, Royal Cobalt `#0369A1`, Cyan-Teal `#0D7377`, Emerald `#15803D`, Indigo/Violet `#4F46E5` / `#6D28D9`, Amber `#B45309`, Crimson `#C41414`), directional multi-stop 3D surface gradients, radial 3D sphere shading on nodes, crisp specular edge highlights, and clean `feDropShadow` elevation depth while keeping all `Cambria` labels and mathematical symbols crystal-clear and un-distorted.
   - Apply subtle native PowerPoint OOXML **3D elevation & cool soft drop shadows** (`outerShdw` + clean `<a:sp3d>` bevel depth where appropriate) to embedded diagram frames and standalone cover artwork across existing and future `.pptx` decks, avoiding muddy shadows behind logos, watermarks, or dense text/equation screenshots.

7. **Cardless & Transparent Modern Standard (`SECE4221` AI & `SEML4212` NNDL — Module 3+ & All Practicals)**:
   - For **SECE4221_Artificial_Intelligence** and **SEML4212_Neural_Networks_and_Deep_Learning** starting from **Module 3 onwards** (Module 3 and future Modules 4–8) AND **all Practicals** (`PRAC-01` onwards):
     - **Targeted Interactive Borders Only**: Keep general text slides (definitions, stories, derivations, roadmaps, code blocks, closing slides) **cardless and directly on the clean slide canvas**; apply crisp transparent-fill rounded borders (`noFill`, `1.4–1.5 pt` accent border) **ONLY to comparison tables, differences, and "A vs. B" comparison content** to make comparisons structured and interactive.
     - **Last-Bench Text Readability & Code Size Preservation**: Verify strict `Cambria` font consistency across every run and keep textual content large for last-bench visibility (`17.5–19.0 pt` body bullets, `18.5–20.0 pt` subheadings, `28–30 pt` single-line titles, `15.0–16.8 pt` comparison tables), while **not increasing code block font sizes** (`10.8–11.5 pt` or original size).
     - **Transparent SVG Images & Diagrams**: Render all SVG diagrams, charts, and cover visuals as **32-bit RGBA PNGs with transparent backgrounds** (`render_svg_batch(..., transparent_bg=True)`), floating cleanly without opaque white backdrops or enclosing frames while preserving single-line headings/subheadings, `soelogo.png`, centered `watermark.png`, `RKS` footer, speaker notes, and 3D visual styling.


