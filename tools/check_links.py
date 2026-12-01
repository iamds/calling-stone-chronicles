"""Check that every local href/src/url() in the site's HTML and CSS points at a file that exists.

Usage (from the repo root):  python3 tools/check_links.py
"""
import os, re, sys, urllib.parse

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = []
for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x not in ('.git', 'tools')]
    for f in files:
        if not f.endswith(('.html', '.css')):
            continue
        path = os.path.join(d, f)
        s = open(path, encoding='utf-8').read()
        for m in re.finditer(r'''(?:href|src)="([^"#]+)|url\(['"]?([^'")]+)''', s):
            u = m.group(1) or m.group(2)
            if re.match(r'(https?:|mailto:|data:|tel:)', u):
                continue
            target = os.path.normpath(os.path.join(d, urllib.parse.unquote(u)))
            if not os.path.exists(target):
                bad.append((os.path.relpath(path, root), u))
for page, u in sorted(set(bad)):
    print(f'{page}: {u}')
print(f'{len(set(bad))} broken link(s)')
sys.exit(1 if bad else 0)
