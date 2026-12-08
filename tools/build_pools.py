"""Build sealed practice-exam pools from src/bank_S*.json (made by bankgen.py).
python3 tools/build_pools.py [outdir]   (run after: set -a; . ./course.env; set +a)
 -> <PREFIX>_PracticeExam_PoolA..D.moodle.xml (import these), .gift.txt (fallback), <PREFIX>_PracticeBank_Spares.gift.txt,
    pools_key.md, pools_report.md
Pool shape from course.env POOL_SHAPE, domains in slot order, e.g. POOL_SHAPE="D1:20,D2:17,D3:14,D4:14" (AWS Developer, 65).
Optional per-pool override POOL_SHAPE_A..POOL_SHAPE_D (same domains), e.g. CSSLP: A/C/D 125 items, POOL_SHAPE_B 75 for the live Exam B.
Items are dealt round-robin within each domain (sorted by session), multi-response items first, so each pool mixes every
session; leftovers go to Spares (for replacements, never to students).
Moodle XML: multi-response items use qtype_multichoiceset (All-or-Nothing Multiple Choice plugin), so a partly right
answer scores 0, like the real exam. GIFT gives partial credit: use it only if the plugin can't be installed."""
import json, glob, os, subprocess, sys, re
from collections import Counter, defaultdict
out = sys.argv[1] if len(sys.argv) > 1 else "out/Pools"; os.makedirs(out, exist_ok=True)
COURSE = os.environ["COURSE_NAME"]; PREFIX = os.environ["PREFIX"]
def _shape(v): return {k: int(n) for k, n in (x.split(":") for x in v.split(",") if x)}
SHAPE = _shape(os.environ.get("POOL_SHAPE", ""))
assert SHAPE, 'set POOL_SHAPE in course.env, e.g. POOL_SHAPE="D1:20,D2:17,D3:14,D4:14", and source it first'
DOMS = list(SHAPE); POOLS = "ABCD"
SHAPES = {p: (_shape(os.environ.get(f"POOL_SHAPE_{p}", "")) or SHAPE) for p in POOLS}
for p in POOLS: assert list(SHAPES[p]) == DOMS, f"POOL_SHAPE_{p} must list the same domains in the same order as POOL_SHAPE"
items = []
for f in sorted(glob.glob("src/bank_S*.json")):
    s = re.search(r"bank_S(\d+)", f).group(1)
    for i, it in enumerate(json.load(open(f)), 1): it["_id"] = f"B{s}-{i:02d}"; items.append(it)
by = defaultdict(list)
for it in items: by[it["domain"]].append(it)
pools = {p: defaultdict(list) for p in POOLS}; spares = []
for d, lst in by.items():
    need = sum(SHAPES[p][d] for p in POOLS)
    assert len(lst) >= need, f"{d}: {len(lst)} items, need {need}"
    # deal multi items first so each pool gets a fair share, then singles
    order = [x for x in lst if x.get("multi")] + [x for x in lst if not x.get("multi")]
    k = 0
    for it in order:
        placed = False
        for _ in range(len(POOLS)):
            p = POOLS[k % len(POOLS)]; k += 1
            if len(pools[p][d]) < SHAPES[p][d]: pools[p][d].append(it); placed = True; break
        if not placed: spares.append(it)
from xml.sax.saxutils import escape as E
def moodle_xml(parts):
    """Moodle XML. Single-answer items: multichoice. Multi-response items: multichoiceset (the
    All-or-Nothing Multiple Choice plugin), so a partly right answer scores 0, like the real exam."""
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<quiz>']
    for cat, tag, lst in parts:
        x += ['<question type="category"><category><text>$course$/' + E(cat) + '</text></category></question>']
        for i, it in enumerate(lst, 1):
            multi = bool(it.get("multi")); t = "multichoiceset" if multi else "multichoice"
            x += [f'<question type="{t}"><name><text>S{tag}-Q{i:02d} {E(it["title"])}</text></name>',
                  f'<questiontext format="html"><text><![CDATA[<p>{it["stem"]}</p>]]></text></questiontext>',
                  '<defaultgrade>1</defaultgrade><shuffleanswers>1</shuffleanswers><answernumbering>abc</answernumbering>']
            if not multi: x += ['<single>true</single>']
            for txt, ok, fb in it["answers"]:
                fr = "100" if ok else "0"
                x += [f'<answer fraction="{fr}" format="html"><text><![CDATA[{txt}]]></text><feedback format="html"><text><![CDATA[{fb}]]></text></feedback></answer>']
            x += ['</question>']
    x += ['</quiz>']; return "\n".join(x)
tmp = "/tmp/pools_tmp"; os.makedirs(tmp, exist_ok=True)
def gift(lst, cat, path, tag="PE"):
    j = f"{tmp}/x.json"; json.dump(lst, open(j, "w"))
    subprocess.run([sys.executable, "tools/gift.py", j, path, f"{tmp}/k.md", "--session", tag, "--category", cat], check=True, stdout=subprocess.DEVNULL)
    return open(path).read()
key = ["# Practice Exam Pools: Instructor Key", "", "*Internal only. Never import per-session bank files; import only these pools.*", ""]
rep = ["# Practice Exam Pools: Coverage Report", "", "| Pool | " + " | ".join(DOMS) + " | Total | Multi-response | Sessions represented |", "|" + "---|" * (len(DOMS) + 4)]
for p in POOLS:
    parts = []; xml_parts = []
    for d in DOMS:
        parts.append(gift(pools[p][d], f"{COURSE}/PracticeExam Pool {p}/{d}", f"{tmp}/{p}{d}.gift", f"{p}{d}"))
        xml_parts.append((f"{COURSE}/PracticeExam Pool {p}/{d}", f"{p}{d}", pools[p][d]))
    open(f"{out}/{PREFIX}_PracticeExam_Pool{p}.gift.txt", "w").write("\n".join(parts))
    open(f"{out}/{PREFIX}_PracticeExam_Pool{p}.moodle.xml", "w").write(moodle_xml(xml_parts))
    allp = [x for d in pools[p] for x in pools[p][d]]
    rep.append(f"| {p} | " + " | ".join(str(len(pools[p][d])) for d in DOMS) + f" | {len(allp)} | {sum(1 for x in allp if x.get('multi'))} | {len(set(x['_id'][1:3] for x in allp))} |")
    key += [f"## Pool {p}", "", "| Slot | Bank ID | Domain | Objective | Answer(s) |", "|---|---|---|---|---|"]
    n = 0
    for d in DOMS:
        for x in pools[p][d]:
            n += 1; a = "; ".join(t for t, ok, _ in x["answers"] if ok).replace("|", "¦")
            key.append(f"| {n} | {x['_id']} | {d} | {x['objective']} | {a} |")
    key.append("")
def _slots(sh):
    out_, a = [], 1
    for d in DOMS: out_.append((d, a, a + sh[d] - 1)); a += sh[d]
    return out_
SLOTS = _slots(SHAPE)
open(f"{out}/{PREFIX}_PracticeBank_Spares.gift.txt", "w").write(gift(spares, f"{COURSE}/PracticeExam Spares (do not use in quizzes)", f"{tmp}/sp.gift"))
rep += ["", f"Spares: {len(spares)} ({dict(Counter(x['domain'] for x in spares))}). Total bank: {len(items)}.",
        "", "Slots run " + ", ".join(f"{d} {a}–{b}" for d, a, b in SLOTS) + " when the categories are added to the quiz in that order."]
for p in POOLS:
    if SHAPES[p] != SHAPE: rep.append(f"Pool {p} ({sum(SHAPES[p].values())} items): slots run " + ", ".join(f"{d} {a}–{b}" for d, a, b in _slots(SHAPES[p])) + ".")
json.dump({p: [x["objective"] for d in DOMS for x in pools[p][d]] for p in POOLS}, open(f"{out}/pools_items.json", "w"))
open(f"{out}/pools_key.md", "w").write("\n".join(key)); open(f"{out}/pools_report.md", "w").write("\n".join(rep))
print("\n".join(rep))
