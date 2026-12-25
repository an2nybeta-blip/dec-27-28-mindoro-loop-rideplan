"""Audit trip.json: km/time sums, gaps, pins, sleep, sunset. Usage: python3 audit.py trip.json"""
import json, re, sys

T = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "trip.json"))
SUNSET = 17 * 60 + 35          # Mindoro, ~Dec 27 (San Jose ~5:38, Calapan ~5:33; use 5:35)
fails = []

def mins(t):                    # "1h 30m" -> 90
    h = re.findall(r"(\d+)h", t); m = re.findall(r"(\d+)m", t)
    return (int(h[0]) if h else 0) * 60 + (int(m[0]) if m else 0)

def clock(t):                   # "4:15 AM" -> minutes since midnight
    a, b = map(int, re.match(r"(\d+):(\d+)", t).groups())
    return (a % 12 + (12 if "PM" in t else 0)) * 60 + b

def fmt(m): return "%dh %02dm" % (m // 60, m % 60)

for d in T["days"]:
    R = d["rows"]; L = [r for r in R if r["type"] == "leg"]
    km = sum(int(re.sub(r"[^0-9]", "", r["km"])) for r in L if r.get("ride", True))
    mv = sum(mins(r["time"]) for r in L if r.get("ride", True))
    s_km = int(re.sub(r"[^0-9]", "", d["summary"]["layo"]))
    s_mv = mins(d["summary"]["takbo"])
    print(f"\n== {d['id']} ({d['date']}) ==")
    print(f"  legs km={km} vs summary {s_km} | moving {fmt(mv)} vs summary {fmt(s_mv)}")
    if km != s_km: fails.append(f"{d['id']}: km {km} != summary {s_km}")
    if mv != s_mv: fails.append(f"{d['id']}: takbo {fmt(mv)} != summary {fmt(s_mv)}")
    # gaps: stop -> leg -> stop ; next stop time must be >= prev stop time + leg time
    for i in range(len(R) - 2):
        a, l, b = R[i], R[i + 1], R[i + 2]
        if a["type"] == "stop" and l["type"] == "leg" and b["type"] == "stop":
            gap = clock(b["time"]) - clock(a["time"]) - mins(l["time"])
            if gap < 0:
                fails.append(f"{d['id']}: negative gap {gap}m {a['name']} -> {b['name']}")
                print(f"  NEG GAP {gap}m: {a['name']} -> {b['name']}")
    # alis / dating match first/last stop
    stops = [r for r in R if r["type"] == "stop"]
    if d["summary"]["alis"] != stops[0]["time"].split(" (")[0] and not d["summary"]["alis"].startswith(stops[0]["time"]):
        print("  note: alis differs from first stop time (ok if meetup earlier)")
    # pins
    for r in R:
        if r["type"] == "stop" and r.get("pin") and r["pin"] not in T["pins"]:
            fails.append(f"{d['id']}: missing pin {r['pin']}")
    for k in d["route"]:
        if k not in T["pins"]: fails.append(f"{d['id']}: route pin {k} missing")
    # sunset: last riding arrival (mountain/coastal winding) before sunset
    arr = clock(d["mountain_arrival"]) if d.get("mountain_arrival") else None
    if arr is not None:
        ok = arr <= SUNSET - 30
        print(f"  arrival after winding roads {d['mountain_arrival']} (sunset ~5:35 PM) -> {'OK' if ok else 'TOO LATE'}")
        if not ok: fails.append(f"{d['id']}: arrival {d['mountain_arrival']} too close to sunset")

# sleep: arrival + 1h settle -> next departure - 1h prep >= 8h
for s in T["sleep_checks"]:
    a = clock(s["arrive"]) + 60; dep = clock(s["depart"]) - 60
    hrs = (dep - a) % (24 * 60)
    print(f"\nSleep {s['label']}: arrive {s['arrive']} -> depart {s['depart']} = {fmt(hrs)} window")
    if hrs < 8 * 60: fails.append(f"sleep {s['label']}: only {fmt(hrs)}")

# Google Maps links: https and (for Mindoro legs) exact coordinates
urls = [T["overview"]["loop_url"]] + [g["url"] for d in T["days"] for g in d["gmaps"]]
for u in urls:
    if not u.startswith("https://www.google.com/maps/"): fails.append(f"bad gmaps url {u[:60]}")
for d in T["days"]:
    m = [g for g in d["gmaps"] if g.get("main")][0]["url"]
    if not re.search(r"origin=1[23]\.\d+%2C12[01]\.\d+", m): fails.append(f"{d['id']}: main gmaps link not using coordinates")
    if "waypoints=" in m and m.split("waypoints=")[1].count("%7C") > 2: fails.append(f"{d['id']}: >3 waypoints (mobile limit)")
lw = T["overview"]["loop_url"].split("waypoints=")[1].count("%7C")
if lw > 2: fails.append("loop url >3 waypoints")
# home before midnight on last day
for d in [d for d in T["days"] if d["id"].startswith("d2")] or [T["days"][-1]]:
    last = [r for r in d["rows"] if r["type"] == "stop"][-1]["time"]
    print(f"\nLast day ({d['id']}) arrival Magallanes: {last} (must be before 12 midnight, ~1h buffer to home)")
    if clock(last) > 23 * 60: fails.append(f"{d['id']}: last day arrival too late for midnight")
# every stop has pin or search link
for d in T["days"]:
    for r in d["rows"]:
        if r["type"] == "stop" and not (r.get("pin") or r.get("q")): fails.append(f"{d['id']}: {r['name']} has no maps link")
for k, p in T["pins"].items():
    if not (12.0 < p["lat"] < 14.7 and 120.3 < p["lng"] < 121.8):
        fails.append(f"pin {k} out of area: {p['lat']},{p['lng']}")
    if not p.get("url", "").startswith("https://"):
        fails.append(f"pin {k} has no maps link")

print("\nRESULT:", "CLEAN ✅" if not fails else "FAIL ❌")
for f in fails: print("  -", f)
sys.exit(1 if fails else 0)
