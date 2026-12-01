"""Practice-bank helper. In a bank source file:
  from bankgen import B
  b = B("01")
  b.q("D1","1.1.3","stem", "right answer", "why right", ("trap", "why it fails"), ("wrong", "why"), ("wrong", "why"))
  b.m("D1","1.1.3","stem ... Choose two.", [("right1","why"),("right2","why")], ("trap","why"), ("wrong","why"), ("wrong","why"))
  b.save()
Writes src/bank_SNN.json in the quiz format (first false answer = trap, feedback starts "Trap.").
Run from the course repo or the workspace root: PYTHONPATH=tools python3 bank/bank_s07.py
(output goes to ./src, or to $BANK_OUT if set). Then tools/build_pools.py deals the pools."""
import json, os, random
class B:
    def __init__(s, n): s.n=n; s.items=[]
    def q(s, dom, obj, stem, right, rfb, trap, *wrong):
        ans=[[right,True,"Correct. "+rfb],[trap[0],False,"Trap. "+trap[1]]]+[[w,False,f] for w,f in wrong]
        assert len(ans)==4, stem[:40]
        s.items.append({"title":stem[:60],"domain":dom,"objective":obj,"stem":stem,"answers":s._order(ans)})
    def m(s, dom, obj, stem, rights, trap, *wrong):
        ans=[[r,True,"Correct. "+f] for r,f in rights]+[[trap[0],False,"Trap. "+trap[1]]]+[[w,False,f] for w,f in wrong]
        assert len(ans)>=5 and len(rights)>=2
        s.items.append({"title":stem[:60],"domain":dom,"objective":obj,"multi":True,"stem":stem,"answers":s._order(ans)})
    def _order(s, ans):
        # deterministic shuffle so the right answer isn't always first; keep the trap as the first false answer
        r=random.Random(len(s.items)*7+int(s.n)); a=ans[:]; r.shuffle(a)
        trap=next(x for x in ans if x[2].startswith("Trap."))
        falses=[x for x in a if not x[1]]
        if falses[0] is not trap:
            i,j=a.index(falses[0]),a.index(trap); a[i],a[j]=a[j],a[i]
        return a
    def save(s):
        d=os.environ.get("BANK_OUT","src"); os.makedirs(d,exist_ok=True)
        p=os.path.join(d,f"bank_S{s.n}.json")
        json.dump(s.items,open(p,"w"),indent=1)
        from collections import Counter
        print(f"bank_S{s.n}: {len(s.items)} items", dict(Counter(i['domain'] for i in s.items)), "multi:", sum(1 for i in s.items if i.get('multi')))
