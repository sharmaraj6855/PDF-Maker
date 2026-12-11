import json
import os
import re

class Config:
    def __init__(self, project_root):
        self.project_root = project_root
        self.content_root = os.path.join(project_root, 'content')
        self.subjects_root = os.path.join(self.content_root, 'subjects')

    def get_global_config(self):
        config_path = os.path.join(self.project_root, 'config', 'project_config.json')
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "institution": "P P Savani University",
            "department": "Department of Computer Engineering",
            "school": "School of Engineering",
            "author": "Mr. Raj Kumar Sharma",
            "academic_year": "2026 - 2027",
            "theme": "default"
        }

    def get_subject_meta(self, subject_path):
        meta_path = os.path.join(subject_path, 'subject_meta.json')
        if os.path.exists(meta_path):
            with open(meta_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def get_module_meta(self, module_path):
        meta_path = os.path.join(module_path, 'meta.json')
        if os.path.exists(meta_path):
            with open(meta_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        base = os.path.basename(module_path)
        return {
            "module_ref": base.upper(),
            "module_title": base.replace('_', ' ').title(),
            "full_title": f"{base.upper()}: {base.replace('_', ' ').title()}"
        }

    def get_merged_meta(self, module_path):
        """Merges global config, parent subject metadata, and module metadata."""
        config = self.get_global_config().copy()
        
        # Traverse up to see if parent directory is a subject
        parent_dir = os.path.dirname(os.path.abspath(module_path))
        if os.path.basename(parent_dir) == 'modules':
            subject_dir = os.path.dirname(parent_dir)
        else:
            subject_dir = parent_dir
            
        subject_meta = self.get_subject_meta(subject_dir)
        config.update(subject_meta)
        
        module_meta = self.get_module_meta(module_path)
        config.update(module_meta)
        config['module_path'] = module_path
        config['subject_path'] = subject_dir
        config['subject_slug'] = os.path.basename(subject_dir)
        return config

    def list_subjects(self):
        """Lists all subjects registered in content/subjects or content."""
        subjects = []
        scan_dirs = [self.subjects_root, self.content_root]
        seen = set()

        for s_root in scan_dirs:
            if not os.path.exists(s_root):
                continue
            for item in os.listdir(s_root):
                full_path = os.path.join(s_root, item)
                if not os.path.isdir(full_path) or full_path in seen:
                    continue
                # Check if it has subject_meta.json or a modules/ directory
                has_meta = os.path.exists(os.path.join(full_path, 'subject_meta.json'))
                has_modules = os.path.exists(os.path.join(full_path, 'modules'))
                if has_meta or has_modules or ('SECE' in item.upper()):
                    seen.add(full_path)
                    meta = self.get_subject_meta(full_path)
                    subjects.append({
                        'slug': item,
                        'path': full_path,
                        'code': meta.get('course_code', item.split('_')[0]),
                        'name': meta.get('course_name', item.replace('_', ' ')),
                        'meta': meta
                    })
        return subjects

    def find_subject(self, query):
        """Finds a subject by code (e.g. SECE4221), slug, or keyword."""
        query_clean = str(query).strip().lower().replace('_', '').replace('-', '')
        subjects = self.list_subjects()
        for subj in subjects:
            code = str(subj.get('code', '')).lower().replace('_', '').replace('-', '')
            slug = str(subj.get('slug', '')).lower().replace('_', '').replace('-', '')
            name = str(subj.get('name', '')).lower().replace('_', '').replace('-', '')
            if query_clean in code or query_clean in slug or query_clean in name or code in query_clean:
                return subj
        return None

    def list_modules(self, subject_path):
        """Lists all module directories in a subject."""
        modules = []
        modules_dir = os.path.join(subject_path, 'modules')
        target_dir = modules_dir if os.path.exists(modules_dir) else subject_path
        
        for item in sorted(os.listdir(target_dir)):
            full_path = os.path.join(target_dir, item)
            if not os.path.isdir(full_path) or item.startswith('.'):
                continue
            if os.path.exists(os.path.join(full_path, 'meta.json')) or os.path.exists(os.path.join(full_path, 'content.html')):
                meta = self.get_module_meta(full_path)
                modules.append({
                    'folder': item,
                    'path': full_path,
                    'ref': meta.get('module_ref', item),
                    'title': meta.get('module_title', item),
                    'meta': meta
                })
        return modules

    def find_module(self, subject_path, module_query):
        """Finds a module in a subject by index number (1..N) or name/ref."""
        modules = self.list_modules(subject_path)
        # Try as 1-based integer index
        try:
            idx = int(module_query)
            if 1 <= idx <= len(modules):
                return modules[idx - 1]
        except ValueError:
            pass

        query_clean = str(module_query).strip().lower().replace('_', '').replace('-', '')
        for mod in modules:
            ref = str(mod.get('ref', '')).lower().replace('_', '').replace('-', '')
            folder = str(mod.get('folder', '')).lower().replace('_', '').replace('-', '')
            title = str(mod.get('title', '')).lower().replace('_', '').replace('-', '')
            if query_clean in ref or query_clean in folder or query_clean in title:
                return mod
        return None
