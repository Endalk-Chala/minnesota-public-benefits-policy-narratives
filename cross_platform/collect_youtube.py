#!/usr/bin/env python3
"""Official YouTube Data API v3: local short-video CANDIDATE metadata collector.

Duration <=180s does not prove a YouTube Short. Human confirmation required.
No video/comment downloading or scraping. Requires YOUTUBE_API_KEY env var.
"""
import argparse, csv, datetime as dt, json, os, re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen, Request

BASE="https://www.googleapis.com/youtube/v3/"
COLS="record_id platform content_type source_url source_content_id published_utc observed_utc search_id discovery_method query_or_channel theme narrative_code claim_status stance language account_type privacy_tier actor_id_private caption_summary translation_notes views likes shares comments engagement_observed_utc source_reference_url related_record_id policy_event_id verification_source_url review_status notes".split()
LOGCOLS="search_id platform search_date_utc window_start_utc window_end_utc query_or_channel language method sort_or_filter pages_checked items_screened items_retained researcher limitations".split()
def now(): return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
def req(endpoint, params, key):
    url=BASE+endpoint+"?"+urlencode({**params,"key":key})
    with urlopen(Request(url,headers={"User-Agent":"CIP-narrative-research/0.1"}),timeout=30) as f:
        return json.load(f)
def duration(s):
    m=re.fullmatch(r"P(?:\d+D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",s or "")
    return None if not m else sum(int(x or 0)*a for x,a in zip(m.groups(),(3600,60,1)))
def append(path, fields, rows):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    needs_header=not path.exists() or path.stat().st_size==0
    with path.open("a",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        if needs_header:w.writeheader()
        w.writerows(rows)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--queries",default="cross_platform/queries.csv")
    ap.add_argument("--start",default="2025-12-01T00:00:00Z")
    ap.add_argument("--end",default="2026-02-01T00:00:00Z")
    ap.add_argument("--max-pages",type=int,default=2)
    ap.add_argument("--output",default="secure_data/youtube_candidates.csv")
    ap.add_argument("--search-log",default="secure_data/youtube_search_log.csv")
    a=ap.parse_args()
    if a.max_pages<1 or a.max_pages>10:ap.error("--max-pages must be in 1..10")
    key=os.environ.get("YOUTUBE_API_KEY")
    if not key:raise SystemExit("YOUTUBE_API_KEY required in environment, NOT in GitHub")
    existing=set()
    if Path(a.output).exists():
        with open(a.output,encoding="utf-8",newline="") as f:
            existing={row["source_content_id"] for row in csv.DictReader(f)}
    with open(a.queries,encoding="utf-8-sig",newline="") as f:
        queries=list(csv.DictReader(f))
    if not queries or not all(row.get("query","").strip() for row in queries):
        raise SystemExit("queries.csv needs a nonempty query column")
    for i,row in enumerate(queries,1):
        query=row["query"].strip(); token=None; seen={}; pages=0
        search_id=f"YT-{i:03d}-{dt.datetime.now(dt.timezone.utc):%Y%m%d}"
        while pages<a.max_pages:
            params={"part":"snippet","q":query,"type":"video","videoDuration":"short",
                    "publishedAfter":a.start,"publishedBefore":a.end,"maxResults":50,"order":"date"}
            if token:params["pageToken"]=token
            res=req("search",params,key);pages+=1
            for it in res.get("items",[]):
                vid=it.get("id",{}).get("videoId")
                if vid:seen[vid]=it
            token=res.get("nextPageToken")
            if not token:break
        new=[]
        ids=[vid for vid in seen if vid not in existing]
        for offset in range(0,len(ids),50):
            res=req("videos",{"part":"snippet,contentDetails,statistics","id":",".join(ids[offset:offset+50])},key)
            for v in res.get("items",[]):
                secs=duration(v.get("contentDetails",{}).get("duration",""))
                if secs is None or secs>180:continue
                vid=v["id"];sn=v.get("snippet",{});st=v.get("statistics",{});stamp=now()
                new.append({"record_id":"YT-"+vid,"platform":"YouTube",
                    "content_type":"Shorts candidate (verify)",
                    "source_url":"https://www.youtube.com/watch?v="+vid,
                    "source_content_id":vid,"published_utc":sn.get("publishedAt",""),
                    "observed_utc":stamp,"search_id":search_id,"discovery_method":"YouTube Data API search.list",
                    "query_or_channel":query,"theme":row.get("theme",""),
                    "claim_status":"Not assessed","stance":"Unclear","privacy_tier":"Uncertain",
                    "actor_id_private":sn.get("channelId",""),
                    "caption_summary":sn.get("title",""),"views":st.get("viewCount",""),
                    "likes":st.get("likeCount",""),"comments":st.get("commentCount",""),
                    "engagement_observed_utc":stamp,"review_status":"Needs content review",
                    "notes":f"{secs}s. Short format NOT verified. Query language: {row.get('query_language','unspecified')}."})
                existing.add(vid)
        append(a.output,COLS,new)
        append(a.search_log,LOGCOLS,[{"search_id":search_id,"platform":"YouTube",
            "search_date_utc":now(),"window_start_utc":a.start,"window_end_utc":a.end,
            "query_or_channel":query,"language":row.get("query_language",""),
            "method":"YouTube Data API","sort_or_filter":"date; videoDuration=short (<4m); duration <=180s",
            "pages_checked":pages,"items_screened":len(seen),"items_retained":len(new),
            "limitations":"Selection depends on API search, duration is NOT a Shorts format certification."}])
        print(search_id,":",len(seen),"screened;",len(new),"candidate records stored locally")
if __name__=="__main__":main()
