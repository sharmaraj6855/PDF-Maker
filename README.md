# PDF_SLIDES_MAKER (Academic Publishing & Presentation Framework)

A modular, subject-oriented academic publishing framework that separates **Subject Content** (Markdown / HTML), **Presentation Templates** (HTML/CSS), and **Generation Pipelines** (Puppeteer + PyMuPDF) to produce publication-ready A4 notes and 16:9 presentation slide decks.

---

## 📁 Subject-Wise Project Structure

```text
PDF_SLIDES_MAKER/
├── config/
│   └── project_config.json                 # Global institutional metadata
├── templates/
│   ├── pdf/
│   │   ├── base_layout.html                # Academic document layout
│   │   ├── cover.html                      # Formal cover page template
│   │   └── styles.css                      # Print styles (A4 portrait, cards, typography)
│   └── slides/
│       └── slides.css                      # Presentation deck styles (A4 landscape / 16:9)
├── content/
│   └── subjects/
│       └── SECE4221_Artificial_Intelligence/
│           ├── subject_meta.json           # Course info (credits, exam scheme, textbooks)
│           ├── modules/
│           │   ├── module_01_introduction_to_ai/
│           │   │   ├── meta.json
│           │   │   ├── content.html        # Academic notes (PDF)
│           │   │   └── slides.html         # Slide deck (Presentation)
│           │   ├── module_02_search_techniques/
│           │   ├── module_03_knowledge_representation/
│           │   ├── module_04_prolog_programming/
│           │   ├── module_05_uncertain_reasoning/
│           │   ├── module_06_game_theory/
│           │   ├── module_07_natural_language_processing/
│           │   └── module_08_connectionist_models/
│           └── practicals/
│               └── practicals_list.json    # 11 syllabus laboratory experiments
├── output/
│   └── SECE4221_Artificial_Intelligence/
│       ├── pdf/                            # Generated module notes (A4 Portrait with footers)
│       └── slides/                         # Generated slide decks (.html & .pdf)
├── scripts/
│   ├── build.py                            # Interactive CLI pipeline
│   └── render_pdf.mjs                      # Puppeteer headless rendering engine
└── src/
    ├── core/                               # Configuration & discovery
    ├── generators/                         # PDF and Slide builders
    └── utils/                              # PyMuPDF paginator & bookmarking
```

---

## 🚀 Build Pipeline Commands

### 1. Discover Subjects and Modules
```powershell
python scripts/build.py --list
```

### 2. Build a Specific Module (PDF + Slides)
```powershell
python scripts/build.py --subject SECE4221 --module 1 --format all
```

### 3. Build Only PDFs for All Modules
```powershell
python scripts/build.py --subject SECE4221 --all --format pdf
```

### 4. Build Only Presentation Slide Decks
```powershell
python scripts/build.py --subject SECE4221 --all --format slides
```

---

## ➕ Adding a New Subject
To add another subject (e.g. `SECE2221_Data_Structures`):
1. Create folder `content/subjects/<Subject_Code>_<Name>/`.
2. Add `subject_meta.json` with course details.
3. Create `modules/module_01_.../` with `meta.json`, `content.html`, and `slides.html`.
4. It will immediately appear in `python scripts/build.py --list` and compile to `output/<Subject_Name>/`.
