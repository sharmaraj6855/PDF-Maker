import os
import subprocess
import re

def build_slides(project_root, module_path, global_config, module_meta):
    """Compiles presentation slides for a module to both HTML deck and A4 Landscape PDF."""
    temp_dir = os.path.join(project_root, 'temp')
    os.makedirs(temp_dir, exist_ok=True)

    subject_slug = module_meta.get('subject_slug') or global_config.get('subject_slug')
    if subject_slug:
        output_dir = os.path.join(project_root, 'output', subject_slug, 'slides')
    else:
        output_dir = os.path.join(project_root, 'output', 'slides')
    os.makedirs(output_dir, exist_ok=True)

    slides_file = os.path.join(module_path, 'slides.html')
    if not os.path.exists(slides_file):
        slides_file = os.path.join(module_path, 'slides.md')

    if not os.path.exists(slides_file):
        print(f"  [Notice] No slides.html found in {module_path}. Skipping slides.")
        return None

    # Read and embed slides.css for 100% self-contained presentation deck
    with open(slides_file, 'r', encoding='utf-8') as f:
        html_content = f.read()

    css_path = os.path.join(project_root, 'templates', 'slides', 'slides.css')
    if os.path.exists(css_path):
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()
        if re.search(r'<link\s+[^>]*rel=["\']stylesheet["\'][^>]*>', html_content, re.IGNORECASE):
            html_content = re.sub(
                r'<link\s+[^>]*rel=["\']stylesheet["\'][^>]*>',
                f'<style>\n{css_content}\n</style>',
                html_content,
                flags=re.IGNORECASE
            )
        elif '<head>' in html_content:
            html_content = html_content.replace('<head>', f'<head>\n<style>\n{css_content}\n</style>')

    module_ref = module_meta.get('module_ref', 'MOD')
    module_title = module_meta.get('module_title', 'Slides')
    clean_title = "".join(c for c in module_title if c.isalnum() or c in (' ', '-', '_')).strip()

    # 1. Output self-contained presentation HTML file
    final_html_name = f"{module_ref} - {clean_title} - Slides.html"
    final_html_path = os.path.join(output_dir, final_html_name)
    with open(final_html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    # 2. Render to Landscape Presentation PDF
    final_pdf_name = f"{module_ref} - {clean_title} - Slides.pdf"
    final_pdf_path = os.path.join(output_dir, final_pdf_name)

    print("  -> Step 1: Rendering Presentation Slides to Landscape PDF via Puppeteer...")
    subprocess.run([
        'node',
        os.path.join(project_root, 'scripts', 'render_pdf.mjs'),
        final_html_path,
        final_pdf_path,
        '--landscape'
    ], check=True)

    print(f"Generated Presentation HTML: {final_html_path}")
    print(f"Generated Presentation PDF:  {final_pdf_path}")
    return {
        'html': final_html_path,
        'pdf': final_pdf_path
    }
