#!/usr/bin/env python3
import json,glob,sys,collections
def load():
    rows=[]
    for f in sorted(glob.glob("*.jsonl")):
        for l in open(f):
            l=l.strip()
            if l: rows.append(json.loads(l))
    return rows
def main():
    if len(sys.argv)<2: print(__doc__ or "usage: query.py last-in-stock|history|cheaper-than ..."); return
    cmd=sys.argv[1]; rows=load()
    if cmd=="last-in-stock":
        page=sys.argv[2]; seen={}
        for r in sorted(rows,key=lambda r:(r["date"],r.get("time") or "")):
            if r["page"]!=page: continue
            if r["availability"]=="in_stock": seen[r["store"]]=(r["date"],r.get("time"),r["price"],r["stock_text"])
            elif r["store"] not in seen: seen[r["store"]]=None
        for s,v in seen.items():
            print(f"{s:10} " + (f"آخر توفر {v[0]} {v[1]} · {v[2]} · {v[3]}" if v else "مفيش سجل توفر"))
    elif cmd=="history":
        page=sys.argv[2]; store=sys.argv[3] if len(sys.argv)>3 else None
        for r in sorted(rows,key=lambda r:(r["date"],r.get("time") or "")):
            if r["page"]!=page: continue
            if store and r["store"]!=store: continue
            print(f'{r["date"]} {r.get("time")} {r["store"]:9} {r["price"]} {"مشطوب "+str(r["struck"]) if r["struck"] else ""} {r["availability"]} {r["stock_text"]}')
    elif cmd=="cheaper-than":
        page=sys.argv[2]; thr=float(sys.argv[3])
        for r in rows:
            if r["page"]==page and r["price"] and r["price"]<thr:
                print(f'{r["date"]} {r.get("time")} {r["store"]:9} {r["price"]} {r["availability"]}')
    else: print("commands: last-in-stock | history | cheaper-than")
main()
