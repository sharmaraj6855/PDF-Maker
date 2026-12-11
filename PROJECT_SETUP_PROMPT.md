# Project Setup Prompt: PDF_SLIDES_MAKER

Use the prompt below in any AI coding assistant (or follow the automated bash script) to scaffold this exact project structure and architecture on any new system.

---

```markdown
# AI Prompt: Scaffold Academic Content & PDF Generation Framework (PDF_SLIDES_MAKER)

You are an expert full-stack and systems developer. Please set up the exact project structure, dependencies, configuration, and boilerplate code for the **PDF_SLIDES_MAKER** project on this machine.

### Project Overview
`PDF_SLIDES_MAKER` is a modular academic publishing framework designed to separate educational **Content** (Markdown / HTML) from **Presentation** (HTML/CSS templates) and **Generation Pipelines** (Node.js/Puppeteer + Python/PyMuPDF). It compiles course materials, question banks, lab manuals, and slides into publication-ready A4 PDFs with dynamic cover pages, running headers/footers, automated pagination, and PDF bookmarks/outlines.

---

### 1. Directory Tree to Create

Create the following folder hierarchy:

```text
PDF_SLIDES_MAKER/
├── .gitignore
├── package.json
├── requirements.txt
├── README.md
├── config/
│   └── project_config.json
├── assets/
│   ├── fonts/
│   └── images/
├── templates/
│   ├── pdf/
│   │   ├── base_layout.html
│   │   ├── cover.html
│   │   └── styles.css
│   └── slides/
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── parser.py
│   ├── generators/
│   │   ├── __init__.py
│   │   ├── pdf_builder.py
│   │   └── slides_builder.py
│   └── utils/
│       ├── __init__.py
│       ├── paginator.py
│       └── toc_generator.py
├── scripts/
│   ├── build.py
│   └── render_pdf.mjs
├── content/
│   └── computer_science/
│       └── sample_module/
│           ├── meta.json
│           └── content.html
├── output/
│   ├── pdf/
│   ├── html/
│   └── slides/
└── temp/
```

---

### 2. Configuration & Dependency Files

#### `package.json`
```json
{
  "name": "pdf_slides_maker",
  "version": "1.0.0",
  "type": "module",
  "description": "Academic Content and PDF/Slides Generation Pipeline",
  "scripts": {
    "render": "node scripts/render_pdf.mjs"
  },
  "dependencies": {
    "puppeteer": "^25.10.0"
  }
}
```

#### `requirements.txt`
```text
PyMuPDF>=1.23.0
beautifulsoup4>=4.12.0
Pillow>=10.0.0
```

#### `.gitignore`
```gitignore
node_modules/
__pycache__/
*.pyc
temp/
output/
.DS_Store
*.ipc
```

#### `config/project_config.json`
```json
{
  "institution": "Your University / Institution",
  "department": "Department of Computer Science",
  "school": "School of Engineering",
  "author": "Instructor / Author Name",
  "academic_year": "2026 - 2027",
  "theme": "default",
  "output_formats": ["pdf", "html", "slides"]
}
```

---

### 3. Core Framework Scripts

#### `scripts/render_pdf.mjs`
```javascript
import puppeteer from 'puppeteer';
import path from 'path';

const args = process.argv.slice(2);
if (args.length < 2) {
  console.error("Usage: node render_pdf.mjs <input.html> <output.pdf>");
  process.exit(1);
}

const inputHtml = path.resolve(args[0]);
const outputPdf = path.resolve(args[1]);

(async () => {
  const browser = await puppeteer.launch({
    headless: "new",
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const page = await browser.newPage();
  await page.goto(`file://${inputHtml}`, { waitUntil: 'networkidle0', timeout: 120000 });
  await new Promise(r => setTimeout(r, 1000));
  
  await page.pdf({
    path: outputPdf,
    format: 'A4',
    printBackground: true,
    margin: { top: '0mm', bottom: '0mm', left: '0mm', right: '0mm' }
  });

  await browser.close();
  console.log(`Rendered PDF: ${outputPdf}`);
})();
```

#### `src/core/config.py`
```python
import json
import os

class Config:
    def __init__(self, project_root):
        self.project_root = project_root

    def get_global_config(self):
        config_path = os.path.join(self.project_root, 'config', 'project_config.json')
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "institution": "University Name",
            "department": "Department of Computer Science",
            "school": "School of Engineering",
            "author": "Instructor",
            "theme": "default"
        }

    def get_module_meta(self, module_path):
        meta_path = os.path.join(module_path, 'meta.json')
        if os.path.exists(meta_path):
            with open(meta_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "module_ref": "MOD-01",
            "module_title": "Untitled Module",
            "full_title": "Module 01: Untitled"
        }
```

#### `src/utils/paginator.py`
```python
import fitz  # PyMuPDF
import sys
import os

def add_page_numbers(pdf_path, output_path, start_page_idx=1, footer_text="Academic Notes"):
    doc = fitz.open(pdf_path)
    for page_num in range(start_page_idx, len(doc)):
        page = doc[page_num]
        rect = page.rect
        y = rect.height - 25

        # Footer Left
        page.insert_text(
            fitz.Point(45, y),
            footer_text,
            fontsize=9,
            color=(0.35, 0.45, 0.50)
        )

        # Footer Right (Page number)
        page_str = f"Page {page_num + 1}"
        page.insert_text(
            fitz.Point(rect.width - 90, y),
            page_str,
            fontsize=9,
            color=(0.35, 0.45, 0.50)
        )

    doc.save(output_path)
    doc.close()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python paginator.py <input.pdf> <output.pdf> [--start-page 1]")
        sys.exit(1)
    start_idx = 1
    if "--start-page" in sys.argv:
        start_idx = int(sys.argv[sys.argv.index("--start-page") + 1])
    add_page_numbers(sys.argv[1], sys.argv[2], start_page_idx=start_idx)
```

#### `src/generators/pdf_builder.py`
```python
import os
import subprocess
import shutil

def build_pdf(project_root, module_path, global_config, module_meta):
    temp_dir = os.path.join(project_root, 'temp')
    output_dir = os.path.join(project_root, 'output', 'pdf')
    os.makedirs(temp_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    content_file = os.path.join(module_path, 'content.html')
    if not os.path.exists(content_file):
        content_file = os.path.join(module_path, 'content.md')

    temp_html = os.path.join(temp_dir, 'build.html')
    shutil.copy(content_file, temp_html)

    raw_pdf = os.path.join(temp_dir, 'raw.pdf')
    print("  -> Step 1: Rendering PDF via Puppeteer...")
    subprocess.run(['node', os.path.join(project_root, 'scripts', 'render_pdf.mjs'), temp_html, raw_pdf], check=True)

    final_name = f"{module_meta.get('module_ref', 'MOD')} - {module_meta.get('module_title', 'Document')}.pdf"
    final_pdf = os.path.join(output_dir, final_name)

    print("  -> Step 2: Adding footers & page numbers...")
    footer = f"{global_config.get('author', '')} | {global_config.get('institution', '')}"
    subprocess.run([
        'python3',
        os.path.join(project_root, 'src', 'utils', 'paginator.py'),
        raw_pdf,
        final_pdf,
        '--start-page', '1'
    ], check=True)

    print(f"Generated output: {final_pdf}")
```

#### `scripts/build.py`
```python
#!/usr/bin/env python3
import argparse
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.core.config import Config
from src.generators.pdf_builder import build_pdf

def main():
    parser = argparse.ArgumentParser(description="Universal Academic Build Pipeline")
    parser.add_argument('--module', required=True, help="Path to module folder (e.g. content/computer_science/sample_module)")
    parser.add_argument('--format', choices=['pdf', 'all'], default='pdf', help="Output format")
    args = parser.parse_args()

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    module_path = os.path.abspath(args.module)

    if not os.path.exists(module_path):
        print(f"Error: Module directory does not exist: {module_path}")
        sys.exit(1)

    cfg = Config(project_root)
    build_pdf(project_root, module_path, cfg.get_global_config(), cfg.get_module_meta(module_path))

if __name__ == '__main__':
    main()
```

---

### 4. Sample Content & Templates

#### `content/computer_science/sample_module/meta.json`
```json
{
  "module_ref": "MOD-01",
  "module_title": "Introduction to Algorithms",
  "full_title": "MOD-01: Introduction to Algorithms",
  "semester": "Semester 2",
  "academic_year": "2026 - 2027"
}
```

#### `content/computer_science/sample_module/content.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <style>
    @page { size: A4 portrait; margin: 20mm; }
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #1e293b; line-height: 1.6; }
    h1 { color: #1e40af; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; margin-top: 24px; }
    .page-break { page-break-before: always; }
    .card { background: #f8fafc; border-left: 4px solid #3b82f6; padding: 12px 16px; margin: 16px 0; border-radius: 4px; }
  </style>
</head>
<body>
  <h1>MOD-01: Introduction to Algorithms</h1>
  <div class="card">
    <strong>Module Overview:</strong> This module covers algorithm fundamentals, time complexity, and Big-O notation.
  </div>
  <p>Welcome to the first module of the course.</p>
</body>
</html>
```

---

### 5. Setup Commands to Run

```bash
# 1. Install Node.js dependencies
npm install

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Test build the sample module
python3 scripts/build.py --module content/computer_science/sample_module --format pdf
```
```

---

## Direct Bash Setup Script (Alternative)

If you prefer to run a single shell script on a new Unix/macOS/Linux system to initialize everything instantly, copy and execute this:

```bash
mkdir -p PDF_SLIDES_MAKER/{config,assets/{fonts,images},templates/{pdf,slides},src/{core,generators,utils},scripts,content/computer_science/sample_module,output/{pdf,html,slides},temp}
cd PDF_SLIDES_MAKER

# Dependencies
cat << 'EOF' > package.json
{
  "name": "pdf_slides_maker",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {
    "puppeteer": "^25.10.0"
  }
}
EOF

cat << 'EOF' > requirements.txt
PyMuPDF>=1.23.0
beautifulsoup4>=4.12.0
Pillow>=10.0.0
EOF

cat << 'EOF' > .gitignore
node_modules/
__pycache__/
*.pyc
temp/
output/
.DS_Store
EOF

cat << 'EOF' > config/project_config.json
{
  "institution": "P P Savani University",
  "department": "Department of Computer Science",
  "school": "School of Engineering",
  "author": "Mr. Raj Kumar Sharma",
  "theme": "default",
  "output_formats": ["pdf", "html"]
}
EOF

# Install dependencies
npm install
pip install -r requirements.txt
```

