"""Builds trip.json, day-N.gpx and the app HTML for the Mindoro ride 2D1N. FINAL (Dec 16): Option B in via Calapan, beachfront overnight in Mansalay (LaSersita), Day 2 check-out 11 AM and back via Calapan. day1a/day2a/strip_a are kept but unused."""
import json, os, urllib.parse
from xml.sax.saxutils import escape

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "mindoro-loop"

def gm(q):
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)

def gdir(origin, dest, wps=()):
    u = "https://www.google.com/maps/dir/?api=1&travelmode=driving&origin=" + urllib.parse.quote(origin) + "&destination=" + urllib.parse.quote(dest)
    if wps: u += "&waypoints=" + urllib.parse.quote("|".join(wps))
    return u

def gm_at(q, lat, lng, z=17):
    """Google Maps: search the name, centred on the exact coordinates (opens the place card when Google has it)."""
    return "https://www.google.com/maps/search/" + urllib.parse.quote(q) + "/@" + str(lat) + "," + str(lng) + "," + str(z) + "z"

def pin(name, lat, lng, q, src):
    return {"name": name, "lat": lat, "lng": lng, "url": gm_at(q, lat, lng), "src": src}


# --- Cabalwa white sand strip: simple drawing (hindi satellite), order based sa Google Maps screenshot ni Anthony, Dec 17 ---
def _sl(name, y, side_note="", label=None):
    u = gm(name + " Cabalwa Mansalay Oriental Mindoro"); label = label or name
    return ('<a href="' + u + '" target="_blank" rel="noopener">'
            '<circle cx="222" cy="' + str(y) + '" r="9" fill="#e11d48" stroke="#fff" stroke-width="3"/>'
            '<text x="206" y="' + str(y+5) + '" text-anchor="end" font-size="14" font-weight="700" fill="#0f172a">' + label + '</text></a>'
            + ('<text x="206" y="' + str(y+22) + '" text-anchor="end" font-size="11" fill="#475569">' + side_note + '</text>' if side_note else ''))
STRIP_SVG = (
 '<div style="margin:4px 0 12px"><div class="small" style="font-weight:700;margin-bottom:4px">🏝️ Ganito ang white sand strip (mga ~600 m ang haba, hilaga → timog). I-tap ang pangalan para sa Google Maps:</div>'
 '<svg viewBox="0 0 340 330" width="100%" style="max-width:420px;background:#f8fafc;border-radius:12px" role="img" aria-label="Diagram ng Cabalwa white sand strip">'
 '<rect x="245" y="0" width="95" height="330" fill="#7dd3fc"/>'
 '<path d="M232 0 Q242 110 236 200 T244 330 L258 330 Q250 200 254 110 T246 0 Z" fill="#fde68a"/>'
 '<line x1="226" y1="25" x2="230" y2="315" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>'
 '<text x="334" y="45" text-anchor="end" font-size="12" fill="#075985" font-weight="700">DAGAT</text>'
 '<text x="10" y="18" font-size="11" fill="#334155" font-weight="700">⬆ HILAGA (Mansalay town)</text>'
 '<text x="10" y="322" font-size="11" fill="#334155">⬇ timog (Bulalacao)</text>'
 + _sl("MB Hiraya Beach Resort", 45, "pinakahilaga", "MB Hiraya")
 + '<circle cx="224" cy="85" r="6" fill="#fb923c"/><circle cx="225" cy="105" r="6" fill="#fb923c"/>'
 + '<text x="206" y="92" text-anchor="end" font-size="11" fill="#9a3412">2 pang resort</text><text x="206" y="106" text-anchor="end" font-size="11" fill="#9a3412">(i-check pa ang pangalan)</text>'
 + _sl("Teresa by the Sea", 195, "gitna")
 + _sl("Sky and Shore Beach Resort", 275, "dulong timog", "Sky & Shore")
 + '<text x="10" y="150" font-size="11" fill="#475569">⬅ highway</text>'
 + '</svg><div class="small">Ang PGD, MegaBuena at Alpuerto: nasa Cabalwa rin, pero <b>i-check pa</b> kung saan mismo sa strip.</div></div>'
)

# ---------- PINS (coords only from a named source; see src) ----------
pins = {
 "batangas_port": pin("Batangas Port (Passenger Terminal 1)", 13.75496, 121.041903, "Batangas Port Passenger Terminal 1, Batangas City", "getbyferry.com/en-us/port/batangas"),
 "abra_port": pin("Abra de Ilog Port", 13.46732, 120.77254, "Abra de Ilog Port, Occidental Mindoro", "en.wikipedia.org/wiki/Port_of_Abra_de_Ilog"),
 "mamburao_townhall": pin("Mamburao Municipal Hall", 13.226317, 120.59465, "Mamburao Municipal Hall, Occidental Mindoro", "waypoints.ph"),
 "parola_park": pin("Parola Park (Presing Park), Sablayan", 12.8299, 120.76595, "Parola Park Sablayan Occidental Mindoro", "waypoints.ph"),
 "topaz": pin("Topaz Bed & Breakfast, San Jose", 12.34968, 121.064616, "Topaz Bed and Breakfast San Jose Occidental Mindoro", "Booking.com"),
 "aroma_beach": pin("Aroma Beach, San Jose", 12.359519, 121.0421654, "Aroma Beach San Jose Occidental Mindoro", "en.wikivoyage.org/wiki/San_Jose_(Mindoro)"),
 "sj_cathedral": pin("St. Joseph Cathedral, San Jose", 12.354062, 121.068312, "St. Joseph Cathedral San Jose Occidental Mindoro", "gcatholic.org"),
 "seasons_cafe": pin("Seasons Cafe, San Jose", 12.357666, 121.050535, "Seasons Cafe San Jose Occidental Mindoro", "research agent (Google listing)"),
 "magsaysay_church": pin("Magsaysay Parish Church", 12.308688, 121.143563, "Magsaysay Occidental Mindoro parish church", "gcatholic.org"),
 "bulalacao_pier": pin("Bulalacao Pier", 12.318933, 121.3423, "Bulalacao Port Oriental Mindoro", "waypoints.ph"),
 "mansalay_church": pin("Santa Catalina Church, Mansalay", 12.520938, 121.439062, "Santa Catalina de Alejandria Parish Mansalay Oriental Mindoro", "gcatholic.org"),
 "kuta_ruins": pin("Kuta Church Ruins / Fuerza de Bongabong (1737)", 12.7232806, 121.5122889, "Kuta Church Ruins Bongabong Oriental Mindoro", "en.wikipedia.org/wiki/Kuta_Church_Ruins"),
 "pinamalayan_church": pin("St. Augustine Church, Pinamalayan", 13.033063, 121.488062, "St. Augustine Parish Church Pinamalayan Oriental Mindoro", "gcatholic.org"),
 "calapan_port": pin("Calapan Port (Calapan Pier)", 13.42816, 121.19506, "Calapan Port, Calapan City, Oriental Mindoro", "mapcarta.com/N4656649190"),
 "petron_calapan": pin("Petron Luna (Panaligan), Calapan", 13.4043199, 121.1730918, "Petron Panaligan Calapan City", "vymaps / nearbyph"),
 "omsdh_roxas": pin("Oriental Mindoro Southern District Hospital (Roxas)", 12.598163, 121.492578, "Oriental Mindoro Southern District Hospital Roxas", "clinicfinderph / roxasormin.com"),
 "omph": pin("Oriental Mindoro Provincial Hospital (Calapan)", 13.37644, 121.17794, "Oriental Mindoro Provincial Hospital Calapan", "mapcarta.com/W654961376"),
 "calapan_cityhall": pin("Calapan City Hall Compound (PNP Calapan)", 13.37908, 121.1837, "Calapan City Police Station", "mapcarta.com/W985412158"),
 # hotels
 "gustav": pin("Gustav's Place Silver Beach Dive Resort, Sablayan", 12.855287, 120.779068, "Gustav's Place Silver Beach Dive Resort Sablayan", "Booking.com"),
 "prince": pin("Prince Transient House, San Jose", 12.351368, 121.075848, "Prince Transient House San Jose Occidental Mindoro", "Booking.com"),
 "gb_transient": pin("G & B Transient House, San Jose", 12.348787, 121.072715, "G and B Transient House San Jose Occidental Mindoro", "Booking.com"),
 "adventure_camp": pin("Adventure Camp Beach Resort, Sablayan", 12.839286, 120.763551, "Adventure Camp Beach Resort Sablayan", "Booking.com"),
 "paraiso": pin("Sablayan Paraiso Beach Resort", 12.856394, 120.778927, "Sablayan Paraiso Beach Resort", "Booking.com"),
 "casa_ison": pin("Casa Ison, Sablayan", 12.844423, 120.777501, "Casa Ison Sablayan", "Booking.com"),
 "casa_gracias": pin("Casa Gracia's, Roxas (Catalina Beach)", 12.586283, 121.523398, "Casa Gracia's and Restaurant Roxas Oriental Mindoro", "Booking.com"),
 "destiny": pin("Destiny's Place Hotel, Calapan", 13.402184, 121.183249, "Destiny's Place Hotel Calapan", "Booking.com"),
 "apt_b": pin("Calapan Mindoro Transient APT B", 13.417382, 121.207216, "Calapan Mindoro Transient Apartment Villa Arce Suqui", "Booking.com"),
 "apt_a": pin("Calapan Mindoro Transient APT A", 13.417388, 121.207233, "Calapan Mindoro Transient Apartment Villa Arce Suqui", "Booking.com"),
 "burj": pin("Burj Calapan", 13.4109, 121.181386, "Burj Calapan Zamora MH Del Pilar", "Booking.com"),
 "lasersita": pin("LaSersita Casitas & Water Spa Beach Resort, Mansalay", 12.483559, 121.437845, "LaSersita Casitas and Water Spa Beach Resort Mansalay", "Booking.com"),
 "wharf": pin("The Wharf Transient Hotel, Batangas City", 13.75504, 121.0436, "The Wharf Transient Hotel Batangas City", "Booking.com"),
 "royale_parc": pin("Royale Parc Hotel, Batangas City", 13.759819, 121.057897, "Royale Parc Hotel and Convention Center Batangas City", "Booking.com"),
 "petron_star": dict(pin("Petron STAR Tollway Southbound (checkpoint)", 13.9978827, 121.1546641, "Petron STAR Tollway Southbound", "Google Maps link mula kay Anthony, Dec 17, 2026"), url="https://maps.app.goo.gl/8J4qdAwixVgjLaKS8"),
 "louise_noodles": dict(pin("Louise House of Noodles, Mamburao", 13.2272356, 120.5909951, "Louise House of Noodles Mamburao", "Google Maps link mula kay Anthony, Dec 17, 2026"), url="https://maps.app.goo.gl/oLXcSY5PSkpxDPgQ8"),
 "naz_foodhouse": dict(pin("Naz FoodHouse, Sablayan", 12.8320603, 120.7790308, "Naz FoodHouse Sablayan", "Google Maps link mula kay Anthony, Dec 17, 2026"), url="https://maps.app.goo.gl/R8QqSNRj4EvhmUzt9"),
 "cafe_francesca": dict(pin("Café Francesca, Bulalacao", 12.3108116, 121.3364378, "Cafe Francesca Bulalacao", "Google Maps link mula kay Anthony, Dec 17, 2026"), url="https://maps.app.goo.gl/jUYr4L6uTgLNTqL26"),
 "sadya": dict(pin("Sadyâ, Bulalacao", 12.3120236, 121.3382406, "Sadya Bulalacao", "Google Maps link mula kay Anthony, Dec 17, 2026"), url="https://maps.app.goo.gl/TyHMGUmKQtyc55nf7"),
 "cabalwa": pin("Cabalwa white sand (Kabalwa beach road, Sitio Bingig), Mansalay", 12.46348, 121.42146, "beach resort Cabalwa Mansalay Oriental Mindoro", "OpenStreetMap (Kabalwa beach road), Dec 17, 2026"),
 "huanying": pin("Huanying Hotel, Calapan", 13.413071, 121.177755, "Huanying Hotel Calapan", "Booking.com"),
}

def ll(k):  # exact coordinates for Google Maps directions
    return f"{pins[k]['lat']},{pins[k]['lng']}"

MAGALLANES = "Caltex SLEX Magallanes, Makati"

def S(time, emoji, name, note, pin=None, q=None):
    r = {"type": "stop", "time": time, "emoji": emoji, "name": name, "note": note, "pin": pin}
    if q: r["q"] = q
    return r

def LG(km, time, road, note="", ride=True):
    return {"type": "leg", "km": km, "time": time, "road": road, "note": note, "ride": ride}

day1 = {
 "id": "d1", "tab": "D1", "date": "Linggo, Dec 27",
 "title": "Manila → Batangas → RoRo → Calapan → Pinamalayan → Mansalay (beachfront overnight)",
 "summary": {"layo": "261 km", "takbo": "4h 40m", "alis": "4:30 AM", "dating": "2:05 PM"},
 "mountain_arrival": "2:05 PM",
 "weather": "Amihan season. Ang <b>east coast</b> (Calapan → Mansalay) ay nakaharap sa amihan, kaya posible ang ulan at hangin. Rain gear sa top box. I-check ang PAGASA simula <b>Dec 22</b> at ang FB page ng Starlite/Coast Guard sa gabi ng <b>Dec 26</b>. Sa Mansalay, <b>sunrise sa dagat</b> (~6:14 AM); ang sunset (~5:35 PM) ay sa likod ng bundok.",
 "alert": {"level": "red", "title": "⏰ Time gates (Day 1)",
   "text": "<b>Gate 1, RoRo 7:00 AM:</b> Target ang <b>Starlite 7:00 AM</b> Batangas → Calapan (nasa 2026 schedules). I-confirm pa rin. Backup: <b>Montenegro 8:00 AM</b> o <b>Starlite 9:00 AM</b>.<br><b>Gate 2, 1:00 PM:</b> Dapat <b>paalis na ng Calapan Port</b>. Kung lampas, tulog sa Roxas o Calapan (Plan B).<br><b>Gate 3, 5:00 PM:</b> Dapat <b>nasa resort na</b> sa Mansalay. Walang ride pagkatapos dumilim."},
 "rows": [
  S("4:00 AM", "⛽", "Caltex SLEX Magallanes (meetup)", "Full tank lahat. Bili ng baon na almusal (pandesal/sandwich, tubig). Briefing 4:15, alis 4:30.", q="Caltex SLEX Magallanes Makati"),
  LG("107 km", "1h 25m", "SLEX → STAR (expressway)", "400cc+ lang. Autosweep RFID kailangan."),
  S("5:55 AM", "⛴️", "Batangas Port: Starlite papuntang Calapan", "Motor ₱1,580 (i-check kung kasama ang rider). <b>Terminal fee ₱90</b> (simula Jul 1, 2026). Tingnan ang ⛴️ RoRo card sa ibaba para sa booking at boarding steps. Kain ng baon.", "batangas_port"),
  LG("~2h 15m", "2h 15m", "RoRo (Starlite 7:00 AM, i-check pa)", "Byahe sa dagat, hindi kasama sa takbo. I-secure ang motor. Puwedeng 2–3 oras depende sa barko.", ride=False),
  S("9:15 AM", "🏝️", "Calapan Port: welcome sa Oriental Mindoro!", "Bilang ng riders, CR. <b>Dito nagsisimula ang Google Maps route ng Day 1.</b> Alis 9:30.", "calapan_port"),
  LG("70 km", "1h 25m", "National road: Naujan → Victoria → Socorro → Pinamalayan", "⚠️ <b>Baha hotspot ng 2026:</b> Bucayao (Calapan), Naujan (Curva, Pinagsabangan) hanggang Victoria (Mabini). Hindi madaanan ng light vehicles noong Feb 9 at Aug 18, 2026. Huwag lumusong sa baha."),
  S("10:55 AM", "⛽", "Shell Pinamalayan", "FULL TANK. Bukas 6 AM–6/7 PM. 15 min.", q="Shell Pinamalayan Oriental Mindoro"),
  LG("2 km", "5m", "Town road"),
  S("11:15 AM", "🍛", "Lunch: Nanay Goya's Garden Restaurant, Pinamalayan", "≤₱250. Linggo ngayon: i-check kung bukas (0999 152 5037). Backup: Jollibee Pinamalayan sa highway. Hanggang 12:00.", q="Nanay Goya's Garden Restaurant Pinamalayan"),
  LG("77 km", "1h 35m", "National road: Gloria → Bansud → Bongabong → Roxas → Mansalay", "Patag, puwedeng 50–55 km/h. Maraming baryo at tricycle. <b>Skip ang Kuta Ruins</b> (photo na lang sa daan kung may makita)."),
  S("1:35 PM", "⛪", "Mansalay: Shell + Santa Catalina Church", "<b>Top-up dito</b> (6 AM–6 PM lang ang Shell Mansalay). Photo sa simbahan. Hanggang 1:55.", "mansalay_church"),
  LG("~5 km", "10m", "National road pa-south, tapos ~1 km papasok sa resort", "Sitio Alupiran, Brgy Don Pedro. Dahan-dahan sa huling 1 km (i-check kung sementado)."),
  S("2:05 PM", "🏖️", "Check-in: LaSersita Casitas & Water Spa Beach Resort (BEACHFRONT)", "<b>O ang Cabalwa resort na mag-confirm</b> (Sky & Shore, MB Hiraya, Teresa, PGD, MegaBuena o Alpuerto; nasa 🛏️ Tulugan tab). Mas malapit sa bayan ang Cabalwa, kaya mas maaga ang dating. LaSersita: 2 Deluxe Double, <b>may aircon, balcony at sea view</b>, may breakfast. Free private parking, 24h desk, may restaurant. Ipasok ang 4 na motor. <b>Tapos na ang ride ngayong araw.</b>", "lasersita"),
  S("2:30 PM", "🌊", "Beach time + pahinga", "Swim, o tulog muna. <b>Mag-nap kung kaya.</b> <b>Optional: Buktot White Beach</b> (Brgy Manaul, ~6 km south): may ~1.7 km na rough road, kaya <b>tricycle na lang</b> at iwan ang big bike sa resort. Entrance ~₱10.", "lasersita"),
  S("5:15 PM", "🌅", "Golden hour sa beach", "Group photo kasama ang mga motor. Ang sunset (~5:35 PM) ay sa likod ng bundok; ang <b>sunrise bukas</b> ang tanaw sa dagat.", "lasersita"),
  S("6:30 PM", "🍛", "Dinner sa resort restaurant", "≤₱250/head. Walang byahe: lakad lang. Briefing para bukas: <b>relax na umaga, check-out at alis 11:00 AM</b>, barko 5:00 PM sa Calapan.", "lasersita"),
  S("8:00 PM", "😴", "Tulog by 8:30 PM", "Charge ang phone at action cam. Walang alarm bukas: sunrise 6:14 AM (optional), breakfast 7:30 AM. 10+ oras na tulog.", "lasersita"),
 ],
 "route": ["batangas_port", "calapan_port", "pinamalayan_church", "mansalay_church", "lasersita"],
 "todo": [
  "Dec 26: nasa bahay by 5:30 PM, tulog by 6:30 PM, gising 2:30 AM, alis ng bahay 3:30 AM (8 oras na tulog + 1h prep).",
  "Mag-reserve ng <b>Starlite 7:00 AM</b> (Batangas → Calapan) para sa 4 na motor: tawag sa Starlite Batangas <b>0956 884 9497</b> o online na 'With Vehicle'.",
  "Full tank sa Caltex Magallanes, Pinamalayan at <b>Mansalay (bago mag-6 PM)</b>. Dala ng Autosweep RFID na may load.",
  "<b>Travel insurance sa GCash (GInsure → Travel), ~₱179, hanggang Dec 24</b> (48h rule). Steps nasa 🆘 SOS tab. I-send sa GC ang policy number.",
  "Dala: OR/CR, lisensya, valid ID (kailangan sa port), at cash ₱3,000+. Cash lang sa ibang kainan at resort.",
  "<b>I-book na ang LaSersita</b> (2 Deluxe Double, sea view, may breakfast). I-message muna: aircon na malamig, parking ng 4 na big bike, at kung OK ang <b>check-out ng 11:00 AM</b> sa Dec 28.",
  "I-download ang offline map ng Mindoro sa OsmAnd/Organic Maps at i-import ang day-1.gpx at day-2.gpx.",
 ],
 "advice": [
  "Holiday rush sa Batangas Port (Coast Guard heightened alert Dec 18–Jan 5). Huwag pumatol sa fixers.",
  "Calapan → Mansalay: maraming bayan at tricycle. Max 60 km/h sa town proper, at huwag mag-overtake sa kurbada.",
  "Maaga tayong darating sa resort: sulitin ang beach, pero <b>walang inuman nang sobra</b>. Magra-ride pa tayo bukas ng 11 AM.",
  "Buddy system: sweeper ang pinaka-experienced, lead ang may GPX.",
 ],
 "ferry": {"title": "⛴️ RoRo schedule: Batangas → Calapan (Linggo, Dec 27)",
  "intro": "Galing sa 2025–2026 schedules (search snippets, nakuha Dec 16, 2026). <b>I-check pa</b> sa operator. ~2h 15m hanggang 3h ang byahe. Terminal fee sa Batangas: ₱90.",
  "lines": [
   {"tag": "✅ MAIN", "name": "Starlite Ferries", "fare": "Motor ₱1,580", "tel": "0956 884 9497", "book": [["Starlite (official site)", "https://starliteferries.com/"], ["Rates (official)", "https://starliteferries.com/schedule-and-rates-2025-calapan-routes/"]],
    "times": "Kada ~2 oras mula 1:00 AM: 5:00 · <b>7:00 AM ← target natin</b> · <b>9:00 AM ← backup</b> · 11:00 AM ... (Pamasahe 2026). Ayon sa isang listahan: '07:00 AM DAILY'.",
    "note": "Ibang presyo sa ibang site (₱1,470 / ₱2,070), kaya i-confirm. ⚠️ May isang aggregator (TripHappy) na nagmarka ng Starlite RoRo na 'Temporarily Unavailable', kaya <b>tawagan muna</b>. Calapan office: 0906 528 5026."},
   {"tag": "🔁 BACKUP 1", "name": "Montenegro Lines", "fare": "Motor ₱1,440", "tel": "0906 402 4869", "book": [["Barkota", "https://www.barkota.com/"]],
    "times": "Kada ~2 oras mula 12 MN: 4:00 · 6:00 · <b>8:00 AM ← backup</b> · ... (Escape Manila 2026). May 2025 list din na may 11:30 AM at 1:30 PM.",
    "note": "Libre raw ang driver. ~2–3h ang byahe. Kung 8:00 AM ang masakyan: dating Calapan ~10:30–11:00 AM, Mansalay ~3:00 PM."},
   {"tag": "🔁 BACKUP 2", "name": "FastCat", "fare": "400cc+: ₱2,770", "tel": "0961 827 6932", "book": [["FastCat rates (official)", "https://fastcat.ph/rates/"]],
    "times": "1:00 AM · <b>7:00 AM</b> · 3:00 PM (schedule simula Aug 25, 2026; may ibang listahan na mas marami ang trips)",
    "note": "Pinakamahal para sa big bike. ~2h ang byahe. Hindi pang-motor ang SuperCat at OceanJet (pasahero lang; suspended pa ang OceanJet)."}
  ],
  "steps_title": "🎟️ Paano mag-book at mag-board kasama ang motor (Batangas Port)",
  "steps": [
   "<b>Bago ang ride: mag-reserve ng slot para sa motor.</b> Ang PPA ORAS ay pang-pasahero lang. Ang sigurado: <b>tumawag sa Starlite Batangas (0956 884 9497)</b> at ipa-reserve ang 4 na motor sa 7:00 AM ng Dec 27. May online booking din ang Starlite na may option na <b>'With Vehicle'</b> (Chelsea Travel), pero 'subject to space availability' pa rin.",
   "<b>Dalhin:</b> original + photocopy ng <b>OR/CR</b>, lisensya, at valid ID. Cash para sa fare at terminal fee.",
   "<b>Dumating nang maaga</b> (holiday rush). Target natin: 5:55 AM para sa 7:00 AM.",
   "<b>Sa vehicle/RoRo gate pumasok</b>, hindi sa passenger terminal. Sundin ang marshal papunta sa <b>RoRo Marshalling Area</b>.",
   "<b>Bayad:</b> terminal fee <b>₱90</b> bawat tao, tapos ang <b>RoRo ticket ng motor</b>. Ipakita ang OR/CR at lisensya.",
   "<b>Pila sa vehicle lane</b> hanggang tawagin. Puwedeng i-check ng Coast Guard o port staff ang papeles.",
   "<b>Pag-akyat sa ramp:</b> 1st gear, dahan-dahan, isa-isa, at sundin ang crew. Madulas ang bakal na ramp, lalo na kapag basa.",
   "<b>Sa car deck:</b> park kung saan ituro. Engine off, naka-gear, side stand. Itatali ng crew ang motor. Lagyan ng tuwalya ang tangke kung may lubid. Kunin ang valuables.",
   "<b>Akyat sa passenger deck.</b> Bawal manatili sa car deck habang naglalayag.",
   "<b>Pagdating sa Calapan:</b> bumaba sa car deck kapag inanunsyo, hintaying kalasin ng crew ang tali, tapos dahan-dahan pababa ng ramp. Bilangin ang riders sa labas ng port."
  ],
  "foot": "⚠️ <b>Huwag sumakay ng lampas 11:00 AM.</b> Dapat paalis tayo ng Calapan by 1:00 PM para nasa Mansalay bago mag-5 PM. Kapag puno lahat hanggang 11 AM: tulog sa Roxas o Calapan, o i-reschedule ang ride."},
 "plan_b": "Kung na-miss ang Starlite 7:00 AM: sakay sa <b>Montenegro 8:00 AM</b> o <b>Starlite 9:00 AM</b> (dating Calapan ~11 AM–12 NN). To-go na lang ang lunch sa Pinamalayan. Dating Mansalay ~3:30–4:00 PM, bago dumilim. <b>Gate: paalis ng Calapan Port by 1:00 PM.</b> Kung lampas, o malakas ang ulan sa east coast: tulog sa <b>Casa Gracia's, Roxas</b> (Catalina Beach, 20 km bago Mansalay) at tuloy bukas. Kung wala talagang barko bago 11 AM, i-reschedule ang ride.",
 "gpx": "day-1.gpx",
 "gmaps": [
  {"label": "🗺️ Day 1: Calapan Port → Pinamalayan → Mansalay → LaSersita (beachfront)", "main": True,
   "url": gdir(ll("calapan_port"), ll("lasersita"), [ll("pinamalayan_church"), ll("mansalay_church")])},
  {"label": "🛣️ Manila leg: Caltex Magallanes → Batangas Port", "url": gdir(MAGALLANES, ll("batangas_port"))},
 ],
 "sos": [
  {"name": "Emergency", "tel": "911", "note": "Pulis, ambulansya, bumbero"},
  {"name": "Starlite Ferries, Batangas", "tel": "0956 884 9497", "note": "Kung late/cancelled ang barko"},
  {"name": "Oriental Mindoro Provincial Hospital, Calapan", "tel": "0950 453 3086", "note": "ER mobile. ER landline (043) 288 3078", "pin": "omph"},
  {"name": "OM Southern District Hospital, Roxas", "tel": "0962 128 1080", "note": "Pinakamalapit na ospital sa tulugan sa Mansalay. Alt: 0936 308 5380", "pin": "omsdh_roxas"},
  {"name": "Oriental Mindoro PDRRMO", "tel": "0948 146 0382", "note": "Baha (Naujan–Victoria), landslide, sarado ang daan"},
 ],
}

day2 = {
 "id": "d2", "tab": "D2", "date": "Lunes, Dec 28",
 "title": "Cabalwa, Mansalay (check-out 11 AM) → Roxas (sea-view lunch) → Kuta Ruins → Pinamalayan → Calapan Port → RoRo → Manila",
 "summary": {"layo": "279 km", "takbo": "5h 05m", "alis": "11:00 AM", "dating": "9:15 PM"},
 "mountain_arrival": "3:55 PM",
 "weather": "Ang <b>east coast</b> (Mansalay → Calapan) ay nakaharap sa amihan, kaya posible ang ulan at hangin. Rain gear sa top box. Sunrise ~6:14 AM sa harap ng resort; sunset ~5:35 PM (nasa barko na tayo, kaya <b>sunset sa dagat</b>). I-check ang FB page ng Starlite kung tuloy ang trips.",
 "alert": {"level": "gold", "title": "⏰ Time gates (Day 2): relax na umaga, pero bantay sa barko",
   "text": "Patag na east coast lang, walang bundok. <b>Check-out 11:00 AM</b>, kaya may buong umaga pa sa beach.<br><b>Gate 1, 12:30 PM:</b> tapos na ang lunch sa Roxas. Kung late, <b>i-skip ang Kuta Ruins</b>.<br><b>Gate 2, 2:30 PM:</b> Paalis na ng Pinamalayan, para nasa <b>Calapan Port bago mag-4:00 PM</b>, habang maliwanag pa.<br><b>Gate 3, 7:00 PM:</b> huling safe na sakay sa Calapan. Kung lampas o suspended: tulog sa Calapan (Destiny's Place, nasa 🏨 Backup)."},
 "rows": [
  S("6:00 AM", "🌅", "Sunrise sa dagat (optional)", "Sunrise ~6:14 AM sa dagat ng Cabalwa. Walang alarm kung gusto pang matulog: <b>walang rush ngayong umaga</b>.", "lasersita"),
  S("7:30 AM", "☕", "Breakfast", "Sa resort (kung kasama sa booking) o sa malapit na carinderia. Kape habang tanaw ang dagat.", "cabalwa"),
  S("8:30 AM", "🏖️", "Beach time / swim", "Huling ligo sa white sand ng Cabalwa. Balik by 10:00.", "cabalwa"),
  S("10:00 AM", "🎒", "Ligo, pack, load ng gamit sa motor", "Rain gear sa top box. I-check ang gulong, chain at ilaw. <b>Tawagan ang Starlite Calapan (0906 528 5026)</b> para i-confirm ang 5:00 PM.", "cabalwa"),
  S("11:00 AM", "🔑", "Check-out sa Cabalwa: alis 11:00 AM", "I-confirm muna sa resort na OK ang 11:00 AM check-out. Group photo sa white sand bago umalis.", "cabalwa"),
  LG("10 km", "15m", "Cabalwa → bayan ng Mansalay (Calapan South Road)", "Madadaanan ang LaSersita sa kanan."),
  S("11:15 AM", "⛽", "Shell Mansalay + Santa Catalina Church", "<b>FULL TANK</b> (huling branded na gas mula San Jose kahapon). Photo sa simbahan. <b>Alis 11:25.</b>", "mansalay_church"),
  LG("18 km", "25m", "National road: Mansalay → Roxas (Catalina Beach)", "Patag. Maraming tricycle at baryo. Max 60 km/h sa town proper."),
  S("11:50 AM", "🍛", "LUNCH (mabilisan): Roxas", "<b>Mabilis na kainan</b>: <b>Jollibee Roxas</b> (Bagumbayan). ≤₱250. <b>Kung gusto ng tanaw ng dagat</b> at may oras: <b>Seaside Resto Grill</b> sa Catalina Beach (sit-down, kaya mag-order agad o tumawag bago dumating). <b>Alis 12:30 PM (Gate 1).</b>", q="Jollibee Bagumbayan Roxas Oriental Mindoro"),
  LG("19 km", "30m", "National road: Roxas → Bongabong (Anilao)"),
  S("1:00 PM", "🏛️", "Kuta Church Ruins / Fuerza de Bongabong (1737)", "Lumang kutang bato, may <b>NHCP historical marker</b> (2013), nasa Sitio Cuta, Brgy Anilao. Photo stop, 15 min lang (busog na tayo mula sa Roxas). <b>Alis 1:15 PM.</b> I-skip kung lampas na sa Gate 1.", "kuta_ruins"),
  LG("54 km", "1h 05m", "National road: Bansud → Gloria → Pinamalayan"),
  S("2:20 PM", "⛽", "Shell Pinamalayan + ☕ coffee break (Gate 2)", "Top-up para sa Calapan + Batangas → Manila (~180 km). <b>☕ Coffee break</b> (1h05 na tuloy-tuloy mula Kuta; 1h25 pa papuntang Calapan): kape, CR, stretching. 10 min. <b>Alis 2:30 PM.</b>", q="Shell Pinamalayan Oriental Mindoro"),
  LG("71 km", "1h 25m", "National road: Socorro → Victoria → Naujan → Calapan", "Sa <b>Socorro</b>, abangan sa kaliwa ang <b>Naujan Lake</b> (pinakamalaking lawa sa Mindoro; may viewpoint sa Socorro ayon sa Philstar Life, i-check pa kung tanaw mula sa highway). ⚠️ <b>Baha hotspot ng 2026:</b> Naujan (Curva, Pinagsabangan) hanggang Victoria (Mabini) at Bucayao. Huwag lumusong sa baha."),
  S("3:55 PM", "⛴️", "Calapan Port: ticket + pila", "Terminal fee ~₱30. Target: <b>Starlite 5:00 PM</b> (motor ₱1,580). Backup: Montenegro 6:00 PM o Starlite 7:00 PM. Tingnan ang ⛴️ RoRo card sa ibaba. <b>Tapos na ang ride sa Mindoro bago dumilim.</b>", "calapan_port"),
  LG("~2h 15m", "2h 15m", "RoRo (Starlite 5:00 PM)", "Oras sa barko; hindi kasama sa takbo. <b>Sunset sa dagat</b> (~5:35 PM). Matulog o kumain sa barko.", ride=False),
  S("7:15 PM", "⛴️", "Batangas Port: baba", "Bilang ng riders, CR, kape. Isuot ang reflective vest. Alis 7:40 PM.", "batangas_port"),
  LG("50 km", "40m", "STAR Tollway pa-norte (gabi na)", "Expressway lang, walang bundok. Max 80 km/h, staggered, reflective vest."),
  S("8:20 PM", "☕", "☕ Coffee break: unang Petron/Shell sa SLEX northbound", "<b>10 min, planado ito</b>: pagod na tayo mula Mindoro + gabi na. Kape, CR, stretching, bilang ng riders. Kung may inaantok pa: <b>15–20 min</b>, walang mamadali. <b>Alis 8:30 PM.</b>", q="Petron SLEX Northbound Santo Tomas Batangas"),
  LG("57 km", "45m", "SLEX pa-Manila (gabi)", "Huling stretch. Staggered, high beam kapag walang kasalubong."),
  S("9:15 PM", "🏁", "Caltex SLEX Magallanes: uwian!", "Salamat sa ride! Mag-chat sa GC kapag nakauwi na. Target: nasa bahay bago mag-12 midnight ✅", q="Caltex SLEX Magallanes Makati"),
 ],
 "route": ["cabalwa", "mansalay_church", "casa_gracias", "kuta_ruins", "pinamalayan_church", "calapan_port", "batangas_port"],
 "todo": [
  "Walang alarm: breakfast 7:30 AM, beach hanggang 10:00, <b>check-out at alis 11:00 AM</b>.",
  "<b>I-confirm sa Cabalwa resort</b> na OK ang check-out ng 11:00 AM.",
  "<b>I-book ang Starlite 5:00 PM</b> Calapan → Batangas para sa 4 na motor: online na 'With Vehicle', o tawag sa Starlite Calapan <b>0906 528 5026</b>.",
  "Full tank sa Mansalay; top-up sa Pinamalayan.",
  "Dala ng <b>reflective vest</b> at malinis na visor: gabi na ang Batangas → Manila.",
 ],
 "advice": [
  "Huwag ma-late sa pag-alis: ang 11:00 AM check-out ang pinakamalaking gate. Kapag 11:30 na, i-skip ang Kuta.",
  "Nasa Calapan Port tayo ~3:45 PM: <b>walang riding sa Mindoro pagdilim</b>. Ang gabi ay sa expressway lang (STAR/SLEX).",
  "Pagod pa mula Day 1 at may beach pa sa umaga: 10 min break kada 1.5 oras. Kumain at matulog sa barko.",
 ],
 "ferry": {"title": "⛴️ RoRo schedule: Calapan → Batangas (Lunes, Dec 28)",
  "intro": "Galing sa 2025–2026 schedules (nakuha Dec 9 at Dec 16, 2026). <b>I-check pa</b>. ~2h 15m ang byahe. Terminal fee sa Calapan: ~₱30. Dating natin sa port: <b>~3:45 PM</b>.",
  "lines": [
   {"tag": "✅ MAIN", "name": "Starlite Ferries", "fare": "Motor ₱1,580", "tel": "0906 528 5026", "book": [["Starlite (official site)", "https://starliteferries.com/"], ["Rates (official)", "https://starliteferries.com/schedule-and-rates-2025-calapan-routes/"]],
    "times": "Odd hours: ... 1:00 PM · 3:00 PM · <b>5:00 PM ← target natin</b> · <b>7:00 PM ← huling safe</b> · 9:00 PM",
    "note": "May cancelled trips sa Dec 24, 25 at 31 lang; walang nakitang cancellation sa Dec 28. I-check kung kasama ang rider sa fare. Kung 5:00 PM: Batangas ~7:15 PM, Magallanes ~8:55 PM."},
   {"tag": "🔁 BACKUP 1", "name": "Montenegro Lines", "fare": "Motor ₱1,440", "tel": "(043) 288 4346", "book": [["Barkota", "https://www.barkota.com/"]],
    "times": "... 2:30 PM · <b>4:00 PM</b> (kung aabot) · <b>6:00 PM ← backup</b> · 8:00 PM ...",
    "note": "Libre raw ang driver. Galing sa Escape Manila 2026 list. Kung 6:00 PM: Magallanes ~10 PM."},
   {"tag": "🔁 BACKUP 2", "name": "FastCat", "fare": "400cc+: ₱2,770", "tel": "0951 870 2885", "book": [["FastCat rates (official)", "https://fastcat.ph/rates/"]],
    "times": "4:00 AM · 12:00 NN · 9:00 PM (simula Aug 25, 2026)",
    "note": "Wala sa oras natin (9:00 PM ay masyadong late), kaya pang-kinabukasan lang kung na-stuck."}
  ],
  "steps_title": "🎟️ Paano mag-book at mag-board pauwi (Calapan Port)",
  "steps": [
   "<b>Bago ang ride:</b> Starlite online booking na <b>'With Vehicle'</b> (Chelsea Travel). I-book ang <b>5:00 PM ng Dec 28</b> para sa 4 na motor. O tumawag sa Starlite Calapan (0906 528 5026).",
   "<b>Sa check-out (11 AM) at sa lunch sa Pinamalayan:</b> tawagan ulit ang Starlite Calapan para i-confirm ang slot at kung on time. Backup: Montenegro Calapan ((043) 288 4346) para sa 6:00 PM.",
   "<b>Sa Calapan Port:</b> vehicle/RoRo lane. Terminal fee ~₱30 at RoRo ticket ng motor. Ipakita ang OR/CR, lisensya at ID.",
   "<b>Pila, ramp, park, passenger deck:</b> parehong steps gaya ng sa Batangas (Day 1 tab).",
   "<b>Pagdating sa Batangas:</b> dahan-dahan pababa ng ramp, reflective vest ON, bilangin ang riders bago mag-STAR."
  ],
  "outlets_title": "📍 Saan bibili ng ticket (Day 2, Calapan) · naka-pin sa Google Maps",
  "outlets_intro": "Sa <b>port counter sa Calapan</b> binabayaran ang motor. Pagdating 3:55 PM, diretso sa Starlite counter. Opisyal na counter o opisyal na site lang ang bayaran.",
  "outlets": [
   {"name": "Starlite Ferries: Calapan Port (MAIN, 5:00 PM)", "note": "Calapan Terminal, San Antonio Port Area, Calapan City.", "tel": "0906 528 5026", "map": gm("Starlite Ferries Calapan Port San Antonio Calapan City"), "links": [["Starlite official site", "https://starliteferries.com/"]]},
   {"name": "Montenegro Lines: Calapan Port office (backup 6:00 PM)", "note": "Port Area, San Antonio, Calapan City. Landline galing sa directory (i-check pa).", "tel": "(043) 288 4346", "map": gm("Montenegro Shipping Lines Calapan Port San Antonio Calapan City")},
   {"name": "FastCat: Calapan Port (backup)", "note": "Nasa parehong port. Tingnan ang fares sa official site.", "tel": "0951 870 2885", "map": gm("FastCat Calapan Port"), "links": [["FastCat rates (official)", "https://fastcat.ph/rates/"]]},
  ],
  "foot": "⏰ <b>Huling safe na sakay: Starlite 7:00 PM</b> (Magallanes ~11 PM). Kapag lampas na o suspended: <b>tulog sa Calapan</b> (Destiny's Place, 24h desk; nasa 🏨 Backup tab) at sakay sa unang trip kinabukasan."},
 "plan_b": "<b>Late sa check-out (lampas 11:30 AM):</b> i-skip ang Kuta Ruins at to-go na lang ang lunch; aabot pa rin sa 5:00 PM. <b>Puno ang 5:00 PM:</b> Montenegro 6:00 PM o Starlite 7:00 PM (uwi ~10–11 PM, expressway lang). <b>Umuulan nang malakas o may baha sa Naujan–Victoria:</b> dahan-dahan; may oras tayo hanggang 7:00 PM. <b>Suspended ang byahe o lampas na sa 7:00 PM:</b> tulog sa <b>Destiny's Place, Calapan</b> (₱700/head) at sakay sa unang trip kinabukasan.",
 "gpx": "day-2.gpx",
 "gmaps": [
  {"label": "🗺️ Day 2: Cabalwa white sand → Mansalay → Kuta Ruins → Pinamalayan → Calapan Port", "main": True,
   "url": gdir(ll("cabalwa"), ll("calapan_port"), [ll("mansalay_church"), ll("kuta_ruins"), ll("pinamalayan_church")])},
  {"label": "🛣️ Manila leg: Batangas Port → Caltex Magallanes", "url": gdir(ll("batangas_port"), MAGALLANES)},
 ],
 "sos": [
  {"name": "Emergency", "tel": "911", "note": "Pulis, ambulansya, bumbero"},
  {"name": "OM Southern District Hospital, Roxas", "tel": "0962 128 1080", "note": "Pinakamalapit mula Cabalwa hanggang Bongabong. Alt: 0936 308 5380", "pin": "omsdh_roxas"},
  {"name": "Oriental Mindoro Provincial Hospital, Calapan", "tel": "0950 453 3086", "note": "ER mobile. ER landline (043) 288 3078", "pin": "omph"},
  {"name": "Oriental Mindoro PDRRMO", "tel": "0948 146 0382", "note": "Baha (Naujan–Victoria), sarado ang daan"},
  {"name": "Starlite Ferries, Calapan", "tel": "0906 528 5026", "note": "Kung late/cancelled ang 5:00 PM"},
  {"name": "Montenegro Lines, Calapan", "tel": "(043) 288 4346", "note": "Backup na barko (6:00 PM)"},
 ],
}


# ================= OPTION A: Abra de Ilog → west coast → zigzag → Mansalay; Day 2 east coast → Calapan =================
day1a = {
 "id": "d1a", "tab": "D1 · A", "date": "Linggo, Dec 27",
 "title": "Option A: Manila → Batangas → RoRo 3 AM → Abra de Ilog → Mamburao → Sablayan → San Jose → Bulalacao → Mansalay (beachfront)",
 "summary": {"layo": "406 km", "takbo": "8h 20m", "alis": "12:15 AM", "dating": "2:25 PM"},
 "mountain_arrival": "2:25 PM",
 "weather": "Amihan season. Ang <b>west coast</b> (Abra → San Jose) ay nasa likod ng bundok kaya kadalasang mas tuyo, pero mahangin at maalon sa dagat. I-check ang PAGASA simula <b>Dec 22</b> at ang FB page ng Montenegro/Coast Guard sa hapon ng <b>Dec 26</b> (bago matulog). Sunrise ~6:14 AM, sunset ~5:35 PM.",
 "alert": {"level": "red", "title": "⏰ Time gates (Option A, Day 1)",
   "text": "<b>Bakit 3:00 AM ang barko?</b> Kapag 7:30 AM ang sinakyan, dating Abra 10:00 AM at aabutin tayo ng <b>dilim sa zigzag ng Bulalacao (~6:00 PM)</b>. Bawal iyon.<br><b>Gate 1, RoRo 3:00 AM:</b> Montenegro 3:00 AM Batangas → Abra. Kapag naiwan: <b>lumipat sa Option B</b> (Starlite 7:00 AM papuntang Calapan, parehong port).<br><b>Gate 2, 12:00 NN:</b> Dapat <b>paalis na ng San Jose</b> papasok sa bundok. Kung lampas 12:30 PM: <b>huwag nang pumasok sa bundok</b>, tulog sa San Jose.<br><b>Gate 3, 5:00 PM:</b> Nasa resort na sa Mansalay. Walang ride pagkatapos dumilim."},
 "rows": [
  S("12:00 AM", "⛽", "Caltex SLEX Magallanes (meetup, hatinggabi)", "Full tank lahat. Kape. Briefing 12:10, alis 12:15 AM. <b>Dapat 8 oras ang tulog sa hapon ng Dec 26</b> (3:15 PM–11:15 PM).", q="Caltex SLEX Magallanes Makati"),
  LG("107 km", "1h 25m", "SLEX → STAR (expressway, gabi)", "400cc+ lang. Max 80 km/h, staggered, naka-low beam. Autosweep RFID kailangan."),
  S("1:40 AM", "⛴️", "Batangas Port: Montenegro 3:00 AM papuntang Abra de Ilog", "Motor ₱1,404 (kasama raw ang rider; i-check pa). <b>Terminal fee ₱90.</b> Tingnan ang ⛴️ RoRo card sa ibaba para sa booking at boarding steps.", "batangas_port"),
  LG("~2.5h", "2h 30m", "RoRo (Montenegro 3:00 AM, i-check pa)", "<b>Matulog sa barko</b> (2 oras). Byahe sa dagat, hindi kasama sa takbo.", ride=False),
  S("5:30 AM", "🏝️", "Abra de Ilog Port: kape muna, hintayin ang liwanag", "Madilim pa. Kape, CR, bilang ng riders. <b>Alis 5:50 AM</b> (unang liwanag; sunrise 6:14). Dito nagsisimula ang Google Maps route ng Option A.", "abra_port"),
  LG("31 km", "40m", "National road, Abra → Mamburao (madaling-araw)", "Dahan-dahan: may aso, kalabaw at tricycle sa madaling-araw. Low beam, max 50 km/h."),
  S("6:30 AM", "⛽", "Mamburao: Petron + almusal", "<b>FULL TANK</b> (Petron, National Road, Poblacion; i-check kung bukas nang ganito kaaga). Almusal: baon o carinderia (≤₱150). Hanggang 7:00. ⚠️ 172 km pa ang San Jose; kung sarado ang Petron, top-up sa Petron Calintaan.", "mamburao_townhall"),
  LG("87 km", "1h 45m", "National road, dadaan sa Santa Cruz", "Coastal at rolling na daan. Dagat sa kanan. ⚠️ May bahagi ng kalsada sa Sablayan na nai-report na hindi madaanan noong Jul 2026 (bagyong Inday). I-check pa."),
  S("8:45 AM", "🗼", "Parola Park (Presing Park), Sablayan", "Spanish-era watchtower at kanyon sa tabi ng dagat. Entrance ~₱10. Group photo, CR, tubig. 15 min.", "parola_park"),
  LG("85 km", "1h 45m", "National road: Sablayan → Calintaan → Rizal → San Jose", "Patag/rolling. Top-up sa Petron Calintaan kung kailangan."),
  S("10:45 AM", "⛽", "Shell San Jose + early lunch (Gate 2)", "<b>FULL TANK</b> (24h ang Shell): ~100 km ang San Jose → Mansalay na <b>walang branded na gasolinahan</b>. Early lunch (Jollibee o Seasons Cafe, ≤₱250). <b>Alis 11:30 AM</b>; pinakahuli 12:00 NN.", q="Shell San Jose Occidental Mindoro A. Quezon St"),
  LG("70 km", "2h", "Bundok/zigzag: San Jose → Magsaysay → Bulalacao", "Pinaka-teknikal na parte. 25–35 km/h, walang overtake sa blind curve. ⚠️ <b>Hindi verified na sementado lahat</b> (DPWH repairs 2025, rider report ng lubak at dirt Mar 2025). Pagod na tayo dito, kaya <b>10 min break sa Magsaysay</b>. Mahina ang signal: i-text ang GC bago pumasok."),
  S("1:30 PM", "🏝️", "Bulalacao Pier + bay view", "Tanaw ang mga isla. Tubig, 10 min. Text sa GC: nakalabas na sa bundok.", "bulalacao_pier"),
  LG("26 km", "45m", "Zigzag: Bulalacao → Mansalay", "Mangyan area. Bantay sa rockfall at madulas na daan pagkatapos ng ulan. Nasa kanan ang resort bago ang bayan."),
  S("2:25 PM", "🏖️", "Check-in: LaSersita Casitas & Water Spa Beach Resort (BEACHFRONT)", "2 Deluxe Double, <b>may aircon, balcony at sea view</b>, may breakfast. Free private parking. Ipasok ang 4 na motor. <b>Tapos na ang ride.</b>", "lasersita"),
  S("2:45 PM", "😴", "TULOG MUNA (2–3 oras)", "Gising tayo mula 11:15 PM. <b>Nap bago mag-beach.</b> Optional pagkagising: Buktot White Beach via tricycle.", "lasersita"),
  S("5:15 PM", "🌅", "Golden hour sa beach", "Group photo kasama ang mga motor. Sunrise bukas ang tanaw sa dagat.", "lasersita"),
  S("6:30 PM", "🍛", "Dinner sa resort restaurant", "≤₱250/head. Lakad lang. Briefing: <b>alis 7:00 AM</b> bukas, east coast na lang (walang bundok).", "lasersita"),
  S("8:00 PM", "😴", "Tulog by 8:30 PM", "Gising 6:00 AM (9+ oras na tulog). Kailangan ito pagkatapos ng hatinggabing alis.", "lasersita"),
 ],
 "route": ["batangas_port", "abra_port", "mamburao_townhall", "parola_park", "bulalacao_pier", "lasersita"],
 "todo": [
  "<b>Dec 26: nasa bahay by 1:15 PM, tulog 3:15 PM, gising 11:15 PM</b>, alis ng bahay 11:40 PM (8 oras na tulog + prep). Patayin ang phone notifications.",
  "Mag-reserve ng <b>Montenegro 3:00 AM</b> (Batangas → Abra) para sa 4 na motor: 0906 402 4869. I-confirm sa hapon ng Dec 26 kung tuloy ang trip.",
  "Full tank sa Caltex, Mamburao at San Jose. Dala ng Autosweep RFID na may load.",
  "Dala: OR/CR, lisensya, valid ID, cash ₱3,000+, baon na almusal at tubig.",
  "<b>I-book ang LaSersita</b> (pareho sa Option B). Sabihin: check-in ~2:30 PM.",
  "I-download ang offline map at i-import ang GPX ng Option A.",
 ],
 "advice": [
  "<b>Pinakamahirap na araw</b> sa dalawang option: hatinggabing alis + 8h 20m takbo + bundok sa hapon. Kapag may inaantok sa San Jose, <b>huwag nang pumasok sa bundok</b>: tulog sa San Jose.",
  "Huwag pilitin ang 3 AM kung kulang ang tulog. Mas ligtas ang Option B.",
  "Buddy system: sweeper ang pinaka-experienced, lead ang may GPX.",
 ],
 "ferry": {"title": "⛴️ RoRo schedule: Batangas → Abra de Ilog (Linggo, Dec 27) · Option A",
  "intro": "Galing sa 2026 schedules (nakuha Dec 9 at Dec 16, 2026). <b>I-check pa</b> sa operator. ~2.5h ang byahe. Terminal fee sa Batangas: ₱90.",
  "lines": [
   {"tag": "✅ MAIN", "name": "Montenegro Lines", "fare": "Motor ₱1,404", "tel": "0906 402 4869", "book": [["ORAS / online reservation (info)", "https://pamasahe.com/posts/montenegro-shipping-lines-implements-mandatory-online-reservation-at-batangas-and-lucena-ports"], ["Barkota", "https://www.barkota.com/"]],
    "times": "<b>3:00 AM ← target natin</b> · 7:30 AM (huli na para sa Option A) · 11:30 AM · 4:00 PM · 8:00 PM · 11:30 PM",
    "note": "Kasama raw ang rider sa motor fare. Nov 6, 2026 advisory: normal ang 6 na trips. <b>Kapag 7:30 AM lang ang may slot: lumipat sa Option B.</b>"},
   {"tag": "🔁 BACKUP", "name": "Island Water", "fare": "Motor ₱1,550", "tel": "0956 513 7324", "book": [["Schedule (Pamasahe)", "https://pamasahe.com/routes/batangas-abra-de-ilog-island-water-schedule-fares"]],
    "times": "<b>12:30 AM</b> · 4:30 PM (ang 9:00 AM ay weekdays lang)",
    "note": "Kung 12:30 AM: alis Magallanes 10:45 PM, dating Abra ~3:00 AM, kaya maghihintay sa port hanggang magliwanag. Madalas ma-cancel, kaya tawagan muna."},
   {"tag": "🔁 BACKUP", "name": "Starhorse Shipping", "fare": "Motor ₱1,728",
    "times": "1:00 AM lang",
    "note": "Bumalik ang byahe noong Jul 10, 2026. ~3h. I-check pa."}
  ],
  "steps_title": "🎟️ Paano mag-book at mag-board (Batangas Port, hatinggabi)",
  "steps": [
   "<b>Bago ang ride:</b> tumawag sa <b>Montenegro Batangas (0906 402 4869)</b> at ipa-reserve ang 4 na motor sa <b>3:00 AM ng Dec 27</b>. Ang PPA ORAS ay pang-pasahero lang.",
   "<b>Dalhin:</b> original + photocopy ng <b>OR/CR</b>, lisensya, valid ID, at cash.",
   "<b>Dumating 1:40 AM</b> (mahigit 1 oras bago umalis). Sa <b>vehicle/RoRo gate</b> pumasok at sundin ang marshal.",
   "<b>Bayad:</b> terminal fee <b>₱90</b> bawat tao, tapos ang RoRo ticket ng motor. Ipakita ang OR/CR.",
   "<b>Ramp:</b> 1st gear, dahan-dahan, isa-isa. <b>Car deck:</b> engine off, naka-gear, itatali ng crew.",
   "<b>Akyat sa passenger deck at MATULOG.</b> Mag-alarm ng 5:15 AM.",
   "<b>Sa Abra:</b> hintaying kalasin ang tali, dahan-dahan pababa ng ramp, bilangin ang riders, kape muna habang madilim pa."
  ],
  "foot": "⚠️ <b>Kapag naiwan ang 3:00 AM o cancelled:</b> huwag nang mag-Option A. Lumipat sa <b>Option B</b> (Starlite 7:00 AM papuntang Calapan, parehong Batangas Port)."},
 "plan_b": "<b>Naiwan ang 3:00 AM:</b> lumipat sa <b>Option B</b> (D1 · B tab): Starlite 7:00 AM papuntang Calapan, pareho pa rin ang tulugan. <b>Late sa San Jose (lampas 12:30 PM) o malakas ang ulan:</b> huwag pumasok sa bundok. Tulog sa San Jose (hal. Prince Transient House o G&B Transient House, i-check sa Booking) at tumawid sa umaga ng Dec 28. <b>Inaantok ang isang rider:</b> tumigil, 20 min power nap, kape. Walang iwanan.",
 "gpx": "day-1-option-a.gpx",
 "gmaps": [
  {"label": "🗺️ Option A Day 1: Abra de Ilog Port → Mamburao → Parola Sablayan → Bulalacao → LaSersita Mansalay", "main": True,
   "url": gdir(ll("abra_port"), ll("lasersita"), [ll("mamburao_townhall"), ll("parola_park"), ll("bulalacao_pier")])},
  {"label": "🛣️ Manila leg: Caltex Magallanes → Batangas Port", "url": gdir(MAGALLANES, ll("batangas_port"))},
 ],
 "sos": [
  {"name": "Emergency", "tel": "911", "note": "Pulis, ambulansya, bumbero"},
  {"name": "Montenegro Lines, Batangas", "tel": "0906 402 4869", "note": "Kung late/cancelled ang 3:00 AM"},
  {"name": "Occ. Mindoro Provincial Hospital, Mamburao", "tel": "0998 266 6108", "note": "Hotline mula sa FB page ng ospital (i-check pa)", "q": "Occidental Mindoro Provincial Hospital Mamburao"},
  {"name": "San Sebastian District Hospital, Sablayan", "tel": "0950 039 4645", "note": "Galing sa provincial hotline list", "q": "San Sebastian District Hospital Sablayan"},
  {"name": "San Jose District Hospital", "tel": "0939 920 7693", "note": "Bago pumasok sa bundok ng Magsaysay", "q": "San Jose District Hospital Occidental Mindoro"},
  {"name": "OM Southern District Hospital, Roxas", "tel": "0962 128 1080", "note": "Pinakamalapit mula Bulalacao hanggang Mansalay. Alt: 0936 308 5380", "pin": "omsdh_roxas"},
 ],
}

day2a = {
 "id": "d2a", "tab": "D2 · A", "date": "Lunes, Dec 28",
 "title": "Option A: Mansalay → Roxas → Bongabong (Kuta Ruins) → Pinamalayan → Calapan → RoRo → Manila",
 "summary": {"layo": "261 km", "takbo": "4h 45m", "alis": "7:00 AM", "dating": "4:55 PM"},
 "mountain_arrival": "7:10 AM",
 "weather": "Ang <b>east coast</b> (Mansalay → Calapan) ay nakaharap sa amihan, kaya posible ang ulan at hangin. Rain gear sa top box. I-check ang Starlite FB page kung tuloy ang trips.",
 "alert": {"level": "gold", "title": "⏰ Time gates (Option A, Day 2): chill na araw",
   "text": "Patag na east coast lang, walang bundok. <b>Alis 7:00 AM</b> pagkatapos ng breakfast at sunrise.<br><b>Gate 1, 12:00 NN:</b> Nasa <b>Calapan Port</b>. Sakay sa unang barkong may slot (Starlite 1:00 PM / Montenegro 12 NN o 2:00 PM).<br><b>Gate 2, 7:00 PM:</b> huling safe na sakay. Kung lampas: tulog sa Calapan (Destiny's Place, nasa 🏨 Backup)."},
 "rows": [
  S("6:00 AM", "☕", "Gising + sunrise sa dagat + breakfast", "Sunrise ~6:14 AM sa harap ng resort. Breakfast kasama sa LaSersita. Check-out. <b>Alis 7:00 AM.</b>", "lasersita"),
  LG("~5 km", "10m", "Resort → bayan ng Mansalay"),
  S("7:10 AM", "⛽", "Shell Mansalay + Santa Catalina Church", "FULL TANK (bukas 6 AM). Photo sa simbahan. 15 min.", "mansalay_church"),
  LG("~31 km", "40m", "National road: Mansalay → Roxas → Bongabong", "Patag. Maraming tricycle at baryo."),
  S("8:05 AM", "🏛️", "Kuta Church Ruins / Fuerza de Bongabong (1737)", "Lumang kutang bato sa tabi ng daan. Photo stop at kasaysayan. 30 min.", "kuta_ruins"),
  LG("~46 km", "1h", "National road: Bansud → Gloria → Pinamalayan"),
  S("9:35 AM", "⛽", "Shell Pinamalayan", "FULL TANK para sa Calapan + Batangas → Manila (~180 km). 10 min.", q="Shell Pinamalayan Oriental Mindoro"),
  LG("2 km", "5m", "Town road"),
  S("9:50 AM", "🍛", "Brunch: Nanay Goya's Garden Restaurant, Pinamalayan", "≤₱250. ⚠️ <b>Posibleng sarado tuwing Lunes</b>, kaya tawagan muna: 0999 152 5037. Backup: Jollibee Pinamalayan. <b>Tawagan ang Starlite Calapan (0906 528 5026)</b> para sa slot. Hanggang 10:30.", q="Nanay Goya's Garden Restaurant Pinamalayan"),
  LG("70 km", "1h 25m", "National road: Socorro → Victoria → Naujan → Calapan", "⚠️ <b>Baha hotspot ng 2026:</b> Naujan (Curva, Pinagsabangan) hanggang Victoria (Mabini) at Bucayao. Huwag lumusong sa baha."),
  S("11:55 AM", "⛴️", "Calapan Port: ticket + pila (Gate 1)", "Terminal fee ~₱30. Sakay sa <b>unang may slot</b>: Starlite 1:00 PM (motor ₱1,580) o Montenegro 12 NN / 2:00 PM (₱1,440). Tingnan ang ⛴️ RoRo card sa ibaba.", "calapan_port"),
  LG("~2h 15m", "2h 15m", "RoRo (Starlite 1:00 PM)", "Oras sa barko; hindi kasama sa takbo.", ride=False),
  S("3:15 PM", "⛴️", "Batangas Port: baba", "Bilang ng riders, CR, kape. 15 min.", "batangas_port"),
  LG("107 km", "1h 25m", "STAR → SLEX (expressway)", "Maliwanag pa. Max 80 km/h, staggered."),
  S("4:55 PM", "🏁", "Caltex SLEX Magallanes: uwian!", "Salamat sa ride! Uwi bago dumilim. Mag-chat sa GC kapag nakauwi na ✅", q="Caltex SLEX Magallanes Makati"),
 ],
 "route": ["lasersita", "mansalay_church", "kuta_ruins", "pinamalayan_church", "calapan_port", "batangas_port"],
 "todo": [
  "Gising 6:00 AM, alis 7:00 AM. Naka-pack na ang gamit mula kagabi.",
  "Full tank sa Mansalay at Pinamalayan.",
  "I-book online ang Starlite Calapan → Batangas 1:00 PM ('With Vehicle'), o tumawag sa 0906 528 5026.",
 ],
 "advice": [
  "Pinakamaluwag na araw: kung maaga tayo sa Calapan, sumakay na sa mas maagang barko.",
  "Pagod pa mula Day 1: 10 min break kada 1.5 oras.",
 ],
 "ferry": {"title": "⛴️ RoRo schedule: Calapan → Batangas (Lunes, Dec 28) · Option A",
  "intro": "Galing sa 2025–2026 schedules (nakuha Dec 9 at Dec 16, 2026). <b>I-check pa</b>. ~2h 15m ang byahe. Terminal fee sa Calapan: ~₱30. Dating natin sa port: <b>~11:55 AM</b>.",
  "lines": [
   {"tag": "✅ MAIN", "name": "Starlite Ferries", "fare": "Motor ₱1,580", "tel": "0906 528 5026", "book": [["Starlite (official site)", "https://starliteferries.com/"], ["Rates (official)", "https://starliteferries.com/schedule-and-rates-2025-calapan-routes/"]],
    "times": "Odd hours: ... 11:00 AM · <b>1:00 PM ← target natin</b> · 3:00 PM · 5:00 PM · 7:00 PM · 9:00 PM",
    "note": "May cancelled trips sa Dec 24, 25 at 31 lang; walang nakitang cancellation sa Dec 28. I-check kung kasama ang rider sa fare."},
   {"tag": "🔁 BACKUP 1", "name": "Montenegro Lines", "fare": "Motor ₱1,440", "tel": "(043) 288 4346", "book": [["Barkota", "https://www.barkota.com/"]],
    "times": "<b>12 NN</b> · <b>2:00 PM</b> · 2:30 PM · 4:00 PM · 6:00 PM · 8:00 PM ...",
    "note": "Libre raw ang driver. Galing sa Escape Manila 2026 list."},
   {"tag": "🔁 BACKUP 2", "name": "FastCat", "fare": "400cc+: ₱2,770", "tel": "0951 870 2885", "book": [["FastCat rates (official)", "https://fastcat.ph/rates/"]],
    "times": "4:00 AM · <b>12:00 NN</b> · 9:00 PM (simula Aug 25, 2026)",
    "note": "Pinakamahal para sa big bike."}
  ],
  "steps_title": "🎟️ Paano mag-book at mag-board pauwi (Calapan Port)",
  "steps": [
   "<b>Online:</b> Starlite online booking na <b>'With Vehicle'</b> (Chelsea Travel). I-book ang 1:00 PM ng Dec 28 para sa 4 na motor.",
   "<b>Sa brunch sa Pinamalayan:</b> tawagan ang Starlite Calapan (0906 528 5026) at Montenegro Calapan ((043) 288 4346) para sa slot.",
   "<b>Sa Calapan Port:</b> vehicle/RoRo lane. Terminal fee ~₱30 at RoRo ticket ng motor. Ipakita ang OR/CR, lisensya at ID.",
   "<b>Pila, ramp, park, passenger deck:</b> parehong steps gaya ng sa Batangas.",
   "<b>Pagdating sa Batangas:</b> dahan-dahan pababa ng ramp, bilangin ang riders bago mag-STAR."
  ],
  "foot": "⏰ <b>Huling safe na sakay: 7:00 PM.</b> Kapag lampas na o suspended: tulog sa Calapan (Destiny's Place, 24h desk; nasa 🏨 Backup tab) at sakay sa unang trip kinabukasan."},
 "plan_b": "Kung puno ang 1:00 PM: Montenegro 2:00 PM o Starlite 3:00 PM (uwi ~7 PM). Kung umuulan nang malakas: dahan-dahan, may oras tayo hanggang 7:00 PM. Kung suspended ang byahe: tulog sa Calapan (Destiny's Place) at sakay kinabukasan.",
 "gpx": "day-2-option-a.gpx",
 "gmaps": [
  {"label": "🗺️ Option A Day 2: LaSersita Mansalay → Kuta Ruins → Pinamalayan → Calapan Port", "main": True,
   "url": gdir(ll("lasersita"), ll("calapan_port"), [ll("mansalay_church"), ll("kuta_ruins"), ll("pinamalayan_church")])},
  {"label": "🛣️ Manila leg: Batangas Port → Caltex Magallanes", "url": gdir(ll("batangas_port"), MAGALLANES)},
 ],
 "sos": [
  {"name": "Emergency", "tel": "911", "note": "Pulis, ambulansya, bumbero"},
  {"name": "OM Southern District Hospital, Roxas", "tel": "0962 128 1080", "note": "Pinakamalapit mula Mansalay hanggang Bongabong", "pin": "omsdh_roxas"},
  {"name": "Oriental Mindoro Provincial Hospital, Calapan", "tel": "0950 453 3086", "note": "ER mobile. ER landline (043) 288 3078", "pin": "omph"},
  {"name": "Oriental Mindoro PDRRMO", "tel": "0948 146 0382", "note": "Baha (Naujan–Victoria), sarado ang daan"},
  {"name": "Starlite Ferries, Calapan", "tel": "0906 528 5026", "note": "Schedule at suspension ng byahe"},
 ],
}

strip_a = [
 ["⛽", "Caltex Magallanes", "12:00 AM", "107 km · SLEX/STAR"],
 ["⛴️", "Batangas Port", "1:40 AM", "RoRo ~2.5h (Montenegro 3:00 AM)"],
 ["🏝️", "Abra de Ilog", "5:30 AM", "31 km"],
 ["⛽", "Mamburao: Petron + almusal", "6:30 AM", "87 km · Santa Cruz"],
 ["🗼", "Sablayan: Parola", "8:45 AM", "85 km · Calintaan · Rizal"],
 ["⛽", "San Jose: Shell + early lunch", "10:45 AM", "70 km zigzag · Magsaysay"],
 ["🏝️", "Bulalacao", "1:30 PM", "26 km zigzag"],
 ["🏖️", "Mansalay: tulog sa BEACHFRONT (LaSersita, aircon)", "2:25 PM", "Day 2 · alis 7:00 AM · east coast"],
 ["🏛️", "Bongabong: Kuta Ruins", "8:05 AM", "46 km · Gloria"],
 ["🍛", "Pinamalayan: Shell + brunch", "9:35 AM", "70 km · Victoria · Naujan"],
 ["⛴️", "Calapan Port", "11:55 AM", "RoRo ~2h 15m (Starlite 1:00 PM)"],
 ["🏁", "Batangas → Magallanes", "4:55 PM", ""],
]


def H(name, price, per, rating, room, parking, phone, why, book=None, p=None, tags=(), reviews=(), links=(), q=None):
    return {"name": name, "price": price, "per_head": per, "rating": rating, "room": room, "parking": parking,
            "phone": phone, "why": why, "book": book, "pin": p, "tags": [list(t) for t in tags],
            "reviews": list(reviews), "links": [list(l) for l in links], "q": q}

BK = "https://www.booking.com/hotel/ph/{}.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=4&no_rooms=1"
MSG = "via Booking.com messages (i-check pa)"
def BK2(slug, rooms=1):
    return f"https://www.booking.com/hotel/ph/{slug}.html?checkin=2026-12-28&checkout=2026-12-29&group_adults=4&no_rooms={rooms}"
def GS(s):  # Google search (para sa Agoda: walang nakitang eksaktong listing URL)
    return "https://www.google.com/search?q=" + urllib.parse.quote(s)
AIRBNB_M = "https://www.airbnb.com/mansalay-philippines/stays"
TOUR = "https://www.travelorientalmindoro.ph/place/"
def TEL(n):
    return ["📞 " + n, "tel:" + "".join(c for c in n if c.isdigit() or c == "+")]

hotels = {
 "intro": "<b>FINAL NA DESTINATION NG DAY 1: CABALWA (Sitio Bingig), ang white sand area ng Mansalay</b>, ~10 km south ng bayan, sa daan mula Bulalacao (Sky & Shore, Teresa by the Sea, MB Hiraya, PGD, MegaBuena at Alpuerto). <b>Na-check noong Dec 16, 2026:</b> <b>walang bakante sa Booking.com</b> ang mga resort sa Cabalwa para sa Dec 27. Nakalista ang Sky & Shore at Teresa by the Sea, pero 'no availability'; hindi lumabas ang iba. Kaya <b>sa Facebook Messenger o tawag</b> ang booking nila. Ang reviews ay galing sa Facebook, Booking, Agoda, TripAdvisor at Google (search results, Dec 16), kaya i-message muna bago magbayad.",
 "nights": [{
  "label": "Gabi 1 · Dec 27 · Mansalay",
  "groups": [
   {"title": "🏝️ Cabalwa white sand: i-message silang lahat", "border": "var(--gold)",
    "intro": STRIP_SVG + "Magkakatabi ang mga ito sa <b>Sitio Bingig / Sitio Culasi, Brgy Cabalwa</b>, sa beach road ~1 km mula sa highway (Calapan South Road). <b>Hindi pa verified ang aircon</b> sa karamihan, kaya itanong. I-copy ang message sa ibaba at ipadala sa lahat nang sabay, tapos piliin ang unang mag-confirm ng <b>aircon + parking ng 4 na big bike + check-out 11 AM</b>.",
    "btns": [["📍 Buksan ang white sand strip (satellite)", "https://www.google.com/maps/@12.46348,121.42146,17z/data=!3m1!1e3"], ["🗺️ Tingnan ang Cabalwa resorts sa Google Maps", gm("beach resort Cabalwa Mansalay Oriental Mindoro")]],
    "list": [
     H("Sky & Shore Beach Resort (dating Aron Beach Resort)", "I-check (message sa FB). May '2D1N ₱2,500/pax' package sa isang unofficial na website", "I-check",
       "Facebook 98% recommend (28 reviews) · Agoda 9.2 (2) · Booking 9.0 (1)",
       "<b>Aircon rooms</b> ayon sa isang unofficial na website ng resort (hindi pa confirmed sa FB). May beachfront cottages din.", "Free parking (Agoda)", "0927 117 7156 · Messenger",
       "<b>'White Sand Beach'</b> mismo ang tawag ng FB page nila. Pinakamaraming magandang review sa Cabalwa. <b>Booking.com: nakalista, pero walang bakante sa Dec 27</b> (Dec 16 check), kaya Messenger o tawag.",
       None, None, (("🏖️ White sand", "gold"), ("⭐ 98% FB", "gold"), ("🅿️ Free parking", ""), ("❓ Aircon", "red")),
       reviews=["👍 98% ng 28 reviewers sa Facebook ang nag-recommend.", "👍 Agoda 9.2 at Booking 9.0 (kaunti pa lang ang reviews)."],
       links=[["📘 Facebook", "https://www.facebook.com/luberaron/"],
              ["📘 Facebook (bagong page)", "https://www.facebook.com/p/Sky-Shore-Mindoro-Resort-61576036313353/"],
              ["🏝️ Travel Oriental Mindoro", TOUR + "sky-and-shore-beach-resort-formerly-aron-beach-resort"],
              ["🔎 Agoda (hanapin)", GS("Sky and Shore Beach Resort Mansalay Agoda")], TEL("0927 117 7156")],
       q="Sky and Shore Beach Resort Cabalwa Mansalay"),
     H("MB Hiraya Beach Resort", "I-check (message sa FB)", "I-check", "Facebook 100% recommend (11 reviews) · ~17K followers",
       "<b>Aircon: hindi pa verified</b>, itanong", "I-check", "0936 802 4848 (Travel Oriental Mindoro) · Messenger",
       "Sa <b>Sitio Bingig, Cabalwa</b>, sa hilagang dulo ng hanay ng mga resort. Walang nakitang listing sa Booking.com, Agoda o Airbnb, kaya FB o tawag lang.",
       None, None, (("🏖️ White sand", "gold"), ("⭐ 100% FB", "gold"), ("❓ Aircon", "red"), ("❓ Parking", "red")),
       reviews=["👍 100% ng 11 reviewers sa Facebook ang nag-recommend.", "👍 'A quiet and peaceful place to unwind and destress' (YouTube vlog)."],
       links=[["📘 Facebook", "https://www.facebook.com/mbhirayabeachresort/"],
              ["🎥 YouTube vlog", "https://www.youtube.com/watch?v=51tNp2eBxLE"],
              ["🏝️ Travel Oriental Mindoro", TOUR + "mb-hiraya-beach-resort"], TEL("0936 802 4848")],
       q="MB Hiraya Beach Resort Mansalay"),
     H("Teresa by the Sea", "I-check (message sa FB o tawag)", "I-check", "Wala pang nakitang review score · ~1,000 likes sa FB",
       "<b>Aircon: hindi pa verified</b>, itanong", "I-check", "0906 970 7061 (Travel Oriental Mindoro) · Messenger",
       "Maliit na beach resort sa <b>Sitio Culasi, Cabalwa</b>, sa pagitan ng MB Hiraya at Sky & Shore. Pang-pamilya at barkada. <b>Booking.com: nakalista, pero walang bakante sa Dec 27</b> (Dec 16 check).",
       None, None, (("🏖️ Beach", "gold"), ("❓ Aircon", "red"), ("❓ Parking", "red")),
       links=[["📘 Facebook", "https://www.facebook.com/p/Teresa-by-the-Sea-100087464477939/"],
              ["🏝️ Travel Oriental Mindoro", TOUR + "teresa-by-the-sea"], TEL("0906 970 7061")],
       q="Teresa by the Sea Cabalwa Mansalay"),
     H("PGD White Sand Beach Resort (PGD Beach Resort)", "I-check (message sa FB)", "I-check", "Wala pang nakitang review score · ~3,950 likes sa FB · Sandee: 'highly rated for cleanliness and service'",
       "<b>Aircon: hindi pa verified</b>, itanong", "⚠️ <b>Limited parking</b> daw (Sandee), kaya itanong para sa 4 na big bike", "+63 966 940 1445 (FB) · 0908 952 8014 (tourism portal)",
       "Sa <b>Sitio Bingig, Cabalwa</b>. Beachfront. Walang nakitang listing sa Booking.com, Agoda o Airbnb. Dalawang magkaibang number ang nakalista, kaya subukan pareho.",
       None, None, (("🏖️ White sand", "gold"), ("❓ Aircon", "red"), ("⚠️ Parking", "red")),
       reviews=["👍 'Highly rated for its cleanliness and service' (Sandee beach guide)."],
       links=[["📘 Facebook", "https://www.facebook.com/p/PGD-White-Sand-Beach-Resort-100066638183318/"],
              ["🏝️ Travel Oriental Mindoro", TOUR + "pgd-beach-resort"], TEL("0966 940 1445"), TEL("0908 952 8014")],
       q="PGD White Sand Beach Resort Mansalay"),
     H("MegaBuena Beach Resort", "Mula ~US$54–100 / gabi (TripAdvisor/aggregators, i-check)", "I-check", "Wala pang score sa Booking; may positive na TripAdvisor review",
       "Native huts / rooms na may kitchenette at sariling CR. <b>Aircon:</b> 'bawat kwarto' ayon sa Booking, pero <b>2 aircon rooms lang</b> + 4 villa rooms + open cottages ayon sa Travel Oriental Mindoro, kaya itanong",
       "<b>Magkasalungat:</b> Booking: walang on-site parking; ibang site: meron. <b>I-message muna.</b>", "Facebook Messenger",
       "Nasa <b>Sitio Bingig, Brgy Cabalwa</b>. Beachfront, may sea view mula sa balcony. ⚠️ Check-out 6–9 AM daw, kaya <b>itanong kung puwede ang late check-out (11 AM)</b>. <b>Booking.com: may listing, pero hindi lumabas na available sa Dec 27</b>.",
       "https://www.booking.com/hotel/ph/megabuena-beach-resort.html", None, (("🏖️ Beachfront", "gold"), ("❄️ Aircon (ilan)", ""), ("❓ Parking", "red")),
       reviews=["👍 Maganda raw ang pools at ang sea view mula sa balcony (TripAdvisor)."],
       links=[["📘 Facebook", "https://www.facebook.com/profile.php?id=61564720734728"],
              ["🦉 TripAdvisor", "https://www.tripadvisor.com.sg/Hotel_Review-g5001343-d34147358-Reviews-MegaBuena_Beach_Resort-Mansalay_Oriental_Mindoro_Province_Mindoro.html"],
              ["🏝️ Travel Oriental Mindoro", TOUR + "mega-buena-beach-resort"],
              ["🔎 Agoda (hanapin)", GS("MegaBuena Beach Resort Mansalay Agoda")]],
       q="MegaBuena Beach Resort Cabalwa Mansalay"),
     H("Alpuerto Beach Resort", "Mula ~US$11–22 / gabi (aggregators, i-check). May 'Kubotel 2–4 person' overnight", "I-check",
       "Facebook 96% (18) · Agoda 8.4 (3) · Google 4.0 (22)",
       "<b>Kubo</b> para sa 2–4. Aircon at fan: nasa amenities ng Booking, pero i-check kung sa kubo mismo", "⚠️ <b>Booking: walang parking</b>. Itanong kung may lugar para sa motor.", "0936 334 8684",
       "Sa <b>Brgy Cabalwa</b>, katabi ng fishing village, tanaw ang bay. Pinakamura sa listahan. Pinupuri ng mga guest ang may-ari dahil sa local tips (Google). <b>Booking.com: may listing, pero walang bakante sa Dec 27</b> (Dec 16 check).",
       "https://www.booking.com/hotel/ph/alpuerto-beach-resort-mansalay1.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=4&no_rooms=1", None, (("🛖 Kubo", ""), ("💸 Mura", "gold"), ("❓ Parking", "red")),
       reviews=["👍 96% ng 18 reviewers sa Facebook ang nag-recommend.", "👍 Matulungin ang may-ari, may local tips (Google, 4.0/22 reviews)."],
       links=[["📘 Facebook", "https://www.facebook.com/Alpuerto-beach-resort-104508708585297/"],
              ["🦉 TripAdvisor", "https://www.tripadvisor.com/Hotel_Review-g5001343-d27946466-Reviews-Alpuerto_Beach_Resort-Mansalay_Oriental_Mindoro_Province_Mindoro.html"],
              ["🏝️ Travel Oriental Mindoro", TOUR + "alpuerto-beach-resort-"],
              ["🔎 Agoda (hanapin)", GS("Alpuerto Beach Resort Mansalay Agoda")], TEL("0936 334 8684")],
       q="Alpuerto Beach Resort Mansalay"),
     H("Airbnb: Bungalow 20 meters from the sea (Cabalwa)", "I-check sa Airbnb", "I-check", "Airbnb ~4.7/5 (20 reviews) ayon sa search results",
       "<b>Air-conditioned rooms</b> na may sariling CR, hot & cold shower, mini ref (ayon sa listing)", "⚠️ <b>Walang daan papunta sa bungalow</b>: ~500 m (10 min) lakad mula sa parking lot nila. May libreng quad bike daw para sa gamit.", "Airbnb messages",
       "Nasa gilid ng fishing village ng Cabalwa. <b>Ito lang ang Airbnb na nakita sa Cabalwa na may aircon.</b> Iwan ang big bike sa parking nila at maglakad, kaya itanong kung bantay ang parking.",
       None, None, (("🏠 Airbnb", ""), ("❄️ Aircon", "gold"), ("⚠️ 500 m lakad", "red")),
       links=[["🏠 Airbnb listing", "https://www.airbnb.com/rooms/666860215020609584"], ["🏠 Airbnb: Mansalay stays", AIRBNB_M]],
       q="Cabalwa Mansalay Oriental Mindoro"),
    ]},
   {"title": "✅ Safety net: pinakamadaling i-book (Booking.com, may bakante)",
    "intro": "Kung <b>walang sumagot o walang aircon</b> sa Cabalwa bago mag-<b>Dec 20</b>, ito ang i-book. <b>Ito lang ang resort sa Mansalay na may bakante sa Booking.com</b> para sa Dec 27 (Dec 16 check). Nasa Brgy Don Pedro, ~4 km north ng Cabalwa (madadaanan pa rin pa-norte). Dagdag ~10 min lang sa Day 1.",
    "list": [H("LaSersita Casitas & Water Spa Beach Resort (by Cocotel)", "₱7,479 / gabi (2 Deluxe Double, sea view, may breakfast)", "₱1,870",
            "Iba-iba: Expedia 9.6 (~4 reviews) · TripAdvisor 3.7/5 (3) · Booking 4.3–8.3 (depende sa listing)",
            "<b>2 Deluxe Double Room with Balcony and Sea View</b> (52 sqm, max 2 bawat isa). <b>May aircon</b> ayon sa Booking.",
            "Free private parking · 24h front desk · restaurant",
            "0963 405 2262 (galing sa article, i-check pa) · Messenger",
            "<b>Beachfront</b>, at <b>may bakante mismo sa Booking</b> (8 rooms noong Dec 16), kaya pinakamadaling i-book. Kasama ang breakfast. ⚠️ 'Special conditions' ang cancellation, kaya basahin bago mag-book. May isang lumang listing na nagsabing hindi tumatanggap ng booking, kaya i-message muna. Hindi pa verified kung white sand ang mismong harap; malapit ang Buktot White Beach.",
            "https://www.booking.com/hotel/ph/lasersita-casitas-and-water-spa-beach-resort.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=4&no_rooms=2",
            "lasersita", (("🏖️ Beachfront", "gold"), ("❄️ Aircon", "gold"), ("🌊 Sea view", ""), ("🍳 Breakfast", ""), ("🅿️ Free parking", "")),
            reviews=["👍 <i>\"Staff were VERY friendly\"</i>, malaki raw ang kwarto (Expedia/Travelocity).",
                     "👎 <i>\"The aircon in the room was not that cold\"</i> (Expedia). Humingi ng kwartong malamig ang aircon.",
                     "👎 Marumi at may amag daw ang pool at water spa (review, Oct 2025)."],
            links=[["📘 Facebook", "https://www.facebook.com/LaSersita"],
                   ["🦉 TripAdvisor", "https://www.tripadvisor.com/Hotel_Review-g5001343-d23877449-Reviews-LaSersita_Casitas_and_WaterSpa_Beach_Resort-Mansalay_Oriental_Mindoro_Province_Mindo.html"],
                   ["🔎 Agoda (hanapin)", GS("LaSersita Casitas Mansalay Agoda")],
                   ["🏠 Airbnb: Mansalay stays", AIRBNB_M], TEL("0963 405 2262")])]},
  ]}],
 "planb_title": "🅱️ Plan B overnight",
 "planb": [
  H("Prince Transient House (San Jose)", "I-check sa Booking.com", "I-check", "Booking.com listing", "I-check para sa 4", "I-check", MSG,
    "<b>Plan B Day 1</b>: lampas 3:30 PM na sa San Jose, may inaantok, o umuulan, kaya <b>huwag pumasok sa bundok</b>. Matulog dito at tumawid sa umaga ng Dec 28.", None, "prince", (("🛑 Gate 2", "red"),)),
  H("G & B Transient House (San Jose)", "I-check sa Booking.com", "I-check", "Booking.com listing", "I-check para sa 4", "I-check", MSG,
    "Isa pang option sa San Jose kung puno ang Prince.", None, "gb_transient", ()),
  H("RC Farm and Resort (Mansalay)", "I-check (may aircon at fan room rate sa FB)", "I-check", "Lonely Planet: 'cute concrete cottages' na may maliit na pool",
    "Concrete cottages, <b>may aircon room</b> (ayon sa FB page)", "Courtyard (i-check para sa 4 na big bike)", "Facebook Messenger",
    "Hindi beachfront, pero <b>malapit sa Buktot White Beach</b> (Brgy Manaul). Family-run.", None, None, (("❄️ Aircon", ""),),
    links=[["📘 Facebook", "https://www.facebook.com/RcfarmandResort/"]], q="RC Farm and Resort Manaul Mansalay"),
  H("Casa Gracia's (Roxas, Catalina Beach)", "₱4,000 / gabi (Dec 8 rate)", "₱1,000", "8.3 / 10 (18 reviews)", "para sa 4", "May parking", MSG,
    "<b>Plan B Day 1 (via Calapan)</b>: kung puno ang Montenegro 7:30 AM at late din ang barko sa Calapan, o malakas ang ulan sa east coast. Beach, ~30 km bago Cabalwa.", BK.format("casa-gracias-and-restaurant"), "casa_gracias", (("🏖️ Beach", ""),)),
  H("Destiny's Place Hotel (Calapan)", "₱2,800 / gabi (Family Room para sa 4)", "₱700", "Wala pang review sa Booking", "1 Family Room para sa 4", "Free private parking · 24h front desk", MSG,
    "<b>Plan B Day 2</b>: kung naiwan ng huling safe na barko (7:00 PM) o suspended ang byahe sa Calapan. 24h desk, ~4 km mula sa port.", BK2("destinys-place"), "destiny", (("🕛 24h desk", ""),)),
 ],
 "missed_boat": {
  "title": "⛴️❌ Naiwan ng barko sa Calapan (Day 2, Dec 28)",
  "intro": "Kada 1–2 oras ang barko sa Calapan, kaya malaki ang tsansang makasakay. Pero kung <b>lampas na sa 7:00 PM</b> o <b>suspended ang byahe</b> (amihan/bagyo): <b>tulog sa Calapan</b> at sakay sa unang trip kinabukasan. Kung 9:00 PM na barko ang nasakyan, dating Batangas ~11:15 PM: <b>huwag nang mag-SLEX</b>, tulog sa <b>The Wharf</b> katabi ng Batangas Port. Presyo: Booking.com, Dec 16, 2026, 1 gabi (Dec 28), 4 na tao, kasama na ang VAT.",
  "steps_title": "📲 Paano mag-book (madali lang, sa phone)",
  "steps": [
   "<b>I-install ang Booking.com app</b> at mag-log in bago ang ride, para isang tap na lang.",
   "<b>Sa Calapan Port (~3:40 PM):</b> kapag puno na hanggang 7:00 PM o suspended, i-book agad ang <b>Destiny's Place</b> (Family Room para sa 4).",
   "I-message ang hotel sa Booking app: <i>\"4 kami, may 4 na big bike, darating ngayong gabi. Saan po ang parking?\"</i>",
   "<b>Kinabukasan (Dec 29):</b> 8 oras na tulog muna, tapos unang barkong may slot (Starlite kada 2 oras, Montenegro, o FastCat 4:00 AM).",
  ],
  "list": [
   H("Destiny's Place Hotel (Calapan)", "₱2,800 / gabi (Family Room para sa 4)", "₱700", "Wala pang review sa Booking",
     "1 Family Room para sa 4", "Free private parking · <b>24h front desk</b>", MSG,
     "<b>Main backup.</b> ~4 km mula sa Calapan Port. 24h desk, kaya OK kahit gabi na ang dating.",
     BK2("destinys-place"), "destiny", (("🕛 24h desk", "gold"), ("🅿️ Free parking", ""))),
   H("The Wharf Transient Hotel (Batangas Port)", "₱4,480 / gabi (2 Standard rooms)", "₱1,120", "Wala pang review score sa Booking",
     "<b>2 Standard Twin/Double rooms</b> (2 tao bawat kwarto), aircon", "Free private parking · <b>parking garage</b> · <b>24h front desk</b>", MSG,
     "Kung <b>9:00 PM na barko</b> ang nasakyan (dating ~11:15 PM). <b>Katabi mismo ng Batangas Port.</b> Free cancellation hanggang Dec 28, 5:59 PM.",
     BK2("the-wharf", 2), "wharf", (("🕛 24h desk", "gold"), ("📍 Katabi ng port", "gold"))),
   H("Royale Parc Hotel and Convention Center (Batangas City)", "₱3,450 / gabi", "₱863", "Wala pang review score sa Booking",
     "1 room para sa 4 ayon sa Booking search (i-check ang kama)", "Free private parking · <b>24h front desk</b>", MSG,
     "~1.5 km mula sa Batangas Port. Mas mura kaysa The Wharf.",
     BK2("royale-parc-and-convention-center-batangas-city"), "royale_parc", (("🕛 24h desk", ""),)),
  ],
  "foot": "⚠️ Rule: nasa bahay bago mag-12 midnight. Kung ang barko ay lampas 7:00 PM, <b>tulog muna</b> (Calapan o Batangas) at uwi kinabukasan.",
 },
 "other_sites": [
  "<b>Booking.com (Dec 16 check, Dec 27–28, 4 adults):</b> sa loob ng 12 km ng Mansalay, <b>LaSersita lang ang may bakante</b>. Nakalista pero walang bakante: Sky & Shore, Teresa by the Sea, Alpuerto. May listing pero hindi lumabas na available: MegaBuena. Walang listing: MB Hiraya at PGD.",
  "<b>Agoda:</b> walang nakitang eksaktong Agoda URL para sa mga resort sa Cabalwa, kaya Google search ang <b>🔎 Agoda (hanapin)</b> button. May Agoda rating ang Alpuerto (8.4) at Sky & Shore (9.2).",
  "<b>Airbnb:</b> isa lang ang nakita sa Cabalwa na may aircon: ang <a href=\"https://www.airbnb.com/rooms/666860215020609584\" target=\"_blank\" rel=\"noopener\">bungalow 20 m mula sa dagat</a> (~500 m lakad mula sa parking). Iba pa: <a href=\"https://www.airbnb.com/mansalay-philippines/stays\" target=\"_blank\" rel=\"noopener\">Airbnb Mansalay page</a>.",
  "<b>Facebook:</b> sa <b>Messenger</b> nagbu-book ang karamihan ng resort sa Cabalwa. Isa pang kapitbahay: <a href=\"https://www.facebook.com/gobeachresortmansalay/\" target=\"_blank\" rel=\"noopener\">GO Beach Resort</a> (Cabalwa). Tourism page ng bayan: <a href=\"https://www.facebook.com/VisitMansalayOrientalMindoroPh/\" target=\"_blank\" rel=\"noopener\">Visit Mansalay Oriental Mindoro</a>.",
  "Rule: walang booking kung walang <b>secure motorcycle parking</b> para sa 4 na big bike.",
 ],
 "note": {"level": "gold", "title": "📲 I-copy at i-message sa FB (lahat nang sabay)", "text": "<i>\"Hi po! Overnight po kami sa Dec 27 (check-in mga <b>6:30 PM</b>, pero puwedeng hanggang ~9 PM kung ma-delay ang barko; okay lang po ba ang late check-in?) hanggang Dec 28 (check-out 11 AM), 4 adults, naka-4 na big bike. (1) May available po bang <b>aircon</b> na kwarto para sa 4 (1 family room o 2 rooms)? (2) Magkano po lahat? (3) May ligtas na <b>parking para sa 4 na motor</b>? (4) Puwede po ba ang <b>check-out ng 11 AM</b>? (5) Paano po ang bayad at reservation? Salamat po!\"</i><br><b>Rule:</b> walang booking kung walang aircon at secure na parking. Huwag magbayad ng buo hangga't walang resibo o malinaw na confirmation. <b>Deadline: Dec 20</b>. Kung wala pang confirmed na Cabalwa resort, i-book ang LaSersita sa Booking.com."},
}

budget = {
 "items": [
  ["Toll (Magallanes ↔ Batangas, balikan)", "₱826", "₱413 × 2: Magallanes–Alabang ₱118 + Alabang–Sto. Tomas ₱174 + STAR ₱121 (Jul 1, 2026 rates). Ang ₱118 ay galing sa aggregators, kaya i-check pa. Autosweep RFID ang gamitin; huwag umasa sa cash lane."],
  ["RoRo papunta: Montenegro Batangas → Abra de Ilog 7:30 AM (motor)", "₱1,404", "Kasama raw ang rider; i-check pa. Island Water: ₱1,550. Plan B (Starlite papuntang Calapan): ₱1,580."],
  ["RoRo pauwi: Starlite Calapan → Batangas (motor)", "₱1,580", "I-check kung kasama ang rider. Montenegro: ₱1,440. FastCat 400cc+: ₱2,770."],
  ["Terminal fees", "₱120", "Batangas ₱90 (Jul 2026) + Calapan ~₱30 (i-check pa)"],
  ["Gas (~660 km)", "₱2,314", "661 km ÷ 20 km/L × ₱70/L. Estimate lang ang ₱70 (RON 91 pagkatapos ng Dec 8 hike); i-adjust ayon sa motor mo."],
  ["Hotel (Cabalwa white sand, aircon)", "₱1,870", "Estimate pa lang (LaSersita rate na ₱7,479 ÷ 4). Papalitan kapag nag-confirm na ang Cabalwa resort; posibleng mas mura (hal. Alpuerto)."],
  ["Travel insurance (GCash GInsure, optional pero recommended)", "₱179", "Standard Insurance, Elite, 3 araw (Dec 27–29). Ito ang binayaran ni Captain noong Dec 17, 2026. Tingnan ang 🆘 SOS tab para sa steps."],
  ["Pagkain", "₱1,350", "Almusal D1 sa barko ₱200 · mabilisang lunch D1 sa Sablayan ₱250 · kape/merienda sa Bulalacao at dinner sa resort ₱250 · breakfast D2 kasama na sa hotel (i-check) · mabilisang lunch D2 sa Roxas ₱250 · kape/snacks ₱250 · hapunan sa barko/Batangas ₱150 (≤₱250/meal)"],
 ],
 "total": "₱9,643",
 "note": "Magdala ng <b>₱1,000 buffer</b> (Parola entrance, Kuta entrance kung meron, tubig, big-bike surcharge sa barko, emergency), kaya <b>~₱10,500/head</b> ang dalhin. Kung maiwan ng barko at matulog sa Calapan: <b>+₱700</b> (Destiny's Place). Estimates ito, lalo na ang RoRo fares. Tumawag sa Starlite (Batangas 0956 884 9497 / Calapan 0906 528 5026).",
}

safety = {
 "top": "Tumawag sa <b>911</b>, libre at gumagana sa Globe/Smart kahit mahina ang load.",
 "steps": [
  "<b>Safe muna.</b> Itabi ang motor, hazard lights ON, at may isang rider na magbabantay sa daan (likod ng aksidente) para bumagal ang mga sasakyan. <b>Huwag tanggalin ang helmet</b> ng sugatan maliban kung hindi siya makahinga.",
  "<b>Tawag sa 911: ang Captain o sweeper ang tatawag.</b> Sabihin: (1) ano ang nangyari, (2) saan: bayan + huling stop sa timeline + ilang km na, (3) ilan ang sugatan.",
  "<b>I-share ang live location sa GC</b> at i-tap ang 📍 Maps ng pinakamalapit na ospital sa ibaba. Ang isa pang rider ang tatawag sa hotel o ferry kung male-late tayo.",
 ],
 "groups": [
  {"title": "⛴️ Ferry (barko)", "items": [
   {"name": "Montenegro Lines, Batangas", "note": "Day 1: Batangas → Abra de Ilog 7:30 AM.", "tel": "0906 402 4869"},
   {"name": "Island Water, Batangas", "note": "Day 1 backup (12:30 AM papuntang Abra). Madalas ma-cancel.", "tel": "0956 513 7324"},
   {"name": "Starlite Ferries, Batangas", "note": "Plan B Day 1: Batangas → Calapan 7:00 AM.", "tel": "0956 884 9497"},
   {"name": "Starlite Ferries, Calapan", "note": "Day 2: Calapan → Batangas 5:00 PM.", "tel": "0906 528 5026"},
   {"name": "Montenegro Lines, Calapan", "note": "Day 2 backup (6:00 PM).", "tel": "(043) 288 4346"},
   {"name": "Coast Guard Calapan", "note": "Status ng byahe ng barko (suspension).", "tel": "0917 724 3682"},
  ]},
  {"title": "📍 Abra de Ilog · Mamburao · Sablayan (Day 1 umaga)", "items": [
   {"name": "Occ. Mindoro Provincial Hospital, Mamburao", "note": "Hotline mula sa FB page ng ospital (i-check pa).", "tel": "0998 266 6108", "q": "Occidental Mindoro Provincial Hospital Mamburao"},
   {"name": "San Sebastian District Hospital, Sablayan", "note": "Galing sa provincial hotline list.", "tel": "0950 039 4645", "q": "San Sebastian District Hospital Sablayan"},
   {"name": "MDRRMO Sablayan", "note": "Baha, landslide, sarado ang daan.", "tel": "0981 327 8187"},
  ]},
  {"title": "📍 San Jose (Day 1 tanghali, bago ang bundok)", "items": [
   {"name": "San Jose District Hospital", "note": "Bago pumasok sa bundok ng Magsaysay.", "tel": "0939 920 7693", "q": "San Jose District Hospital Occidental Mindoro"},
   {"name": "PNP San Jose", "note": "Walang verified na direct number, kaya 911.", "tel": "911"},
   {"name": "Skygo motor shop, San Jose", "note": "Flat tire at sira ng motor.", "tel": "043 457 0974", "q": "Skygo San Jose Occidental Mindoro"},
  ]},
  {"title": "📍 Bulalacao · Cabalwa · Mansalay · Roxas (tulugan)", "items": [
   {"name": "Oriental Mindoro Southern District Hospital, Roxas", "note": "Confirmed ng provincial gov (Dec 2025). Alt: 0936 308 5380. Pinakamalapit na ospital sa tulugan at sa zigzag.", "tel": "0962 128 1080", "pin": "omsdh_roxas"},
   {"name": "PNP Roxas", "note": "Mababa ang kumpiyansa sa number, kaya 911 muna.", "tel": "(043) 289 7117"},
  ]},
  {"title": "📍 Pinamalayan · Naujan · Calapan (Day 2 hapon)", "items": [
   {"name": "Oriental Mindoro Provincial Hospital (Calapan)", "note": "ER mobile. ER landline (043) 288 3078. C5 Road, Sta. Isabel.", "tel": "0950 453 3086", "pin": "omph"},
   {"name": "Oriental Mindoro PDRRMO", "note": "Status ng kalsada at baha sa east coast.", "tel": "0948 146 0382"},
   {"name": "PNP Calapan", "note": "Sa loob ng City Hall Compound.", "tel": "043 288 2353", "pin": "calapan_cityhall"},
   {"name": "Motorcentral Calapan (Suzuki)", "note": "Motor shop. Tumawag muna.", "tel": "0925 868 7748", "q": "Motorcentral Calapan"},
  ]},
 ],
 "rules": [
  "OK lang kahit gabi dumating sa Cabalwa (desisyon ng captain), pero walang dilim sa zigzag ng Magsaysay–Bulalacao: paalis ng San Jose pinakahuli 3:30 PM. Ang huling 26 km (Bulalacao → Cabalwa): sama-sama, low beam sa may kasalubong, max 50 km/h, sweep rider sa likod. Day 2: nasa Calapan Port by 4 PM. Ang dilim sa expressway: Day 1 4:00–5:50 AM, Day 2 ~7:40 PM: reflective vest, staggered, max 80 km/h.",
  "Mahina ang signal sa bundok ng Magsaysay–Bulalacao. I-text ang GC bago pumasok at paglabas.",
  "Full gear: helmet, jacket, gloves, boots. Rain gear sa top box.",
  "Bawal ang alak bago at habang nagra-ride. Sa dinner, lakad o tricycle lang.",
  "Live location ON sa GC buong ride.",
  "Dala ng sweeper: first-aid kit, tire repair kit, pump.",
 ],
}

import base64
def img64(f):
    return "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(os.path.dirname(__file__), "img", f), "rb").read()).decode()

insurance = {
 "title": "🛡️ Travel insurance sa GCash (GInsure) · ~₱179 lang",
 "intro": "Kumuha si Captain gamit ang <b>GCash → GInsure → Travel</b>, at <b>~2 minuto lang</b>. Bawat rider, <b>sariling policy</b> sa sarili nilang GCash. ⏰ <b>Bumili hanggang Dec 24 para sigurado</b>: kailangang nabili ito <b>48 oras bago ang alis</b> para sa <b>Delayed Departure</b> benefit (hal. late o cancelled ang barko).",
 "steps": [
  "Buksan ang <b>GCash</b> → <b>GInsure</b> → piliin ang <b>Travel</b>.",
  "Pumili ng plan. Ang kinuha ni Captain: <b>Standard Insurance</b> (Travel Protect Saver Plus, 'as low as ₱103'). Iba pang nasa listahan: Oona Infinity Travel (₱299), Oona Smart Flight Delay (₱149, pang-eroplano), Standard Travel Protect International (₱299), Malayan Travel Master (₱950).",
  "<b>Travel Details:</b> ilagay ang alis (<b>Dec 27</b>) at balik. Gawing <b>Dec 29</b> ang balik (3 araw), para covered pa rin kung maiwan tayo ng barko at matulog sa Calapan. Travelers: 1 (0–65 yrs old). Purpose: <b>Leisure</b>.",
  "<b>Select Package:</b> Essential o <b>Elite</b> (Elite, 3 araw = <b>₱179</b>). I-tap ang <b>Benefits</b> para makita ang coverage ng bawat isa.",
  "<b>Assured Details:</b> buong pangalan (gaya ng ID), birthday, civil status, gender, email at number. Sagutin nang tapat ang <b>pre-existing condition</b>, tapos i-check ang confirmation → <b>Submit</b>.",
  "<b>Summary:</b> i-check ang details → <b>Get Policy</b> → i-check ang Declaration at Terms → <b>CONFIRM AND PAY</b>.",
  "Bayad sa <b>GCash (Pay now)</b> o GCredit → i-tap ang pay.",
  "Lalabas ang <b>'Congratulations, you are now insured!'</b> kasama ang <b>Policy Number</b>, at may email din. I-tap ang <b>VIEW TRAVEL CERTIFICATE</b> at <b>i-screenshot</b> ito.",
  "<b>I-send sa GC ang screenshot ng policy number</b>, para alam ng Captain kung sino na ang insured.",
 ],
 "imgs": [[img64("gcash_list.jpg"), "Step 1–2: GInsure → Travel, ang mga plan"], [img64("gcash_details.jpg"), "Step 3–4: Travel Details, Elite ₱179 (3 araw)"]],
 "warn": "⚠️ <b>Basahin ang Benefits at Terms</b> bago magbayad: <b>i-check kung covered ang aksidente habang nagmomotor</b> (big bike) at ano ang hindi covered. Hindi pa ito na-verify sa app na ito. Tanong: <b>ginsure@standard-insurance.com</b>. Hindi kapalit ng insurance ng motor (CTPL/comprehensive) ang travel insurance.",
}

offline = [
 "<b>I-download ang OsmAnd o Organic Maps</b> (libre). Official na App Store / Google Play / website lang ang link sa ibaba, kaya ligtas: <br><b>OsmAnd:</b> <a class=\"btn\" href=\"https://apps.apple.com/app/id934850257\" target=\"_blank\" rel=\"noopener\">🍎 iPhone (App Store)</a> <a class=\"btn\" href=\"https://play.google.com/store/apps/details?id=net.osmand\" target=\"_blank\" rel=\"noopener\">🤖 Android (Google Play)</a> <a class=\"btn alt\" href=\"https://osmand.net/\" target=\"_blank\" rel=\"noopener\">🌐 osmand.net</a><br><b>Organic Maps:</b> <a class=\"btn\" href=\"https://apps.apple.com/app/id1567437057\" target=\"_blank\" rel=\"noopener\">🍎 iPhone (App Store)</a> <a class=\"btn\" href=\"https://play.google.com/store/apps/details?id=app.organicmaps\" target=\"_blank\" rel=\"noopener\">🤖 Android (Google Play)</a> <a class=\"btn alt\" href=\"https://organicmaps.app/\" target=\"_blank\" rel=\"noopener\">🌐 organicmaps.app</a>",
 "🔒 <b>Safety:</b> mag-install lang mula sa <b>App Store o Google Play</b>. Huwag mag-download ng APK o app mula sa ibang link na ipinadala sa chat. Bago mag-install, tingnan ang developer: <b>OsmAnd B.V.</b> (OsmAnd) at <b>Organic Maps OÜ</b> (Organic Maps).",
 "Sa app, i-download ang offline map ng <b>Philippines → Mindoro</b> at <b>Luzon/Batangas</b> habang may WiFi pa.",
 "Buksan ang <b>day-1.gpx</b> at <b>day-2.gpx</b> na ipapadala ng Captain sa GC. Sa iPhone: i-tap ang file → Share → OsmAnd/Organic Maps. Backup: may <b>📋 Kopyahin ang GPX</b> button sa bawat Day tab.",
 "Sa OsmAnd: My Places → Tracks → piliin ang GPX → 'Navigate'. Sa Organic Maps, lalabas ang mga stop bilang bookmarks.",
 "<b>Google Maps offline:</b> sa Google Maps app → profile → Offline maps → Select your own map. I-zoom sa buong Mindoro at i-download. Gagana pa rin ang mga Google Maps button dito kahit mahina ang signal. <a class=\"btn alt\" href=\"https://support.google.com/maps/answer/6291838?hl=en\" target=\"_blank\" rel=\"noopener\">📖 Official na Google help</a>",
 "I-screenshot ang Day 1 at Day 2 timeline para may kopya kahit walang signal.",
]

content = [
 {"title": "🎣 Hook ideas", "items": [
  "'Buong Mindoro sa loob ng 2 araw. Kaya ba ng big bike?'",
  "'Alis 4 AM, barko 7:30, bundok bago lumubog ang araw, white sand pagdilim.'",
  "'Natulog kami sa white sand ng Cabalwa, Mansalay. Sulit ba?'",
  "'₱9,500 lang: 660 km, 2 barko, 1 isla, at white sand pa.'",
 ]},
 {"title": "📱 iPhone 15 Pro Max shot list: Day 1", "items": [
  "4K60 Cinematic: suot ng helmet sa Caltex, madilim pa (Action mode para stable).",
  "Timelapse: pagpasok ng mga motor sa RoRo ramp sa Batangas, 2 AM.",
  "Sunrise sa Abra/Mamburao: unang liwanag sa west coast (Photo + 4K60).",
  "0.5× ultra-wide: Parola Park sa Sablayan, watchtower + kanyon + motor.",
  "Helmet POV sa San Jose–Bulalacao zigzag (dahan-dahan, ligtas). 5× telephoto: mga isla ng Bulalacao.",
  "Golden hour sa white sand ng Cabalwa: 4 na rider at motor (Photo, ProRAW 48MP).",
 ]},
 {"title": "📱 iPhone 15 Pro Max shot list: Day 2", "items": [
  "Sunrise sa dagat sa Mansalay, POV ng kape sa balcony.",
  "Slow-mo 4K120: huling ligo sa dagat bago mag-check-out.",
  "0.5× ultra-wide: Kuta Church Ruins (1737), motor sa harap ng kutang bato.",
  "Chest mount POV: east coast pa-north, Bongabong → Pinamalayan (4K30, Action mode).",
  "Timelapse: <b>sunset sa dagat</b> mula sa deck ng Starlite (~5:35 PM).",
  "Night shot: ilaw ng 4 na motor pababa ng ramp sa Batangas, tapos huling shot sa Caltex: 'Uwian na.'",
 ]},
 {"title": "🎞️ B-roll list", "items": ["Ticket ng 2 barko sa kamay", "Odometer: simula vs dulo (~660 km)", "Gulong sa ramp ng RoRo", "Mangyan na tindahan sa Mansalay (magpaalam muna)", "Alon at white sand sa Mansalay", "Parola ng Sablayan at Kuta Ruins", "Tali ng gear sa motor", "Lahat ng plato sa kainan, top-down"]},
 {"title": "🖼️ Thumbnail idea", "text": "Ikaw sa beach ng Mansalay, bukas ang visor, sa kanan ang motor. Malaking text: <b>'BUONG MINDORO SA 2 ARAW'</b>, at maliit na '660 km · ₱9.5K'. Mapa ng ruta sa sulok."},
 {"title": "✍️ Caption drafts (Becoming Filipino / Kulas style)", "items": [
  "Akala ko beach lang ang Mindoro. May mga kutang bato pala dito na mas matanda pa sa lolo ng lolo ko. Minsan, nasa gilid lang ng kalsada ang kasaysayan.",
  "Dalawang barko, isang isla, apat na rider. Hindi namin nakita lahat. Pero sapat na para gustuhin naming bumalik.",
  "Sa Mansalay, sumikat ang araw sa dagat bago kami umalis. Walang nagsalita. Minsan, sapat na ang tanawin.",
 ]},
 {"title": "♻️ 1 ride → 7 outputs", "items": [
  "<b>YouTube long (15–20 min):</b> buong ride. Prep → 3 meetup sa SLEX/STAR → barko ng 7:30 AM → west coast → lunch sa Sablayan + Parola → zigzag → white sand sa Cabalwa → sea-view lunch sa Roxas → Kuta Ruins → sunset sa barko → uwi + gastos.",
  "<b>Shorts (3×):</b> 'Mindoro loop in 60s' · '₱9.5K breakdown' · 'Beachfront sa Mansalay'.",
  "<b>TikTok:</b> parehong Shorts plus trending audio. Mas maikli ang hook (1.5s).",
  "<b>FB Reel:</b> sunrise sa white sand ng Cabalwa + caption na may aral.",
  "<b>FB post:</b> mapa ng loop + 5 photos + buong itinerary at gastos (save-worthy).",
  "<b>Story:</b> live updates bawat bayan, may poll: 'Saan kami next ride?'",
  "<b>Carousel (IG/FB):</b> '7 slides: Mindoro Loop guide' (ruta, barko, gastos, hotel, kain, tips).",
 ]},
]

sources = [
 ["Wikivoyage: San Jose (Mindoro) (Baybees Coffee Shop, plaza food kiosks)", "https://en.wikivoyage.org/wiki/San_Jose_(Mindoro)"],
 ["Trip.com: Sablayan food guide (Kafé Point, BigBrew, Jollibee)", "https://au.trip.com/travel-guide/destination/sablayan-1474360"],
 ["Trip.com: San Jose food list (Diko's, Dong's Lechon)", "https://au.trip.com/travel-guide/destination/san-jose-14666"],
 ["Wanderlog: Mabuhay Panciteria, Calapan", "https://wanderlog.com/place/details/3059316/mabuhay-panciteria"],
 ["OpenStreetMap routing (km ng mga leg sa Mindoro, Dec 17, 2026)", "https://www.openstreetmap.org/"],
 ["Booking.com: LaSersita Casitas, Mansalay (rates Dec 16, 2026)", "https://www.booking.com/hotel/ph/lasersita-casitas-and-water-spa-beach-resort.html"],
 ["TripAdvisor: LaSersita reviews", "https://www.tripadvisor.com/Hotel_Review-g5001343-d23877449-Reviews-LaSersita_Casitas_and_WaterSpa_Beach_Resort-Mansalay_Oriental_Mindoro_Province_Mindo.html"],
 ["Travel Oriental Mindoro: Mansalay resorts", "https://www.travelorientalmindoro.ph/accommodation/resort/in/mansalay"],
 ["Travel Oriental Mindoro: MB Hiraya Beach Resort", "https://www.travelorientalmindoro.ph/place/mb-hiraya-beach-resort"],
 ["Travel Oriental Mindoro: PGD Beach Resort", "https://www.travelorientalmindoro.ph/place/pgd-beach-resort"],
 ["Travel Oriental Mindoro: Teresa by the Sea", "https://www.travelorientalmindoro.ph/place/teresa-by-the-sea"],
 ["Booking.com: Alpuerto Beach Resort", "https://www.booking.com/hotel/ph/alpuerto-beach-resort-mansalay1.html"],
 ["TripAdvisor: Alpuerto Beach Resort", "https://www.tripadvisor.com/Hotel_Review-g5001343-d27946466-Reviews-Alpuerto_Beach_Resort-Mansalay_Oriental_Mindoro_Province_Mindoro.html"],
 ["TripAdvisor: MegaBuena Beach Resort", "https://www.tripadvisor.com.sg/Hotel_Review-g5001343-d34147358-Reviews-MegaBuena_Beach_Resort-Mansalay_Oriental_Mindoro_Province_Mindoro.html"],
 ["Airbnb: Bungalow 20 m from the sea, Cabalwa", "https://www.airbnb.com/rooms/666860215020609584"],
 ["Lonely Planet: Buktot Beach, Mansalay", "https://www.lonelyplanet.com/points-of-interest/buktot-beach/1576098"],
 ["Airbnb: Mansalay stays", "https://www.airbnb.com/mansalay-philippines/stays"],
 ["Pamasahe: Starlite Batangas–Calapan 2026", "https://pamasahe.com/routes/batangas-calapan-starlite-ferries-schedule-fares"],
 ["Escape Manila: Batangas–Calapan ferry schedule", "https://escapemanila.com/batangas-to-calapan-ferry-schedule"],
 ["Escape Manila: Batangas–Abra de Ilog ferry schedule (Montenegro 7:30 AM)", "https://www.escapemanila.com/batangas-to-abra-de-ilog-ferry-schedule/"],
 ["Travel Oriental Mindoro: Seaside Resto Grill, Roxas", "https://www.travelorientalmindoro.ph/place/seaside-resto-grill"],
 ["Mamburao LGU Tourism (NAP's Restaurant, mga pasyalan)", "https://mamburao.gov.ph/tourism-3"],
 ["Philstar: Jollibee sa Petron SLEX southbound", "https://www.philstar.com/lifestyle/on-the-radar/2020/02/07/1980129/photos-what-friends-and-families-should-know-about-jollibees-latest-level-joy-store-laguna"],
 ["Philstar Life: Naujan Lake (viewpoint sa Socorro)", "https://philstarlife.com/amp/article/867492-naujan-lake-an-off-the-beaten-path-destination-in-mindoro"],
 ["Google Maps (option ni captain): Louise House of Noodles, Mamburao", "https://maps.app.goo.gl/oLXcSY5PSkpxDPgQ8"],
 ["Google Maps (option ni captain): Naz FoodHouse, Sablayan", "https://maps.app.goo.gl/R8QqSNRj4EvhmUzt9"],
 ["Google Maps (option ni captain): Café Francesca, Bulalacao", "https://maps.app.goo.gl/jUYr4L6uTgLNTqL26"],
 ["Google Maps (option ni captain): Sadyâ, Bulalacao", "https://maps.app.goo.gl/TyHMGUmKQtyc55nf7"],
 ["Pamasahe: FastCat Batangas–Calapan update", "https://pamasahe.com/posts/fastcat-releases-updated-ferry-schedule-for-batangas-calapan-route"],
 ["People's Tonight: Oplan Biyaheng Ayos Pasko 2026 (Dec 15)", "https://peoplestonightonline.com/news/oplan-biyaheng-ayos-pasko-2026-pcg-nagtaaas-ng-alerto-sa-pagdagsa-ng-6m-pasahero"],
 ["Pamasahe: Island Water Batangas–Abra de Ilog", "https://pamasahe.com/routes/batangas-abra-de-ilog-island-water-schedule-fares"],
 ["Pamasahe: Montenegro online reservation sa Batangas", "https://pamasahe.com/posts/montenegro-shipping-lines-implements-mandatory-online-reservation-at-batangas-and-lucena-ports"],
 ["Starlite Ferries: Calapan routes schedule & rates", "https://starliteferries.com/schedule-and-rates-2025-calapan-routes/"],
 ["FastCat: rates", "https://fastcat.ph/rates/"],
 ["Manila Times: Mindoro Island Loop guide (June 2026)", "https://www.manilatimes.net/2026/06/09/fast-times/mindoro-island-loop-guide-a-400-kilometer-road-trip-around-oriental-and-occidental-mindoro/2360486"],
 ["Occidental Mindoro Tourism: Mindoro loop motorcycle adventour", "https://tourism.occidentalmindoro.gov.ph/2024/03/mindoro-island-loop-motorcycle-adventour"],
 ["RidePhilippines: traversing Mindoro", "https://ridephilippines.com/philippine-loop-traversing-mindoro-island/"],
 ["GMA: SLEX/STAR July 1, 2026 toll rates", "https://www.gmanetwork.com/news/money/motoring/992933/slex-star-2nd-tranche-of-toll-hike-to-take-effect-july-1-trb/story/"],
 ["Expressway.ph: Magallanes–Alabang", "https://www.expressway.ph/routes/magallanes-to-alabang"],
 ["Rappler: fuel price adjustment Dec 8, 2026", "https://www.rappler.com/business/fuel-prices-adjustments-december-8-2026/"],
 ["Tribune: PCG holiday heightened alert Dec 18–Jan 5", "https://tribune.net.ph/2026/12/01/pcg-targets-zero-maritime-incidents-during-holiday-rush"],
 ["PAGASA: onset of Northeast Monsoon 2026", "https://pubfiles.pagasa.dost.gov.ph/pagasaweb/files/piias/press_release/6ae067a52be4b_2026_ONSET%20North%20East%20Monsoon_10272026.pdf"],
 ["PIA: Oriental Mindoro typhoon response", "https://pia.gov.ph/disaster-information-service/oriental-mindoro-activates-response-plan-with-several-towns-under-signal-no-2/"],
 ["Sunrise/sunset San Jose", "https://sunrisesunset.io/ph/occidental-mindoro/san-jose/"],
 ["Wikipedia: Port of Abra de Ilog", "https://en.wikipedia.org/wiki/Port_of_Abra_de_Ilog"],
 ["Wikipedia: Kuta Church Ruins", "https://en.wikipedia.org/wiki/Kuta_Church_Ruins"],
 ["Wikivoyage: San Jose (Mindoro)", "https://en.wikivoyage.org/wiki/San_Jose_(Mindoro)"],
 ["GCatholic: Mindoro churches", "https://gcatholic.org/"],
 ["Shell San Jose (Occ. Mindoro)", "https://find.shell.com/ph/fuel/10021673-sh-san-jose-occ-mindoro/en_US"],
 ["Shell Mansalay", "https://find.shell.com/ph/fuel/10021950-sh-mansalay-or-mindoro/en_PH"],
 ["Shell Roxas", "https://find.shell.com/ph/fuel/12611507-sh-roxas-oriental-mindoro/en_PH"],
 ["Shell Pinamalayan", "https://find.shell.com/ph/fuel/12715294-sh-pinamalayan-oriental-min/en_PH"],
 ["TripAdvisor: Mindoro restaurants (Ian Jole's)", "https://www.tripadvisor.co.uk/Restaurants-g294253-Mindoro.html"],
]

assumptions = [
 "4 riders, lahat <b>400cc pataas</b> (SLEX/STAR). Kung may under 400cc, national road ang ruta nila (Calamba–Lipa): +1h 15m, kaya dapat alis 3:15 AM.",
 "Pace na ibinigay mo: <b>200 km sa 4 oras</b> (~50 km/h). Ginamit ko ang 45–55 km/h sa national road at 25–35 km/h sa bundok/zigzag.",
 "<b>FINAL (Dec 17):</b> Day 1 via <b>Abra de Ilog</b> (alis 4:00 AM Caltex Magallanes, meetup Petron SLEX 4:30 at Petron STAR 5:25 (full tank bago RoRo), Montenegro 7:30 AM) → west coast → bundok → <b>Cabalwa white sand</b>, Mansalay. Day 2: check-out 11:00 AM → east coast → Calapan (Starlite 5:00 PM). Masikip ang 7:30 AM: halos walang palugit bago ang 3:30 PM cutoff sa San Jose.",
 "<b>Starlite 7:00 AM Batangas → Calapan:</b> nasa Pamasahe 2026 schedule. I-check sa official site (starliteferries.com) o tumawag. May isang aggregator na nagmarka ng Starlite RoRo na 'Temporarily Unavailable', kaya tawagan muna.",
 "<b>Montenegro 7:30 AM Batangas → Abra (dating ~10:00 AM):</b> nasa 2026 timetables (Escape Manila, at iba pa). I-check pa sa Montenegro. Ang mga meetup point (Petron SLEX na may Jollibee, Petron STAR) ay ayon sa captain; i-check pa ang eksaktong pin.",
 "Ang pin ng <b>Cabalwa</b> ay ang Kabalwa beach road sa OpenStreetMap. Ang eksaktong resort ay depende sa mag-co-confirm (🛏️ Tulugan tab).",
 "<b>Starlite 5:00 PM Calapan → Batangas:</b> odd-hour trips ayon sa Starlite 2025–2026 schedule; walang nakitang cancellation sa Dec 28 (Dec 24, 25 at 31 lang). I-check pa.",
 "Ang km ng mga leg sa Mindoro ay galing sa <b>OpenStreetMap routing</b> (Dec 17, 2026), hal. San Jose → Bulalacao 54 km, Bulalacao → Cabalwa 26 km, Cabalwa → bayan ng Mansalay 10 km. Ang oras ay sa pace natin (45–55 km/h sa national road, 25–35 km/h sa bundok). Tingnan ang actual sa Google Maps buttons.",
 "Walang verified na Maps coordinates ang Caltex Magallanes, Ian Jole's, Nanay Goya's, MegaBuena, Sky & Shore at ang Shell stations, kaya search link ang gamit.",
 "Hindi pa confirmed: kung aling Cabalwa resort ang may bakante, kung may aircon at malamig, parking ng 4 na big bike, at check-out ng 11:00 AM. Kung walang mag-confirm bago Dec 20: LaSersita (Booking.com).",
 "Kung maiwan ng huling safe na barko sa Calapan (7:00 PM): tulog sa Destiny's Place, Calapan.",
 "Gas ₱70/L (estimate) at 20 km/L. 6 AM–6 PM lang ang Shell Mansalay (Day 2 doon ang full tank). Shell San Jose ang huling branded na gas sa Day 1.",
 "Weather: wala pang PAGASA forecast para sa Dec 27. Amihan na (simula Oct 27); 1–2 bagyo ang inaasahan ng PAGASA ngayong Disyembre. I-check simula Dec 20.",
]

strip = [
 # [emoji, place, time, km/road to next or "" ]
 ["⛽", "Meetup 1: Caltex Magallanes (full tank)", "3:45 AM", "alis 4:00 AM · ~22 km SLEX"],
 ["⛽", "Meetup 2: Petron SLEX (tapat ng Jollibee)", "4:30 AM", "~46 km · SLEX → STAR"],
 ["⛽", "Checkpoint 3: Petron STAR: FULL TANK bago RoRo", "5:25 AM", "~33 km · Batangas Port"],
 ["⛴️", "Batangas Port", "6:20 AM", "RoRo ~2.5h (Montenegro 7:30 AM) · almusal sa barko"],
 ["🏝️", "Abra de Ilog Port", "10:00 AM", "lapag at diretso · 38 km"],
 ["⛽", "Mamburao: Petron FULL TANK (gas + snack)", "10:55 AM", "76 km · Santa Cruz"],
 ["🍛", "Sablayan: Parola Park + mabilisang lunch", "12:35 PM", "84 km · Calintaan · Rizal"],
 ["⛽", "San Jose: Shell FULL TANK (alis ≤3:30 PM)", "3:05 PM", "54 km bundok · Magsaysay"],
 ["🌅", "Bulalacao: bay view + kape habang sunset", "4:55 PM", "26 km · madilim na"],
 ["🏖️", "Cabalwa, Mansalay: tulog sa WHITE SAND (aircon)", "6:25 PM", "Day 2 · sunrise sa dagat · check-out 11:00 AM · 10 km"],
 ["⛽", "Mansalay: Shell", "11:15 AM", "18 km · Roxas"],
 ["🍛", "Roxas: mabilisang lunch", "11:50 AM", "19 km · Bongabong"],
 ["🏛️", "Kuta Ruins, Bongabong", "1:00 PM", "54 km · Bansud · Gloria"],
 ["⛽", "Pinamalayan: Shell", "2:20 PM", "71 km · Socorro (Naujan Lake) · Naujan"],
 ["⛴️", "Calapan Port", "3:55 PM", "RoRo ~2h 15m (Starlite 5:00 PM) · sunset sa dagat"],
 ["🏁", "Batangas → Magallanes", "9:15 PM", "☕ coffee break sa SLEX 8:20"],
]

STRIP_LINKS = [gm("Caltex SLEX Magallanes Makati"), gm("Petron SLEX Southbound Jollibee San Pedro Laguna"), "petron_star", "batangas_port", "abra_port",
  "mamburao_townhall", "parola_park", ("Shell San Jose Occidental Mindoro", "sj_cathedral"), "bulalacao_pier", "cabalwa", "mansalay_church",
  ("Jollibee Bagumbayan Roxas Oriental Mindoro", "casa_gracias"), "kuta_ruins", ("Shell Pinamalayan Oriental Mindoro", "pinamalayan_church"), "calapan_port", None]
for _s, _l in zip(strip, STRIP_LINKS):
    if isinstance(_l, tuple): _s.append(gm_at(_l[0], pins[_l[1]]["lat"], pins[_l[1]]["lng"], 15))
    elif _l and _l in pins: _s.append(pins[_l]["url"])
    elif _l: _s.append(_l)

overview = {
 "hello": "Mindoro Loop: Abra de Ilog → Cabalwa white sand → Calapan",
 "intro": "<b>FINAL na ruta.</b> Alis <b>4:00 AM sa Caltex Magallanes</b> (meetup din sa Petron SLEX 4:30 at checkpoint sa Petron STAR 5:25 (full tank)), barko ng <b>7:30 AM papuntang Abra de Ilog</b>, tapos ang buong <b>west coast</b> (Mamburao, lunch sa Sablayan, San Jose), ang bundok ng <b>Magsaysay–Bulalacao</b>, hanggang sa <b>white sand ng Cabalwa, Mansalay</b>, kung saan tayo matutulog (aircon). Kinabukasan, <b>relax na umaga</b> at <b>check-out 11:00 AM</b>. East coast pa-norte: <b>lunch na tanaw ang dagat sa Roxas</b>, <b>Kuta Ruins</b>, at barko sa <b>Calapan ng 5:00 PM</b> (sunset sa dagat). <b>Buong isla sa 2 araw.</b>",
 "chips": [["📅 Kailan", "Dec 27–28"], ["🏍️ Riders", "4 (400cc+)"], ["📏 Takbo", "~660 km"], ["💸 Per head", "~₱9,500"]],
 "loop_url": gdir(ll("abra_port"), ll("calapan_port"), [ll("parola_park"), ll("cabalwa"), ll("kuta_ruins")]),
 "loop_label": "🗺️ Buong loop sa Google Maps: Abra de Ilog → Sablayan → Cabalwa white sand → Kuta Ruins → Calapan",
 "strip": strip,
 "alert": {"level": "red", "title": "⚠️ Pinaka-delikadong parte", "text": "<b>1) Masikip ang oras ng Day 1:</b> alis 4:00 AM, barko 7:30 AM, dating Abra ~10:00 AM. Kailangang <b>paalis ng San Jose bago 3:30 PM</b> para may liwanag sa bundok. Kapag late ang barko nang 30+ min, malamang tulog sa San Jose.<br><b>2) Bundok San Jose → Magsaysay → Bulalacao</b> (Day 1, ~3:20–4:55 PM): mahina ang signal. Kape at sunset sa Bulalacao, tapos ang huling 26 km papuntang Cabalwa ay madilim na (OK sa captain).<br><b>3) Barko:</b> holiday rush (Coast Guard alert Dec 18–Jan 5) at amihan. I-reserve ang <b>Montenegro 7:30 AM</b> (Dec 27) at <b>Starlite 5:00 PM</b> (Dec 28).<br><b>4) Naujan–Victoria</b> (Day 2 hapon): baha hotspot kapag may shear line.<br><b>5) Dilim sa SLEX/STAR:</b> Day 1 4:00–5:50 AM at Day 2 ~7:40–9 PM. Reflective vest, staggered, max 80 km/h."},
 "highlights": [
  "🏖️ <b>White sand ng Cabalwa, Mansalay</b>: overnight na may aircon, at <b>sunrise sa dagat</b>.",
  "🍛 <b>Sablayan: Parola Park</b> (Spanish-era watchtower sa tabi ng dagat) + mabilisang lunch (Jollibee o Naz FoodHouse).",
  "🌅 <b>Bulalacao Bay</b>: sunset at kape paglabas ng bundok.",
  "🌊 <b>Catalina Beach, Roxas</b>: puwedeng lunch na tanaw ang dagat (Seaside Resto Grill) kung may oras sa Day 2.",
  "🏛️ <b>Kuta Church Ruins, Bongabong (1737)</b>: kutang bato sa tabi ng daan.",
  "🌅 <b>Sunset sa dagat</b> mula sa barko pauwi (Starlite 5:00 PM).",
  "🛣️ <b>Buong isla</b>: west coast, bundok, at east coast sa 2 araw.",
 ],
 "rules": [
  "😴 8 oras na tulog bawat gabi: <b>Dec 26 tulog 6:30 PM, gising 2:30 AM</b> (4:00 AM ang alis); Dec 27 tulog 8:30 PM, gising kahit anong oras (check-out 11 AM).",
  "🌙 OK lang kahit gabi dumating sa Cabalwa, pero <b>walang dilim sa zigzag</b>: paalis ng San Jose <b>pinakahuli 3:30 PM</b>. Kape at sunset sa Bulalacao, dating sa Cabalwa ~6:25 PM. Day 2: nasa Calapan Port by 4 PM.",
  "⛽ Gas stops: <b>Caltex Magallanes</b> (full) → <b>Petron STAR (FULL bago RoRo)</b> → lapag sa Abra, diretso → <b>Petron Mamburao</b> (FULL) → <b>Shell San Jose</b> (FULL, huling branded bago bundok) → Day 2: <b>Shell Mansalay</b> (full) → <b>Shell Pinamalayan</b> (top-up).",
  "☕ <b>Coffee break tuwing ~1.5–2 oras ng takbo</b>, para gising at buhay lahat. Day 1: Mamburao (45 min pagbaba ng barko) → <b>Sablayan lunch + kape</b> → <b>San Jose ☕ bago bundok</b> → <b>Bulalacao ☕ sunset</b>. Day 2: Roxas → Kuta → <b>Pinamalayan ☕</b> → Calapan → <b>☕ SLEX northbound 8:20 PM</b>. Pinakamahabang tuloy-tuloy: <b>1h45</b>. Kung may inaantok sa gitna: senyas sa lead, hinto sa <b>pinakamalapit na ligtas na gasolinahan</b> (hindi sa gilid ng zigzag), 10 min. Bawi sa oras ng Bulalacao stop.",
  "🍛 Kainan: <b>local karinderya muna</b> (i-tap ang 🔎 Karinderya malapit dito, piliin ang may pinakamaraming review = sikat sa lugar), tapos mabilisang kainan (noodles, ihaw, fast food). Sit-down na restaurant: kung may oras lang. Subukan ang <b>adobong pugita</b>, specialty ng Occidental Mindoro.",
  "🧭 Lead = may GPX. Sweeper = pinaka-experienced. Walang iwanan.",
  "🍻 Walang alak kapag magra-ride pa.",
 ],
}

def gpx(day):
    pts = [pins[k] for k in day["route"]]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<gpx version="1.1" creator="Tonying Travels RidePlan" xmlns="http://www.topografix.com/GPX/1/1">',
           f'<metadata><name>{escape(day["tab"] + " " + day["date"])}</name><desc>{escape(day["title"])}</desc></metadata>']
    for p in pts:
        out.append(f'<wpt lat="{p["lat"]}" lon="{p["lng"]}"><name>{escape(p["name"])}</name></wpt>')
    out.append(f'<rte><name>{escape(day["tab"] + ": " + day["title"])}</name>')
    for p in pts:
        out.append(f'<rtept lat="{p["lat"]}" lon="{p["lng"]}"><name>{escape(p["name"])}</name></rtept>')
    out.append('</rte></gpx>')
    return "\n".join(out) + "\n"

day1_new = {
 "id": "d1", "tab": "D1", "date": "Linggo, Dec 27",
 "title": "Manila (alis 4:00 AM) → Batangas → RoRo 7:30 AM → Abra de Ilog → Mamburao → Sablayan → San Jose → Bulalacao → Cabalwa white sand (Mansalay)",
 "summary": {"layo": "380 km", "takbo": "8h 05m", "alis": "4:00 AM", "dating": "6:25 PM"},
 "mountain_arrival": "4:55 PM",
 "weather": "Amihan season. Ang <b>west coast</b> (Abra → San Jose) ay nasa likod ng bundok kaya kadalasang mas tuyo, pero mahangin at maalon sa dagat. I-check ang PAGASA simula <b>Dec 22</b> at ang FB page ng Montenegro/Coast Guard sa hapon ng <b>Dec 26</b> (bago matulog ng 6:30 PM). Sunrise ~6:14 AM, sunset ~5:35 PM.",
 "alert": {"level": "red", "title": "⏰ Time gates (Day 1)",
   "text": "<b>4:00 AM ang alis, kaya Montenegro 7:30 AM ang barko</b> (dating Abra ~10:00 AM). Ibig sabihin: <b>halos walang palugit</b> para may liwanag pa sa zigzag. Maikli ang bawat stop.<br><b>FULL TANK sa Petron STAR (5:25 AM) bago sumakay ng RoRo.</b><br><b>Gate 1, Batangas Port 6:20 AM:</b> nakapila na para sa Montenegro 7:30 AM. Kapag puno o cancelled: <b>Plan B via Calapan</b> (Starlite 7:00 o 9:00 AM, parehong Batangas Port).<br><b>Gate 2, San Jose: alis pinakahuli 3:30 PM.</b> Ito ang pinakamahalaga: kailangang may liwanag sa bundok ng Magsaysay → Bulalacao (labas ~4:55 PM, sunset 5:35). <b>Kapag na-late ang barko nang 30+ min, malamang lampas tayo rito</b>: tulog sa San Jose, o desisyon ng captain sa San Jose.<br><b>Gate 3, kape at sunset sa Bulalacao, tapos dating sa Cabalwa ~6:25 PM:</b> ang huling 26 km (Bulalacao → Cabalwa) ay madilim na. OK ito sa captain: sama-sama, max 50 km/h, sweep rider sa likod."},
 "rows": [
  S("3:45 AM", "⛽", "Meetup 1: Caltex SLEX Magallanes", "<b>Full tank lahat.</b> Kape, CR. Briefing 3:50. <b>Alis 4:00 AM sharp.</b> Hindi na kailangang mag-gas ulit hanggang Petron STAR.", q="Caltex SLEX Magallanes Makati"),
  LG("~22 km", "25m", "SLEX southbound", "Madilim pa. Reflective vest, staggered, max 80 km/h. Autosweep RFID kailangan."),
  S("4:30 AM", "🍔", "Meetup 2: Petron SLEX southbound, sa tapat ng Jollibee", "Ang unang Petron sa SLEX southbound (may Jollibee; ayon sa news ay nasa San Antonio, San Pedro, Laguna, tabi ng Muntinlupa; <b>i-check pa ang eksaktong pin</b>). Kape at CR lang dito (Jollibee). <b>Ang almusal ay sa barko</b> papuntang Abra. <b>Alis 4:45 AM.</b>", q="Petron SLEX Southbound Jollibee San Pedro Laguna"),
  LG("~46 km", "40m", "SLEX → STAR Tollway southbound", "Mag-umaga na pagdating sa STAR. Max 80 km/h."),
  S("5:25 AM", "⛽", "Checkpoint 3: Petron STAR Tollway southbound: FULL TANK bago RoRo", "<b>FULL TANK lahat dito</b> (huling gas bago ang barko; ~33 km na lang sa port). CR, kape, bilang ng riders. Ito ang eksaktong Petron na pinili ni captain (pin sa Google Maps). <b>Alis 5:45 AM.</b>", "petron_star"),
  LG("~33 km", "35m", "STAR → Batangas Port", "Sundin ang karatula papunta sa Batangas Port (Sta. Clara). Diretso sa vehicle/RoRo gate."),
  S("6:20 AM", "⛴️", "Batangas Port: Montenegro 7:30 AM papuntang Abra de Ilog (Gate 1)", "Motor ₱1,404 (kasama raw ang rider; i-check pa). <b>Terminal fee ₱90.</b> Mahigit 1 oras bago umalis ang barko. Tingnan ang ⛴️ RoRo card sa ibaba.", "batangas_port"),
  LG("~2.5h", "2h 30m", "RoRo (Montenegro 7:30 AM, i-check pa)", "<b>Almusal sa barko</b> (canteen ng barko, ≤₱200; magdala rin ng baon kung sakali), tapos <b>tulog</b> (maaga ang gising natin). Byahe sa dagat, hindi kasama sa takbo.", ride=False),
  S("10:00 AM", "🏝️", "Abra de Ilog Port: lapag at DIRETSO", "Pagbaba ng ramp: bilang ng riders, tapos <b>diretso na ang byahe (alis ~10:10 AM)</b>. Nag-almusal na sa barko. Sa Mamburao ang full tank, sa Sablayan ang lunch. Dito nagsisimula ang Google Maps route ng Day 1.", "abra_port"),
  LG("38 km", "45m", "National road, Abra → Mamburao", "Coastal na daan. Ingat sa tricycle at aso."),
  S("10:55 AM", "⛽", "Mamburao: Petron FULL TANK (gas + snack lang)", "<b>FULL TANK</b> (unang gas stop pagbaba ng Abra) sa Petron (National Road, Poblacion; i-check pa). CR, tubig, at <b>kape o snack to-go</b> kung gusto (nag-almusal na sa barko). 10 min lang. 161 km pa ang San Jose. <b>Alis 11:05 AM.</b> Ang lunch ay sa Sablayan.", "mamburao_townhall"),
  LG("76 km", "1h 30m", "National road, dadaan sa Santa Cruz", "Coastal at rolling na daan. Dagat sa kanan. ⚠️ May bahagi ng kalsada sa Sablayan na nai-report na hindi madaanan noong Jul 2026 (bagyong Inday). I-check pa."),
  S("12:35 PM", "🗼", "Sablayan: Parola Park (photo stop)", "Spanish-era watchtower at kanyon sa tabi ng dagat. Entrance ~₱10. Group photo, 5 min lang.", "parola_park"),
  LG("1 km", "5m", "Town road papunta sa kainan"),
  S("12:45 PM", "🍛", "LUNCH (mabilisan): Sablayan, H. Daño St", "<b>Karinderya o mabilisang kainan</b> para hindi maubos ang oras: <b>Naz FoodHouse</b> (option ni captain) o <b>Jollibee Sablayan</b> (parehong kalye), o i-tap ang <b>🔎 Karinderya malapit dito</b> sa ibaba. ≤₱250. Mag-order agad pagdating. Target 30 min. <b>☕ Kape pagkatapos kumain</b> (to-go) para hindi antukin sa 1h45 papuntang San Jose. <b>Alis 1:20 PM.</b>", q="Jollibee Sablayan Occidental Mindoro"),
  LG("84 km", "1h 45m", "National road: Sablayan → Calintaan → Rizal → San Jose", "Patag/rolling. Top-up sa Petron Calintaan kung kailangan."),
  S("3:05 PM", "⛽", "Shell San Jose: FULL TANK + ☕ coffee break (Gate 2)", "<b>FULL TANK</b> (24h ang Shell): ~80 km ang San Jose → Cabalwa na <b>walang branded na gasolinahan</b>. <b>☕ Coffee break bago bundok</b>: 1h45 na tuloy-tuloy mula Sablayan, at susunod ang pinaka-teknikal na parte. Kape habang nagpapakarga, CR, stretching, tubig. <b>Alis 3:20 PM, pinakahuli 3:30 PM</b> (para may liwanag sa bundok). Lampas 3:30: tulog sa San Jose (Plan B).", q="Shell San Jose Occidental Mindoro A. Quezon St"),
  LG("54 km", "1h 35m", "Bundok/zigzag: San Jose → Magsaysay → Bulalacao", "Pinaka-teknikal na parte. 25–35 km/h, walang overtake sa blind curve. ⚠️ <b>Hindi verified na sementado lahat</b> (DPWH repairs 2025, rider report ng lubak at dirt Mar 2025). Mahina ang signal: i-text ang GC bago pumasok."),
  S("4:55 PM", "🌅", "Bulalacao: bay view + kape habang sunset", "Labas na ng bundok! Text sa GC. Tanaw ang <b>Bulalacao Bay at mga isla</b> habang lumulubog ang araw (~5:35 PM). Kape o merienda sa malapit: mga option sa box sa ibaba, kasama ang <b>Café Francesca</b> at <b>Sadyâ</b> (options ni captain, magkalapit lang). ≤₱250. <b>I-check pa ang oras</b> ng mga kainan. <b>Alis 5:40 PM</b>, sama-sama, naka-vest.", "bulalacao_pier"),
  LG("26 km", "45m", "Bulalacao → Cabalwa (Mansalay), madilim na", "Sama-sama, low beam kapag may kasalubong, max 50 km/h, sweep rider sa likod. Bantay sa rockfall, aso at tricycle na walang ilaw. Pagdating sa Kabalwa, <b>kumanan papunta sa beach road (~1 km)</b>."),
  S("6:25 PM", "🏖️", "Check-in: Cabalwa white sand resort (ang napili sa 🛏️ Tulugan tab)", "Sky & Shore, MB Hiraya, Teresa by the Sea, PGD, MegaBuena o Alpuerto: kung sino ang nag-confirm ng <b>aircon + parking + late check-in</b>. Ipasok ang 4 na motor. <b>Tapos na ang ride.</b> Safety net: LaSersita (~4 km north).", "cabalwa"),
  S("7:00 PM", "🍛", "Dinner sa resort", "≤₱250/head (o light lang kung kumain na sa Bulalacao). Walang byahe pagkatapos. Briefing: <b>sunrise sa dagat bukas (6:14 AM), check-out 11:00 AM</b>, barko 5:00 PM sa Calapan.", "cabalwa"),
  S("9:00 PM", "😴", "Tulog by 9:00 PM", "Gising tayo mula 2:30 AM. Walang alarm bukas: 10+ oras na tulog.", "cabalwa"),
 ],
 "route": ["petron_star", "batangas_port", "abra_port", "mamburao_townhall", "parola_park", "bulalacao_pier", "cabalwa"],
 "todo": [
  "<b>Dec 26: nasa bahay by 5:30 PM, tulog 6:30 PM, gising 2:30 AM</b>, alis ng bahay 3:30 AM (8 oras na tulog + prep). Patayin ang phone notifications.",
  "Mag-reserve ng <b>Montenegro 7:30 AM</b> (Batangas → Abra) para sa 4 na motor: 0906 402 4869. I-confirm sa hapon ng Dec 26 kung tuloy ang trip. <b>Holiday rush: kapag walang slot sa 7:30 AM, Plan B via Calapan.</b>",
  "⛽ Gas plan: <b>Caltex Magallanes (full)</b> → Petron SLEX (meetup lang) → <b>Petron STAR (FULL bago RoRo)</b> → lapag sa Abra, diretso → <b>Petron Mamburao (FULL, unang gas stop)</b> → <b>Shell San Jose (FULL, huling branded bago bundok)</b>. Dala ng Autosweep RFID na may load.",
  "Dala: OR/CR, lisensya, valid ID, cash ₱3,000+, tubig at snacks (para sa San Jose → Cabalwa).",
  "<b>I-book ang Cabalwa resort bago Dec 20</b> (🛏️ Tulugan tab): aircon + parking ng 4 na big bike, <b>late check-in ~6–9 PM</b>, check-out 11 AM sa Dec 28.",
  "<b>Travel insurance sa GCash (GInsure → Travel), ~₱179, hanggang Dec 24</b> (48h rule). Steps nasa 🆘 SOS tab. I-send sa GC ang policy number.",
  "I-download ang offline map at i-import ang day-1.gpx at day-2.gpx (➕ Iba pa tab).",
 ],
 "advice": [
  "<b>Pinakamahirap na araw</b>: gising 2:30 AM + 8h 05m takbo + bundok sa hapon (~3:20–4:55 PM). Kapag may inaantok sa San Jose, <b>huwag nang pumasok sa bundok</b>: tulog sa San Jose.",
  "Walang palugit ang schedule: <b>maikli ang bawat stop</b> (gas 10–15 min, lunch 30–35 min, mabilisang kainan lang). Kapag late ang barko nang 30+ min, pag-usapan sa Abra kung tuloy sa bundok o tulog sa San Jose.",
  "Buddy system: sweeper ang pinaka-experienced, lead ang may GPX.",
 ],
 "ferry": {"title": "⛴️ RoRo schedule: Batangas → Abra de Ilog (Linggo, Dec 27)",
  "intro": "Galing sa 2026 schedules (nakuha Dec 9 at Dec 16, 2026). <b>I-check pa</b> sa operator. ~2.5h ang byahe. Terminal fee sa Batangas: ₱90.",
  "lines": [
   {"tag": "✅ MAIN", "name": "Montenegro Lines", "fare": "Motor ₱1,404", "tel": "0906 402 4869", "book": [["ORAS / online reservation (info)", "https://pamasahe.com/posts/montenegro-shipping-lines-implements-mandatory-online-reservation-at-batangas-and-lucena-ports"], ["Barkota", "https://www.barkota.com/"]],
    "times": "3:00 AM · <b>7:30 AM ← target natin</b> (dating ~10:00 AM) · 11:30 AM (huli na) · 4:00 PM · 8:00 PM · 11:30 PM",
    "note": "Kasama raw ang rider sa motor fare. Nov 6, 2026 advisory: normal ang 6 na trips. <b>Kapag puno o cancelled ang 7:30 AM: Plan B via Calapan.</b> Ang 11:30 AM ay huli na (dilim sa zigzag)."},
   {"tag": "🔁 BACKUP", "name": "Island Water", "fare": "Motor ₱1,550", "tel": "0956 513 7324", "book": [["Schedule (Pamasahe)", "https://pamasahe.com/routes/batangas-abra-de-ilog-island-water-schedule-fares"]],
    "times": "<b>12:30 AM</b> · 4:30 PM (ang 9:00 AM ay weekdays lang)",
    "note": "Hindi tugma sa 4:00 AM na alis natin. Madalas ma-cancel, kaya tawagan muna."},
   {"tag": "🔁 BACKUP", "name": "Starhorse Shipping", "fare": "Motor ₱1,728",
    "times": "1:00 AM lang (hindi tugma sa 4:00 AM na alis)",
    "note": "Bumalik ang byahe noong Jul 10, 2026. ~3h. I-check pa."},
   {"tag": "🅱️ PLAN B", "name": "Starlite Ferries → Calapan (ibang port sa Mindoro)", "fare": "Motor ₱1,580", "tel": "0956 884 9497", "book": [["Starlite (official site)", "https://starliteferries.com/"]],
    "times": "5:00 · <b>7:00 AM</b> · 9:00 AM ... (Batangas → Calapan, kada ~2 oras)",
    "note": "Kung puno o cancelled ang Montenegro 7:30 AM: Starlite 7:00 o 9:00 AM papuntang Calapan → east coast → Mansalay → Cabalwa (~166 km, walang bundok). Dating ~2:30–4:30 PM."}
  ],
  "steps_title": "🎟️ Paano mag-book at mag-board (Batangas Port, umaga)",
  "steps": [
   "<b>Bago ang ride:</b> tumawag sa <b>Montenegro Batangas (0906 402 4869)</b> at ipa-reserve ang 4 na motor sa <b>7:30 AM ng Dec 27</b>. Ang PPA ORAS ay pang-pasahero lang.",
   "<b>Dalhin:</b> original + photocopy ng <b>OR/CR</b>, lisensya, valid ID, at cash.",
   "<b>Dumating 6:20 AM</b> (full tank na mula sa Petron STAR) (mahigit 1 oras bago umalis). Sa <b>vehicle/RoRo gate</b> pumasok at sundin ang marshal.",
   "<b>Bayad:</b> terminal fee <b>₱90</b> bawat tao, tapos ang RoRo ticket ng motor. Ipakita ang OR/CR.",
   "<b>Ramp:</b> 1st gear, dahan-dahan, isa-isa. <b>Car deck:</b> engine off, naka-gear, itatali ng crew.",
   "<b>Akyat sa passenger deck at MATULOG.</b> Mag-alarm ng 9:40 AM.",
   "<b>Sa Abra:</b> hintaying kalasin ang tali, dahan-dahan pababa ng ramp, bilangin ang riders, <b>diretso na ang byahe</b> (alis ~10:10 AM)."
  ],
  "outlets_title": "📍 Saan bibili ng ticket (Day 1) · naka-pin sa Google Maps",
  "outlets_intro": "Sa <b>port counter</b> binabayaran ang motor (RoRo/rolling cargo). Ang mga online site ay pang-pasahero lang kadalasan. <b>Huwag magbayad sa FB page o GCash ng hindi kilalang tao</b>: sa opisyal na counter o opisyal na site lang. Ang mga numero na may 'i-check pa' ay galing sa directory, hindi sa opisyal na site.",
  "outlets": [
   {"name": "Montenegro Lines: Batangas Port office (MAIN, 7:30 AM)", "note": "Old PPA Admin Building, Sta. Clara, Batangas City (sa loob ng Batangas Port). Dito ang reservation at bayad ng motor. Alt na landline: (043) 723 6980 (i-check pa).", "tel": "0906 402 4869", "map": gm("Montenegro Shipping Lines Batangas Port Office Old PPA Building Santa Clara Batangas City")},
   {"name": "Starlite Ferries: Batangas ticketing (Plan B papuntang Calapan)", "note": "Batangas Port Access Road, Brgy. Sta. Clara, Batangas City. Para sa motor na hindi makita sa online booking: email <b>starlite@chelseacustomercare.ph</b> (galing sa official site).", "tel": "0956 884 9497", "map": gm("Starlite Ferries Batangas Port Santa Clara Batangas City"), "links": [["Starlite official site", "https://starliteferries.com/"]]},
   {"name": "Montenegro Lines: Abra de Ilog Port office (pagbaba)", "note": "Matabang Port, Abra de Ilog. Dito magtanong kung may problema sa pagbaba o pabalik. Number galing sa directory (i-check pa).", "tel": "0916 333 1288", "map": gm("Montenegro Shipping Lines Abra de Ilog Port Matabang")},
   {"name": "Online (pasahero lang): Barkota", "note": "Kilalang online ferry booking sa PH. Ayon sa FAQ nila, ilang shipping line lang ang may cargo booking, kaya <b>ang motor ay sa port counter pa rin</b>.", "links": [["Barkota", "https://www.barkota.com/"]]},
  ],
  "foot": "⚠️ <b>Kapag puno o cancelled ang 7:30 AM:</b> huwag nang hintayin ang 11:30 AM (dilim sa zigzag). Sumakay sa <b>Starlite 7:00 o 9:00 AM papuntang Calapan</b> (parehong Batangas Port) at bumaba sa east coast papuntang Cabalwa."},
 "plan_b": "<b>Puno o cancelled ang Montenegro 7:30 AM:</b> Starlite 7:00 o 9:00 AM papuntang <b>Calapan</b> → Pinamalayan → Mansalay → Cabalwa (~166 km, walang bundok, dating ~2:30–4:30 PM). Pareho pa rin ang tulugan. <b>Late ang barko o mabagal sa daan:</b> tuloy pa rin sa Cabalwa (OK kahit gabi dumating; sabihan ang resort). Basta <b>paalis ng San Jose bago 3:30 PM</b> para may liwanag sa zigzag. <b>Lampas 3:30 PM, malakas ang ulan, o may inaantok:</b> tulog sa San Jose (Prince o G&B Transient House, nasa 🏨 Backup). Dinner: <b>Galleria Pizza House</b> (Airport Road, may roof deck na tanaw ang dagat, ayon sa isang local blog; i-check pa) o <b>Kusina ni Lea</b> (aircon, seafood). Tumawid sa umaga ng Dec 28 at diretso na sa Day 2. <b>Inaantok ang isang rider:</b> tumigil, 20 min power nap, kape. Walang iwanan.",
 "gpx": "day-1.gpx",
 "gmaps": [
  {"label": "🗺️ Day 1: Abra de Ilog Port → Mamburao → Parola Park (Sablayan) → Bulalacao → Cabalwa white sand", "main": True,
   "url": gdir(ll("abra_port"), ll("cabalwa"), [ll("mamburao_townhall"), ll("parola_park"), ll("bulalacao_pier")])},
  {"label": "🅱️ Plan B (puno ang 7:30 AM): Calapan Port → Pinamalayan → Mansalay → Cabalwa", "url": gdir(ll("calapan_port"), ll("cabalwa"), [ll("pinamalayan_church"), ll("mansalay_church")])},
  {"label": "🛣️ Manila leg: Caltex Magallanes → Petron SLEX → Petron STAR → Batangas Port", "url": gdir(MAGALLANES, ll("batangas_port"), ["Petron SLEX Southbound San Pedro Laguna", ll("petron_star")])},
 ],
 "sos": [
  {"name": "Emergency", "tel": "911", "note": "Pulis, ambulansya, bumbero"},
  {"name": "Montenegro Lines, Batangas", "tel": "0906 402 4869", "note": "Kung late/cancelled ang 7:30 AM"},
  {"name": "Occ. Mindoro Provincial Hospital, Mamburao", "tel": "0998 266 6108", "note": "Hotline mula sa FB page ng ospital (i-check pa)", "q": "Occidental Mindoro Provincial Hospital Mamburao"},
  {"name": "San Sebastian District Hospital, Sablayan", "tel": "0950 039 4645", "note": "Galing sa provincial hotline list", "q": "San Sebastian District Hospital Sablayan"},
  {"name": "San Jose District Hospital", "tel": "0939 920 7693", "note": "Bago pumasok sa bundok ng Magsaysay", "q": "San Jose District Hospital Occidental Mindoro"},
  {"name": "OM Southern District Hospital, Roxas", "tel": "0962 128 1080", "note": "Pinakamalapit mula Bulalacao hanggang Mansalay. Alt: 0936 308 5380", "pin": "omsdh_roxas"},
 ],
}

day1 = day1_new

# ---------- FOOD / CAFE suggestions per stop (names = clickable Google Maps links) ----------
def _fl(name, where, note="", url=None, near=None, z=15):
    if not url:
        url = gm_at(name + ", " + where, pins[near]["lat"], pins[near]["lng"], z) if near else gm(name + ", " + where)
    return "• <a href='" + url + "' target='_blank' rel='noopener'><b>" + name + "</b></a>" + (" · " + note if note else "")
def FOOD(near, opened, *items):
    rows = "<br>".join(_fl(*(list(it) + [None] * (4 - len(it))), near=near) for it in items)
    near_btns = ""
    if near:
        la, lo = pins[near]["lat"], pins[near]["lng"]
        near_btns = ("<div class='nearby'><a class='nb' href='" + gm_at("carinderia", la, lo, 15) + "' target='_blank' rel='noopener'>🔎 Karinderya malapit dito</a>"
                     "<a class='nb' href='" + gm_at("coffee", la, lo, 15) + "' target='_blank' rel='noopener'>☕ Kapihan malapit dito</a></div>")
    return ("<details class='food'" + (" open" if opened else "") + "><summary>🍽️ Kainan / kapihan dito (" + str(len(items)) + ")</summary>"
            "<div class='fl'>" + near_btns + rows + "<div class='fnote'>🔎 = totoong karinderya sa mapa (piliin ang maraming review). ⚡ = mabilis. I-tap ang pangalan = Google Maps. Oras at presyo: <b>i-check pa</b>.</div></div></details>")
QUICK = "⚡ mabilis"
FOOD_BY_STOP = {
 "☕ Coffee break: unang Petron/Shell": FOOD(None, False, ("Petron o Shell SLEX northbound", "SLEX Northbound, Laguna", "kape + CR sa loob ng gas station; walang lalabas ng expressway")),
 "Meetup 2: Petron SLEX": FOOD(None, False, ("Jollibee Petron SLEX", "SLEX Southbound, San Pedro, Laguna", "kape at CR; ang almusal ay sa barko")),
 "Mamburao: Petron FULL TANK": FOOD("mamburao_townhall", False,
     ("Louise House of Noodles", "Mamburao", QUICK + " · noodles · ⭐ option ni captain", "https://maps.app.goo.gl/oLXcSY5PSkpxDPgQ8"),
     ("NAP's Restaurant", "Mamburao, Occidental Mindoro", "Filipino; isa sa pinakamagaling sa bayan (Mamburao tourism)")),
 "LUNCH (mabilisan): Sablayan": FOOD("naz_foodhouse", True,
     ("Naz FoodHouse", "Sablayan", QUICK + " · lutong-bahay · ⭐ option ni captain", "https://maps.app.goo.gl/R8QqSNRj4EvhmUzt9"),
     ("Jollibee Sablayan", "West Coast Road cor H. Dano, Sablayan, Occidental Mindoro", QUICK + " · fast food, parehong kalye"),
     ("Kafé Point", "Sablayan, Occidental Mindoro", "☕ kape to-go pagkatapos kumain (Trip.com listing)"),
     ("BigBrew Sablayan", "Sablayan, Occidental Mindoro", "☕ mabilis, iced coffee"),
     ("Camalig Restaurant", "Sablayan, Occidental Mindoro", "sit-down (mas matagal); pinakamagaling sa bayan ayon sa Lonely Planet")),
 "Shell San Jose": FOOD("sj_cathedral", False,
     ("Baybees Coffee Shop", "San Jose, Occidental Mindoro", "☕ local coffee shop malapit sa beach (Wikivoyage)"),
     ("Diko's House Of Roasted Chicken And Grilled Ribs", "San Jose, Occidental Mindoro", QUICK + " · local ihaw, to-go"),
     ("Dong's Lechon", "San Jose, Occidental Mindoro", QUICK + " · local lechon, to-go"),
     ("Jollibee San Jose", "San Jose, Occidental Mindoro", QUICK + " · kape/to-go para sa bundok"),
     ("Kusina ni Lea", "San Jose, Occidental Mindoro", "aircon, seafood; 6 AM–12 MN (Trip.com)")),
 "Bulalacao: bay view": FOOD("bulalacao_pier", True,
     ("Café Francesca", "Bulalacao", QUICK + " · kape · ⭐ option ni captain", "https://maps.app.goo.gl/jUYr4L6uTgLNTqL26"),
     ("Sadyâ", "Bulalacao", QUICK + " · ⭐ option ni captain", "https://maps.app.goo.gl/TyHMGUmKQtyc55nf7"),
     ("Dimpols Resto", "Cawakat, Bulalacao, Oriental Mindoro", "Filipino")),
 "Dinner sa resort": FOOD("cabalwa", False,
     ("LaSersita Casitas & Water Spa Beach Resort", "Mansalay, Oriental Mindoro", "may restaurant; ~4 km north kung sarado ang kusina ng resort"),
     ("Nature's Gift Garden Resto", "Western Nautical Highway, Mansalay, Oriental Mindoro", "Filipino; wala pang review")),
 "LUNCH (mabilisan): Roxas": FOOD("casa_gracias", True,
     ("Jollibee Roxas", "Bagumbayan, Roxas, Oriental Mindoro", QUICK + " · fast food · 👍 suggestion ko"),
     ("Seaside Resto Grill", "Catalina Beach, Roxas, Oriental Mindoro", "🌊 tanaw ang dagat; sit-down (mas matagal)"),
     ("Casa Gracia's Restaurant", "Catalina Beach, Roxas, Oriental Mindoro", "🌊 parehong beach; sit-down")),
 "Kuta Church Ruins": FOOD("kuta_ruins", False,
     ("Bongabong View Hotel & Restaurant", "Poblacion, Bongabong, Oriental Mindoro", "'scenic views' ayon sa provincial tourism"),
     ("ViKing Grill", "Bongabong, Oriental Mindoro", "ihaw")),
 "Shell Pinamalayan + ☕": FOOD("pinamalayan_church", False,
     ("Mang Inasal Pinamalayan", "Pinamalayan, Oriental Mindoro", QUICK + " · ihaw; pinakamalaking branch sa Mindoro daw"),
     ("Circle Food Center", "Pinamalayan, Oriental Mindoro", QUICK + " · budget, Asian dishes"),
     ("Nanay Goya's Garden Restaurant", "Pinamalayan, Oriental Mindoro", "sit-down; tawagan muna: 0999 152 5037"),
     ("Hightown Cafe", "Pola, Oriental Mindoro", "☕🌊 kape na tanaw ang dagat (Rappler); kung may oras lang")),
 "Calapan Port": FOOD("calapan_port", True,
     ("Mabuhay Panciteria", "85 Ramirez St, Calapan City, Oriental Mindoro", QUICK + " · local pancit house, kilala sa Calapan"),
     ("Starbites Restaurant", "Calapan City, Oriental Mindoro", "restaurant ng Starlite mismo"),
     ("Café del Jardin", "Calapan City, Oriental Mindoro", "aircon; pinakamagaling sa Calapan ayon sa Lonely Planet (~2 km)"),
     ("Vencio's Garden Seafood Cafe", "J.P. Rizal St, Tawiran, Calapan City", "seafood")),
}
def add_food(day):
    for r in day["rows"]:
        if r["type"] != "stop": continue
        for k, html in FOOD_BY_STOP.items():
            if r["name"].startswith(k):
                r["note"] += html; break
add_food(day1); add_food(day2)
NEAR_Q = {"Shell San Jose": "sj_cathedral", "LUNCH (mabilisan): Sablayan": "naz_foodhouse", "LUNCH (mabilisan): Roxas": "casa_gracias",
          "Shell Pinamalayan + ☕": "pinamalayan_church"}
for _d in (day1, day2):
    for r in _d["rows"]:
        if r["type"] == "stop" and r.get("q") and not r.get("pin"):
            k = next((v for kk, v in NEAR_Q.items() if r["name"].startswith(kk)), None)
            r["url"] = gm_at(r["q"], pins[k]["lat"], pins[k]["lng"], 15) if k else gm(r["q"])
day1["iso"] = "2026-12-27"; day2["iso"] = "2026-12-28"

days = [day1, day2]
trip = {
 "meta": {"title": "December 27–28 · Mindoro Loop", "subtitle": "Dec 27–28, 2026 · FINAL: Abra de Ilog → Cabalwa white sand (Mansalay) → Calapan · Day 2 check-out 11 AM",
          "assumptions": assumptions, "pdf": "mindoro-loop-ride.pdf", "footer": "Tonying Travels RidePlan · ginawa Dec 8, 2026 · audited Dec 9, 2026 · updated Dec 17, 2026 (final: via Abra → Cabalwa → Calapan) · i-check ulit ang weather at barko bago umalis"},
 "overview": overview, "days": days, "hotels": hotels, "budget": budget, "safety": safety,
 "offline": offline, "insurance": insurance, "content": content, "sources": sources, "pins": pins,
 "sleep_checks": [
  {"label": "Bago ang ride (Dec 26, tulog nang maaga)", "arrive": "5:30 PM", "depart": "3:30 AM"},
  {"label": "Gabi 1 (Dec 27, Cabalwa white sand)", "arrive": "6:25 PM", "depart": "11:00 AM"},
 ],
 "gpx": {d["id"]: gpx(d) for d in days},
}

json.dump(trip, open(os.path.join(OUT, "trip.json"), "w"), ensure_ascii=False, indent=1)
for d in days:
    open(os.path.join(OUT, d["gpx"]), "w").write(trip["gpx"][d["id"]])

tpl = open(os.path.join(os.path.dirname(__file__), "template.html")).read()
data = json.dumps(trip, ensure_ascii=False).replace("</", "<\\/")
DESC = "2-day big bike Mindoro loop: Batangas ⛴️ Abra de Ilog → Sablayan → San Jose → Bulalacao → Cabalwa white sand (Mansalay) → Kuta Ruins → Calapan ⛴️ Batangas. Timeline, Google Maps, barko, tulugan, budget at SOS."
OG = os.environ.get("OG_IMAGE", "")
ogtag = (f'<meta property="og:image" content="{OG}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n') if OG else ""
html = tpl.replace("__TITLE__", trip["meta"]["title"]).replace("__DESC__", DESC).replace("__OGIMG__", ogtag).replace("__TRIP_JSON__", data)
open(os.path.join(OUT, f"{SLUG}-ride.html"), "w").write(html)
print("built", len(html) // 1024, "KB")
