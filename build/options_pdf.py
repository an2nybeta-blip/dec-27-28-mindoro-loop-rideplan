"""Builds mindoro-loop-options.html (+ audit) for Options A, B, C. PDF is printed by pdf.js (Playwright)."""
import json, os, re, io, base64, urllib.parse
import qrcode, qrcode.image.svg

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
T = json.load(open(os.path.join(OUT, "trip.json")))
P = T["pins"]

def ll(k): return f"{P[k]['lat']},{P[k]['lng']}"
def gdir(o, d, w=()):
    u = "https://www.google.com/maps/dir/?api=1&travelmode=driving&origin=" + urllib.parse.quote(o) + "&destination=" + urllib.parse.quote(d)
    if w: u += "&waypoints=" + urllib.parse.quote("|".join(w))
    return u
def S(t, e, n, note="", pin=None, q=None): return {"type": "stop", "time": t, "emoji": e, "name": n, "note": note, "pin": pin, "q": q}
def LG(km, t, road, ride=True): return {"type": "leg", "km": km, "time": t, "road": road, "ride": ride}

# ---------------- Option A (from the app's trip.json) ----------------
A = {
 "key": "A", "color": "#0b5c6b", "soft": "#e6f3f5", "name": "Option A · Balanced", "tag": "✅ RECOMMENDED",
 "sleep_town": "San Jose", "one_liner": "Kalahati ng isla bawat araw. Tulog sa San Jose, bundok sa umaga ng Day 2.",
 "pros": ["Pantay ang pagod: ~5h 40m at ~7h 20m na takbo", "Normal na gising (2:30 AM), walang puyat", "Ang bundok ng Bulalacao ay sa umaga, kaya maliwanag at fresh pa", "Pinakamura: ~₱7,960/head"],
 "cons": ["Hindi beachfront ang tulugan (sunset sa Aroma Beach, tricycle lang)", "Gabi na ang uwi (~9 PM sa Magallanes)"],
 "wake": "Dec 26: tulog 6:30 PM, gising 2:30 AM. Meetup 4:00 AM",
 "ferry_in": "Montenegro 7:30 AM, Batangas → Abra (i-check pa)", "ferry_out": "Starlite 5:00 PM, Calapan → Batangas",
 "days": T["days"],
 "hotel": {"name": "Topaz Bed & Breakfast, San Jose", "info": "₱3,404.80 para sa 4 = ₱851/head · 8.7/10 (47 reviews) · may breakfast · free parking · 24h desk", "pin": "topaz"},
 "hotel_alt": "Backup: Prince Transient House (₱624/head, 8.2) · G & B Transient House (₱875/head)",
 "planb": ["Day 1: late o hindi umabot sa 3:00 PM gate → tulog sa Sablayan (Adventure Camp Beach Resort)", "Day 2: na-miss ang 7:00 PM na barko → tulog sa Calapan (Destiny's Place)"],
 "gmaps": [("Day 1: Abra → Mamburao → Sablayan → San Jose", T["days"][0]["gmaps"][0]["url"]), ("Day 2: San Jose → Bulalacao → Kuta → Pinamalayan → Calapan", T["days"][1]["gmaps"][0]["url"])],
 "budget": [("Toll balikan", 826), ("Barko papunta (Montenegro)", 1404), ("Barko pauwi (Starlite)", 1580), ("Terminal fees", 60), ("Gas ~658 km", 2170), ("Hotel (Topaz)", 851), ("Pagkain", 1070)],
 "sleep": [("Dec 26 sa bahay", "5:30 PM", "3:30 AM"), ("Dec 27 San Jose", "7:30 PM", "7:00 AM")],
}

# ---------------- Option B: dulo muna (Roxas beach) ----------------
B_d1 = {"id": "b1", "tab": "Day 1", "date": "Linggo, Dec 27",
 "title": "Magallanes 12 MN → Barko 3 AM → Abra → Sablayan → San Jose → Bulalacao → Mansalay → Roxas (beach)",
 "summary": {"layo": "424 km", "takbo": "8h 50m", "alis": "12:15 AM", "dating": "4:25 PM"}, "mountain_arrival": "3:45 PM",
 "gates": "<b>Gate 1, 1:00 PM:</b> Kung nasa San Jose pa → <b>tulog sa San Jose</b> (Topaz/Prince). Bawal pumasok sa bundok ng Bulalacao nang hapon na.<br><b>Gate 2, barko:</b> Kung walang 3:00 AM na Montenegro → sakay sa 7:30 AM at gawin na lang ang <b>Option A</b>.",
 "rows": [
  S("12:00 AM", "⛽", "Caltex SLEX Magallanes (meetup)", "Full tank. Alis 12:15 AM. Expressway, OK ang gabi.", q="Caltex SLEX Magallanes Makati"),
  LG("107 km", "1h 25m", "SLEX → STAR"),
  S("1:40 AM", "⛴️", "Batangas Port", "Montenegro 3:00 AM papuntang Abra (i-check pa ang schedule).", "batangas_port"),
  LG("~2.5h", "2h 30m", "Barko (Montenegro 3:00 AM)", ride=False),
  S("5:30 AM", "🏝️", "Abra de Ilog Port", "Madilim pa. Kape at baon sa port, hintayin ang liwanag. Alis 6:05.", "abra_port"),
  LG("31 km", "40m", "National road"),
  S("6:45 AM", "⛽", "Mamburao: Petron", "FULL TANK. Walang verified na gas sa Sablayan.", "mamburao_townhall"),
  LG("80 km", "1h 35m", "National road via Santa Cruz"),
  S("8:35 AM", "🍤", "Brunch: Ian Jole's Camalig, Sablayan", "Seafood/kinilaw ≤₱200. Bukas 8 AM.", q="Ian Jole's Camalig Restaurant Sablayan"),
  LG("3 km", "10m", "Town road"),
  S("9:30 AM", "🗼", "Parola Park, Sablayan", "Photo, 20 min.", "parola_park"),
  LG("85 km", "1h 45m", "Sablayan → New Dagupan → Magsikap → San Jose"),
  S("11:35 AM", "⛽", "San Jose: Shell gas + lunch sa Kusina ni Lea", "FULL TANK bago ang bundok. Mabilis na lunch, 1 oras lahat.", q="Shell San Jose Occidental Mindoro A. Quezon St"),
  LG("70 km", "2h", "Bundok/zigzag: Magsaysay → Bulalacao"),
  S("2:35 PM", "🏝️", "Bulalacao Pier, bay view", "20 min. Pinakapagod na parte ng araw.", "bulalacao_pier"),
  LG("30 km", "50m", "Zigzag pa-Mansalay"),
  S("3:45 PM", "⛪", "Mansalay: Shell gas + church photo", "15 min.", "mansalay_church"),
  LG("18 km", "25m", "National road → Roxas → Catalina Beach"),
  S("4:25 PM", "🏖️", "Check-in: Casa Gracia's, Catalina Beach, Roxas", "Beach! Dinner sa restaurant nila (i-check ang presyo). Tulog by 8:30 PM.", "casa_gracias"),
 ]}
B_d2 = {"id": "b2", "tab": "Day 2", "date": "Lunes, Dec 28",
 "title": "Roxas → Kuta Ruins → Pinamalayan → Calapan (pancit) → Barko 1 PM → Manila",
 "summary": {"layo": "238 km", "takbo": "4h 20m", "alis": "7:30 AM", "dating": "5:00 PM"}, "mountain_arrival": "",
 "gates": "<b>Gate 1, 11:30 AM:</b> Dapat nasa Calapan na para sa 1:00 PM Starlite. Kung hindi, OK ang 3:00 o 5:00 PM na barko (uwi 7–9 PM).<br><b>Gale warning:</b> tulog sa Calapan (Destiny's Place).",
 "rows": [
  S("6:15 AM", "🌅", "Sunrise sa Catalina Beach + breakfast", "East coast kaya sa dagat sisikat ang araw. Last day = sulitin ang view. Alis 7:30.", "casa_gracias"),
  LG("18 km", "25m", "National road"),
  S("7:55 AM", "🏰", "Kuta Church Ruins (1737), Bongabong", "20 min.", "kuta_ruins"),
  LG("40 km", "50m", "Bansud → Gloria → Pinamalayan"),
  S("9:05 AM", "⛪", "Pinamalayan church photo", "10 min.", "pinamalayan_church"),
  LG("2 km", "5m", "Town road"),
  S("9:20 AM", "⛽", "Shell Pinamalayan", "FULL TANK para sa Calapan + Batangas → Manila.", q="Shell Pinamalayan Oriental Mindoro"),
  LG("68 km", "1h 25m", "Socorro → Victoria → Naujan → Calapan"),
  S("11:00 AM", "🍜", "Lunch: Mabuhay Panciteria, Calapan", "Lumang panciteria ng Calapan, ≤₱200. Magkaiba ang listed na oras, kaya tawagan muna.", q="Mabuhay Panciteria Calapan City"),
  LG("3 km", "10m", "City road"),
  S("11:55 AM", "⛴️", "Calapan Port", "Starlite 1:00 PM.", "calapan_port"),
  LG("~2h", "2h 15m", "Barko (Starlite 1:00 PM)", ride=False),
  S("3:15 PM", "⛴️", "Batangas Port", "", "batangas_port"),
  LG("107 km", "1h 25m", "STAR → SLEX"),
  S("5:00 PM", "🏁", "Caltex Magallanes: uwian!", "Maaga ang uwi ✅", q="Caltex SLEX Magallanes Makati"),
 ]}
B = {
 "key": "B", "color": "#c2410c", "soft": "#fff1e6", "name": "Option B · Dulo muna (orig na plano)", "tag": "⚠️ PINAKAMABIGAT ANG DAY 1",
 "sleep_town": "Roxas (beach)", "one_liner": "Halos buong loop sa Day 1, tulog sa beach ng Roxas, chill na uwi sa Day 2.",
 "pros": ["Beachfront na tulugan (Catalina Beach, Roxas)", "Pinakamaagang uwi: ~5 PM sa Day 2", "Sunrise sa dagat sa last day"],
 "cons": ["Puyat: meetup 12 MN, tulog sa hapon ng Dec 26", "Day 1 = 8h 50m na takbo + 2.5h na barko (~18 oras gising)", "Bundok ng Bulalacao sa hapon, kapag pagod na", "Hindi pa confirmed ang 3:00 AM na barko", "Pinakamahal: ~₱8,275/head"],
 "wake": "Dec 26: nasa bahay by 1:30 PM, tulog 2:30 PM, gising 10:30 PM. Meetup 12:00 MN",
 "ferry_in": "Montenegro 3:00 AM, Batangas → Abra (i-check pa)", "ferry_out": "Starlite 1:00 PM, Calapan → Batangas",
 "days": [B_d1, B_d2],
 "hotel": {"name": "Casa Gracia's, Catalina Beach, Roxas", "info": "₱4,000 para sa 4 = ₱1,000/head · 8.3/10 (18 reviews) · beach · may parking · may restaurant", "pin": "casa_gracias"},
 "hotel_alt": "🏖️ Mas sosyal na beachfront: LaSersita Casitas & Water Spa, Mansalay (₱1,870/head, may pool at breakfast). Tingnan ang Beachfront page. Plan B: San Jose (Topaz/Prince)",
 "planb": ["Day 1: lampas 1:00 PM nasa San Jose pa → tulog sa San Jose (Topaz ₱851/head), tapos Option A Day 2", "Day 2: suspended ang barko → tulog sa Calapan (Destiny's Place)"],
 "gmaps": [("Day 1: Abra → Sablayan → San Jose → Bulalacao → Roxas", gdir(ll("abra_port"), ll("casa_gracias"), [ll("parola_park"), ll("topaz"), ll("bulalacao_pier")])),
           ("Day 2: Roxas → Kuta → Pinamalayan → Calapan Port", gdir(ll("casa_gracias"), ll("calapan_port"), [ll("kuta_ruins"), ll("pinamalayan_church")]))],
 "budget": [("Toll balikan", 826), ("Barko papunta (Montenegro)", 1404), ("Barko pauwi (Starlite)", 1580), ("Terminal fees", 60), ("Gas ~662 km", 2185), ("Hotel (Casa Gracia's)", 1000), ("Pagkain (may breakfast ₱150)", 1220)],
 "sleep": [("Dec 26 sa bahay (hapon)", "1:30 PM", "11:30 PM"), ("Dec 27 Roxas", "7:00 PM", "7:30 AM")],
}

# ---------------- Option C: beach chill sa Sablayan ----------------
C_d1 = {"id": "c1", "tab": "Day 1", "date": "Linggo, Dec 27",
 "title": "Magallanes → Barko 7:30 AM → Abra → Mamburao → Sablayan (beach buong hapon)",
 "summary": {"layo": "221 km", "takbo": "3h 50m", "alis": "4:30 AM", "dating": "1:45 PM"}, "mountain_arrival": "",
 "gates": "<b>Gate, barko:</b> Kung walang 7:30 AM → Island Water 9:00 AM. Maikli ang Day 1, kaya OK pa rin (check-in ~3:15 PM).",
 "rows": [
  S("4:00 AM", "⛽", "Caltex SLEX Magallanes (meetup)", "Full tank, baon. Alis 4:30.", q="Caltex SLEX Magallanes Makati"),
  LG("107 km", "1h 25m", "SLEX → STAR"),
  S("5:55 AM", "⛴️", "Batangas Port", "Montenegro 7:30 AM (i-check pa).", "batangas_port"),
  LG("~2.5h", "2h 30m", "Barko (Montenegro 7:30 AM)", ride=False),
  S("10:00 AM", "🏝️", "Abra de Ilog Port", "", "abra_port"),
  LG("31 km", "40m", "National road"),
  S("10:45 AM", "⛽", "Mamburao: Petron + town hall photo", "FULL TANK.", "mamburao_townhall"),
  LG("80 km", "1h 35m", "National road via Santa Cruz"),
  S("12:40 PM", "🍤", "Lunch: Ian Jole's Camalig, Sablayan", "Seafood/kinilaw ≤₱200.", q="Ian Jole's Camalig Restaurant Sablayan"),
  LG("3 km", "10m", "Town road"),
  S("1:45 PM", "🏖️", "Check-in: Adventure Camp Beach Resort", "Beachfront ✅ Bago mag-3 PM ✅ Ligo, pahinga, beach buong hapon.", "adventure_camp"),
  LG("~1 km", "10m", "Lakad/tricycle", ride=False),
  S("4:45 PM", "🌅", "Sunset sa Parola Park", "Watchtower + kanyon, sunset ~5:38.", "parola_park"),
  LG("~3 km", "10m", "Tricycle", ride=False),
  S("6:00 PM", "🍽️", "Dinner: resort restaurant (i-check pa) o Ian Jole's ulit", "Bumili na rin ng baon na almusal para bukas (alis 6 AM).", "adventure_camp"),
 ]}
C_d2 = {"id": "c2", "tab": "Day 2", "date": "Lunes, Dec 28",
 "title": "Sablayan 6 AM → San Jose → Bulalacao → Mansalay → Kuta → Pinamalayan → Calapan → Barko 5 PM → Manila",
 "summary": {"layo": "435 km", "takbo": "9h 05m", "alis": "6:00 AM", "dating": "8:55 PM"}, "mountain_arrival": "11:20 AM",
 "gates": "<b>Gate 1, 6:15 AM:</b> Dapat paalis na ng Sablayan.<br><b>Gate 2, 11:30 AM:</b> Kung hindi pa lampas ng Mansalay → <b>skip ang Kuta</b>.<br><b>Gate 3, 4:00 PM:</b> Dapat nasa Calapan Port. 7:00 PM na Starlite ang huling safe (uwi ~10:50 PM). Lampas doon → tulog sa Calapan.",
 "rows": [
  S("6:00 AM", "🏍️", "Alis sa Adventure Camp", "Gising 5:00. Kainin ang baon sa San Jose.", "adventure_camp"),
  LG("87 km", "1h 50m", "Sablayan → New Dagupan → Magsikap → San Jose"),
  S("7:50 AM", "⛽", "Shell San Jose + baon na almusal", "FULL TANK bago ang bundok. 25 min.", q="Shell San Jose Occidental Mindoro A. Quezon St"),
  LG("70 km", "2h", "Bundok/zigzag: Magsaysay → Bulalacao"),
  S("10:15 AM", "🏝️", "Bulalacao Pier, bay view", "15 min.", "bulalacao_pier"),
  LG("30 km", "50m", "Zigzag pa-Mansalay"),
  S("11:20 AM", "⛽", "Shell Mansalay", "Gas, 15 min.", "mansalay_church"),
  LG("29 km", "40m", "Via Roxas"),
  S("12:15 PM", "🏰", "Kuta Ruins (1737), Bongabong", "Photo, 15 min.", "kuta_ruins"),
  LG("40 km", "50m", "Bansud → Gloria → Pinamalayan"),
  S("1:20 PM", "🍛", "Lunch: Nanay Goya's Garden Restaurant", "≤₱200, 45 min. Tawagan muna (Monday hours).", q="Nanay Goya's Garden Restaurant Pinamalayan"),
  LG("2 km", "5m", "Town road"),
  S("2:10 PM", "⛽", "Shell Pinamalayan", "FULL TANK.", q="Shell Pinamalayan Oriental Mindoro"),
  LG("70 km", "1h 25m", "Socorro → Victoria → Naujan → Calapan"),
  S("3:50 PM", "⛴️", "Calapan Port", "Starlite 5:00 PM.", "calapan_port"),
  LG("~2h", "2h 15m", "Barko (Starlite 5:00 PM)", ride=False),
  S("7:15 PM", "⛴️", "Batangas Port", "", "batangas_port"),
  LG("107 km", "1h 25m", "STAR → SLEX"),
  S("8:55 PM", "🏁", "Caltex Magallanes: uwian!", "Bago mag-midnight ✅", q="Caltex SLEX Magallanes Makati"),
 ]}
C = {
 "key": "C", "color": "#15803d", "soft": "#e9f8ee", "name": "Option C · Beach chill sa Sablayan", "tag": "🏖️ PINAKA-RELAX ANG DAY 1",
 "sleep_town": "Sablayan (beach)", "one_liner": "Maikling Day 1 at beach buong hapon. Ang kapalit: pinakamahabang Day 2.",
 "pros": ["Beachfront na tulugan at check-in bago mag-3 PM", "Sunset sa Parola Park, lakad lang", "Normal na gising sa Day 1 (2:30 AM)"],
 "cons": ["Day 2 = 9h 05m na takbo + 2h 15m na barko (pinakamahaba)", "Alis 6 AM, baon ang almusal", "Halos walang oras sa stops ng Day 2"],
 "wake": "Dec 26: tulog 6:30 PM, gising 2:30 AM. Meetup 4:00 AM",
 "ferry_in": "Montenegro 7:30 AM, Batangas → Abra (i-check pa)", "ferry_out": "Starlite 5:00 PM, Calapan → Batangas",
 "days": [C_d1, C_d2],
 "hotel": {"name": "Adventure Camp Beach Resort, Sablayan", "info": "2 Double rooms ₱3,900 = ₱975/head, o Family Room na sea view ₱5,000 = ₱1,250/head · 8.7/10 (57 reviews) · beachfront · free parking · 24h desk · free cancel hanggang Dec 23", "pin": "adventure_camp"},
 "hotel_alt": "Mas mura: Sablayan Paraiso (₱430/head, 9.1/10, beachfront) pero hindi listed ang parking. Casa Ison (₱900/head)",
 "planb": ["Day 1: madaling makaabot, kaya walang Plan B na kailangan (Casa Ison ang backup kung puno)", "Day 2: lampas 7:00 PM na barko → tulog sa Calapan (Destiny's Place)"],
 "gmaps": [("Day 1: Abra → Mamburao → Sablayan (Adventure Camp)", gdir(ll("abra_port"), ll("adventure_camp"), [ll("mamburao_townhall")])),
           ("Day 2: Sablayan → San Jose → Bulalacao → Kuta → Calapan", gdir(ll("adventure_camp"), ll("calapan_port"), [ll("sj_cathedral"), ll("bulalacao_pier"), ll("kuta_ruins")]))],
 "budget": [("Toll balikan", 826), ("Barko papunta (Montenegro)", 1404), ("Barko pauwi (Starlite)", 1580), ("Terminal fees", 60), ("Gas ~656 km", 2165), ("Hotel (Adventure Camp, 2 rooms)", 975), ("Pagkain", 1150)],
 "sleep": [("Dec 26 sa bahay", "5:30 PM", "3:30 AM"), ("Dec 27 Sablayan", "7:30 PM", "6:00 AM")],
}
OPTS = [A, B, C]

# ---------------- audit ----------------
def mins(t):
    h = re.findall(r"(\d+)h", t); m = re.findall(r"(\d+)m", t)
    return (int(h[0]) if h else 0) * 60 + (int(m[0]) if m else 0)
def clock(t):
    a, b = map(int, re.match(r"(\d+):(\d+)", t).groups())
    return (a % 12 + (12 if "PM" in t else 0)) * 60 + b
fails = []
for o in OPTS:
    for d in o["days"]:
        R = d["rows"]; L = [r for r in R if r["type"] == "leg" and r.get("ride", True)]
        km = sum(int(re.sub(r"[^0-9]", "", r["km"])) for r in L); mv = sum(mins(r["time"]) for r in L)
        if km != int(re.sub(r"[^0-9]", "", d["summary"]["layo"])): fails.append(f"{o['key']} {d['tab']}: km {km} vs {d['summary']['layo']}")
        if mv != mins(d["summary"]["takbo"]): fails.append(f"{o['key']} {d['tab']}: takbo {mv} vs {d['summary']['takbo']}")
        for i in range(len(R) - 2):
            a, l, b = R[i], R[i + 1], R[i + 2]
            if a["type"] == "stop" and l["type"] == "leg" and b["type"] == "stop":
                ta, tb = clock(a["time"]), clock(b["time"])
                if tb < ta: tb += 24 * 60
                if tb - ta - mins(l["time"]) < 0: fails.append(f"{o['key']} {d['tab']}: neg gap {a['name']} -> {b['name']}")
        for r in R:
            if r["type"] == "stop" and r.get("pin") and r["pin"] not in P: fails.append(f"{o['key']}: missing pin {r['pin']}")
        if d.get("mountain_arrival") and clock(d["mountain_arrival"]) > 17 * 60 + 5: fails.append(f"{o['key']} {d['tab']}: mountain after sunset-30")
        last = [r for r in R if r["type"] == "stop"][-1]["time"]
    if clock(last) > 23 * 60: fails.append(f"{o['key']}: home too late")
    for lbl, arr, dep in o["sleep"]:
        w = (clock(dep) - 60 - clock(arr) - 60) % (24 * 60)
        print(f"{o['key']} sleep {lbl}: {w // 60}h{w % 60:02d}")
        if w < 480: fails.append(f"{o['key']} sleep {lbl} only {w}m")
    tot = sum(v for _, v in o["budget"]); o["total"] = tot
    rk = sum(int(re.sub(r"[^0-9]", "", d["summary"]["layo"])) for d in o["days"]); o["km"] = rk
    print(o["key"], "total km", rk, "budget", tot)
print("AUDIT:", "CLEAN ✅" if not fails else fails)


BEACH = [
 ("1", "Adventure Camp Beach Resort", "Sablayan · Option C", "#15803d",
  ["⭐ 8.7/10 (57 reviews)", "🏖️ Beachfront, may private beach area", "🏍️ Free private parking · 🕛 24h desk", "🛏️ 2 Double rooms ₱3,900 (₱975/head) o Family Room na sea view, max 5, ₱5,000 (₱1,250/head)", "✅ Free cancellation hanggang Dec 23", "🍽️ May restaurant at bar"],
  "Pinakabalanse: magandang review, sigurado ang parking, at 1 km lang sa Parola Park para sa sunset.", "adventure_camp",
  "https://www.booking.com/hotel/ph/adventure-camp-beach-resort-sablayan.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=4&no_rooms=1"),
 ("2", "LaSersita Casitas & Water Spa Beach Resort (by Cocotel)", "Mansalay · Option B", "#c2410c",
  ["🏖️ Beachfront + infinity pool + spa", "🏍️ Free private parking · 🕛 24h desk", "🛏️ 2× Deluxe Double, sea view, may balcony at breakfast: ₱7,479 (₱1,870/head)", "⚠️ Wala pang review sa Booking (bago o bagong listing)", "⚠️ Special conditions ang cancellation, kaya basahin muna"],
  "Pinaka-sosyal at pinakamaganda ang ambience. Nasa mismong ruta, ~25–30 km pagkatapos ng Bulalacao. Pinalitan nito ang Roxas sa Option B, kaya mas maaga ang check-in (~3:30 PM).", None,
  "https://www.booking.com/hotel/ph/lasersita-casitas-and-water-spa-beach-resort.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=4&no_rooms=2"),
 ("3", "Sablayan Paraiso Beach Resort", "Sablayan · Option C", "#0b5c6b",
  ["⭐ 9.1/10 (125 reviews), pinakamataas", "🏖️ Beachfront · 🕛 24h desk · may restaurant at bar", "💰 ₱1,720 para sa 4 (~₱430/head)", "⚠️ HINDI listed ang parking, kaya i-message muna bago mag-book"],
  "Pinakasulit at pinakamagandang review. Kunin lang kapag na-confirm na may ligtas na parking para sa 4 na big bike.", "paraiso",
  "https://www.booking.com/hotel/ph/sablayan-paraiso-beach-resort.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=4&no_rooms=1"),
]

# ---------------- HTML ----------------
def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def qr(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); img.save(b); return "data:image/svg+xml;base64," + base64.b64encode(b.getvalue()).decode()
def peso(n): return "₱{:,}".format(n)
def link(r):
    if r.get("pin"): return P[r["pin"]]["url"]
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(r["q"])

def timeline(d):
    h = ""
    for r in d["rows"]:
        if r["type"] == "stop":
            h += f'<tr><td class="t">{esc(r["time"])}</td><td><a href="{esc(link(r))}">{r["emoji"]} <b>{esc(r["name"])}</b></a>' + (f'<div class="n">{r["note"]}</div>' if r["note"] else "") + "</td></tr>"
        else:
            h += f'<tr class="leg"><td></td><td>🏍️ {esc(r["km"])} · {esc(r["time"])} · {esc(r["road"])}</td></tr>'
    return f'<table class="tl">{h}</table>'

def opt_pages(o):
    c = o["color"]
    h = f'<section class="opt" style="--c:{c};--s:{o["soft"]}">'
    h += f'<div class="ohead"><div><div class="tag">{esc(o["tag"])}</div><h2>{esc(o["name"])}</h2><p class="lead">{esc(o["one_liner"])}</p></div><div class="big">{peso(o["total"])}<small>per head (estimate)</small></div></div>'
    h += '<div class="facts">' + "".join(f'<div><b>{k}</b><span>{esc(v)}</span></div>' for k, v in [
        ("😴 Tulog bago ride", o["wake"]), ("⛴️ Barko papunta", o["ferry_in"]), ("⛴️ Barko pauwi", o["ferry_out"]), ("🛏️ Tulugan", o["sleep_town"])]) + "</div>"
    h += '<div class="pc"><div><h4>👍 Maganda</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in o["pros"]) + '</ul></div><div><h4>👎 Mahirap</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in o["cons"]) + "</ul></div></div>"
    h += '<h3>🧭 Google Maps (i-scan o i-tap)</h3><div class="qrs">' + "".join(
        f'<a class="qr" href="{esc(u)}"><img src="{qr(u)}" alt=""><span>{esc(l)}</span></a>' for l, u in o["gmaps"]) + "</div>"
    hp = o["hotel"]
    h += f'<div class="hotel"><b>🛏️ <a href="{esc(P[hp["pin"]]["url"])}">{esc(hp["name"])}</a></b><div>{esc(hp["info"])}</div><div class="n">{esc(o["hotel_alt"])}</div></div>'
    for d in o["days"]:
        s = d["summary"]
        h += f'<div class="day"><h3>{esc(d["tab"])} · {esc(d["date"])}</h3><p class="dt">{esc(d["title"])}</p>'
        h += '<div class="chips">' + "".join(f'<span><b>{k}</b> {esc(v)}</span>' for k, v in [("📏", s["layo"]), ("🏍️ takbo", s["takbo"]), ("🚀 alis", s["alis"]), ("🏁 dating", s["dating"])]) + "</div>"
        gates = d.get("gates") or d.get("alert", {}).get("text", "")
        h += f'<div class="gate"><b>⏰ Time gates</b><br>{gates}</div>' + timeline(d) + "</div>"
    h += '<div class="pc"><div><h4>🅱️ Plan B</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in o["planb"]) + '</ul></div><div><h4>💸 Gastos per head</h4><table class="bud">' + "".join(
        f'<tr><td>{esc(k)}</td><td class="r">{peso(v)}</td></tr>' for k, v in o["budget"]) + f'<tr class="tot"><td>TOTAL</td><td class="r">{peso(o["total"])}</td></tr></table><div class="n">+ ₱1,000 buffer</div></div></div>'
    return h + "</section>"

def drow(o, i):
    d = o["days"][i]["summary"]; return f'{d["layo"]} · {d["takbo"]}<br><small>dating {d["dating"]}</small>'
cmp_rows = [
 ("😴 Gising / meetup", [("2:30 AM / 4:00 AM", ""), ("10:30 PM / 12 MN 😵", "bad"), ("2:30 AM / 4:00 AM", "")]),
 ("🏍️ Day 1", [(drow(A, 0), ""), (drow(B, 0), "bad"), (drow(C, 0), "good")]),
 ("🏍️ Day 2", [(drow(A, 1), ""), (drow(B, 1), "good"), (drow(C, 1), "bad")]),
 ("🛏️ Tulog", [("San Jose (bayan)<br><small>Topaz 8.7 ⭐</small>", ""), ("Mansalay o Roxas 🏖️<br><small>LaSersita / Casa Gracia's</small>", "good"), ("Sablayan, beachfront 🏖️<br><small>Adventure Camp 8.7 ⭐</small>", "good")]),
 ("⛰️ Bundok ng Bulalacao", [("Day 2 umaga, fresh ✅", "good"), ("Day 1 hapon, pagod ⚠️", "bad"), ("Day 2 umaga ✅", "good")]),
 ("🏠 Uwi sa Magallanes", [("Day 2, ~8:55 PM", ""), ("Day 2, ~5:00 PM", "good"), ("Day 2, ~8:55 PM", "")]),
 ("💸 Per head", [(peso(A["total"]), "good"), (peso(B["total"]), ""), (peso(C["total"]), "")]),
]
cmp = '<table class="cmp"><tr><th></th>' + "".join(f'<th style="background:{o["color"]}">Option {o["key"]}<br><small>{esc(o["sleep_town"])}</small></th>' for o in OPTS) + "</tr>"
for lbl, cells in cmp_rows:
    cmp += f"<tr><td class='rl'>{lbl}</td>" + "".join(f'<td class="{k}">{v}</td>' for v, k in cells) + "</tr>"
cmp += "</table>"

beach_html = """<section class="opt" style="--c:#0e7490;--s:#e0f2fe"><h2>🏖️ Beachfront na tulugan (top 3)</h2><p class="lead" style="color:#1d2327">Walang beachfront sa <b>San Jose</b> (Option A) sa Booking.com. Kaya kung gusto n'yo ng beachfront, piliin ang <b>Option C</b> (Sablayan) o <b>Option B</b> (Mansalay/Roxas). Presyo galing Booking.com, kinuha Dec 8, 2026, para sa Dec 27, 4 adults.</p>"""
for n, name, where, col, facts, why, pk, url in BEACH:
    beach_html += f'<div class="hotel" style="border-left-color:{col};background:#f8fafc;break-inside:avoid"><div style="display:flex;justify-content:space-between;gap:10px"><b style="font-size:14pt">#{n} {esc(name)}</b><span style="color:{col};font-weight:800;white-space:nowrap">{esc(where)}</span></div><ul style="margin:4px 0;padding-left:18px">' + "".join(f"<li>{esc(f)}</li>" for f in facts) + f'</ul><div><b>Bakit:</b> {esc(why)}</div><div class="qrs" style="margin-top:6px"><a class="qr" style="border-color:{col}" href="{esc(url)}"><img src="{qr(url)}" alt=""><span>🛎️ Booking.com</span></a>' + (f'<a class="qr" style="border-color:{col}" href="{esc(P[pk]["url"])}"><img src="{qr(P[pk]["url"])}" alt=""><span>📍 Google Maps</span></a>' if pk else '<a class="qr" style="border-color:{col}" href="https://www.google.com/maps/search/?api=1&query=LaSersita+Casitas+Mansalay"><span>📍 Google Maps: search "LaSersita Casitas Mansalay"</span></a>') + '</div></div>'
beach_html += '<div class="gate"><b>Bago mag-book, i-message ang resort:</b> (1) kasya ba ang 4 na big bike sa ligtas na parking, (2) OK ba ang check-in ~2–4 PM, (3) anong oras ang breakfast.</div></section>'

common = """
<section class="opt" style="--c:#b42318;--s:#fff1f0">
<h2>🆘 Para sa LAHAT ng option</h2>
<div class="pc"><div><h4>📞 Emergency</h4><ul>
<li><b>911</b>: pulis, ambulansya, bumbero</li>
<li>San Jose District Hospital: <b>0939 920 7693</b></li>
<li>OM Southern District Hospital, Roxas: <b>0962 128 1080</b></li>
<li>OM Provincial Hospital, Calapan: <b>0998 842 5839</b></li>
<li>PNP Calapan: <b>043 288 2353</b></li>
<li>Skygo motor shop, San Jose: <b>043 457 0974</b></li>
<li>Motorcentral Calapan: <b>0925 868 7748</b></li>
<li>Montenegro Batangas: <b>0906 402 4869</b></li>
<li>Starlite Calapan: <b>0906 528 5026</b> · Batangas: <b>0956 884 9497</b></li>
</ul></div><div><h4>🆘 Kapag may aksidente</h4><ol>
<li>Itabi ang motor, hazard ON. Huwag tanggalin ang helmet ng sugatan (maliban kung hindi makahinga).</li>
<li>Captain/sweeper ang tatawag sa 911: ano ang nangyari, saan (bayan + huling stop + km), ilan ang sugatan.</li>
<li>I-share ang live location sa GC.</li></ol>
<h4>📌 Rules</h4><ul><li>8 oras na tulog bawat gabi</li><li>Walang night ride sa bundok. Sundin ang time gates</li><li>Full tank sa bawat Shell/Petron sa listahan. Walang verified na gas sa Sablayan</li><li>Walang alak kapag magra-ride pa</li></ul></div></div>
<h3>⚠️ I-check pa bago mag-book</h3><ul>
<li><b>Montenegro Batangas → Abra:</b> hindi pa confirmed ang 7:30 AM (A, C) at 3:00 AM (B). May advisory na "limited schedule". Backup: Island Water 9:00 AM. Mag-reserve online.</li>
<li>Dagdag-singil ng barko para sa 400cc+ (FastCat pauwi: ₱2,770 kung Starlite ang puno).</li>
<li>Hotel: kasya ang 4 na big bike sa parking, at oras ng breakfast.</li>
<li>Km: galing sa published distances at layo ng mga pin, hindi sa Google routing. Tingnan ang totoong km sa Google Maps QR.</li>
<li>Presyo: Booking.com, kinuha Dec 8, 2026. Gas ₱66/L, 20 km/L. Weather: i-check ang PAGASA simula Dec 22.</li></ul>
</section>"""

html = f"""<!DOCTYPE html><html lang="fil"><head><meta charset="utf-8"><title>Mindoro Loop: Option A, B, C</title>
<style>
@page{{size:A4;margin:12mm 11mm}}
*{{box-sizing:border-box}}body{{margin:0;font:11.5pt/1.4 "Noto Sans","DejaVu Sans",Arial,sans-serif;color:#1d2327}}
a{{color:inherit;text-decoration:none}}
.cover{{background:#0b5c6b;color:#fff;border-radius:14px;padding:14px 18px;margin-bottom:8px}}
.cover h1{{margin:0;font-size:25pt;line-height:1.1}}.cover p{{margin:6px 0 0;font-size:12pt;opacity:.95}}
.how{{font-size:11pt;background:#fff7e8;border-radius:10px;padding:10px 14px;margin:10px 0}}
.cmp{{width:100%;border-collapse:separate;border-spacing:4px;font-size:10.5pt}}
.cmp th{{color:#fff;border-radius:8px;padding:8px;font-size:13pt}}.cmp td{{background:#f4f6f7;border-radius:8px;padding:7px 8px;text-align:center;vertical-align:middle}}
.cmp td.rl{{background:none;text-align:left;font-weight:700;width:22%}}.cmp td.good{{background:#dcfce7}}.cmp td.bad{{background:#fee2e2}}
.verdict{{border:3px solid #0b5c6b;border-radius:12px;padding:10px 14px;margin-top:10px;font-size:12pt}}
.opt{{break-before:page;--c:#0b5c6b}}
.ohead{{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;background:var(--c);color:#fff;border-radius:14px;padding:14px 18px}}
.ohead h2{{margin:2px 0;font-size:20pt}}.lead{{margin:0;font-size:11.5pt}}.tag{{font-weight:800;font-size:10pt;opacity:.9}}
.big{{font-size:22pt;font-weight:900;text-align:right;white-space:nowrap}}.big small{{display:block;font-size:9pt;font-weight:600}}
.opt>h2{{color:var(--c);margin:0 0 6px}}
.facts{{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0}}.facts div{{background:var(--s);border-radius:8px;padding:6px 10px}}.facts b{{display:block;font-size:9pt;color:#5b6770}}
.pc{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.pc h4{{margin:8px 0 2px;color:var(--c);font-size:12pt}}.pc ul,.pc ol{{margin:0;padding-left:18px}}.pc li{{margin:2px 0}}
h3{{color:var(--c);margin:10px 0 4px;font-size:14pt}}
.qrs{{display:flex;gap:12px}}.qr{{flex:1;display:flex;gap:10px;align-items:center;border:2px solid var(--c);border-radius:10px;padding:6px 10px;font-weight:700;font-size:10.5pt}}.qr img{{width:84px;height:84px}}
.hotel{{background:var(--s);border-left:6px solid var(--c);border-radius:8px;padding:8px 12px;margin:10px 0}}
.day{{break-inside:auto;margin-top:6px}}.dt{{margin:0 0 4px;font-weight:600}}
.chips{{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px}}.chips span{{background:var(--s);border-radius:20px;padding:3px 10px;font-size:10.5pt}}
.gate{{background:#fff1f0;border:2px solid #f5b5ae;border-radius:8px;padding:6px 10px;font-size:10.5pt;margin-bottom:6px;break-inside:avoid}}
.tl{{width:100%;border-collapse:collapse}}.tl td{{padding:3px 6px;vertical-align:top;border-bottom:1px solid #eef1f3;break-inside:avoid}}.tl td.t{{width:68px;font-weight:800;color:var(--c);white-space:nowrap}}
.tl tr.leg td{{color:#5b6770;font-size:9.5pt;border-bottom:0;padding:1px 6px 1px 14px}}.n{{font-size:9.5pt;color:#5b6770}}
.bud{{width:100%;border-collapse:collapse;font-size:10.5pt}}.bud td{{padding:2px 4px;border-bottom:1px solid #eef1f3}}.r{{text-align:right;white-space:nowrap}}.tot td{{font-weight:900;border-top:2px solid #1d2327}}
.foot{{font-size:9pt;color:#5b6770;margin-top:10px}}
</style></head><body>
<div class="cover"><h1>🏍️ Mindoro Island Loop · Option A, B, C</h1><p>Dec 27–28, 2026 · 4 riders (400cc+) · Meetup: Caltex SLEX Magallanes · Tonying Travels</p>
<p>Papasok sa <b>Abra de Ilog</b>, iikot sa buong isla, lalabas sa <b>Calapan</b>. Iisa ang ruta ng tatlong option; ang pinagkaiba lang ay <b>kung saan matutulog</b>.</p></div>
<div class="how">📖 <b>Paano basahin:</b> Ang <span style="background:#dcfce7;padding:0 4px">berde</span> ay mas madali, ang <span style="background:#fee2e2;padding:0 4px">pula</span> ay mas mahirap. Sa bawat option, may <b>QR code</b>: i-scan sa phone o i-tap para mabuksan ang <b>totoong ruta sa Google Maps</b>. Clickable din ang bawat stop sa timeline.</div>
{cmp}
<div class="verdict">🏆 <b>Rekomendasyon ng Captain: Option A.</b> Pantay ang pagod sa 2 araw, walang puyat, at umaga dadaanan ang bundok ng Bulalacao.<br>
🏖️ Kung <b>beach</b> ang priority: <b>C</b> (chill ang Day 1, pero mahaba ang Day 2).<br>
⚠️ <b>B</b> lang kung kaya ng lahat ang puyat at halos 9 oras na takbo sa Day 1.</div>
<div class="how">🗺️ <b>Iisang loop:</b> Batangas ⛴️ Abra de Ilog → Mamburao → Santa Cruz → Sablayan → New Dagupan → Magsikap → San Jose → Magsaysay → Bulalacao → Mansalay → Roxas → Bongabong → Bansud → Gloria → Pinamalayan → Socorro → Victoria → Naujan → Calapan ⛴️ Batangas</div>
{beach_html}
{"".join(opt_pages(o) for o in OPTS)}
{common}
<p class="foot">Tonying Travels RidePlan · ginawa Dec 8, 2026 · Estimates ang oras gamit ang 45–55 km/h sa national road at 25–35 km/h sa bundok. Mas mabilis ang pace n'yo (200 km / 4h), kaya may buffer pa.</p>
</body></html>"""
open(os.path.join(OUT, "mindoro-loop-options.html"), "w").write(html)
print("html ok")
