import json, os, subprocess, sys, time
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
W="/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25"
ids=sorted(f[:-5] for f in os.listdir(W+"/pages/live") if f.endswith(".html") and f[:-5].isdigit())
print(len(ids),"ids")
bad=[]
for i,pid in enumerate(ids):
    out=f"live/{pid}.json"
    if os.path.exists(out) and os.path.getsize(out)>300: continue
    for attempt in range(3):
        r=subprocess.run(["curl","-s","-m","40","-A",UA,"-o",out,"-w","%{http_code}",f"https://chem.libretexts.org/@api/deki/pages/{pid}/contents?mode=view&format=html&dream.out.format=json"],capture_output=True,text=True)
        if r.stdout.strip()=="200": break
        time.sleep(2)
    else:
        bad.append((pid,r.stdout))
    time.sleep(0.25)
print("bad",bad)
