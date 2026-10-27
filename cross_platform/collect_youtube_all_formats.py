#!/usr/bin/env python3
"""YouTube Data API v3: reproducible all-format metadata collection.
No audio/video/chat scraping. Shorts classification requires human confirmation.
"""
import argparse, csv, datetime as dt, json, os, re, sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen, Request
from urllib.error import HTTPError

BASE="https://www.googleapis.com/youtube/v3/"
FIELDS="video_id record_id title channel channel_id url published_at observed_at duration_seconds format_candidate shorts_status live_origin live_state scheduled_start actual_start actual_end views likes comments engagement_observed_at matched_queries search_modes review_status".split()
LOG="search_id timestamp query mode window_start window_end pages_returned items_returned quota_units status".split()
OBS="video_id observed_at views likes comments live_state concurrent_viewers".split()
def now(): return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
def duration(s):
    m=re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?",s or "")
    return sum(int(x or 0)*n for x,n in zip(m.groups(),(86400,3600,60,1))) if m else None
def clean(s):
    s=str(s if s is not None else "").replace("\r"," ").replace("\n"," ")
    return "'"+s if s[:1] in ("=","+","-","@","\t") else s
def write(path,fields,rows,append=False):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    header=not append or not p.exists() or not p.stat().st_size
    with p.open("a" if append else "w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        if header:w.writeheader()
        for r in rows:w.writerow({k:clean(r.get(k,"")) for k in fields})
def api(path,params,key):
    url=BASE+path+"?"+urlencode({**params,"key":key})
    try:
        with urlopen(Request(url,headers={"User-Agent":"CIP-MN-narrative-study/1.0"}),timeout=30) as h:return json.load(h)
    except HTTPError as e:raise RuntimeError("YouTube API HTTP %s: %s"%(e.code,e.read(350).decode("utf-8","replace"))) from e
def classify(v):
    sn=v.get("snippet") or {};live=v.get("liveStreamingDetails") or {}
    dur=duration((v.get("contentDetails") or {}).get("duration"))
    if live.get("actualEndTime"):return "Archived livestream","Not applicable","Confirmed completed live","Completed",dur
    if live.get("actualStartTime"):return "Active livestream","Not applicable","Confirmed current live","Live",dur
    if live.get("scheduledStartTime"):return "Scheduled livestream","Not applicable","Scheduled live","Upcoming",dur
    if sn.get("liveBroadcastContent") in ("live","upcoming"):
        return "Possible live event","Unverified","Unverified",sn["liveBroadcastContent"],dur
    if dur is None:return "Unknown format","Unknown","Not established","Unknown",dur
    if dur<=180:return "Short-duration upload","Shorts candidate ONLY","Not established","Not live",dur
    return "Longer upload","Shorts not indicated","Not established","Not live",dur
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--queries",default="cross_platform/queries_all_formats.csv")
    p.add_argument("--start",default="2025-12-20T00:00:00Z")
    p.add_argument("--end",default="2026-02-01T00:00:00Z")
    p.add_argument("--modes",default="all,completed,live")
    p.add_argument("--max-pages",type=int,default=1)
    p.add_argument("--max-search-calls",type=int,default=65)
    p.add_argument("--output",default="secure_data/youtube_all_formats.csv")
    p.add_argument("--log",default="secure_data/youtube_all_formats_search_log.csv")
    p.add_argument("--observations",default="secure_data/youtube_all_formats_metrics.csv")
    p.add_argument("--dry-run",action="store_true")
    a=p.parse_args()
    modes=[x.strip() for x in a.modes.split(",") if x.strip()]
    if not modes or set(modes)-{"all","completed","live","upcoming"}:p.error("modes: all,completed,live,upcoming")
    if not 1<=a.max_pages<=10 or a.max_search_calls<1:p.error("invalid safety caps")
    with open(a.queries,encoding="utf-8-sig",newline="") as f:
        queries=[r for r in csv.DictReader(f) if r.get("query","").strip()]
    if not queries:p.error("query CSV must contain a non-empty query column")
    planned=len(queries)*len(modes)*a.max_pages
    print("Planned up to",min(planned,a.max_search_calls),"search.list calls /",min(planned,a.max_search_calls)*100,"search quota units")
    if a.dry_run:
        for r in queries:print(r["query"],"|",",".join(modes))
        return 0
    key=os.environ.get("YOUTUBE_API_KEY")
    if not key:raise SystemExit("Set YOUTUBE_API_KEY locally, never in GitHub")
    found={};logs=[];calls=0;stopped=False
    run=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for i,r in enumerate(queries,1):
        for mode in modes:
            token=None;pages=0;items_seen=0;status="OK"
            search_id=f"{run}-{i:03d}-{mode}"
            while pages<a.max_pages:
                if calls>=a.max_search_calls:
                    status="STOPPED_QUOTA_CAP";stopped=True;break
                params={"part":"snippet","q":r["query"],"type":"video","publishedAfter":a.start,
                        "publishedBefore":a.end,"order":"date","maxResults":50}
                if mode!="all":params["eventType"]=mode
                if token:params["pageToken"]=token
                calls+=1
                try:res=api("search",params,key)
                except Exception as err:
                    status="API_ERROR: "+str(err);stopped=True;break
                pages+=1
                for item in res.get("items",[]):
                    items_seen+=1;vid=(item.get("id") or {}).get("videoId")
                    if not vid:continue
                    m=found.setdefault(vid,{"q":set(),"modes":set()})
                    m["q"].add(r["query"]);m["modes"].add(mode)
                token=res.get("nextPageToken")
                if not token:break
            logs.append({"search_id":search_id,"timestamp":now(),"query":r["query"],"mode":mode,
                         "window_start":a.start,"window_end":a.end,"pages_returned":pages,
                         "items_returned":items_seen,"quota_units":pages*100,"status":status})
            if stopped:break
        if stopped:break
    write(a.log,LOG,logs,append=True)
    allrows=[];snapshots=[]
    ids=list(found)
    for start in range(0,len(ids),50):
        try:result=api("videos",{"part":"snippet,contentDetails,statistics,liveStreamingDetails",
                                 "id":",".join(ids[start:start+50])},key)
        except Exception as err:
            print("Metadata enrichment failed:",err,file=sys.stderr);return 2
        for v in result.get("items",[]):
            vid=v["id"];sn=v.get("snippet") or {};st=v.get("statistics") or {}
            live=v.get("liveStreamingDetails") or {};stamp=now()
            kind,shorts,origin,state,secs=classify(v)
            allrows.append({"video_id":vid,"record_id":"YT-"+vid,"title":sn.get("title"),
                "channel":sn.get("channelTitle"),"channel_id":sn.get("channelId"),
                "url":"https://www.youtube.com/watch?v="+vid,
                "published_at":sn.get("publishedAt"),"observed_at":stamp,
                "duration_seconds":secs,"format_candidate":kind,"shorts_status":shorts,
                "live_origin":origin,"live_state":state,"scheduled_start":live.get("scheduledStartTime"),
                "actual_start":live.get("actualStartTime"),"actual_end":live.get("actualEndTime"),
                "views":st.get("viewCount"),"likes":st.get("likeCount"),"comments":st.get("commentCount"),
                "engagement_observed_at":stamp,"matched_queries":" | ".join(sorted(found[vid]["q"])),
                "search_modes":" | ".join(sorted(found[vid]["modes"])),
                "review_status":"Human screening needed; no TikTok match verified"})
            snapshots.append({"video_id":vid,"observed_at":stamp,"views":st.get("viewCount"),
                              "likes":st.get("likeCount"),"comments":st.get("commentCount"),
                              "live_state":state,"concurrent_viewers":live.get("concurrentViewers")})
    # Deduplicate across modes AND across successive local runs; metrics have separate observation rows.
    old={}
    if Path(a.output).exists():
        with open(a.output,encoding="utf-8",newline="") as f:
            old={r["video_id"]:r for r in csv.DictReader(f)}
    added=0
    for r in allrows:
        vid=r["video_id"]
        if vid not in old:old[vid]=r;added+=1
        else:
            for k in ("matched_queries","search_modes"):
                old[k] if False else None
                old[vid][k]=" | ".join(sorted(set(filter(None,(old[vid].get(k,"")+" | "+r[k]).split(" | ")))))
            for k in ("live_origin","live_state","actual_start","actual_end","format_candidate","shorts_status"):
                if r.get(k):old[vid][k]=r[k]
    write(a.output,FIELDS,[old[k] for k in sorted(old)])
    write(a.observations,OBS,snapshots,append=True)
    print("Search calls:",calls,"distinct IDs:",len(ids),"metadata returned:",len(allrows),"new:",added)
    if stopped:print("WARNING: incomplete search; see status in search log.",file=sys.stderr)
    return 2 if any("API_ERROR" in log["status"] for log in logs) else 0
if __name__=="__main__":sys.exit(main())
