#!/usr/bin/env python3
"""Deduplicate/validate manually identified public post URLs; no scraping."""
import argparse,csv,datetime as dt,hashlib
from pathlib import Path
from urllib.parse import urlparse
HOSTS={"TikTok":["tiktok.com"],"YouTube":["youtube.com","youtu.be"],
       "Facebook":["facebook.com","fb.watch"],"Telegram":["t.me","telegram.me"]}
REQUIRED={"platform","source_url","theme","discovery_method","privacy_tier"}
def valid(p,url):
    host=(urlparse(url).hostname or "").lower()
    return any(host==h or host.endswith("."+h) for h in HOSTS.get(p,[]))
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input",required=True)
    ap.add_argument("--output",default="secure_data/manual_intake.csv")
    a=ap.parse_args()
    with open(a.input,encoding="utf-8-sig",newline="") as f:
        rd=csv.DictReader(f); cols=list(rd.fieldnames or []);rows=list(rd)
    if not REQUIRED.issubset(cols):raise SystemExit("Missing columns: "+",".join(REQUIRED-set(cols)))
    for c in ("record_id","observed_utc","review_status"):
        if c not in cols:cols.append(c)
    path=Path(a.output);old=[]
    if path.exists():
        with path.open(encoding="utf-8",newline="") as f:
            rd=csv.DictReader(f);old=list(rd);cols=list(dict.fromkeys(list(rd.fieldnames or [])+cols))
    seen={(r.get("platform"),r.get("source_url")) for r in old}
    stamp=dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
    added=0
    for index,r in enumerate(rows,2):
        p=r.get("platform","").strip();u=r.get("source_url","").strip()
        if not valid(p,u):raise SystemExit(f"Row {index}: invalid platform/URL")
        if r.get("privacy_tier","").strip()=="Private individual":
            raise SystemExit(f"Row {index}: private individual; exclude from this public-source intake")
        if (p,u) in seen:continue
        r["record_id"]=r.get("record_id") or "MAN-"+hashlib.sha256((p+"|"+u).encode()).hexdigest()[:12]
        r["observed_utc"]=r.get("observed_utc") or stamp
        r["review_status"]=r.get("review_status") or "Needs content review"
        old.append(r);seen.add((p,u));added+=1
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",encoding="utf-8",newline="") as f:
        wr=csv.DictWriter(f,fieldnames=cols,extrasaction="ignore");wr.writeheader();wr.writerows(old)
    print(f"Added {added}; {len(old)} local records")
if __name__=="__main__":main()
