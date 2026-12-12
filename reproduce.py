"""Recalculate the translation tables from anonymous, aligned outcome codes.

Requires only the Python standard library. The companion data contain recorded
classifications, not prompts, text, model weights or training checkpoints.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

LOCK = "facf44ff8a043bbd678ea4fa97dcb53fe82b52612901f2e51c2a442406718ad2"
TOTAL = "9350e29ebcd308faeed54aa5568d6c58ab1fafd9d1e7229fdaad62f3e16cdd26"
ARMS = ("projection_full","donor_full","direct_full","anchor_full","projection_restricted",
        "donor_restricted","lookup_full","lookup_restricted")
PAIRS = ("a","b")
SEEDS = ("101","202","303")
MASKS = {"000":120,"100":216,"010":168,"001":126,"110":72,"101":54,"011":42,"111":18}

def check(test, message):
    if not test:
        raise ValueError(message)

def canonical(value):
    return json.dumps(value,sort_keys=True,allow_nan=False,separators=(",",":")).encode()

def digits(n):
    return n//120, n//10%12, n%10

def grouped(items):
    check(len(items)==816 and Counter(row[0] for row in items)==MASKS,"split")
    for k in (1,2):
        check(len({row[k] for row in items})==816,"duplicate command")
    tables=[{} for _ in range(3)]
    for mask,a,b in items:
        check(all(type(x) is int and 0<=x<1200 for x in (a,b)),"label code")
        for j,(x,y) in enumerate(zip(digits(a),digits(b))):
            check((mask[j]=="1")== (x!=y) and tables[j].setdefault(x,y)==y,"dictionary mismatch")
    for t,k,n in zip(tables,(3,3,2),(10,12,10)):
        check(len(t)==len(set(t.values()))==n and sum(i!=j for i,j in t.items())==k,"permutation")
    return {m:[i for i,row in enumerate(items) if row[0]==m] for m in MASKS} | {
        "withheld":[i for i,row in enumerate(items) if row[0]!="000"]}

def calculate(data):
    items=data["items"]
    groups=grouped(items)
    captures=data["predictions"]
    check(set(captures)=={p+s for p in PAIRS for s in SEEDS},"coverage")
    runs={}
    for name,streams in captures.items():
        check(set(streams)=={a+"/"+k for a in ARMS for k in (("restricted",) if a.endswith("_restricted") else ("A","B"))},"stream names")
        for tag,vals in streams.items():
            check(len(vals)==816 and all(type(x) is int and -3<=x<1200 for x in vals),"prediction code")
            if tag.startswith("lookup"):
                col=2 if tag.endswith("/B") else 1
                check(vals==[-3 if tag.endswith("/restricted") and row[0]!="000" else row[col] for row in items],"lookup control")
            else:
                check(-3 not in vals,"unexpected abstention")
        run=runs[name]={}
        for group,ids in groups.items():
            group_data=run[group]={"n":len(ids)}
            hits={}
            for arm in ARMS:
                outcomes=group_data[arm]={}
                correct=[]
                for col,key in enumerate("AB",1):
                    vals=streams[arm+"/"+("restricted" if arm.endswith("_restricted") else key)]
                    counts=dict(exact=0,wrong_valid=0,invalid=0,truncated=0,abstain=0,other_key=0)
                    ok=set()
                    for i in ids:
                        pred=vals[i]
                        if pred==items[i][col]:
                            counts["exact"]+=1
                            ok.add(i)
                        elif pred<0:
                            counts[{-1:"invalid",-2:"truncated",-3:"abstain"}[pred]]+=1
                        else:
                            counts["wrong_valid"]+=1
                            counts["other_key"]+=int(pred==items[i][3-col])
                    check(sum(counts.values())-counts["other_key"]==len(ids),"denominator")
                    outcomes[key]=counts
                    correct.append(ok)
                hits[arm]=correct[0]&correct[1]
                outcomes["paired"]=len(hits[arm])
            p,d=hits["projection_full"],hits["donor_full"]
            table=dict(both=len(p&d),projection_only=len(p-d),donor_only=len(d-p),neither=len(ids)-len(p|d))
            check(sum(table.values())==len(ids),"paired table")
            group_data["joint"]=table
            group_data["gap_pp"]=100*(len(p)-len(d))/len(ids)
    summary={}
    for pair in PAIRS:
        part=[runs[pair+s]["withheld"] for s in SEEDS]
        net=sum(r["joint"]["projection_only"]-r["joint"]["donor_only"] for r in part)
        summary[pair]=dict(mean_gap_pp=100*net/(3*696),net=net,
            counts={arm:[r[arm]["paired"] for r in part] for arm in ARMS},
            gaps_pp=[r["gap_pp"] for r in part])
    legacy={}
    check(set(data["legacy"])==set(PAIRS),"legacy pair coverage")
    for p,streams in data["legacy"].items():
        check(set(streams)=={"donor","projection","anchor"},"legacy stream names")
        legacy[p]={}
        for arm,rows in streams.items():
            check(len(rows)==3 and all(len(row)==40 and all(type(x) is int and x in (0,1) for x in row) for row in rows),"legacy flags")
            legacy[p][arm]=dict(counts=[sum(row) for row in rows],same_flags=rows[0]==rows[1]==rows[2],
                                distinct_passes=sum(any(column) for column in zip(*rows)))
    return dict(summary=summary,runs=runs,legacy=legacy)

def main():
    payload=Path(__file__).with_name("outcomes.json").read_bytes()
    check(sha256(payload).hexdigest()==LOCK,"The outcome file changed")
    results=calculate(json.loads(payload))
    check(sha256(canonical(results)).hexdigest()==TOTAL,"Table mismatch")
    print(json.dumps(results,indent=2,sort_keys=True,allow_nan=False))
    print("ALL_CHECKS_PASSED")

if __name__=="__main__":
    main()
