import re
import os

readmes = ['README.md', 'README.en.md', 'README.zh-CN.md']

print("=== CHECKING ALL RELATIVE FILE LINKS IN READMES ===")
all_ok = True
for r in readmes:
    with open(r, 'r', encoding='utf-8') as f:
        text = f.read()
    links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', text)
    print(f"\n{r}: found {len(links)} links")
    for label, target in links:
        if target.startswith('http://') or target.startswith('https://') or target.startswith('mailto:'):
            continue
        if target.startswith('#'):
            continue
        # File link
        fpath = target.split('#')[0]
        exists = os.path.exists(fpath)
        print(f"  [{label}] -> {target} | File exists: {exists}")
        if not exists:
            print(f"  [ERROR] Broken link in {r}: {target}")
            all_ok = False

assert all_ok, "Broken file links found in READMEs!"
print("\nAll relative file links in READMEs verified to exist on disk!")
