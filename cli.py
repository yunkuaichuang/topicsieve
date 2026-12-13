#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""topicsieve - Score a pile of topic ideas down to the few worth writing.
Zero dependencies (Python 3.9+ stdlib). Offline demo needs no key.
LLM mode uses YOUR key from TOPICSIEVE_API_KEY (env only, never printed).
"""

import argparse, json, os, sys, urllib.error, urllib.request
def llm(prompt, env):
    key=os.environ.get(env+"_API_KEY","")
    if not key: raise SystemExit(f"error: {env}_API_KEY is not set. Set your own key, or run with --offline.")
    base=os.environ.get(env+"_BASE_URL","https://api.openai.com/v1").rstrip("/")
    model=os.environ.get(env+"_MODEL","gpt-4o-mini")
    payload=json.dumps({"model":model,"messages":[{"role":"system","content":"Follow the method exactly. No invented facts."},{"role":"user","content":prompt}],"temperature":0.7}).encode("utf-8")
    req=urllib.request.Request(base+"/chat/completions",data=payload,headers={"Content-Type":"application/json","Authorization":"Bearer "+key},method="POST")
    try:
        with urllib.request.urlopen(req,timeout=60) as r: body=json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e: raise SystemExit(f"error: API HTTP {e.code}: {e.read().decode('utf-8',errors='replace')[:300]}")
    except urllib.error.URLError as e: raise SystemExit(f"error: cannot reach {base}: {e.reason}")
    try: return body["choices"][0]["message"]["content"].strip()
    except Exception: raise SystemExit("error: unexpected API response shape")
def read_input(args):
    if getattr(args,"input",None):
        with open(args.input,encoding="utf-8",errors="replace") as f: return f.read().strip()
    return (getattr(args,"text","") or "").strip()

def offline(text,a):
    lines=[l.strip("- ").strip() for l in text.splitlines() if l.strip()]
    scored=[]
    for l in lines:
        s=0; reasons=[]
        if any(w in l.lower() for w in ("how","why","cost","save","mistake","为什么","如何","成本")): s+=2; reasons.append("reader stake")
        if any(ch.isdigit() for ch in l): s+=1; reasons.append("concrete")
        if len(l)>25: s+=1; reasons.append("specific")
        scored.append({"topic":l,"score":s,"reasons":reasons or ["weak stake"]})
    scored.sort(key=lambda x:-x["score"])
    return {"keep":scored[:a.keep],"cut":scored[a.keep:]}
def prompt(text,a): return f"Score each topic on reader stake, freshness, evidence availability (gate), angle distinctness. Keep top {a.keep}, explain every cut in one line. Topics:\n{text[:8000]}"

def main():
    p=argparse.ArgumentParser(description="topicsieve")
    p.add_argument("text",nargs="?",default="")
    p.add_argument("--input"); p.add_argument("--offline",action="store_true")
    p.add_argument("--dry-run",action="store_true"); p.add_argument("--format",choices=["text","json"],default="text")
    p.add_argument("--output")
    p.add_argument("--keep",type=int,default=5)
    a=p.parse_args(); text=read_input(a)
    if not text: raise SystemExit("error: give text or --input FILE")
    if a.dry_run: print(prompt(text,a)); return
    result=offline(text,a) if a.offline else {"result":llm(prompt(text,a),"TOPICSIEVE")}
    out=json.dumps(result,ensure_ascii=False,indent=2) if a.format=="json" or a.offline else result["result"]
    if a.output:
        with open(a.output,"w",encoding="utf-8") as f: f.write(out+"\n")
    else: print(out)
if __name__=="__main__": main()
