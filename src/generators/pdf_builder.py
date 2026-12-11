import os
import subprocess
import re
import sys

def build_pdf(project_root, module_path, global_config, module_meta):
    temp_dir = os.path.join(project_root, 'temp')
    os.makedirs(temp_dir, exist_ok=True)

    # Determine subject-wise output folder if applicable
    subject_slug = module_meta.get('subject_slug') or global_config.get('subject_slug')
    if subject_slug:
        output_dir = os.path.join(project_root, 'output', subject_slug, 'pdf')
    else:
        output_dir = os.path.join(project_root, 'output', 'pdf')
    os.makedirs(output_dir, exist_ok=True)

    content_file = os.path.join(module_path, 'content.html')
    if not os.path.exists(content_file):
        content_file = os.path.join(module_path, 'content.md')

    if not os.path.exists(content_file):
        raise FileNotFoundError(f"No content.html or content.md found in {module_path}")

    # Read and embed CSS for 100% self-contained rendering
    with open(content_file, 'r', encoding='utf-8') as f:
        html_content = f.read()

    css_path = os.path.join(project_root, 'templates', 'pdf', 'styles.css')
    if os.path.exists(css_path):
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()
        # Replace <link rel="stylesheet"...> with embedded <style>
        if re.search(r'<link\s+[^>]*rel=["\']stylesheet["\'][^>]*>', html_content, re.IGNORECASE):
            html_content = re.sub(
                r'<link\s+[^>]*rel=["\']stylesheet["\'][^>]*>',
                f'<style>\n{css_content}\n</style>',
                html_content,
                flags=re.IGNORECASE
            )
        elif '<head>' in html_content:
            html_content = html_content.replace('<head>', f'<head>\n<style>\n{css_content}\n</style>')

    temp_html = os.path.join(temp_dir, 'build.html')
    with open(temp_html, 'w', encoding='utf-8') as f:
        f.write(html_content)

    raw_pdf = os.path.join(temp_dir, 'raw.pdf')
    print("  -> Step 1: Rendering PDF via Puppeteer...")
    subprocess.run(['node', os.path.join(project_root, 'scripts', 'render_pdf.mjs'), temp_html, raw_pdf], check=True)

    module_ref = module_meta.get('module_ref', 'MOD')
    module_title = module_meta.get('module_title', 'Document')
    clean_title = "".join(c for c in module_title if c.isalnum() or c in (' ', '-', '_')).strip()
    final_name = f"{module_ref} - {clean_title}.pdf"
    final_pdf = os.path.join(output_dir, final_name)

    print("  -> Step 2: Adding footers & page numbers...")
    author = module_meta.get('author') or global_config.get('author', 'Instructor')
    inst = module_meta.get('institution') or global_config.get('institution', 'University')
    code = module_meta.get('course_code') or global_config.get('course_code', '')
    course_name = module_meta.get('course_name') or global_config.get('course_name', '')

    course_tag = f"{code}: {course_name}" if (code and course_name) else (code or course_name)
    if course_tag:
        footer = f"{author} | {course_tag} | {inst}"
    else:
        footer = f"{author} | {inst}"

    subprocess.run([
        sys.executable,
        os.path.join(project_root, 'src', 'utils', 'paginator.py'),
        raw_pdf,
        final_pdf,
        '--start-page', '1',
        '--footer', footer
    ], check=True)

    print(f"Generated PDF output: {final_pdf}")
    return final_pdf
