#!/usr/bin/env python3
"""TinyFish Opportunity Scout — local scanner and dashboard server."""
from __future__ import annotations
import csv, hashlib, json, re, threading
from datetime import datetime, timezone
from html import unescape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import requests

ROOT=Path(__file__).resolve().parent
SOURCES=ROOT/"sources.json"; STATE=ROOT/"state.json"; RESULTS=ROOT/"results.json"; REPORT=ROOT/"report.md"
PORT=8000; TIMEOUT=20
USER_AGENT="OpportunityScout/1.0 (public opportunity page tracker)"
KEYWORDS=("bounty","challenge","hackathon","grant","competition","deadline","apply","application","prize","reward","student","ambassador","stipend","buildathon","submission","opportunity","جوایز","جایزه","ماموریت","مهلت","دانشجو","سفیر")
def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def load(path,default):
    try: return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
    except (OSError,json.JSONDecodeError): return default
def clean_html(raw):
    raw=re.sub(r"(?is)<!--.*?-->"," ",raw)
    raw=re.sub(r"(?is)<(script|style|noscript|svg|head).*?>.*?</\\1>"," ",raw)
    raw=re.sub(r"(?s)<[^>]+>"," ",raw)
    raw=unescape(raw)
    return re.sub(r"\\s+"," ",raw).strip()
def valid_url(url):
    p=urlparse(url); return p.scheme in ("http","https") and bool(p.netloc)
def score(text,signals):
    if not text or not signals: return 0
    return min(100,round(len(signals)/len(KEYWORDS)*100))
def scan_one(src,prior,session):
    name=str(src.get("name","Untitled source")).strip() or "Untitled source"
    url=str(src.get("url","")).strip()
    out={"name":name,"url":url,"checked_at":now(),"signals":[],"score":0,"excerpt":""}
    if not valid_url(url): return {**out,"status":"SKIPPED","error":"Only complete HTTP(S) URLs are allowed."}
    try:
        r=session.get(url,timeout=TIMEOUT); r.raise_for_status()
        text=clean_html(r.text)
        if not text: return {**out,"status":"EMPTY","error":"No readable text was extracted."}
        digest=hashlib.sha256(text.encode("utf-8")).hexdigest()
        old=prior.get(url)
        status="FIRST CHECK" if old is None else ("UNCHANGED" if old.get("hash")==digest else "CHANGED")
        low=text.casefold(); sig=[k for k in KEYWORDS if k.casefold() in low]
        return {**out,"status":status,"hash":digest,"signals":sig,"score":score(text,sig),
               "excerpt":text[:1200],"characters":len(text),
               "note":"Heuristic signals only; manually verify active status, eligibility, deadline and reward."}
    except requests.RequestException as e:
        return {**out,"status":"ERROR","error":f"{type(e).__name__}: {e}"}
def run_scan():
    sources=load(SOURCES,[]); prior=load(STATE,{})
    if not isinstance(sources,list): raise ValueError("sources.json must be a list.")
    if not isinstance(prior,dict): prior={}
    session=requests.Session(); session.headers.update({"User-Agent":USER_AGENT})
    results=[scan_one(x if isinstance(x,dict) else {},prior,session) for x in sources]
    next_state=dict(prior)
    for r in results:
        if r.get("hash"): next_state[r["url"]]={"hash":r["hash"],"checked_at":r["checked_at"],"name":r["name"]}
    STATE.write_text(json.dumps(next_state,ensure_ascii=False,indent=2),encoding="utf-8")
    RESULTS.write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
    REPORT.write_text(report_text(results),encoding="utf-8")
    return results
def report_text(results):
    lines=["# Opportunity Scout report",f"Generated: {now()}","",
    "> Signal detection is heuristic. This does not confirm an active bounty, eligibility, or approval.","",
    f"Sources: {len(results)} | Changed: {sum(x['status']=='CHANGED' for x in results)} | Signal-bearing: {sum(bool(x['signals']) for x in results)} | Errors: {sum(x['status']=='ERROR' for x in results)}",""]
    for x in results:
        lines += [f"## {x['name']}",f"- Status: {x['status']}",f"- URL: {x['url']}",f"- Signal score: {x.get('score',0)}/100",f"- Signals: {', '.join(x.get('signals',[])) or 'None'}"]
        if x.get("error"): lines.append(f"- Error: {x['error']}")
        if x.get("excerpt"): lines += ["",x["excerpt"]]
        lines.append("")
    return "\\n".join(lines)
class Handler(BaseHTTPRequestHandler):
    def send_data(self,data,ctype="application/json; charset=utf-8",status=200):
        b=data.encode("utf-8") if isinstance(data,str) else data
        self.send_response(status); self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        path=self.path.split("?")[0]
        if path=="/":
            self.send_data((ROOT/"dashboard.html").read_text(encoding="utf-8"),"text/html; charset=utf-8")
        elif path=="/api/status":
            self.send_data(json.dumps({"source_count":len(load(SOURCES,[])),"result_count":len(load(RESULTS,[])),"last_scan":max([x.get("checked_at","") for x in load(RESULTS,[])],default="")},ensure_ascii=False))
        elif path=="/api/results": self.send_data(json.dumps(load(RESULTS,[]),ensure_ascii=False))
        elif path=="/api/scan":
            try: self.send_data(json.dumps(run_scan(),ensure_ascii=False))
            except Exception as e: self.send_data(json.dumps({"error":str(e)}),status=500)
        elif path=="/api/export.csv":
            rows=load(RESULTS,[]); import io
            f=io.StringIO(); w=csv.writer(f); w.writerow(["name","url","status","score","signals","checked_at","error"])
            for x in rows: w.writerow([x.get("name"),x.get("url"),x.get("status"),x.get("score"),"; ".join(x.get("signals",[])),x.get("checked_at"),x.get("error","")])
            self.send_data(f.getvalue(),"text/csv; charset=utf-8")
        elif path=="/api/report.md": self.send_data(load_report(),"text/markdown; charset=utf-8")
        else: self.send_data("Not found",status=404)
    def log_message(self,fmt,*args): print("[Scout]",fmt%args)
def load_report(): return REPORT.read_text(encoding="utf-8") if REPORT.exists() else "# No report yet\\nClick Scan sources in the dashboard."
if __name__=="__main__":
    print(f"Opportunity Scout running locally: http://127.0.0.1:{PORT}")
    print("Press Ctrl+C to stop. Scanning starts only when requested from the dashboard/API.")
    ThreadingHTTPServer(("127.0.0.1",PORT),Handler).serve_forever()
