"""AirStrike 3D II touch-control asset generator.
Gunmetal riveted frames, green icons (amber when pressed) to match the AS2 menus/HUD.
Builds SVG sources, then renders PNGs (normal + pressed) through headless Chromium."""
import os, math
from playwright.sync_api import sync_playwright

OUT = "/home/claude/airstrike2_touch_ui"
SVG_DIR, PNG_DIR = f"{OUT}/svg", f"{OUT}/png"
os.makedirs(SVG_DIR, exist_ok=True); os.makedirs(PNG_DIR, exist_ok=True)

# Palette sampled from AS2: menu green, selection amber, gunmetal, laser-rail red
ORA = "#46e04a"   # accent used by shared icon code (trails) -> menu green
YEL = "#ffb02a"   # missile flame stays amber
GRN_HI, GRN, GRN_LO = "#a8ff9a", "#3fd043", "#137a1c"
AMB_HI, AMB, AMB_LO = "#fff0b0", "#ffb02a", "#d0560a"
RAIL = "#d8324a"

def defs(pressed):
    hi, mid, lo = (AMB_HI, AMB, AMB_LO) if pressed else (GRN_HI, GRN, GRN_LO)
    glow = AMB if pressed else GRN
    return f'''<defs>
  <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#e2e6e8"/>
    <stop offset=".35" stop-color="#8c9294"/>
    <stop offset=".7" stop-color="#4a4f52"/>
    <stop offset="1" stop-color="#9aa0a3"/>
  </linearGradient>
  <radialGradient id="body" cx=".5" cy=".35" r=".75">
    <stop offset="0" stop-color="{'#3a3a2a' if pressed else '#2a302c'}" stop-opacity="{.85 if pressed else .7}"/>
    <stop offset="1" stop-color="#0a0c0b" stop-opacity="{.9 if pressed else .78}"/>
  </radialGradient>
  <linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff" stop-opacity=".12"/>
    <stop offset=".45" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="ico" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{hi}"/>
    <stop offset=".5" stop-color="{mid}"/>
    <stop offset="1" stop-color="{lo}"/>
  </linearGradient>
  <radialGradient id="bolt" cx=".35" cy=".3" r=".8">
    <stop offset="0" stop-color="#f0f2f2"/>
    <stop offset=".45" stop-color="#8a9092"/>
    <stop offset="1" stop-color="#2a2d2e"/>
  </radialGradient>
  <filter id="scratch" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".9 .05" numOctaves="2" seed="7"/>
    <feColorMatrix values="0 0 0 0 .75  0 0 0 0 .78  0 0 0 0 .76  0 0 0 .55 -.18"/>
  </filter>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="{6 if pressed else 4}"/>
  </filter>
  <filter id="iglow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="{4 if pressed else 2.5}" result="b"/>
    <feFlood flood-color="{glow}" flood-opacity="{.95 if pressed else .65}"/>
    <feComposite in2="b" operator="in" result="g"/>
    <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>'''

def octagon(cx, cy, r, ch=0.30):
    c = r * 2 * ch
    x0, y0, x1, y1 = cx - r, cy - r, cx + r, cy + r
    pts = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c),
           (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"

def chamfer_rect(x0, y0, x1, y1, c):
    pts = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"

def bolt(x, y, r=6.5):
    return (f'<g transform="translate({x:.1f},{y:.1f})"><circle r="{r}" fill="url(#bolt)" stroke="#111" stroke-width="1.4"/>'
            f'<line x1="{-r*.6:.1f}" y1="{-r*.6:.1f}" x2="{r*.6:.1f}" y2="{r*.6:.1f}" stroke="#222" stroke-width="1.6"/></g>')

def frame(shape, inner, pressed, uid, stroke=7):
    glow = AMB if pressed else GRN
    return f'''
  <clipPath id="c{uid}"><path d="{shape}"/></clipPath>
  <path d="{shape}" fill="none" stroke="{glow}" stroke-width="{stroke+4}" opacity="{.8 if pressed else .28}" filter="url(#glow)"/>
  <path d="{shape}" fill="url(#body)"/>
  <rect width="100%" height="100%" filter="url(#scratch)" clip-path="url(#c{uid})" opacity=".35"/>
  <path d="{shape}" fill="url(#sheen)"/>
  <path d="{inner}" fill="none" stroke="{glow}" stroke-width="1.6" opacity="{.85 if pressed else .5}"/>
  <path d="{shape}" fill="none" stroke="#0b0c0c" stroke-width="{stroke+3}" stroke-linejoin="miter"/>
  <path d="{shape}" fill="none" stroke="url(#rim)" stroke-width="{stroke}" stroke-linejoin="miter"/>
  <path d="{shape}" fill="none" stroke="#ffffff" stroke-width="1" opacity=".35"/>'''

# ---------------- icons (drawn in a 100x100 box centred on 0,0) ----------------
OUTL = 'stroke="#0b0c0c" stroke-width="2.4" stroke-linejoin="round"'

def bullet(x, y):
    return (f'<g transform="translate({x},{y})">'
            f'<path d="M-7,22 L-7,-6 Q-7,-20 0,-28 Q7,-20 7,-6 L7,22 Z" fill="url(#ico)" {OUTL}/>'
            f'<rect x="-8.5" y="10" width="17" height="4" fill="#0b0c0c" opacity=".55"/></g>')

def ico_fire():
    trails = "".join(f'<line x1="{x}" y1="30" x2="{x}" y2="{46+o}" stroke="{ORA}" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
                     for x, o in ((-12, 0), (12, 6)))
    return f'<g transform="rotate(35)">{trails}{bullet(-12,0)}{bullet(12,6)}</g>'

def ico_missile():
    return f'''<g transform="rotate(45)">
  <path d="M-6,30 Q0,52 6,30 Z" fill="{YEL}" opacity=".9"/>
  <path d="M-4,30 Q0,42 4,30 Z" fill="#fff"/>
  <path d="M-8,14 L-17,30 L-8,27 Z M8,14 L17,30 L8,27 Z" fill="url(#ico)" {OUTL}/>
  <path d="M-8,30 L-8,-18 Q-8,-34 0,-42 Q8,-34 8,-18 L8,30 Z" fill="url(#ico)" {OUTL}/>
  <path d="M-8,-18 L8,-18" stroke="#0b0c0c" stroke-width="2.4"/>
  <path d="M-8,-10 L-15,-2 L-8,-1 Z M8,-10 L15,-2 L8,-1 Z" fill="url(#ico)" {OUTL}/>
</g>'''

def ico_item():
    hexp = " ".join(f"{30*math.cos(math.radians(a)):.1f},{30*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60))
    hexi = " ".join(f"{21*math.cos(math.radians(a)):.1f},{21*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60))
    return f'''<g transform="scale(1.15)">
  <polygon points="{hexp}" fill="url(#ico)" {OUTL}/>
  <polygon points="{hexi}" fill="#0b0c0c" opacity=".85"/>
  <path d="M4,-17 L-9,3 L-1,3 L-5,17 L9,-4 L1,-4 Z" fill="url(#ico)" stroke="#0b0c0c" stroke-width="1.2" stroke-linejoin="round"/>
</g>'''

def ico_cycle(inner):
    # two curved arrows forming a ring, small icon in the middle
    r = 38
    def arc(a0, a1):
        x0, y0 = r*math.cos(math.radians(a0)), r*math.sin(math.radians(a0))
        x1, y1 = r*math.cos(math.radians(a1)), r*math.sin(math.radians(a1))
        return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}"
    def head(a):
        t = math.radians(a)
        px, py = r*math.cos(t), r*math.sin(t)
        tx, ty = -math.sin(t), math.cos(t)     # tangent (clockwise)
        nx, ny = math.cos(t), math.sin(t)
        tip = (px + tx*13, py + ty*13)
        b1 = (px + nx*9, py + ny*9); b2 = (px - nx*9, py - ny*9)
        return f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="url(#ico)" {OUTL}/>'
    ring = ""
    for a0 in (-150, 30):
        ring += f'<path d="{arc(a0, a0+115)}" fill="none" stroke="#0b0c0c" stroke-width="11" stroke-linecap="butt"/>'
        ring += f'<path d="{arc(a0, a0+115)}" fill="none" stroke="url(#ico)" stroke-width="6.5"/>'
        ring += head(a0 + 115)
    return f'{ring}<g transform="scale(.5)">{inner}</g>'

def ico_pause():
    return f'''<rect x="-20" y="-26" width="14" height="52" fill="url(#ico)" {OUTL}/>
<rect x="6" y="-26" width="14" height="52" fill="url(#ico)" {OUTL}/>'''


# ---------------- assets ----------------
def scaled(S, pressed, inner):
    s = 0.95 if pressed else 1.0
    return f'<g transform="translate({S/2},{S/2}) scale({s}) translate({-S/2},{-S/2})">{inner}</g>'

def button_svg(icon, pressed):
    S = 256; C = S/2; R = 100
    body = frame(octagon(C, C, R), octagon(C, C, R-14), pressed, "b")
    d = R * 0.30 * 2 / 2            # midpoint of each cut corner
    k = (R - R*0.30) * 0.98   # midpoint of the cut-corner edge (chamfer = 0.6R)
    bolts = "".join(bolt(C + sx*k, C + sy*k) for sx in (-1, 1) for sy in (-1, 1))
    clamps = "".join(f'<rect x="{C-14}" y="{y}" width="28" height="7" rx="1.5" fill="url(#rim)" stroke="#111" stroke-width="1.2"/>'
                     for y in (C-R-3, C+R-4))
    ico = f'<g transform="translate({C},{C}) scale(1.22)" filter="url(#iglow)">{icon}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}{scaled(S, pressed, body+clamps+bolts+ico)}</svg>'

def pause_svg(pressed):
    S = 160; m = 26
    body = frame(chamfer_rect(m, m, S-m, S-m, 20), chamfer_rect(m+10, m+10, S-m-10, S-m-10, 14), pressed, "p", 6)
    bolts = bolt(m+2, S/2, 6) + bolt(S-m-2, S/2, 6)
    ico = f'<g transform="translate({S/2},{S/2}) scale(.95)" filter="url(#iglow)">{ico_pause()}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}{scaled(S, pressed, body+bolts+ico)}</svg>'

def analog_base_svg(pressed):
    S = 512; C = S/2; R = 210
    glow = AMB if pressed else GRN
    circ = f"M{C-R},{C} A{R},{R} 0 1 1 {C+R},{C} A{R},{R} 0 1 1 {C-R},{C} Z"
    inner = f"M{C-R+20},{C} A{R-20},{R-20} 0 1 1 {C+R-20},{C} A{R-20},{R-20} 0 1 1 {C-R+20},{C} Z"
    body = frame(circ, inner, pressed, "a", 10)
    ticks = ""
    for i in range(36):
        a = math.radians(i*10)
        r0, r1 = (R-46, R-30) if i % 9 == 0 else (R-38, R-30)
        ticks += (f'<line x1="{C+r0*math.cos(a):.1f}" y1="{C+r0*math.sin(a):.1f}" x2="{C+r1*math.cos(a):.1f}" '
                  f'y2="{C+r1*math.sin(a):.1f}" stroke="{glow}" stroke-width="{3 if i%9==0 else 1.6}" opacity="{.85 if i%9==0 else .45}"/>')
    # red laser-rail crosshair (from the AS2 menu rails)
    rails = ""
    for x1, y1, x2, y2 in ((C-R+60, C, C-46, C), (C+46, C, C+R-60, C), (C, C-R+60, C, C-46), (C, C+46, C, C+R-60)):
        rails += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RAIL}" stroke-width="4" opacity=".35" filter="url(#glow)"/>'
        rails += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RAIL}" stroke-width="1.6" opacity=".8"/>'
    rails += f'<circle cx="{C}" cy="{C}" r="46" fill="none" stroke="{glow}" stroke-width="1.5" stroke-dasharray="5 6" opacity=".5"/>'
    chev = ""
    for ang in (0, 90, 180, 270):
        chev += (f'<g transform="translate({C},{C}) rotate({ang}) translate(0,{-R+74}) scale(1.7)">'
                 f'<path d="M-22,10 L0,-12 L22,10 L13,10 L0,-3 L-13,10 Z" fill="url(#ico)" stroke="#0b0c0c" stroke-width="2" stroke-linejoin="round" filter="url(#iglow)"/></g>')
    bolts = "".join(bolt(C+R*math.cos(math.radians(a)), C+R*math.sin(math.radians(a)), 10) for a in (45, 135, 225, 315))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}{body}{ticks}{rails}{chev}{bolts}</svg>'

def analog_knob_svg(pressed):
    S = 256; C = S/2; R = 92
    glow = AMB if pressed else GRN
    knurl = "".join(f'<line x1="{C+(R-14)*math.cos(math.radians(a)):.1f}" y1="{C+(R-14)*math.sin(math.radians(a)):.1f}" '
                    f'x2="{C+(R-4)*math.cos(math.radians(a)):.1f}" y2="{C+(R-4)*math.sin(math.radians(a)):.1f}" stroke="#151717" stroke-width="2.4"/>'
                    for a in range(0, 360, 10))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs(pressed)}
  <radialGradient id="knob" cx=".4" cy=".32" r=".8">
    <stop offset="0" stop-color="#8d9396"/><stop offset=".55" stop-color="#3c4143"/><stop offset="1" stop-color="#121414"/>
  </radialGradient>
  <circle cx="{C}" cy="{C}" r="{R+2}" fill="none" stroke="{glow}" stroke-width="10" opacity="{.95 if pressed else .45}" filter="url(#glow)"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#knob)"/>
  {knurl}
  <circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="url(#rim)" stroke-width="5"/>
  <circle cx="{C}" cy="{C}" r="{R-18}" fill="#141716" stroke="#0a0b0b" stroke-width="3"/>
  <circle cx="{C}" cy="{C}" r="{R-18}" fill="url(#sheen)"/>
  <circle cx="{C}" cy="{C}" r="{R-30}" fill="none" stroke="{glow}" stroke-width="2" opacity=".6"/>
  <g transform="translate({C},{C})" filter="url(#iglow)">
    <circle r="15" fill="url(#ico)" stroke="#0b0c0c" stroke-width="2.4"/>
    <circle r="5.5" fill="#0b0c0c" opacity=".75"/>
  </g>
</svg>'''

ASSETS = {
    "btn_fire":           lambda p: button_svg(ico_fire(), p),
    "btn_switch_weapon":  lambda p: button_svg(ico_cycle(ico_fire()), p),
    "btn_missile":        lambda p: button_svg(ico_missile(), p),
    "btn_switch_missile": lambda p: button_svg(ico_cycle(ico_missile()), p),
    "btn_item":           lambda p: button_svg(ico_item(), p),
    "btn_switch_item":    lambda p: button_svg(ico_cycle(ico_item()), p),
    "btn_pause":          pause_svg,
    "analog_base":        analog_base_svg,
    "analog_knob":        analog_knob_svg,
}

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); page = b.new_page()
        for name, fn in ASSETS.items():
            for state in ("normal", "pressed"):
                ORA = AMB if state == "pressed" else GRN  # icon accent follows state
                svg = fn(state == "pressed"); base = f"{name}_{state}"
                open(f"{SVG_DIR}/{base}.svg", "w").write(svg)
                w = int(svg.split('width="')[1].split('"')[0])
                page.set_viewport_size({"width": w, "height": w})
                page.set_content(f"<html><body style='margin:0;background:transparent'>{svg}</body></html>")
                page.locator("svg").screenshot(path=f"{PNG_DIR}/{base}.png", omit_background=True)
        b.close()
    print("done")
