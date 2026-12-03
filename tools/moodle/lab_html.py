"""Lab guides as clean HTML for the Moodle assignment descriptions (one JSON file, session number -> HTML).

python3 tools/moodle/lab_html.py [OUT.json]      (from the workspace; reads src/labguide_SNN.md)
Drops the "# Title" line (the activity already has the name), puts a blank line before every list and table so
markdown sees them (pasting raw markdown flattened the lists on Nov 12), and uses h3 for the section headings.
Every element gets inline styles (STYLES, same as moodle_helper.js ML.STYLES): the KSD chat widget loads Tailwind's
base reset on every Moodle page, which strips heading sizes, bullets and spacing from class-free HTML (Dec 3, 2026).
In Chrome, read the JSON through the helper's file input and set each lab's introeditor[text] with ML.update;
the worksheet and .pkt attachments are a separate field and stay as they are.
"""
import glob, json, re, sys
import markdown

STYLES = {
    'h1': 'font-size:1.6rem;font-weight:700;margin:1.2rem 0 0.6rem', 'h2': 'font-size:1.35rem;font-weight:700;margin:1.1rem 0 0.5rem',
    'h3': 'font-size:1.15rem;font-weight:700;margin:1rem 0 0.4rem', 'h4': 'font-size:1rem;font-weight:700;margin:0.8rem 0 0.3rem',
    'p': 'margin:0 0 0.75rem', 'ul': 'list-style-type:disc;padding-left:1.75rem;margin:0 0 0.75rem',
    'ol': 'list-style-type:decimal;padding-left:1.75rem;margin:0 0 0.75rem', 'li': 'margin:0 0 0.25rem',
    'blockquote': 'margin:0 0 0.75rem;padding:0.5rem 1rem;border-left:4px solid #ced4da;background-color:#f8f9fa',
    'table': 'border-collapse:collapse;margin:0 0 0.75rem', 'th': 'border:1px solid #dee2e6;padding:0.35rem 0.6rem;font-weight:700',
    'td': 'border:1px solid #dee2e6;padding:0.35rem 0.6rem', 'pre': 'background-color:#f5f5f5;padding:0.6rem;margin:0 0 0.75rem;white-space:pre-wrap',
}


def inline_style(html):
    for tag, css in STYLES.items():
        html = re.sub(rf'<{tag}(\s[^>]*)?>', lambda m: f'<{tag}{re.sub(r" style=\"[^\"]*\"", "", m.group(1) or "")} style="{css}">', html)
    return re.sub(r'(<li[^>]*>\s*)<p style="[^"]*">', r'\1<p style="margin:0">', html)


out = {}
for f in sorted(glob.glob('src/labguide_S*.md')):
    n = int(re.search(r'S(\d+)', f).group(1))
    lines = open(f, encoding='utf-8').read().split('\n')
    if lines and lines[0].startswith('# '): lines = lines[1:]
    fixed = []
    for l in lines:
        is_list = bool(re.match(r'^\s*([-*]|\d+\.)\s', l)); is_tbl = l.startswith('|')
        prev = fixed[-1] if fixed else ''
        if (is_list and prev.strip() and not re.match(r'^\s*([-*]|\d+\.)\s', prev)) or (is_tbl and prev.strip() and not prev.startswith('|')):
            fixed.append('')
        fixed.append(l)
    html = markdown.markdown('\n'.join(fixed), extensions=['tables', 'sane_lists'])
    html = html.replace('<table>', '<table class="table table-bordered">').replace('<h2>', '<h3>').replace('</h2>', '</h3>')
    out[n] = inline_style(html)
dest = sys.argv[1] if len(sys.argv) > 1 else 'out/lab_descriptions.json'
json.dump(out, open(dest, 'w', encoding='utf-8'))
print(f'{len(out)} lab descriptions -> {dest}')
