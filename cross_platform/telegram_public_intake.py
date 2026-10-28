#!/usr/bin/env python3
"""Offline validated intake of permission-cleared Telegram public-post references.
Never connects to Telegram, scrapes channels, stores message text or member lists.
"""
import argparse,csv,hashlib,re
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urlparse

FIELDS="telegram_record_id public_post_permalink posted_utc observed_utc post_format theme narrative_role claim_status forward_indicator public_origin_reference external_url_reference language access_permission_basis ethics_approval_status review_status research_notes".split()
PERMISSIONS={"specific_informed_consent","rights_holder_permission","written_license"}
KINDS={"Text","Video","Photo","Audio","Voice","Document","Poll","Link post","Mixed","Live event","Archived event","Unknown"}
def is_public_post(url):
    p=urlparse((url or "").strip())
    if p.scheme!="https" or p.netloc.lower() not in {"t.me","www.t.me","telegram.me","www.telegram.me"}:return False
    parts=p.path.strip("/").split("/")
    if parts[0]=="s":parts=parts[1:]
    return len(parts)==2 and bool(re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{3,}",parts[0])) and bool(re.fullmatch(r"\d+",parts[1]))
def safe(x):
    x=str(x or "").replace("\n"," ").replace("\r"," ").strip()
    return "'"+x if x[:1] in ("=","+","-","@","\t") else x
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input",required=True)
    ap.add_argument("--output",default="secure_data/telegram_approved_observations.csv")
    ap.add_argument("--max-rows",type=int,default=50)
    args=ap.parse_args()
    if args.max_rows<1 or args.max_rows>50:ap.error("maximum 50 per small approved pilot")
    with open(args.input,encoding="utf-8-sig",newline="") as f:
        rd=csv.DictReader(f)
        if not rd.fieldnames or not set(FIELDS).issubset(rd.fieldnames):ap.error("missing required columns; see template")
        if set(rd.fieldnames)-set(FIELDS):ap.error("unexpected columns; raw message text and handles are not accepted")
        rows=list(rd)
    if len(rows)>args.max_rows:ap.error("input exceeds small pilot safety cap")
    target=Path(args.output);data={}
    if target.exists():
        with target.open(newline="",encoding="utf-8") as f:
            for row in csv.DictReader(f):data[row["public_post_permalink"]]=row
    stamp=datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    for number,row in enumerate(rows,2):
        url=(row.get("public_post_permalink") or "").strip()
        if not is_public_post(url):ap.error(f"row {number}: not a public channel post permalink")
        if (row.get("access_permission_basis") or "").strip() not in PERMISSIONS:ap.error(f"row {number}: permission/consent required")
        if (row.get("ethics_approval_status") or "").strip()!="Approved":ap.error(f"row {number}: ethics review must be Approved")
        if (row.get("post_format") or "").strip() not in KINDS:ap.error(f"row {number}: invalid post format")
        row["telegram_record_id"]=row.get("telegram_record_id") or "TG-"+hashlib.sha256(url.encode()).hexdigest()[:16]
        row["observed_utc"]=row.get("observed_utc") or stamp
        row["review_status"]=row.get("review_status") or "Human review needed"
        data[url]={k:safe(row.get(k,"")) for k in FIELDS}
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(data.values())
    print(f"Validated {len(rows)} permitted researcher-supplied rows; {len(data)} saved locally. No Telegram access.")
if __name__=="__main__":main()
