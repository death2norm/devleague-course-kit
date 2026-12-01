"""Find words split across two lines on rendered slides (e.g. "Configurati / on").
python3 tools/deck_wrap_check.py out/Presentation/X_S08_SlideDeck.pptx [more.pptx ...]
Renders each deck to PDF with LibreOffice, then flags any line break inside a word the deck's own text has whole.
Breaks after a hyphen or slash (cost- / effective) and after short words (a / way, 1 / 3) are normal wrapping and are not flagged. Exit 1 on any FAIL.
build_pptx.py's fit() shrinks long words to their box, so this should stay clean; run it after changing the layouts."""
import re, subprocess, sys, tempfile, os
from xml.etree import ElementTree as ET
from pptx import Presentation

def tokens(pptx):
    t = set()
    for s in Presentation(pptx).slides:
        for sh in s.shapes:
            if sh.has_text_frame:
                t |= set(re.findall(r"[A-Za-z0-9_./:'()]+", sh.text_frame.text.replace('​', '')))
    return t

def check(pptx, tmp):
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, pptx], capture_output=True, timeout=300)
    pdf = os.path.join(tmp, os.path.basename(pptx)[:-5] + '.pdf'); html = pdf + '.html'
    subprocess.run(['pdftotext', '-bbox-layout', pdf, html], check=True)
    root = ET.fromstring(open(html).read().replace('xmlns="http://www.w3.org/1999/xhtml"', ''))
    toks, out = tokens(pptx), []
    clean = lambda w: (w or '').strip('.,;"“”')
    for n, page in enumerate(root.iter('page'), 1):
        for blk in page.iter('block'):
            lines = [[clean(w.text) for w in l.iter('word')] for l in blk.iter('line')]
            for a, b in zip(lines, lines[1:]):
                if a and b and len(a[-1]) > 3 and b[0] and not a[-1].endswith(('-', '/')) and (a[-1] + b[0]) in toks \
                        and not (a[-1] in toks and b[0] in toks and min(len(a[-1]), len(b[0])) > 3):
                    out.append(f'FAIL {os.path.basename(pptx)} slide {n}: "{a[-1]} / {b[0]}"')
    return out

if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        out = [p for f in sys.argv[1:] for p in check(f, tmp)]
    print('\n'.join(out) if out else f'deck_wrap_check: {len(sys.argv) - 1} deck(s) clean')
    sys.exit(1 if out else 0)
