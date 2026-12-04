import re
import os

doc_path = r'skills/directing-stickman-videos/references/thumbnail-publishing-kit.md'
base_dir = os.path.dirname(doc_path)

with open(doc_path, 'r', encoding='utf-8') as f:
    content = f.read()

links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)

print(f'Total links found in {doc_path}: {len(links)}')
all_valid = True
for text, target in links:
    if target.startswith('http'):
        print(f'EXTERNAL: [{text}] -> {target}')
        continue
    if target.startswith('#'):
        anchor = target[1:]
        found = False
        if f'id="{anchor}"' in content or f'name="{anchor}"' in content:
            found = True
        else:
            for line in content.splitlines():
                if line.startswith('#'):
                    # standard slug
                    raw_h = line.lstrip('#').strip().lower()
                    slug = re.sub(r'[^a-zA-Z0-9\s-]', '', raw_h).replace(' ', '-')
                    # also test with multiple dashes collapsed
                    slug_c = re.sub(r'-+', '-', slug)
                    if slug == anchor or slug_c == anchor:
                        found = True
                        break
        print(f'INTERNAL ANCHOR: [{text}] -> {target} | Valid: {found}')
        if not found:
            all_valid = False
    else:
        parts = target.split('#')
        fpath = parts[0]
        fanchor = parts[1] if len(parts) > 1 else None
        resolved_path = os.path.normpath(os.path.join(base_dir, fpath))
        exists = os.path.exists(resolved_path)
        anchor_ok = True
        if exists and fanchor:
            with open(resolved_path, 'r', encoding='utf-8') as rf:
                rcontent = rf.read()
            if f'id="{fanchor}"' in rcontent or f'name="{fanchor}"' in rcontent:
                anchor_ok = True
            else:
                anchor_ok = False
                for rline in rcontent.splitlines():
                    if rline.startswith('#'):
                        raw_h = rline.lstrip('#').strip().lower()
                        slug = re.sub(r'[^a-zA-Z0-9\s-]', '', raw_h).replace(' ', '-')
                        slug_c = re.sub(r'-+', '-', slug)
                        if slug == fanchor or slug_c == fanchor or slug.startswith(fanchor):
                            anchor_ok = True
                            break
        print(f'FILE LINK: [{text}] -> {target} | Exists: {exists} | Anchor OK: {anchor_ok} | Target file: {resolved_path}')
        if not exists or not anchor_ok:
            all_valid = False

print(f'\nAll links valid: {all_valid}')
