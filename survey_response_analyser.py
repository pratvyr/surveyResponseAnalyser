import re, json, statistics
from collections import Counter, defaultdict
THEMES={"battery":["battery","charge","power"],"price":["price","cost","expensive","cheap"],
"app":["app","ui","screen","bug"],"support":["support","help","response"]}
RESPONSES=[{"segment":"student","likert":5,"nps":10,"text":"battery lasts ages, app is clean"},
{"segment":"student","likert":4,"nps":8,"text":"price feels expensive for students"},
{"segment":"pro","likert":3,"nps":6,"text":"app bug on the settings screen"},
{"segment":"pro","likert":5,"nps":9,"text":"support response was fast, battery great"},
{"segment":"student","likert":2,"nps":3,"text":"charging is slow and price is high"}]
def nps(scores):
    if not scores: raise ValueError("no scores")
    prom=sum(1 for s in scores if s>=9); detr=sum(1 for s in scores if s<=6)
    return round(100*(prom-detr)/len(scores))
def themes(responses):
    counts=Counter()
    for r in responses:
        t=r["text"].lower()
        for theme,kws in THEMES.items():
            if any(k in t for k in kws): counts[theme]+=1
    return dict(counts.most_common())
def analyse(responses=RESPONSES):
    if not responses: raise ValueError("no responses")
    seg=defaultdict(list)
    for r in responses: seg[r["segment"]].append(r["likert"])
    return {"n":len(responses),"likert_mean":round(statistics.mean(r["likert"] for r in responses),2),
      "nps":nps([r["nps"] for r in responses]),"themes":themes(responses),
      "segments":{k:round(statistics.mean(v),2) for k,v in sorted(seg.items())},
      "audit":["mock responses","theme = keyword presence per response"]}
def run_demo(): return json.dumps(analyse(),indent=2)
