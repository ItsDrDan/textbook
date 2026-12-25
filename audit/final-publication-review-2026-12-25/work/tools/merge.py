#!/usr/bin/env python3
"""Merge reviewer packet outputs into the audit ledgers.

Reads  work/findings/*.json, work/assessment/*.json, work/claims/*.json, work/coverage/*.json
Writes work/merged/findings_all.json (stable ids), work/merged/status.json and prints a status table.
The CSV deliverables are written by build_reports.py from the merged files plus lead verdicts.
"""
import json, glob, os, re, collections, sys

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(f"{W}/merged", exist_ok=True)
packets = [p["packet"] if isinstance(p, dict) else p for p in json.load(open(f"{W}/packets/packets.json"))]
bank = [p["packet"] for p in json.load(open(f"{W}/packets/bank_packets.json"))]
extra = sorted(os.path.basename(p)[:-5] for p in glob.glob(f"{W}/findings/lead-*.json") + glob.glob(f"{W}/findings/cur-*.json"))


def load(path, keys=("findings", "items", "claims", "assessment")):
    try:
        d = json.load(open(path))
    except Exception as e:
        return None, str(e)
    if isinstance(d, dict):
        for k in keys:
            if isinstance(d.get(k), list):
                return d[k], None
        return [d], None
    return d, None


SEV = {"Critical": 0, "Major": 1, "Moderate": 2, "Minor": 3}
allf, alla, allc, status, bad = [], [], [], {}, []
for pk in packets + bank + extra:
    st = {"packet": pk, "done": False}
    cov = f"{W}/coverage/{pk}.json"
    if os.path.exists(cov):
        try:
            st["coverage"] = json.load(open(cov)); st["done"] = True
        except Exception as e:
            bad.append((cov, str(e)))
    for kind, store in (("findings", allf), ("assessment", alla), ("claims", allc)):
        p = f"{W}/{kind}/{pk}.json"
        if not os.path.exists(p):
            st[kind] = None; continue
        d, err = load(p)
        if err:
            bad.append((p, err)); st[kind] = None; continue
        st[kind] = len(d)
        for i, x in enumerate(d):
            if not isinstance(x, dict):
                continue
            x = dict(x); x["packet"] = pk; x["n"] = i + 1
            if kind == "findings":
                x["id"] = f"{pk}-F{i+1:03d}"
                x["severity"] = (x.get("severity") or "").strip().capitalize()
            store.append(x)
    status[pk] = st

allf.sort(key=lambda x: (SEV.get(x.get("severity"), 9), x["packet"], x["n"]))
json.dump(allf, open(f"{W}/merged/findings_all.json", "w"), indent=1, ensure_ascii=False)
json.dump(alla, open(f"{W}/merged/assessment_all.json", "w"), indent=1, ensure_ascii=False)
json.dump(allc, open(f"{W}/merged/claims_all.json", "w"), indent=1, ensure_ascii=False)
json.dump(status, open(f"{W}/merged/status.json", "w"), indent=1, ensure_ascii=False)

done = [p for p, s in status.items() if s["done"]]
print(f"packets done {len(done)}/{len(status)}; findings {len(allf)}; assessment items {len(alla)}; claims {len(allc)}")
print("severity:", dict(collections.Counter(x.get("severity") for x in allf)))
print("verdicts:", dict(collections.Counter((x.get("verdict") or "").lower() for x in alla)))
print("not done:", " ".join(p for p, s in status.items() if not s["done"]))
for b in bad:
    print("BAD JSON:", b)
if "-v" in sys.argv:
    for x in allf:
        if x.get("severity") in ("Critical", "Major"):
            print(x["id"], x.get("severity"), x.get("page") or x.get("item"), x.get("category"), "|", (x.get("issue") or "")[:200])
