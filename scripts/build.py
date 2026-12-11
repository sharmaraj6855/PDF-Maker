#!/usr/bin/env python3
import argparse
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.core.config import Config
from src.generators.pdf_builder import build_pdf
from src.generators.slides_builder import build_slides

def list_all(cfg):
    subjects = cfg.list_subjects()
    print("\n================ AVAILABLE SUBJECTS & MODULES ================")
    if not subjects:
        print("  No subjects found in content/subjects/ or content/")
        return
    for s_idx, subj in enumerate(subjects, 1):
        code = subj.get('code') or 'N/A'
        name = subj.get('name') or subj['slug']
        print(f"\n[{s_idx}] Subject: {code} - {name} ({subj['slug']})")
        modules = cfg.list_modules(subj['path'])
        if not modules:
            print("    (No modules found in this subject)")
        for m_idx, mod in enumerate(modules, 1):
            ref = mod.get('ref', f'MOD-{m_idx:02d}')
            title = mod.get('title', mod['folder'])
            print(f"      [{m_idx}] {ref}: {title} (Folder: {mod['folder']})")
    print("=============================================================\n")

def build_single_module(project_root, module_path, cfg, output_format):
    merged_meta = cfg.get_merged_meta(module_path)
    ref = merged_meta.get('module_ref', 'MOD')
    title = merged_meta.get('module_title', os.path.basename(module_path))
    print(f"\n=======================================================")
    print(f"Building: {ref} - {title}")
    print(f"Path: {module_path}")
    print(f"Format: {output_format.upper()}")
    print(f"=======================================================")

    results = {}
    if output_format in ['pdf', 'all']:
        results['pdf'] = build_pdf(project_root, module_path, cfg.get_global_config(), merged_meta)

    if output_format in ['slides', 'all']:
        results['slides'] = build_slides(project_root, module_path, cfg.get_global_config(), merged_meta)

    return results

def main():
    parser = argparse.ArgumentParser(description="Academic Publishing & Presentation Pipeline (Subject-Wise)")
    parser.add_argument('--subject', help="Subject code (e.g. SECE4221), folder slug, or search term")
    parser.add_argument('--module', help="Module index (1..N), folder name, or direct folder path")
    parser.add_argument('--all', '--all-modules', dest='all_modules', action='store_true', help="Build all modules for the subject")
    parser.add_argument('--format', choices=['pdf', 'slides', 'all'], default='pdf', help="Output format (pdf, slides, all)")
    parser.add_argument('--list', action='store_true', help="List all detected subjects and modules")
    args = parser.parse_args()

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    cfg = Config(project_root)

    if args.list:
        list_all(cfg)
        return

    # Check if a direct path was given via --module
    if args.module and os.path.exists(os.path.abspath(args.module)):
        module_path = os.path.abspath(args.module)
        build_single_module(project_root, module_path, cfg, args.format)
        return

    # If subject is specified
    if args.subject:
        subj = cfg.find_subject(args.subject)
        if not subj:
            print(f"Error: Subject '{args.subject}' not found.")
            list_all(cfg)
            sys.exit(1)

        modules = cfg.list_modules(subj['path'])
        if not modules:
            print(f"Error: No modules found under subject '{subj['slug']}'")
            sys.exit(1)

        if args.all_modules or (args.module and args.module.lower() == 'all'):
            print(f"\nBuilding ALL {len(modules)} modules for subject: {subj['code']} - {subj['name']}...")
            for mod in modules:
                build_single_module(project_root, mod['path'], cfg, args.format)
            print(f"\n[Done] All modules compiled successfully.")
            return

        if not args.module:
            print(f"\nAvailable modules for {subj['code']} - {subj['name']}:")
            for m_idx, mod in enumerate(modules, 1):
                print(f"  [{m_idx}] {mod['ref']}: {mod['title']}")
            print(f"\nPlease specify a module with --module <1..{len(modules)}> or --all")
            return

        target_mod = cfg.find_module(subj['path'], args.module)
        if not target_mod:
            print(f"Error: Module '{args.module}' not found in subject '{subj['slug']}'")
            sys.exit(1)

        build_single_module(project_root, target_mod['path'], cfg, args.format)
        return

    # If neither --subject nor direct path was given
    print("Please provide a subject or module to build. Use --list to see available subjects.")
    list_all(cfg)

if __name__ == '__main__':
    main()
