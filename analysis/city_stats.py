"""Whole-city numbers per scenario and seed from stats.xml: trips finished, still running, teleports, mean trip and time loss (min).
usage: city_stats.py <scenario> ..."""
import sys, xml.etree.ElementTree as ET
for s in sys.argv[1:]:
    row = []
    for k in (1, 2, 3):
        r = ET.parse(f"scenarios/{s}/out/seed-{k}/stats.xml").getroot()
        v, t, ts = r.find("vehicles"), r.find("teleports"), r.find("vehicleTripStatistics")
        row.append(f"{int(v.get('inserted'))-int(v.get('running'))}/{v.get('running')}/{t.get('total')}/{float(ts.get('duration'))/60:.1f}/{float(ts.get('timeLoss'))/60:.1f}")
    print(f"{s:28s} finished/running/teleports/mean min/loss min: " + " | ".join(row))
