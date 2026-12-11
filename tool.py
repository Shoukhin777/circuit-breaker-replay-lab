# Created and owned by Shoukhin.
"""Sequential circuit breaker replay; no real service calls."""
import argparse,json
def integer(x,lo=0):
    if type(x) is not int or not lo<=x<=2**63-1:raise ValueError("invalid integer")
    return x
def replay(d):
    if not isinstance(d,dict):raise ValueError("object required")
    threshold=integer(d.get("failure_threshold"),1);cooldown=integer(d.get("cooldown_seconds"),1)
    events=d.get("events")
    if not isinstance(events,list) or len(events)>100000:raise ValueError("invalid events")
    state="closed";failures=0;until=None;last=-1;rows=[]
    for e in events:
        if not isinstance(e,dict):raise ValueError("invalid event")
        t=integer(e.get("at"));ok=e.get("success")
        if t<last or type(ok) is not bool:raise ValueError("invalid time or outcome")
        last=t
        trial=state=="open" and t>=until
        allowed=state=="closed" or trial
        if allowed:
            if ok:state="closed";failures=0;until=None
            elif trial:state="open";failures=threshold;until=t+cooldown
            else:
                failures+=1
                if failures>=threshold:state="open";until=t+cooldown
        rows.append({"at":t,"allowed":allowed,"trial":trial,"outcome":ok if allowed else None,
                     "state_after":state,"consecutive_failures":failures,"open_until":until})
    return {"allowed_count":sum(r["allowed"] for r in rows),"rejected_count":sum(not r["allowed"] for r in rows),
            "final_state":state,"events":rows}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=replay(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid circuit breaker events")
if __name__=="__main__":main()
