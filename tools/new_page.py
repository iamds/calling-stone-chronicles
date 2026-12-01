"""Wrap an HTML body fragment in the site's header, nav and footer.

The header/footer are copied from an existing page, so nav and favicon changes
carry over automatically. Links are made relative to the new page's depth.

Usage (from the repo root):
  python3 tools/new_page.py blog/2026-12-01-my-post "Page Title" "Meta description" blog body.html

  arg 1  folder for the page (index.html is written inside it)
  arg 2  <title> text
  arg 3  meta description
  arg 4  nav section to highlight (blog, lifestyle, creatures, ...)
  arg 5  file holding everything between </header> and <footer>, with links
         written relative to the site root prefixed by {root}, e.g.
         <img src="{root}images/foo.jpg">

Remember to add a card for the new page to the relevant listing page(s):
blog/index.html and the homepage "Latest from the Blog" (keep 3) for posts.
"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'about', 'index.html')

def build(folder, title, desc, section, body):
    tpl = open(TEMPLATE, encoding='utf-8').read()
    head = tpl[:tpl.index('</header>') + len('</header>\n')]
    foot = tpl[tpl.index('<footer class="footer">'):]
    pre = '../' * (folder.strip('/').count('/') + 1)
    fix = lambda s: s.replace('href="../', f'href="{pre}').replace('src="../', f'src="{pre}')
    head, foot = fix(head), fix(foot)
    head = head.replace(' aria-current="page"', '')
    head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)} | The Calling Stone Chronicles</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', head)
    head = head.replace(f'<a href="{pre}{section}/index.html">', f'<a href="{pre}{section}/index.html" aria-current="page">', 1)
    out = os.path.join(ROOT, folder)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(head + body.replace('{root}', pre) + foot)
    return os.path.join(out, 'index.html')

if __name__ == '__main__':
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    folder, title, desc, section, body_file = sys.argv[1:]
    print(build(folder, title, desc, section, open(body_file, encoding='utf-8').read()))
