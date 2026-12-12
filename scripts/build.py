"""Build data/control-variables.csv and data/boundaries.csv from archive/table-7-1-transcribed.csv.
    python3 scripts/build.py      (standard library only)

The transcription is of Table 7.1 of the Planetary Health Check 2026 (archived page text:
archive/phc2026-p109-table-7-1.txt), which gives each control variable's current value, reference
value, Planetary Boundary and High-Risk value in PHC 2026 and in Richardson et al. (2023). Values the
report gives as a range ("100-1000") or bound (">100", "<10") are kept as text and split into low and
high numbers. Status is computed from the numbers: within the Safe Operating Space, beyond the boundary
(Zone of Increasing Risk), or at or beyond the High-Risk value. The build stops if a check fails.
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "archive" / "table-7-1-transcribed.csv", encoding="utf-8")))

def bounds(v):
    """Return (low, high) for '426', '100-1000', '>100', '<10' or ''."""
    v = v.strip()
    if v == "":
        return None, None
    if m := re.fullmatch(r"([\d.]+)-([\d.]+)", v):
        return float(m[1]), float(m[2])
    if v.startswith(">"):
        return float(v[1:]), None
    if v.startswith("<"):
        return None, float(v[1:])
    return float(v), float(v)

def status(r):
    lo, hi = bounds(r["current_value"])
    pb_lo, pb_hi = bounds(r["boundary_value"])
    hr, _ = bounds(r["high_risk_value"])
    pb = pb_hi if pb_hi is not None else pb_lo
    if r["worse_when"] == "higher":
        x = lo  # the least bad end of the current range
        strict = r["current_value"].startswith(">")  # ">0" means above 0
        beyond_pb = x >= pb if strict or pb_lo is None else x > pb
        beyond_hr = hr is not None and x >= hr
    else:
        x = hi
        beyond_pb = x < pb
        beyond_hr = hr is not None and x <= hr
    if beyond_pb and hr is None:
        return "beyond boundary (no high-risk value)"
    if beyond_hr:
        return "high-risk zone"
    if beyond_pb:
        return "zone of increasing risk"
    return "safe operating space"

SHORT = {"Atmospheric CO2 concentration": "CO2 concentration", "Total anthropogenic radiative forcing at top of atmosphere": "Radiative forcing",
         "Genetic diversity: extinctions per million species-years": "Extinction rate", "Functional integrity: energy removed from ecosystems (HANPP as % of pre-industrial NPP)": "Energy taken from ecosystems",
         "Area of forested land as % of original forest cover": "Forest cover", "Blue water: human-induced disturbance of river discharge": "River flows (blue water)",
         "Green water: human-induced disturbance of soil moisture": "Soil moisture (green water)", "Global: phosphorus flow from freshwater systems into the ocean": "Phosphorus to the ocean",
         "Regional: application of mined phosphorus to cropland": "Phosphorus on cropland", "Intentional nitrogen fixation in agriculture": "Nitrogen fixation",
         "Global mean saturation state of aragonite in surface seawater": "Ocean acidification", "Interhemispheric difference in aerosol optical depth": "Aerosols (global)",
         "Stratospheric ozone concentration (global average)": "Ozone layer", "Percentage of synthetic chemicals released without adequate safety testing": "Untested synthetic chemicals",
         "Regional: aerosol optical depth over South Asia": "Aerosols over South Asia"}

def pressure(r):
    """Distance from the reference value as a multiple of the boundary's distance (1 = at the boundary)."""
    lo, hi = bounds(r["current_value"])
    ref, _ = bounds(r["reference_value"])
    pb_lo, pb_hi = bounds(r["boundary_value"])
    pb = pb_hi if pb_hi is not None else pb_lo
    x = lo if r["worse_when"] == "higher" else hi
    if x is None or ref is None or pb is None or pb == ref or r["current_value"].startswith(">") and lo == 0:
        return ""
    return round((x - ref) / (pb - ref), 2)

out = []
for r in rows:
    lo, hi = bounds(r["current_value"])
    o = {"process": r["process"], "control_variable": r["control_variable"], "short_name": SHORT[r["control_variable"]], "unit": r["unit"], "assessment": r["assessment"],
         "current_value": r["current_value"], "current_low": lo if lo is not None else "", "current_high": hi if hi is not None else "",
         "reference_value": r["reference_value"], "boundary_value": r["boundary_value"], "high_risk_value": r["high_risk_value"],
         "worse_when": r["worse_when"], "status": status(r), "pressure_vs_boundary": pressure(r), "proposed": r["proposed"]}
    out.append(o)

procs = []
for p in dict.fromkeys(r["process"] for r in out):
    o = {"process": p}
    for a, col in (("Richardson et al. 2023", "status_2023"), ("PHC 2026", "status_2026")):
        cvs = [r for r in out if r["process"] == p and r["assessment"] == a and r["proposed"] == "false"]
        o[col] = "transgressed" if any(r["status"] != "safe operating space" for r in cvs) else "within"
    o["control_variables"] = len([r for r in out if r["process"] == p and r["assessment"] == "PHC 2026" and r["proposed"] == "false"])
    procs.append(o)

# Checks against the report's text
n26 = sum(o["status_2026"] == "transgressed" for o in procs)
n23 = sum(o["status_2023"] == "transgressed" for o in procs)
if len(procs) != 9 or n26 != 7 or n23 != 6:
    sys.exit(f"build: expected 9 processes, 7 transgressed in 2026 and 6 in 2023; got {len(procs)}, {n26}, {n23}")
if {o["process"] for o in procs if o["status_2026"] == "within"} != {"Increase in Atmospheric Aerosol Loading", "Stratospheric Ozone Depletion"}:
    sys.exit("build: the two processes within the safe space should be aerosols and ozone")
if sum(1 for r in out if r["assessment"] == "PHC 2026" and r["proposed"] == "false") != 14:
    sys.exit("build: expected 14 control variables in Table 7.1")

def write(name, objs):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(objs[0]), lineterminator="\n"); w.writeheader(); w.writerows(objs)
    print(f"{name}: {len(objs)} rows")
write("control-variables.csv", out)
write("boundaries.csv", procs)
