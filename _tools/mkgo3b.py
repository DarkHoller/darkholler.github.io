# Follow-up to mkgo3.py: makes the letters on the state map big enough to read on a phone.
# Bigger pins, the map cropped tight to the state, and four crowded pins nudged apart a hair.
import re, pathlib
go = pathlib.Path(__file__).resolve().parent.parent / "go.html"
s = go.read_text()
m = re.search(r'<svg class="map" viewBox="0 0 760 685".*?</svg>', s, flags=re.S); assert m
old = st = m.group(0)
d = re.search(r'<path d="([^"]+)" fill="#191b1a"', st).group(1)
nums = [float(x) for x in re.findall(r'-?\d+\.?\d*', d)]
xs, ys = nums[0::2], nums[1::2]
print("state box", min(xs), max(xs), min(ys), max(ys))
MOVE = {"N": (130.4, 564.8, 136.3, 569.7), "O": ("110.0", 547.7, 104.1, 542.8), "J": (258.8, "608", 263.1, 603.5),
        "I": (238.5, 629.6, 234.2, 634.1), "K": (374.5, 239.2, 371.5, 234.2)}
pos = {}
def pin(mm):
    L, cx, cy = mm.group("L"), mm.group("cx"), mm.group("cy")
    if L in MOVE:
        ox, oy, nx, ny = MOVE[L]; assert (cx, cy) == (str(ox), str(oy)), (L, cx, cy)
        line = f'x2="{cx}" y2="{cy}"'; assert st.count(line) == 1, line
        pos[line] = f'x2="{nx}" y2="{ny}"'; cx, cy = str(nx), str(ny)
    red = "#8E1B1B" in mm.group(0)
    circ = (f'<circle cx="{cx}" cy="{cy}" r="20" fill="#8E1B1B" stroke="#EDEBE6" stroke-width="1.5"/>' if red else
            f'<circle cx="{cx}" cy="{cy}" r="20" fill="#E0A43A" stroke="#0E0E0F" stroke-width="2"/>')
    fill = "#F3EEE2" if red else "#0E0E0F"
    return (f'<a href="#stop-{L}" aria-label="Stop {L}">{circ}<text x="{cx}" y="{float(cy)+7.2:.1f}" text-anchor="middle" '
            f"font-family=\"'Source Sans 3',Figtree,Arial,sans-serif\" font-size=\"21\" font-weight=\"700\" fill=\"{fill}\">{L}</text></a>")
st, n = re.subn(r'<a href="#stop-(?P<L>[A-P])" aria-label="Stop [A-P]"><circle cx="(?P<cx>[\d.]+)" cy="(?P<cy>[\d.]+)" r="1[34]"[^>]*/><text [^>]*>[A-P]</text></a>', pin, st)
assert n == 16, n
for a, b in pos.items(): st = st.replace(a, b)
assert len(pos) == 5
for a, b in [('<circle cx="238" cy="527" r="42"', '<circle cx="238" cy="528" r="36"'),
             ('<text x="238" y="553" text-anchor="middle"', '<text x="238" y="556" text-anchor="middle"'),
             ('font-size="13" font-weight="700" fill="#E0A43A">1–16', 'font-size="15" font-weight="700" fill="#E0A43A">1–16'),
             ('<text x="192" y="497" text-anchor="end" font-family="Cinzel,Georgia,serif" font-size="17" font-weight="700" letter-spacing="2"',
              '<text x="196" y="491" text-anchor="end" font-family="Cinzel,Georgia,serif" font-size="18" font-weight="700" letter-spacing="1"'),
             ('viewBox="0 0 760 685"', 'viewBox="8 18 684 648"')]:
    assert st.count(a) == 1, a
    st = st.replace(a, b)
s = s.replace(old, st)
go.write_text(s); print("ok")
