#!/usr/bin/env python3
"""Fetch the public AI-device CSV and keep rows whose clearance letter has a PCCP.

No credentials. Writes fda_ai_pccp_69.json next to this file.
Source: https://www.arca.inc/data/ai-enabled-devices.csv
"""
import csv, io, json, os, urllib.request

URL = "https://www.arca.inc/data/ai-enabled-devices.csv"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fda_ai_pccp_69.json")

def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "pccp-bench/0.1.3"})
    with urllib.request.urlopen(req, timeout=60) as r:
        rows = list(csv.DictReader(io.StringIO(r.read().decode("utf-8", "replace"))))
    keep = [x for x in rows if x.get("pccp_in_clearance_letter") == "yes"]
    out = [{
        "submission": x["submission_number"], "device": x["device"], "company": x["company"],
        "date": x["decision_date"], "panel": x["panel_lead"], "product_code": x["primary_product_code"],
        "pathway": x["pathway"], "fda_database_url": x["fda_database_url"],
        "pccp_in_clearance_letter": "yes",
    } for x in keep]
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("rows %d -> %s" % (len(out), OUT))

if __name__ == "__main__":
    main()
