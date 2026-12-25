"""Simple, large-print itinerary PDF (madaling basahin, pang-senior / pang-print).

Reads ../trip.json (run build.py first) and writes:
  ../mindoro-loop-itinerary.html
  ../mindoro-loop-itinerary.pdf  (via Playwright/Chromium)
"""
import html
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
T = json.load(open(os.path.join(OUT, "trip.json")))

KEEP = re.compile(r"Alis|FULL TANK|Gate|cutoff|pinakahuli|Target|almusal|barko|Tulog|check-out|Check-in", re.I)


def text(s):
    s = re.sub(r"<br\s*/?>", " ", s or "")
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


def short(note):
    """First sentence + sentences with times/gates, so the page stays short."""
    body = (note or "").split("<details")[0]
    sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text(body)) if x.strip()]
    keep = sents[:1] + [x for x in sents[1:] if KEEP.search(x)]
    out = re.sub(r",? o i-tap ang .*? sa ibaba", "", " ".join(keep))
    return out if len(out) <= 260 else out[:257].rsplit(" ", 1)[0] + "…"


def foods(note):
    box = (note or "").split("<details", 1)
    if len(box) < 2:
        return []
    names = re.findall(r"<a [^>]*><b>(.*?)</b></a>", box[1])
    return [html.unescape(n) for n in names][:3]


def tel_link(t):
    return f"<a href='tel:{re.sub(r'[^0-9+]', '', t)}'>{html.escape(t)}</a>"


def day_html(d):
    rows = []
    for r in d["rows"]:
        if r["type"] == "stop":
            f = foods(r["note"])
            url = (T["pins"].get(r.get("pin") or "", {}) or {}).get("url") or r.get("url") or ""
            name = html.escape(r["name"])
            if url:
                name = f"<a href='{html.escape(url)}'>{name}</a>"
            rows.append(
                "<tr class='stop'><td class='t'>" + html.escape(r["time"]) + "</td><td>"
                + "<div class='n'>" + r.get("emoji", "📍") + " " + name + "</div>"
                + "<div class='d'>" + html.escape(short(r["note"])) + "</div>"
                + ("<div class='f'>🍽️ Kainan: " + html.escape(" · ".join(f)) + "</div>" if f else "")
                + "</td></tr>")
        else:
            road = html.escape(text(r.get("road", "")))
            rows.append("<tr class='leg'><td></td><td>⬇️ " + html.escape(r["km"]) + " · " + html.escape(r["time"])
                        + (" · " + road if road else "") + "</td></tr>")
    s = d["summary"]
    sos = "".join("<li><b>" + html.escape(i["name"]) + "</b>: " + tel_link(i["tel"]) + "</li>"
                  for i in d.get("sos", []) if i.get("tel"))
    return (
        "<section><h1>" + html.escape(d["tab"]) + " · " + html.escape(d["date"]) + "</h1>"
        + "<p class='big'>" + html.escape(d["title"]) + "</p>"
        + "<div class='sum'><span>🚀 Alis: <b>" + html.escape(s["alis"]) + "</b></span><span>🏁 Dating: <b>"
        + html.escape(s["dating"]) + "</b></span><span>📏 " + html.escape(s["layo"]) + "</span><span>🏍️ "
        + html.escape(s["takbo"]) + " takbo</span></div>"
        + "<table>" + "".join(rows) + "</table>"
        + "<div class='box'><b>🅱️ Plan B</b><br>" + html.escape(text(d.get("plan_b", ""))) + "</div>"
        + ("<div class='box red'><b>📞 Tawagan kung kailangan</b><ul>" + sos + "</ul></div>" if sos else "")
        + "</section>")


CSS = """
@page{size:A4;margin:14mm 13mm}
body{font-family:-apple-system,"Segoe UI",Roboto,Arial,sans-serif;font-size:17pt;line-height:1.35;color:#111}
h1{font-size:28pt;margin:0 0 4pt;color:#0b5c6b}
.big{font-size:17pt;margin:0 0 8pt}
.sum{display:flex;flex-wrap:wrap;gap:6pt 18pt;background:#fff7e8;border:2pt solid #0b5c6b;border-radius:10pt;padding:8pt 12pt;margin:0 0 10pt}
table{width:100%;border-collapse:collapse}
tr.stop td{border-top:1.5pt solid #ccc;padding:7pt 4pt;vertical-align:top}
tr.stop{break-inside:avoid}
td.t{width:30mm;font-weight:900;font-size:19pt;color:#0b5c6b;white-space:nowrap}
.n{font-weight:900;font-size:18pt}
.n a{color:#111}
.d{font-size:15pt;margin-top:2pt}
.f{font-size:14pt;margin-top:3pt;color:#9a3412}
tr.leg td{font-size:13pt;color:#555;padding:2pt 4pt 4pt}
.box{border:2pt solid #b7791f;background:#fffbeb;border-radius:10pt;padding:9pt 12pt;margin:12pt 0 0;font-size:15pt;break-inside:avoid}
.box.red{border-color:#b42318;background:#fff1f0}
.box ul{margin:4pt 0 0;padding-left:20pt}
a{color:#0b5c6b}
section{break-after:page}
.cover h1{font-size:34pt}
.cover li{margin:6pt 0}
.huge{font-size:40pt;font-weight:900;color:#b42318;text-align:center;border:3pt solid #b42318;border-radius:14pt;padding:8pt;margin:12pt 0}
"""

cover = (
    "<section class='cover'><h1>🏍️ " + html.escape(T["meta"]["title"]) + "</h1>"
    + "<p class='big'>Simpleng itinerary, malalaking letra. I-print o i-save sa phone.</p>"
    + "<ul>"
    + "".join("<li><b>" + html.escape(d["tab"]) + " · " + html.escape(d["date"]) + ":</b> alis "
              + html.escape(d["summary"]["alis"]) + ", dating " + html.escape(d["summary"]["dating"]) + "</li>"
              for d in T["days"])
    + "</ul>"
    + "<div class='box'><b>📌 Tandaan</b><ul>"
    + "<li>Ang <b>almusal sa Day 1 ay sa barko</b> (Montenegro 7:30 AM, Batangas → Abra de Ilog).</li>"
    + "<li>May <b>☕ coffee break tuwing 1.5–2 oras</b>. Kung inaantok o pagod: sabihan agad ang lead.</li>"
    + "<li>Uminom ng tubig sa bawat stop. Dalhin ang maintenance na gamot at ID.</li>"
    + "<li>Mag-share ng <b>live location</b> sa group chat.</li>"
    + "</ul></div>"
    + "<div class='huge'>🆘 Emergency: " + tel_link("911") + "</div>"
    + "<p style='font-size:13pt'>Kumpletong app (mapa, directions, hotel, RoRo): "
    + "<a href='https://claude.ai/artifact/NK6TFnubjptQhHytEd7xpt'>claude.ai/artifact/NK6TFnubjptQhHytEd7xpt</a></p>"
    + "</section>")

page = ("<!DOCTYPE html><html lang='tl'><head><meta charset='utf-8'><title>Itinerary · "
        + html.escape(T["meta"]["title"]) + "</title><style>" + CSS + "</style></head><body>"
        + cover + "".join(day_html(d) for d in T["days"]) + "</body></html>")

src = os.path.join(OUT, "mindoro-loop-itinerary.html")
pdf = os.path.join(OUT, "mindoro-loop-itinerary.pdf")
open(src, "w").write(page)
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
      "await p.goto('file://'+process.argv[1]);await p.pdf({path:process.argv[2],format:'A4',printBackground:true,"
      "displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style=\"font-size:10px;width:100%;"
      "text-align:center;color:#666\">Mindoro Loop · Dec 27–28 · page <span class=\"pageNumber\"></span>/"
      "<span class=\"totalPages\"></span></div>',margin:{top:'14mm',bottom:'16mm',left:'13mm',right:'13mm'}});"
      "await b.close()})()")
subprocess.run(["node", "-e", js, src, pdf], check=True)
print("wrote", pdf)
