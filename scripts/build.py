"""Build data/union-density.csv from the OECD SDMX downloads in archive/."""
import csv, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
STATUS = {"A": "", "E": "estimated", "B": "break in series"}
vals, names = {}, {}
for code, measure, col in (("TUD", "TUD", "union_density"), ("CBC", "ERB", "bargaining_coverage")):
    for r in csv.DictReader(open(os.path.join(A, f"oecd-{code}.csv"), encoding="utf-8-sig")):
        assert r["UNIT_MEASURE"] == "PT_SAL" and r["MEASURE"] == measure, (r["UNIT_MEASURE"], r["MEASURE"])
        key = (r["REF_AREA"], int(r["TIME_PERIOD"]))
        names[r["REF_AREA"]] = r["Reference area"]
        rec = vals.setdefault(key, {})
        rec[col] = float(r["OBS_VALUE"])
        rec[col + "_note"] = STATUS[r["OBS_STATUS"]]
cols = ["union_density", "union_density_note", "bargaining_coverage", "bargaining_coverage_note"]
with open(os.path.join(D, "union-density.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["country_code", "country", "year"] + cols)
    for (c, y), v in sorted(vals.items(), key=lambda kv: (names[kv[0][0]], kv[0][1])):
        w.writerow([c, names[c], y] + [f"{v[k]:.1f}" if k in v and not k.endswith("note") else v.get(k, "") for k in cols])
print(len(vals), "rows;", len(names), "countries")
