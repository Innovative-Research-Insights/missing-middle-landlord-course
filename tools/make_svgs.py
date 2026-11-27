"""Generates the course illustrations as SVG. Run: python make_svgs.py <assets/img dir>"""
import sys
OUT = sys.argv[1]
NAVY, STEEL, MIST, OCHRE, GREEN, INK, LINE, BRICK, CREAM, SKY, GRASS = "#1f2a44", "#1f5f8b", "#e8eef4", "#8a6e2f", "#2e6b4f", "#2b2b2b", "#cfd8e3", "#a8553a", "#f3ead1", "#dfeaf4", "#cfe3d2"
FONT = 'font-family="Arial, Helvetica, sans-serif"'


def svg(w, h, body, title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>'


def window(x, y, w=22, h=30):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{NAVY}" stroke-width="2"/><line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{NAVY}" stroke-width="1.5"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="{NAVY}" stroke-width="1.5"/>'


def door(x, y, w=20, h=40, c=STEEL):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{NAVY}" stroke-width="2"/><circle cx="{x+w-5}" cy="{y+h/2}" r="1.8" fill="#fff"/>'


def building(x, base, w, h, roof, doors, stories=1, wall=CREAM, roofc=NAVY, wins=None):
    """A simple house-scale building. doors = number of front doors."""
    top = base - h
    s = f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{wall}" stroke="{NAVY}" stroke-width="2.5"/>'
    s += f'<polygon points="{x-10},{top} {x+w/2},{top-roof} {x+w+10},{top}" fill="{roofc}" stroke="{NAVY}" stroke-width="2.5"/>'
    slot = w / doors
    for i in range(doors):
        cx = x + slot * i + slot / 2
        s += door(cx - 10, base - 40)
        if slot >= 70:
            s += window(cx - 10 - 30, base - 44, 20, 26) if i % 2 == 0 or doors == 1 else ''
            s += window(cx + 14, base - 44, 20, 26)
    if stories == 2:
        n = wins or doors * 2
        for i in range(n):
            s += window(x + (i + .5) * w / n - 10, top + 14, 20, 26)
    return s


def ground(w, y, h=40):
    return f'<rect x="0" y="{y}" width="{w}" height="{h}" fill="{GRASS}"/><line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{NAVY}" stroke-width="2"/>'


def tree(x, base, r=26):
    return f'<rect x="{x-3}" y="{base-34}" width="6" height="34" fill="{OCHRE}"/><circle cx="{x}" cy="{base-48}" r="{r}" fill="{GREEN}" opacity=".85"/>'


def text(x, y, t, size=16, weight="normal", fill=INK, anchor="middle"):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


# ---- hero
b = f'<rect width="1200" height="420" fill="{SKY}"/>' + ground(1200, 350, 70)
b += tree(70, 350, 30) + tree(1130, 350, 32) + tree(455, 350, 22) + tree(800, 350, 24)
b += building(120, 350, 280, 150, 70, 2, stories=2, wall=BRICK, wins=4)          # duplex
b += building(520, 350, 170, 110, 60, 1, wall=CREAM) + building(712, 350, 70, 62, 34, 1, wall="#fff", roofc=STEEL)   # house + ADU
b += building(850, 350, 250, 170, 50, 2, stories=2, wall="#d9c9a3", wins=4)       # fourplex
b += window(875, 262, 20, 26) + window(940, 262, 20, 26) + window(1000, 262, 20, 26) + window(1060, 262, 20, 26)
b += f'<rect x="0" y="390" width="1200" height="30" fill="#b9c4d1"/>'
open(f"{OUT}/hero-street.svg", "w").write(svg(1200, 420, b, "Illustration of a neighborhood street with a duplex, a house with a backyard cottage, and a fourplex"))

# ---- housing types
types = [("House with ADU", "1 + 1 homes"), ("Duplex", "2 homes"), ("Triplex", "3 homes"), ("Fourplex", "4 homes"), ("Cottage court", "4 to 12 small homes"), ("Townhouses", "2 to 8 attached")]
b = f'<rect width="1200" height="330" fill="#fff"/>'
cw = 200
for i, (name, sub) in enumerate(types):
    x0 = i * cw; base = 230
    b += f'<rect x="{x0+8}" y="20" width="{cw-16}" height="290" rx="10" fill="{MIST if i % 2 == 0 else "#f4f6f9"}"/>'
    if i == 0:
        b += building(x0 + 30, base, 90, 70, 40, 1) + building(x0 + 132, base, 44, 40, 22, 1, wall="#fff", roofc=STEEL)
    elif i == 1:
        b += building(x0 + 35, base, 130, 80, 44, 2, wall=BRICK)
    elif i == 2:
        b += building(x0 + 30, base, 140, 120, 36, 3, stories=2, wins=3)
    elif i == 3:
        b += building(x0 + 28, base, 144, 130, 34, 2, stories=2, wall="#d9c9a3", wins=4)
    elif i == 4:
        for k, (dx, dy) in enumerate([(26, 0), (124, 0), (26, -70), (124, -70)]):
            b += building(x0 + dx, base + dy, 50, 34, 20, 1, wall="#fff" if k % 2 else CREAM, roofc=STEEL)
        b += f'<circle cx="{x0+100}" cy="{base-40}" r="12" fill="{GREEN}" opacity=".8"/>'
    else:
        for k in range(4):
            b += building(x0 + 22 + k * 39, base, 39, 110, 22, 1, stories=2, wall=[BRICK, CREAM, "#d9c9a3", BRICK][k], wins=1)
    b += f'<line x1="{x0+20}" y1="{base}" x2="{x0+cw-20}" y2="{base}" stroke="{NAVY}" stroke-width="2"/>'
    b += text(x0 + cw / 2, 268, name, 17, "bold", NAVY) + text(x0 + cw / 2, 290, sub, 13, fill="#595959")
open(f"{OUT}/housing-types.svg", "w").write(svg(1200, 330, b, "Six missing middle housing types: house with accessory dwelling unit, duplex, triplex, fourplex, cottage court, and townhouses"))

# ---- framework
import math
b = f'<rect width="900" height="640" fill="#fff"/>'
cx, cy, R = 450, 310, 215
dims = [("Financial", "sustainability"), ("Legal", "compliance"), ("Housing", "quality"), ("Tenant", "stability"), ("Community", "stewardship")]
pts = []
for i in range(5):
    a = math.radians(-90 + i * 72); pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
for (x, y) in pts:
    b += f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="#9aa7b6" stroke-width="3"/>'
for (x, y), (t1, t2) in zip(pts, dims):
    b += f'<rect x="{x-110:.0f}" y="{y-44:.0f}" width="220" height="88" rx="14" fill="#e6f0ea" stroke="{GREEN}" stroke-width="2.5"/>'
    b += text(f"{x:.0f}", f"{y-4:.0f}", t1, 22, "bold", NAVY) + text(f"{x:.0f}", f"{y+22:.0f}", t2, 19, fill=INK)
b += f'<circle cx="{cx}" cy="{cy}" r="92" fill="{NAVY}"/>'
b += f'<polygon points="{cx-28},{cy-22} {cx},{cy-48} {cx+28},{cy-22}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><rect x="{cx-21}" y="{cy-22}" width="42" height="30" fill="none" stroke="#fff" stroke-width="4"/>'
b += text(cx, cy + 34, "Responsible", 18, "bold", "#fff") + text(cx, cy + 56, "ownership", 18, "bold", "#fff")
b += text(cx, 615, "Long-term household wealth through the provision of safe, stable, well-managed rental housing.", 15, fill="#595959")
open(f"{OUT}/framework.svg", "w").write(svg(900, 640, b, "The Responsible Landlord Framework: financial sustainability, legal compliance, housing quality, tenant stability, and community stewardship around responsible ownership"))

# ---- income waterfall / three measures
b = f'<rect width="1000" height="430" fill="#fff"/>'
steps = [("Gross potential rent", "all rentable units at market rent", STEEL, "#fff"), ("minus vacancy and collection loss", "", MIST, INK),
         ("= Effective gross income", "", STEEL, "#fff"), ("minus operating expenses", "taxes, insurance, repairs, utilities, management", MIST, INK),
         ("= Net operating income (NOI)", "used for cap rate and DSCR", NAVY, "#fff"), ("minus capital reserve deposits", "", MIST, INK),
         ("minus debt service", "principal, interest, mortgage insurance", MIST, INK), ("= Cash flow after reserves and debt", "", GREEN, "#fff")]
y = 20
for i, (t, sub, fill, fg) in enumerate(steps):
    indent = 0 if t.startswith("=") or i == 0 else 30
    b += f'<rect x="{20+indent}" y="{y}" width="{520-indent}" height="42" rx="6" fill="{fill}" stroke="{LINE}"/>'
    b += text(34 + indent, y + 20 if sub else y + 27, t, 15, "bold", fg, "start")
    if sub: b += text(34 + indent, y + 36, sub, 11.5, fill=fg, anchor="start")
    y += 50
boxes = [("1. Household affordability", "What does my household pay each", "month to live here? Net monthly housing cost."), ("2. Actual rental cash flow", "What does the building really earn", "this year, with me living in one unit?"),
         ("3. Stabilized investment performance", "How would it perform with every unit", "rented at market? NOI, cap rate, DSCR.")]
y = 30
for t, s1, s2 in boxes:
    b += f'<rect x="590" y="{y}" width="390" height="108" rx="12" fill="#faf6ea" stroke="{OCHRE}" stroke-width="2"/>'
    b += text(608, y + 32, t, 17, "bold", NAVY, "start") + text(608, y + 60, s1, 14, anchor="start") + text(608, y + 80, s2, 14, anchor="start")
    y += 128
open(f"{OUT}/income-waterfall.svg", "w").write(svg(1000, 430, b, "From gross potential rent to cash flow, and the three measures of a property"))

# ---- ejectment timeline
b = f'<rect width="1100" height="250" fill="#fff"/><line x1="95" y1="92" x2="1005" y2="92" stroke="{NAVY}" stroke-width="4"/>'
st = [("Early contact", "repayment plan,", "assistance, mediation"), ("Notice", "as the lease or", "law requires"), ("File complaint", "form AOC-CVM-201", "with the clerk"), ("Hearing", "magistrate, about", "7 business days"),
      ("Appeal period", "10 days for", "either party"), ("Writ of possession", "sheriff acts", "within 5 days"), ("Belongings", "7 days to retrieve", "(5 if under $500)")]
for i, (t, s1, s2) in enumerate(st):
    x = 95 + i * (910 / 6)
    b += f'<circle cx="{x:.0f}" cy="92" r="17" fill="{GREEN if i == 0 else NAVY}"/>' + text(f"{x:.0f}", 98, str(i), 15, "bold", "#fff")
    b += text(f"{x:.0f}", 140, t, 14.5, "bold", NAVY) + text(f"{x:.0f}", 160, s1, 12.5, fill="#595959") + text(f"{x:.0f}", 177, s2, 12.5, fill="#595959")
b += text(60, 40, "Prevention comes first", 14, "bold", GREEN, "start") + text(1040, 40, "Only the court and the sheriff can remove a tenant", 14, "bold", NAVY, "end")
b += text(550, 225, "An uncontested case usually takes three to five weeks from filing to lockout. Appeals take longer.", 13.5, fill="#595959")
open(f"{OUT}/ejectment-timeline.svg", "w").write(svg(1100, 250, b, "Summary ejectment timeline in North Carolina, from early contact through the tenant's retrieval of belongings"))

# ---- case study illustrations
def case(fn, title, inner):
    body = f'<rect width="400" height="220" fill="{SKY}"/>' + ground(400, 180, 40) + inner
    open(f"{OUT}/{fn}", "w").write(svg(400, 220, body, title))
case("case-a.svg", "Illustration of a brick duplex", tree(50, 180, 22) + building(110, 180, 200, 80, 46, 2, wall=BRICK) + tree(355, 180, 20))
case("case-b.svg", "Illustration of a house with a backyard cottage", building(60, 180, 150, 80, 50, 1) + building(250, 180, 80, 52, 30, 1, wall="#fff", roofc=STEEL) + tree(360, 180, 20))
case("case-c.svg", "Illustration of a two-story fourplex", tree(40, 180, 22) + building(95, 180, 220, 120, 34, 2, stories=2, wall="#d9c9a3", wins=4) + tree(360, 180, 22))
print("svgs built")
