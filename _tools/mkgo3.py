# Rebuilds the map part of go.html (Dec 31, 2026).
# - Close-up map: the brochure's inside map, copied line for line from the design
#   (roads, river, pins 1-16 at the same spots), redrawn as one SVG so it scales on a phone.
# - State map: recolored to match print. Amber letters = on the brochure. Dark red = online only.
# - Pins link to their stop in the list. Stop 16 renamed "Collapsed Mine Shaft".
# Run once. It refuses to run twice (looks for id="close-map").
import re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
go = root / "go.html"
css = root / "assets" / "site.css"
design = pathlib.Path(sys.argv[1]).read_text()  # Brochure-Inside.dc.html

s = go.read_text()
assert 'id="close-map"' not in s, "already rebuilt"

# ---------- 1. close-up map, from the brochure ----------
m = re.search(r'<svg aria-hidden="true" width="292" height="640" viewBox="0 0 292 640"[^>]*>(.*?)</svg>', design, flags=re.S)
assert m, "brochure map drawing not found"
paths = m.group(1)
assert paths.count("<path") == 9, paths.count("<path")

INK, AMBER, CREAM, ROAD, HALO = "#0E0E0F", "#E0A43A", "#EFE5C8", "#CDBF9E", "#0E0E0F"
SANS = "'Source Sans 3',Figtree,Arial,sans-serif"
out = [paths]

def shield(x, y, w, h, label, solid):
    if solid:
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{CREAM}" stroke="{HALO}" stroke-width="2"/>'
                f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="700" fill="{INK}">{label}</text>')
    return (f'<rect x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="{h-1.5}" rx="4" fill="{HALO}" stroke="{ROAD}" stroke-width="1.5"/>'
            f'<text x="{x+w/2}" y="{y+h/2+3.6}" text-anchor="middle" font-family="{SANS}" font-size="10" font-weight="700" fill="{ROAD}">{label}</text>')

out += [shield(213, 28, 22, 15, "60", False), shield(51, 510, 24, 16, "19", True),
        shield(147, 104, 24, 16, "19", True), shield(92, 244, 22, 15, "16", False)]

out.append(f'<text x="169" y="474" font-family="{SANS}" font-size="11" font-style="italic" font-weight="600" letter-spacing="2" fill="#6FA3B8" stroke="{HALO}" stroke-width="3" paint-order="stroke">NEW RIVER</text>')

for x, y, t in [(246, 431, "30 min"), (167, 335, "35 min"), (205, 196, "35 min"), (131, 81, "30 min"), (6, 57, "40 min"), (57, 603, "25 min")]:
    out.append(f'<text x="{x+3}" y="{y+10.5}" font-family="{SANS}" font-size="11" font-weight="700" fill="{AMBER}" stroke="{HALO}" stroke-width="4" paint-order="stroke">{t}</text>')

for x, y, t in [(1, 248, "OAK HILL"), (4, 176, "FAYETTEVILLE"), (214, 56, "ANSTED"), (75, 568, "BECKLEY")]:
    out.append(f'<text x="{x}" y="{y+11.5}" font-family="Cinzel,Georgia,serif" font-size="12" letter-spacing="1" fill="#8E8C87">{t}</text>')

NAMES = {1: "Hank Williams Memorial", 2: "Hank's Last Stop", 3: "Whipple Company Store", 4: "Mount Hope",
         5: "Layland Mine Memorial", 6: "New River Gorge Bridge", 7: "Kaymoor", 8: "Thurmond", 9: "Nuttallburg",
         10: "Hawks Nest", 11: "The Mystery Hole", 12: "Glen Ferris Inn", 13: "Beckley Exhibition Coal Mine",
         14: "Haunted Fayetteville", 15: "The Sodder Billboard", 16: "Collapsed Mine Shaft"}
PINS = {14: (106, 204), 15: (75, 131), 16: (5, 306), 1: (76, 306), 2: (74, 362), 3: (31, 331), 4: (60, 421),
        5: (255, 406), 6: (137, 158), 7: (153, 191), 8: (140, 331), 9: (178, 192), 10: (104, 77), 11: (83, 62),
        12: (13, 32), 13: (30, 599)}
assert len(PINS) == 16
# every pin position must be the one in the brochure file
for n, (x, y) in PINS.items():
    assert re.search(rf'left:{x}px;top:{y}px;width:22px;height:22px;[^>]*>{n}</div>', design), n

for n in [14, 15, 16, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]:
    x, y = PINS[n]; cx, cy = x + 11, y + 11
    ring = f'<circle cx="{cx}" cy="{cy}" r="15" fill="#EDEBE6"/>' if n == 1 else ""
    out.append(f'<a href="#stop-{n}" aria-label="Stop {n}: {NAMES[n]}">{ring}<circle cx="{cx}" cy="{cy}" r="13" fill="{HALO}"/>'
               f'<circle cx="{cx}" cy="{cy}" r="11" fill="{AMBER}"/>'
               f'<text x="{cx}" y="{cy+4.2}" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{INK}">{n}</text></a>')

out.append(f'<text x="105" y="321" font-family="{SANS}" font-size="12" font-weight="700" fill="#EDEBE6" stroke="{HALO}" stroke-width="3" paint-order="stroke">Dark Holler · you are here</text>')

close_svg = ('<svg class="map" viewBox="-6 -6 304 652" role="img" aria-label="Close-up map of the sixteen brochure stops around Oak Hill, '
             'Fayetteville and the New River Gorge. The numbers match the printed brochure.">' + "".join(out) + "</svg>")
legend = ('<p class="maplegend"><span><i class="ln river"></i>River</span><span><i class="ln road"></i>Road</span>'
          '<span>Not to scale</span></p>')
close_block = (f'<h3 class="grp" id="close-map">Close to Dark Holler <small>the same map as the brochure</small></h3>\n'
               f'    <div class="mapbox print close">{close_svg}{legend}</div>\n'
               f'    <p class="note">Tap a number to read about that stop. The minutes on the map are drive times from our front door. They are our best guess, so check your own map.</p>\n')

# ---------- 2. state map, recolored ----------
m = re.search(r'<div class="mapbox"><svg class="map" viewBox="0 0 760 685".*?</svg></div>', s, flags=re.S)
assert m
old_state = m.group(0)
st = old_state

# the five small dots for the close stops go; a dashed amber circle marks the close-up area instead
st, n = re.subn(r'<circle cx="[\d.]+" cy="[\d.]+" r="5" fill="#e8dfc8" opacity="\.75"/>', "", st); assert n == 5, n

def letter_pin(mm):
    cx, cy, r, L = mm.group("cx"), mm.group("cy"), mm.group("r"), mm.group("L")
    cyf = float(cy)
    if r == "14":   # on the brochure
        body = (f'<circle cx="{cx}" cy="{cy}" r="14" fill="{AMBER}" stroke="{HALO}" stroke-width="2"/>'
                f'<text x="{cx}" y="{cyf+5.3:.1f}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="{INK}">{L}</text>')
    else:           # online only
        body = (f'<circle cx="{cx}" cy="{cy}" r="13" fill="#8E1B1B" stroke="#EDEBE6" stroke-width="1.5"/>'
                f'<text x="{cx}" y="{cyf+4.8:.1f}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="#F3EEE2">{L}</text>')
    return f'<a href="#stop-{L}" aria-label="Stop {L}">{body}</a>'

st, n = re.subn(r'<circle cx="(?P<cx>[\d.]+)" cy="(?P<cy>[\d.]+)" r="(?P<r>14|12)" fill="#(?:e8dfc8|121413)"(?: stroke="#e8dfc8" stroke-width="2")?/>'
                r'<text [^>]*>(?P<L>[A-P])</text>', letter_pin, st)
assert n == 16, n

old_home = '<circle cx="235.7" cy="524.1" r="11" fill="#dba54a" stroke="#090a0a" stroke-width="3"/><text x="222" y="503" text-anchor="end" font-family="Libre Baskerville,serif" font-size="21" fill="#ece8df">Dark Holler</text>'
assert old_home in st
new_home = (f'<a href="#close-map" aria-label="Dark Holler and the sixteen close stops: see the close-up map">'
            f'<circle cx="238" cy="527" r="42" fill="{HALO}" fill-opacity=".55" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 5"/>'
            f'<circle cx="235.7" cy="524.1" r="11" fill="{HALO}" stroke="#EDEBE6" stroke-width="3"/><circle cx="235.7" cy="524.1" r="5" fill="#EDEBE6"/>'
            f'<text x="238" y="553" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="700" fill="{AMBER}">1–16</text></a>'
            f'<text x="192" y="497" text-anchor="end" font-family="Cinzel,Georgia,serif" font-size="17" font-weight="700" letter-spacing="2" fill="#EDEBE6" stroke="{HALO}" stroke-width="4" paint-order="stroke">DARK HOLLER</text>')
st = st.replace(old_home, new_home)
st = st.replace('<div class="mapbox">', '<div class="mapbox print">')
st = st.replace('aria-label="Map of West Virginia with Dark Holler marked at Oak Hill and a lettered pin for each stop farther away."',
                'aria-label="Map of West Virginia with Dark Holler marked at Oak Hill and a lettered pin for each stop farther away. Amber letters are on the brochure. Dark red letters are online only."')
st = st.replace('</svg></div>', '</svg><p class="maplegend"><span><i class="pin flap sm">A</i>On the brochure</span>'
                '<span><i class="pin more sm">J</i>Online only</span><span><i class="ring"></i>Close-up map</span></p></div>')

far_block = ('<h3 class="grp" id="far-map">Farther out <small>the long drives</small></h3>\n    ' + st + '\n'
             '    <p class="note">Tap a letter to read about that stop. Miles are in a straight line from our front door. Mountain roads are longer. Pins sit on the town, not the exact spot. Call ahead: several stops are seasonal.</p>\n')

# ---------- 3. put the page back together ----------
head_old = '    <h2>The map</h2>\n    ' + old_state + '\n'
assert head_old in s
old_note1 = '    <p class="note">Miles are in a straight line from our front door. Mountain roads are longer. Pins sit on the town, not the exact spot. Call ahead: several stops are seasonal.</p>\n'
old_grp1 = '    <h3 class="grp">On the brochure <small>the numbers match the paper one</small></h3>\n'
old_note2 = '    <p class="note">All sixteen are close to us: they are the small dots around Dark Holler on the map. Drive times are our best guess, so check your own map.</p>\n'
old_grp2 = '    <h3 class="grp">Worth the long drive <small>also on the brochure · letters match the map</small></h3>\n'
for piece in (old_note1, old_grp1, old_note2, old_grp2):
    assert s.count(piece) == 1, piece

s = s.replace(head_old, '    <h2>The map</h2>\n    <p>Two maps. The first is the close one, the same as the brochure. The second is the whole state, for the long drives.</p>\n' + close_block)
s = s.replace(old_note1, "")
s = s.replace(old_grp1, '    <h3 class="grp">The stops <small>numbers match the brochure</small></h3>\n')
s = s.replace(old_note2, "")
s = s.replace(old_grp2, far_block + '    <h3 class="grp">Worth the long drive <small>on the brochure · amber letters</small></h3>\n')
old_grp3 = '<h3 class="grp">More to see <small>online only · outlined pins on the map</small></h3>'
assert s.count(old_grp3) == 1
s = s.replace(old_grp3, '<h3 class="grp">More to see <small>online only · dark red letters</small></h3>')

# ids on the list so the pins can jump to them
def add_id(mm):
    return f'<li id="stop-{mm.group(2)}" class="{mm.group(1)}"><i class="pin {mm.group(1)}">{mm.group(2)}</i>'
s, n = re.subn(r'<li class="(bro|flap|more)"><i class="pin \1">(\d+|[A-P])</i>', add_id, s)
assert n == 32, n

# stop 16's name
assert s.count("<b>The Hole on 612 <small>") == 1
s = s.replace("<b>The Hole on 612 <small>", "<b>Collapsed Mine Shaft <small>")

# the brochure's fonts, for the maps
old_font = 'family=Figtree:wght@400;600;700&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&display=swap'
assert old_font in s
s = s.replace(old_font, 'family=Cinzel:wght@400;700&family=Figtree:wght@400;600;700&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Source+Sans+3:ital,wght@0,600;0,700;1,600&display=swap')
go.write_text(s)

# ---------- 4. styles ----------
c = css.read_text()
old_css = [".pin.more{background:transparent;border:2px solid var(--bone);color:var(--bone)}",
           ".stops li.more{background:transparent;border-style:dashed}"]
for o in old_css: assert c.count(o) == 1, o
c = c.replace(old_css[0], ".pin.flap{background:#E0A43A;color:#0E0E0F}\n.pin.more{background:#8E1B1B;border:1.5px solid #EDEBE6;color:#F3EEE2}")
c = c.replace(old_css[1], ".stops li.flap{border-left:4px solid #E0A43A}\n.stops li.more{border-left:4px solid #8E1B1B}\n"
    ".stops li{scroll-margin-top:72px}.grp{scroll-margin-top:72px}\n"
    ".stops li:target{outline:2px solid #E0A43A;outline-offset:2px}\n"
    ".mapbox.print{background:#0E0E0F}\n"
    ".mapbox.close{max-width:440px;margin-inline:auto}\n"
    ".mapbox a{cursor:pointer}\n"
    ".maplegend{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;margin:6px 6px 4px;font-size:13px;color:#A9A7A2}\n"
    ".maplegend span{display:inline-flex;align-items:center;gap:7px}\n"
    ".maplegend .ln{display:inline-block;width:26px;height:0}\n"
    ".maplegend .ln.river{border-top:3px solid #4A7C94}.maplegend .ln.road{border-top:2px solid #CDBF9E}\n"
    ".maplegend .ring{display:inline-block;width:16px;height:16px;border-radius:50%;border:1.6px dashed #E0A43A}\n"
    ".pin.sm{width:20px;height:20px;font-size:12px;margin-top:0}")
css.write_text(c)
print("ok")
