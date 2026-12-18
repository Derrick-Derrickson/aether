"""Generate the SVG figures for the Aether style guide.

Run:  python3 tools/figures.py
Writes into images/. The palette, symbol, flow and junction SVGs are
hand-written files and are not generated here.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "images"

W, P, T, N, BG = "#0000B0", "#0000FF", "#000080", "#800000", "#FFFCF8"
IC_F, IC_S = "#FEFECE", "#831100"
GREEN, RED, GREY = "#00A000", "#D00000", "#646464"
TITLE = "#0000FF"
F = 'font-family="sans-serif"'


class S:
    def __init__(s, w, h):
        s.w, s.h, s.e = w, h, []

    # ---- primitives ----------------------------------------------------
    def line(s, *pts, c=W, sw=2.5, dash=None):
        p = " ".join(f"{x},{y}" for x, y in zip(pts[::2], pts[1::2]))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.e.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{sw}"{d}/>')

    def dot(s, x, y, c=W):
        s.e.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{c}"/>')

    def text(s, x, y, t, c=T, size=14, anchor="start", rot=None, bold=False, italic=False):
        tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
        b = ' font-weight="bold"' if bold else ""
        i = ' font-style="italic"' if italic else ""
        s.e.append(f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{c}" '
                   f'text-anchor="{anchor}"{b}{i}{tr}>{t}</text>')

    def rect(s, x, y, w, h, fill="none", stroke=IC_S, sw=2):
        s.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                   f'stroke="{stroke}" stroke-width="{sw}"/>')

    def box(s, x, y, w, h):
        s.rect(x, y, w, h, fill=IC_F, stroke=IC_S)

    def poly(s, pts, fill="none", stroke=P, sw=2.5):
        p = " ".join(f"{x},{y}" for x, y in pts)
        s.e.append(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def path(s, d, stroke=P, sw=2.5, fill="none"):
        s.e.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    # ---- power ---------------------------------------------------------
    def gnd(s, x, y, up=False):
        """0V symbol hanging from wire end (x, y)."""
        k = -1 if up else 1
        s.line(x, y, x, y + 12 * k, c=N)
        s.path(f"M{x-11},{y+12*k} L{x+11},{y+12*k} L{x},{y+28*k} z", stroke=N)
        s.text(x, y + (45 if not up else -33), "0V", N, anchor="middle")

    def pwr(s, x, y, name, down=False):
        """Rail symbol: T-bar up for positive rails, down for negative rails."""
        k = 1 if down else -1
        s.line(x, y, x, y + 30 * k, c=N)
        s.line(x - 12, y + 30 * k, x + 12, y + 30 * k, c=N)
        s.text(x, y + 30 * k + (18 if down else -8), name, N, anchor="middle")

    # ---- passives ------------------------------------------------------
    def cap_v(s, x, y1, y2, polar=False, plus=False):
        m = (y1 + y2) / 2
        s.line(x, y1, x, m - 5, c=P)
        s.line(x - 15, m - 5, x + 15, m - 5, c=P)
        if polar and not plus:
            # Curved negative plate: middle bows toward the flat plate.
            s.path(f"M{x-15},{m+12} Q{x},{m-12} {x+15},{m+12}")
            s.line(x, m + 0, x, y2, c=P)
        else:
            s.line(x - 15, m + 5, x + 15, m + 5, c=P)
            s.line(x, m + 5, x, y2, c=P)
            if plus:
                s.text(x - 24, m - 6, "+", P, size=14)

    def cap_h(s, x1, x2, y):
        m = (x1 + x2) / 2
        s.line(x1, y, m - 5, y, c=P)
        s.line(m - 5, y - 15, m - 5, y + 15, c=P)
        s.line(m + 5, y - 15, m + 5, y + 15, c=P)
        s.line(m + 5, y, x2, y, c=P)

    def res_v(s, x, y1, y2, zig=False):
        m = (y1 + y2) / 2
        if zig:
            s.line(x, y1, x, m - 18, c=P)
            s.line(x, m - 18, x - 7, m - 14, x + 7, m - 7, x - 7, m, x + 7, m + 7, x - 7, m + 14, x, m + 18, c=P)
            s.line(x, m + 18, x, y2, c=P)
        else:
            s.line(x, y1, x, m - 18, c=P)
            s.rect(x - 8, m - 18, 16, 36, fill=BG, stroke=P, sw=2.5)
            s.line(x, m + 18, x, y2, c=P)

    def res_h(s, x1, x2, y):
        m = (x1 + x2) / 2
        s.line(x1, y, m - 18, y, c=P)
        s.rect(m - 18, y - 8, 36, 16, fill=BG, stroke=P, sw=2.5)
        s.line(m + 18, y, x2, y, c=P)

    def ind_h(s, x1, y, n=4, r=10):
        s.path(f"M{x1},{y} " + " ".join(f"a{r},{r} 0 0 1 {2*r},0" for _ in range(n)))

    def ind_v(s, x, y1, n=4, r=10):
        s.path(f"M{x},{y1} " + " ".join(f"a{r},{r} 0 0 1 0,{2*r}" for _ in range(n)))

    def led_v(s, x, y1, y2, colour=GREEN):
        m = (y1 + y2) / 2
        s.line(x, y1, x, m - 8, c=P)
        s.poly([(x - 10, m - 8), (x + 10, m - 8), (x, m + 8)], fill=colour, sw=2)
        s.line(x - 10, m + 8, x + 10, m + 8, c=P)
        s.line(x, m + 8, x, y2, c=P)

    def diode_up(s, x, y1, y2):
        """Diode with cathode at the top (y1)."""
        m = (y1 + y2) / 2
        s.line(x, y1, x, m - 10, c=P)
        s.line(x - 11, m - 10, x + 11, m - 10, c=P)
        s.poly([(x - 11, m + 10), (x + 11, m + 10), (x, m - 10)], fill=P, sw=2)
        s.line(x, m + 10, x, y2, c=P)

    def crystal_v(s, x, y1, y2):
        m = (y1 + y2) / 2
        s.line(x, y1, x, m - 13, c=P)
        s.line(x - 15, m - 13, x + 15, m - 13, c=P)
        s.rect(x - 9, m - 8, 18, 16, fill=BG, stroke=P, sw=2.5)
        s.line(x - 15, m + 13, x + 15, m + 13, c=P)
        s.line(x, m + 13, x, y2, c=P)

    def nmos(s, cx, cy, mirror=False):
        """Simplified N-MOSFET. Drain (cx, cy-30), source (cx, cy+30), gate cx-/+30."""
        k = -1 if mirror else 1
        X = lambda dx: cx - dx * k
        s.line(X(30), cy, X(12), cy, c=P)
        s.line(X(12), cy - 13, X(12), cy + 13, c=P)
        s.line(X(6), cy - 15, X(6), cy + 15, c=P)
        s.line(X(6), cy - 10, cx, cy - 10, cx, cy - 30, c=P)
        s.line(X(6), cy + 10, cx, cy + 10, cx, cy + 30, c=P)
        s.poly([(X(6), cy), (X(-2), cy - 5), (X(-2), cy + 5)], fill=P, sw=1.5)
        s.line(X(-2), cy, cx, cy, cx, cy + 10, c=P, sw=2)
        return {"d": (cx, cy - 30), "s": (cx, cy + 30), "g": (X(30), cy)}

    def motor(s, cx, cy):
        s.e.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{BG}" stroke="{P}" stroke-width="2.5"/>')
        s.text(cx, cy + 6, "M", P, size=18, anchor="middle", bold=True)

    def nc(s, x, y):
        s.line(x - 6, y - 6, x + 6, y + 6, c=RED, sw=2)
        s.line(x - 6, y + 6, x + 6, y - 6, c=RED, sw=2)

    # ---- ICs -----------------------------------------------------------
    def pin(s, x, y, d, name, num, L=30):
        """Pin leaving body edge point (x, y) in direction d (L/R/U/D). Returns end point."""
        dx, dy = {"L": (-L, 0), "R": (L, 0), "U": (0, -L), "D": (0, L)}[d]
        ex, ey = x + dx, y + dy
        s.line(x, y, ex, ey, c=IC_S, sw=2)
        if d == "L":
            s.text(x + 6, y + 5, name, size=13); s.text(x - L / 2, y - 4, str(num), size=11, anchor="middle")
        elif d == "R":
            s.text(x - 6, y + 5, name, size=13, anchor="end"); s.text(x + L / 2, y - 4, str(num), size=11, anchor="middle")
        elif d == "U":
            s.text(x, y + 17, name, size=13, anchor="middle"); s.text(x + 5, y - L / 2 + 4, str(num), size=11)
        else:
            s.text(x, y - 7, name, size=13, anchor="middle"); s.text(x + 5, y + L / 2 + 4, str(num), size=11)
        return ex, ey

    def opamp(s, xl, cy, w=90, h=90):
        s.poly([(xl, cy - h / 2), (xl, cy + h / 2), (xl + w, cy)], fill=IC_F, stroke=IC_S, sw=2)
        s.text(xl + 7, cy - h / 4 + 6, "+", IC_S, size=17)
        s.text(xl + 8, cy + h / 4 + 6, "-", IC_S, size=17)
        return {"p": (xl, cy - h / 4), "n": (xl, cy + h / 4), "o": (xl + w, cy),
                "vp": (xl + w / 2, cy - h / 4), "vn": (xl + w / 2, cy + h / 4)}

    # ---- labels and ports ---------------------------------------------
    def label(s, x, y, name, anchor="start"):
        s.text(x, y - 5, name, N, size=13, anchor=anchor)

    def port(s, x, y, name, point="right", grow="right"):
        w = 8 * len(name) + 22
        x0 = x if grow == "right" else x - w
        a, b = x0, x0 + w
        if point == "right":
            pts = [(a, y - 9), (b - 9, y - 9), (b, y), (b - 9, y + 9), (a, y + 9)]
        elif point == "left":
            pts = [(a + 9, y - 9), (b, y - 9), (b, y + 9), (a + 9, y + 9), (a, y)]
        else:
            pts = [(a + 9, y - 9), (b - 9, y - 9), (b, y), (b - 9, y + 9), (a + 9, y + 9), (a, y)]
        s.poly(pts, fill="#FFFF80", stroke=N, sw=1.5)
        s.text(a + (13 if point != "right" else 7), y + 5, name, N, size=13)
        return a, b

    def entry(s, x, y, name, side, kind):
        """Sheet entry on a sheet symbol edge. side: L or R; kind: in/out/bi."""
        into = {"L": "right", "R": "left"}[side]
        outof = {"L": "left", "R": "right"}[side]
        point = {"in": into, "out": outof, "bi": "both"}[kind]
        a = x if side == "L" else x - 20
        b = a + 20
        if point == "right":
            pts = [(a, y - 6), (b - 6, y - 6), (b, y), (b - 6, y + 6), (a, y + 6)]
        elif point == "left":
            pts = [(a + 6, y - 6), (b, y - 6), (b, y + 6), (a + 6, y + 6), (a, y)]
        else:
            pts = [(a + 6, y - 6), (b - 6, y - 6), (b, y), (b - 6, y + 6), (a + 6, y + 6), (a, y)]
        s.poly(pts, fill="#FFFF80", stroke=N, sw=1.2)
        if side == "L":
            s.text(b + 5, y + 4, name, N, size=12)
        else:
            s.text(a - 5, y + 4, name, N, size=12, anchor="end")

    def sheet(s, x, y, w, h, des, fname):
        s.rect(x, y, w, h, fill="#80FF80", stroke=IC_S)
        s.text(x, y - 20, des, T, size=12)
        s.text(x, y - 6, fname, T, size=12)

    def caption(s, x, y, t, good):
        s.text(x, y, t, GREEN if good else RED, bold=True, anchor="middle")

    def save(s, name, top=0, border=None):
        h = s.h + top
        body = [f'<rect width="{s.w}" height="{h}" fill="{BG}"/>']
        if border:
            body.append(f'<rect x="3" y="3" width="{s.w-6}" height="{h-6}" fill="none" '
                        f'stroke="{border}" stroke-width="6"/>')
        body += [f'<g transform="translate(0,{top})">'] + s.e + ["</g>"]
        (OUT / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {h}" width="{s.w}" height="{h}">\n'
            + "\n".join(body) + "\n</svg>\n")


# ======================================================================
# Symbols
# ======================================================================

def fig_level_translator():
    s = S(600, 390)
    x, y, w, h = 250, 160, 140, 165
    s.box(x, y, w, h); s.text(x, y - 8, "U1"); s.text(x, y + h + 18, "TXS0104E")
    va = s.pin(x + 30, y, "U", "VCCA", 1)
    vb = s.pin(x + w - 30, y, "U", "VCCB", 12)
    s.line(va[0], va[1], va[0], 60, 190, 60); s.dot(230, 60); s.pwr(230, 60, "1V8")
    s.cap_v(190, 60, 120); s.gnd(190, 120)
    s.text(210, 84, "C1"); s.text(210, 100, "100nF"); s.text(210, 116, "16V")
    s.line(vb[0], vb[1], vb[0], 60, 450, 60); s.dot(410, 60); s.pwr(410, 60, "3V3")
    s.cap_v(450, 60, 120); s.gnd(450, 120)
    s.text(470, 84, "C2"); s.text(470, 100, "100nF"); s.text(470, 116, "16V")
    for i in range(4):
        yy = y + 40 + 24 * i
        e = s.pin(x, yy, "L", f"A{i+1}", 2 + i); s.line(e[0], e[1], 130, yy); s.label(136, yy, f"MCU-D{i}")
        e = s.pin(x + w, yy, "R", f"B{i+1}", 13 - i); s.line(e[0], e[1], 510, yy); s.label(426, yy, f"EXT-D{i}")
    e = s.pin(x, y + 145, "L", "OE", 8); s.line(e[0], e[1], 130, y + 145); s.label(136, y + 145, "LS-OE")
    e = s.pin(x + w // 2, y + h, "D", "GND", 7); s.gnd(*e)
    s.save("fig_level_translator.svg")


def fig_opamp():
    s = S(540, 410)
    o = s.opamp(260, 150)
    s.text(255, 98, "U1A"); s.text(318, 200, "MCP6002")
    s.line(120, o["p"][1], *o["p"]); s.label(126, o["p"][1], "SENSOR")
    s.line(*o["vp"], o["vp"][0], 50, 400, 50); s.dot(o["vp"][0], 50); s.pwr(o["vp"][0], 50, "5V")
    s.cap_v(400, 50, 90); s.gnd(400, 90)
    s.text(420, 66, "C1"); s.text(420, 82, "100nF 16V")
    s.line(*o["vn"], o["vn"][0], 215); s.gnd(o["vn"][0], 215)
    s.line(*o["o"], 480, 150); s.dot(420, 150); s.label(426, 150, "AMP-OUT")
    s.line(*o["n"], 230, o["n"][1], 230, 290); s.dot(230, 290)
    s.res_h(230, 420, 290); s.line(420, 290, 420, 150)
    s.text(325, 276, "R1  100k", anchor="middle")
    s.res_v(230, 290, 350); s.gnd(230, 350)
    s.text(242, 316, "R2"); s.text(242, 332, "10k")
    s.save("fig_opamp.svg")


def fig_buck():
    s = S(900, 365)
    x, y, w, h = 340, 80, 130, 150
    s.box(x, y, w, h); s.text(x, y - 8, "U1"); s.text(x, y + h + 18, "TPS563200")
    vin = s.pin(x, 105, "L", "VIN", 3)
    en = s.pin(x, 150, "L", "EN", 5)
    pg = s.pin(x, 190, "L", "PG", 6)
    bst = s.pin(x + w, 105, "R", "BST", 1)
    sw = s.pin(x + w, 150, "R", "SW", 2)
    fb = s.pin(x + w, 200, "R", "FB", 4)
    g = s.pin(440, y + h, "D", "GND", 7)
    # input
    s.line(50, 105, *vin); s.pwr(50, 105, "12V"); s.dot(80, 105); s.dot(140, 105)
    s.cap_v(80, 105, 270, polar=True); s.text(98, 170, "C1"); s.text(98, 186, "47uF"); s.text(98, 202, "25V")
    s.cap_v(140, 105, 270); s.text(158, 170, "C2"); s.text(158, 186, "100nF"); s.text(158, 202, "50V")
    a, b = s.port(220, 150, "BUCK-EN", point="right"); s.line(b, 150, *en)
    a, b = s.port(220, 190, "BUCK-PG", point="left"); s.line(b, 190, *pg)
    # switch node
    s.line(*bst, 530, 105); s.cap_v(530, 105, 150); s.text(548, 118, "C3"); s.text(548, 133, "100nF")
    s.line(*sw, 560, 150); s.dot(530, 150)
    s.ind_h(560, 150); s.text(600, 172, "L1", anchor="middle"); s.text(600, 188, "4.7uH 3A", anchor="middle")
    # output and feedback
    s.line(640, 150, 860, 150); s.pwr(860, 150, "3V3")
    s.dot(680, 150); s.dot(760, 150); s.dot(820, 150)
    s.res_v(680, 150, 200); s.text(692, 172, "R1"); s.text(692, 188, "45.3k")
    s.line(*fb, 680, 200); s.dot(680, 200)
    s.res_v(680, 200, 270); s.text(692, 232, "R2"); s.text(692, 248, "10k")
    s.cap_v(760, 150, 270); s.text(778, 205, "C4"); s.text(778, 221, "22uF"); s.text(778, 237, "10V")
    s.cap_v(820, 150, 270); s.text(838, 205, "C5"); s.text(838, 221, "22uF"); s.text(838, 237, "10V")
    # 0V
    s.line(80, 270, 820, 270); s.line(*g, 440, 270)
    for xx in (140, 440, 680, 760):
        s.dot(xx, 270)
    s.gnd(440, 270)
    s.text(520, 318, "VOUT = 0.6V × (1 + R1/R2) = 3.32V", GREEN, size=13)
    s.text(520, 338, "Keep the SW node copper small.", RED, size=13)
    s.save("fig_buck.svg", top=10)


def fig_complex_split():
    s = S(880, 290)
    # U1A configuration
    x, y = 130, 50
    s.box(x, y, 100, 150); s.text(x, y - 8, "U1A")
    for i, (n, p, net) in enumerate([("TCK", 23, "JTAG-TCK"), ("TMS", 22, "JTAG-TMS"), ("TDI", 21, "JTAG-TDI"),
                                     ("NRST", 6, "nRESET"), ("BOOT0", 31, "BOOT0")]):
        yy = y + 25 + 25 * i
        e = s.pin(x, yy, "L", n, p); s.line(e[0], e[1], 15, yy); s.label(18, yy, net)
    e = s.pin(x + 100, y + 25, "R", "TDO", 24); s.line(e[0], e[1], 340, y + 25); s.label(266, y + 25, "JTAG-TDO")
    s.text(180, 270, "Configuration", GREY, size=13, anchor="middle", italic=True)
    # U1B power
    x, y = 420, 90
    s.box(x, y, 110, 80); s.text(x - 2, y - 8, "U1B", anchor="end")
    e = s.pin(x + 30, y, "U", "VDD", 4); s.pwr(*e, "3V3")
    e = s.pin(x + 80, y, "U", "VDDA", 5); s.pwr(*e, "3V3-A")
    e = s.pin(x + 30, y + 80, "D", "VSS", 3); s.gnd(*e)
    e = s.pin(x + 80, y + 80, "D", "VSSA", 2); s.gnd(*e)
    s.text(475, 270, "Power", GREY, size=13, anchor="middle", italic=True)
    # U1C IO
    x, y = 650, 40
    s.box(x, y, 90, 175); s.text(x, y - 8, "U1C")
    for i, (n, p, net) in enumerate([("PA0", 7, "BTN-1"), ("PA1", 8, "BTN-2"), ("PA2", 9, "UART-TX"),
                                     ("PA3", 10, "UART-RX"), ("PA4", 11, None), ("PA5", 12, "SPI-SCK")]):
        yy = y + 25 + 25 * i
        e = s.pin(x + 90, yy, "R", n, p)
        if net:
            s.line(e[0], e[1], 865, yy); s.label(788, yy, net)
        else:
            s.nc(*e)
    s.text(695, 270, "IO", GREY, size=13, anchor="middle", italic=True)
    s.save("fig_complex_split.svg", top=10)


def fig_single_sided():
    s = S(440, 330)
    x, y = 110, 30
    nets = ["BTN-1", "BTN-2", "MCU-UART-TX", "MCU-UART-RX", None, "SPI-SCK", "SPI-MISO", "SPI-MOSI", "LED-CTL", None]
    s.box(x, y, 100, 22 * len(nets) + 20); s.text(x, y - 8, "U1C"); s.text(x, y + 22 * len(nets) + 40, "STM32G031K8")
    for i, net in enumerate(nets):
        yy = y + 22 + 22 * i
        e = s.pin(x + 100, yy, "R", f"PA{i}", 7 + i)
        if net:
            s.line(e[0], e[1], 400, yy); s.label(250, yy, net)
        else:
            s.nc(*e)
    s.save("fig_single_sided.svg")


def fig_dual_sided():
    s = S(600, 290)
    x, y, w, h = 230, 60, 140, 140
    s.box(x, y, w, h); s.text(x, y - 8, "U3"); s.text(x, y + h + 18, "CP2102N")
    for yy, n, p, net in [(90, "VBUS", 8, "USB-VBUS"), (130, "D+", 4, "USB-D-P"), (155, "D-", 5, "USB-D-N")]:
        e = s.pin(x, yy, "L", n, p); s.line(e[0], e[1], 80, yy); s.label(86, yy, net)
    for yy, n, p, net in [(90, "TXD", 26, "MCU-UART-RX"), (115, "RXD", 25, "MCU-UART-TX"),
                          (140, "RTS", 24, "MCU-UART-CTS"), (165, "CTS", 23, "MCU-UART-RTS")]:
        e = s.pin(x + w, yy, "R", n, p); s.line(e[0], e[1], 560, yy); s.label(406, yy, net)
    e = s.pin(300, y, "U", "VDD", 6); s.pwr(*e, "3V3")
    e = s.pin(300, y + h, "D", "GND", 3); s.gnd(*e)
    s.save("fig_dual_sided.svg", top=40)


# ======================================================================
# Nets and ports
# ======================================================================

def fig_power_ports():
    s = S(700, 330)
    s.line(80, 200, 80, 170); s.pwr(80, 170, "12V")
    s.line(190, 140, 190, 165); s.gnd(190, 165)
    s.line(300, 140, 300, 170); s.pwr(300, 170, "-12V", down=True)
    s.text(80, 255, "Positive rail", anchor="middle", size=13)
    s.text(190, 255, "0V", anchor="middle", size=13)
    s.text(300, 255, "Negative rail", anchor="middle", size=13)
    o = s.opamp(440, 175, w=80, h=80)
    s.text(435, 128, "U2")
    s.line(380, o["p"][1], *o["p"]); s.label(384, o["p"][1], "SIG-IN")
    s.line(380, o["n"][1], *o["n"]); s.label(384, o["n"][1], "SIG-FB")
    s.line(*o["o"], 555, 175); s.label(524, 175, "SIG-OUT")
    s.line(*o["vp"], o["vp"][0], 80, 620, 80); s.dot(o["vp"][0], 80); s.pwr(o["vp"][0], 80, "12V")
    s.line(*o["vn"], o["vn"][0], 270, 620, 270); s.dot(o["vn"][0], 270); s.pwr(o["vn"][0], 270, "-12V", down=True)
    s.cap_v(620, 80, 175); s.cap_v(620, 175, 270); s.dot(620, 175)
    s.line(620, 175, 655, 175); s.gnd(655, 175)
    s.text(596, 116, "C1", anchor="end"); s.text(596, 132, "100nF 25V", anchor="end")
    s.text(596, 216, "C2", anchor="end"); s.text(596, 232, "100nF 25V", anchor="end")
    s.save("fig_power_ports.svg", top=20)


def fig_bus():
    s = S(700, 300)
    s.box(60, 40, 100, 190); s.text(60, 32, "U1"); s.text(60, 248, "MCU")
    s.box(530, 40, 100, 190); s.text(530, 32, "U2"); s.text(530, 248, "SRAM")
    for i in range(8):
        yy = 60 + 20 * i
        e = s.pin(160, yy, "R", f"D{i}", 20 + i); s.line(e[0], e[1], 240, yy, 252, yy - 12)
        s.text(196, yy - 4, f"DATA{i}", N, size=11)
        e = s.pin(530, yy, "L", f"IO{i}", 13 + i); s.line(e[0], e[1], 460, yy, 448, yy - 12)
        s.text(462, yy - 4, f"DATA{i}", N, size=11)
    s.line(252, 36, 252, 265, 448, 265, 448, 36, sw=6)
    s.text(350, 257, "DATA[0..7]", N, size=13, anchor="middle")
    s.save("fig_bus.svg")


def fig_diff_pair():
    s = S(680, 230)
    s.box(40, 50, 130, 120); s.text(40, 42, "U1"); s.text(40, 188, "XC7A35T")
    s.box(520, 50, 120, 120); s.text(520, 42, "U2"); s.text(520, 188, "AD9226")
    p1 = s.pin(170, 85, "R", "IO_L1P", "A4"); n1 = s.pin(170, 135, "R", "IO_L1N", "A5")
    p2 = s.pin(520, 85, "L", "CLK+", 7); n2 = s.pin(520, 135, "L", "CLK-", 8)
    s.line(*p1, *p2); s.line(*n1, *n2)
    s.label(210, 85, "ADC-CLK-P"); s.label(210, 135, "ADC-CLK-N")
    for yy in (85, 135):
        s.line(330, yy, 330, yy - 14, c=RED, sw=1.5)
        s.rect(330, yy - 26, 24, 12, fill=BG, stroke=RED, sw=1.2)
        s.text(342, yy - 16, "DP", RED, size=9, anchor="middle")
    s.dot(440, 85); s.dot(440, 135); s.res_v(440, 85, 135)
    s.text(452, 106, "R1"); s.text(452, 122, "100R")
    s.save("fig_diff_pair.svg")


def fig_ports():
    s = S(700, 200)
    s.box(270, 45, 140, 120); s.text(340, 110, "MOTOR DRIVE", IC_S, size=13, anchor="middle")
    a, b = s.port(100, 80, "MOTOR-EN", point="right"); s.line(b, 80, 270, 80)
    a, b = s.port(100, 130, "MOTOR-DIR", point="right"); s.line(b, 130, 270, 130)
    s.text(90, 85, "input", GREY, size=12, anchor="end", italic=True)
    s.text(90, 135, "input", GREY, size=12, anchor="end", italic=True)
    s.line(410, 80, 450, 80); a, b = s.port(450, 80, "I-SENSE", point="right")
    s.text(b + 10, 85, "output", GREY, size=12, italic=True)
    s.line(410, 130, 450, 130); a, b = s.port(450, 130, "I2C-SDA", point="both")
    s.text(b + 10, 135, "bidirectional", GREY, size=12, italic=True)
    s.save("fig_ports.svg")


# ======================================================================
# Sheets, compartments, notes
# ======================================================================

def fig_compartments():
    s = S(760, 320)
    titles = ["POWER", "MCU", "SENSORS", "CONNECTORS"]

    def filler(x, y):
        s.rect(x, y, 34, 26, fill=IC_F, stroke=IC_S, sw=1)
        s.line(x - 25, y + 13, x, y + 13, sw=1.5); s.line(x + 34, y + 13, x + 60, y + 13, sw=1.5)

    # avoid: a box per compartment
    s.rect(20, 30, 340, 240, stroke="#333", sw=1)
    boxes = [(28, 38, 156, 108), (192, 38, 160, 108), (28, 154, 196, 108), (232, 154, 120, 108)]
    for (x, y, w, h), t in zip(boxes, titles):
        s.rect(x, y, w, h, stroke=W, sw=4); s.text(x + 8, y + 20, t, TITLE, size=13, bold=True)
        filler(x + 50, y + 55)
    s.caption(190, 300, "A box per compartment (avoid)", False)
    # use: single dividing lines
    x0 = 400
    s.rect(x0, 30, 340, 240, stroke="#333", sw=1)
    s.line(x0, 150, x0 + 340, 150, sw=4)
    s.line(x0 + 170, 30, x0 + 170, 150, sw=4)
    s.line(x0 + 220, 150, x0 + 220, 270, sw=4)
    for (x, y), t in zip([(x0, 30), (x0 + 170, 30), (x0, 150), (x0 + 220, 150)], titles):
        s.text(x + 8, y + 20, t, TITLE, size=13, bold=True)
        filler(x + 50, y + 55)
    s.caption(570, 300, "Single dividing lines (use)", True)
    s.save("fig_compartments.svg")


def fig_title_block():
    s = S(580, 210)
    x0, y0, rh = 20, 20, 28
    cols = [20, 110, 250, 330, 440, 560]
    rows = [("TITLE", "Power Supply", None, None), ("PROJECT", "Example Project", None, None),
            ("DRAWN BY", "A. Engineer", "CHECKED", "B. Reviewer"),
            ("REVISION", "B", "SHEET", "3 of 8"),
            ("DATE", "2026-11-03", "FILE", "power.SchDoc")]
    s.rect(x0, y0, 540, rh * 5 + 22, fill="white", stroke="#222", sw=1.5)
    for i, (l1, v1, l2, v2) in enumerate(rows):
        y = y0 + rh * i
        if i:
            s.line(x0, y, cols[4], y, c="#222", sw=1)
        s.text(cols[0] + 6, y + 19, l1, T, size=11, bold=True)
        s.text(cols[1] + 6, y + 19, v1, "#111", size=13)
        if l2:
            s.line(cols[2], y, cols[2], y + rh, c="#222", sw=1); s.line(cols[3], y, cols[3], y + rh, c="#222", sw=1)
            s.text(cols[2] + 6, y + 19, l2, T, size=11, bold=True)
            s.text(cols[3] + 6, y + 19, v2, "#111", size=13)
    s.line(cols[1], y0, cols[1], y0 + rh * 5, c="#222", sw=1)
    s.line(cols[4], y0, cols[4], y0 + rh * 5, c="#222", sw=1)
    s.line(x0, y0 + rh * 5, x0 + 540, y0 + rh * 5, c="#222", sw=1)
    s.text((cols[4] + cols[5]) / 2, y0 + 76, "LOGO", GREY, size=16, anchor="middle", bold=True)
    s.text(x0 + 6, y0 + rh * 5 + 16, "© 2026 Example Company. All rights reserved.", "#333", size=11)
    s.save("fig_title_block.svg")


def fig_notes():
    s = S(560, 300)
    s.box(420, 70, 100, 110); s.text(420, 62, "U1"); s.text(420, 198, "MCU")
    xi = s.pin(420, 100, "L", "XIN", 2); xo = s.pin(420, 150, "L", "XOUT", 3)
    s.line(*xi, 205, 100); s.line(*xo, 205, 150)
    s.dot(260, 100); s.dot(260, 150); s.crystal_v(260, 100, 150)
    s.text(280, 122, "Y1"); s.text(280, 138, "16MHz 9pF")
    s.cap_h(155, 205, 100); s.cap_h(155, 205, 150)
    s.text(180, 76, "C1  12pF", anchor="middle"); s.text(180, 182, "C2  12pF", anchor="middle")
    s.line(155, 100, 120, 100, 120, 200); s.line(155, 150, 120, 150); s.dot(120, 150); s.gnd(120, 200)
    s.text(30, 268, "C1 = C2 = 2 × (CL - Cstray) = 2 × (9pF - 3pF) = 12pF", GREEN, size=13)
    s.text(30, 290, "Place Y1, C1 and C2 within 5mm of U1. No other traces under Y1.", RED, size=13)
    s.save("fig_notes.svg", top=10)


# ======================================================================
# Common structures
# ======================================================================

def fig_decoupling():
    s = S(640, 300)
    s.line(60, 70, 565, 70); s.pwr(60, 70, "3V3")
    for x, n, v, r in [(110, "C1", "10uF", "10V"), (195, "C2", "1uF", "16V"),
                       (280, "C3", "100nF", "16V"), (365, "C4", "100nF", "16V")]:
        s.dot(x, 70); s.cap_v(x, 70, 150)
        s.text(x + 20, 102, n); s.text(x + 20, 118, v); s.text(x + 20, 134, r)
    s.line(110, 150, 365, 150); s.dot(195, 150); s.dot(280, 150); s.gnd(237, 150); s.dot(237, 150)
    x, y = 440, 120
    s.box(x, y, 150, 90); s.text(x, y - 8, "U1B"); s.text(x, y + 108, "STM32G031K8")
    for px, num in [(475, 1), (520, 17), (565, 32)]:
        e = s.pin(px, y, "U", "VDD", num); s.line(*e, px, 70)
    s.dot(475, 70); s.dot(520, 70)
    e1 = s.pin(552, y + 90, "D", "VSS", 16); e2 = s.pin(580, y + 90, "D", "VSS", 33)
    s.line(*e1, *e2); s.dot(566, 240); s.gnd(566, 240)
    s.save("fig_decoupling.svg", top=10)


def fig_lowside():
    s = S(460, 330)
    s.pwr(300, 70, "12V"); s.dot(300, 70)
    s.line(300, 70, 300, 80); s.ind_v(300, 80); s.line(300, 160, 300, 170)
    s.text(285, 116, "L1", anchor="end"); s.text(285, 132, "SOLENOID", anchor="end")
    s.line(300, 70, 370, 70, 370, 95); s.diode_up(370, 95, 135); s.line(370, 135, 370, 170, 300, 170); s.dot(300, 170)
    s.text(384, 112, "D1"); s.text(384, 128, "SS14")
    q = s.nmos(300, 205); s.line(300, 170, 300, 175)
    s.text(316, 202, "Q1"); s.text(316, 218, "AO3400A")
    s.gnd(*q["s"])
    s.line(*q["g"], 230, 205); s.dot(230, 205)
    s.res_h(150, 230, 205); s.text(190, 190, "R1  100R", anchor="middle")
    s.line(150, 205, 60, 205); s.label(64, 205, "SOL-EN")
    s.res_v(230, 205, 265); s.gnd(230, 265)
    s.text(218, 232, "R2", anchor="end"); s.text(218, 248, "10k", anchor="end")
    s.save("fig_lowside.svg", top=10)


def fig_vsense():
    s = S(480, 320)
    s.pwr(200, 60, "VBAT")
    s.res_v(200, 60, 150); s.text(188, 92, "R1", anchor="end"); s.text(188, 108, "100k 1%", anchor="end")
    s.dot(200, 150); s.line(200, 150, 400, 150); s.label(282, 150, "VBAT-SENSE")
    s.dot(270, 150); s.cap_v(270, 150, 240)
    s.text(290, 185, "C1"); s.text(290, 201, "100nF"); s.text(290, 217, "16V")
    s.res_v(200, 150, 240); s.text(188, 190, "R2", anchor="end"); s.text(188, 206, "33k 1%", anchor="end")
    s.line(200, 240, 270, 240); s.dot(235, 240); s.gnd(235, 240)
    s.text(40, 312, "VBAT-SENSE = VBAT × 33k / 133k  (13.2V max gives 3.28V)", GREEN, size=13)
    s.save("fig_vsense.svg", top=20)


# ======================================================================
# Hierarchy
# ======================================================================

def fig_top_sheet():
    s = S(760, 330)
    s.sheet(40, 60, 150, 140, "U_POWER", "power.SchDoc")
    s.sheet(300, 60, 160, 160, "U_MCU", "mcu.SchDoc")
    s.sheet(580, 60, 150, 140, "U_SENSORS", "sensors.SchDoc")
    s.entry(190, 100, "3V3-PG", "R", "out")
    s.entry(300, 100, "3V3-PG", "L", "in")
    s.line(190, 100, 300, 100)
    for yy, n, k_mcu, k_sen in [(100, "I2C-SCL", "out", "in"), (125, "I2C-SDA", "bi", "bi"), (165, "SENS-INT", "in", "out")]:
        s.entry(460, yy, n, "R", k_mcu); s.entry(580, yy, n, "L", k_sen); s.line(460, yy, 580, yy)
    for i, (n, filled) in enumerate([("MH1", False), ("MH2", False), ("MH3", False), ("MH4", False), ("FD1", True), ("FD2", True)]):
        cx = 260 + 50 * i
        s.e.append(f'<circle cx="{cx}" cy="285" r="11" fill="{P if filled else BG}" stroke="{T}" stroke-width="2"/>')
        s.text(cx, 266, n, T, size=11, anchor="middle")
    s.save("fig_top_sheet.svg")


# ======================================================================
# Deviations
# ======================================================================

def fig_bipolar_stack():
    s = S(380, 440)
    s.pwr(200, 60, "12V")
    rows = [(60, 135, "R1", "10k"), (135, 210, "R2", "2.2k"), (210, 285, "R3", "2.2k"), (285, 360, "R4", "10k")]
    for y1, y2, n, v in rows:
        s.res_v(200, y1, y2); s.text(188, (y1 + y2) / 2 - 2, n, anchor="end"); s.text(188, (y1 + y2) / 2 + 14, v, anchor="end")
    s.dot(200, 135); s.line(200, 135, 300, 135); s.label(214, 135, "REF-HI")
    s.dot(200, 210); s.line(200, 210, 240, 210); s.gnd(240, 210)
    s.dot(200, 285); s.line(200, 285, 300, 285); s.label(214, 285, "REF-LO")
    s.pwr(200, 360, "-12V", down=True)
    s.save("fig_bipolar_stack.svg", top=10)


def fig_hbridge():
    s = S(640, 330)
    s.line(200, 70, 440, 70); s.pwr(320, 70, "VBAT"); s.dot(320, 70)
    s.line(200, 270, 440, 270); s.gnd(320, 270); s.dot(320, 270)
    legs = [(200, False, "Q1", "Q2", "MOT-A-HI", "MOT-A-LO"), (440, True, "Q3", "Q4", "MOT-B-HI", "MOT-B-LO")]
    for x, mir, qh, ql, nh, nl in legs:
        hi = s.nmos(x, 120, mirror=mir); lo = s.nmos(x, 210, mirror=mir)
        s.line(*hi["d"], x, 70); s.line(*lo["s"], x, 270)
        s.line(*hi["s"], *lo["d"]); s.dot(x, 165)
        tx, anc = (x + 16, "start") if not mir else (x - 16, "end")
        s.text(tx, 108, qh, anchor=anc); s.text(tx, 228, ql, anchor=anc)
        if not mir:
            s.line(*hi["g"], 60, 120); s.label(64, 120, nh)
            s.line(*lo["g"], 60, 210); s.label(64, 210, nl)
        else:
            s.line(*hi["g"], 580, 120); s.label(576, 120, nh, anchor="end")
            s.line(*lo["g"], 580, 210); s.label(576, 210, nl, anchor="end")
    s.line(200, 165, 298, 165); s.line(342, 165, 440, 165)
    s.motor(320, 165); s.text(320, 132, "M1", anchor="middle")
    s.save("fig_hbridge.svg", top=10)


# ======================================================================
# Bad practices (avoid / use pairs)
# ======================================================================

def fig_bad_footprint():
    s = S(720, 285)
    s.box(120, 50, 110, 140); s.text(120, 42, "U1"); s.text(120, 210, "24C02")
    for i, n in enumerate(["A0", "A1", "A2", "GND"]):
        s.pin(120, 70 + 35 * i, "L", n, i + 1)
    for i, n in enumerate(["VCC", "WP", "SCL", "SDA"]):
        s.pin(230, 70 + 35 * i, "R", n, 8 - i)
    s.line(90, 175, 60, 175, 60, 195); s.gnd(60, 195)
    s.line(260, 70, 290, 70, 290, 40); s.pwr(290, 40, "3V3")
    s.line(90, 70, 70, 70, 70, 175); s.line(90, 105, 70, 105); s.line(90, 140, 70, 140)
    s.dot(70, 105); s.dot(70, 140); s.dot(70, 175)
    s.line(260, 140, 300, 140); s.label(266, 140, "I2C-SCL")
    s.line(260, 175, 300, 175); s.label(266, 175, "I2C-SDA")
    s.line(260, 105, 285, 105, 285, 195); s.gnd(285, 195)
    s.caption(170, 278, "Package order (avoid)", False)
    x0 = 470
    s.box(x0, 70, 110, 110); s.text(x0, 62, "U1"); s.text(x0, 200, "24C02")
    e = s.pin(x0 + 55, 70, "U", "VCC", 8); s.pwr(*e, "3V3")
    e = s.pin(x0 + 55, 180, "D", "GND", 4); s.gnd(*e)
    for i, (n, p) in enumerate([("A0", 1), ("A1", 2), ("A2", 3), ("WP", 7)]):
        s.pin(x0, 95 + 22 * i, "L", n, p)
    s.line(x0 - 30, 95, x0 - 45, 95, x0 - 45, 175)
    for yy in (117, 139, 161):
        s.line(x0 - 30, yy, x0 - 45, yy); s.dot(x0 - 45, yy)
    s.gnd(x0 - 45, 175)
    for i, (n, p) in enumerate([("SCL", 6), ("SDA", 5)]):
        yy = 110 + 25 * i
        e = s.pin(x0 + 110, yy, "R", n, p); s.line(*e, x0 + 215, yy); s.label(x0 + 148, yy, f"I2C-{n}")
    s.caption(x0 + 55, 278, "Grouped by function (use)", True)
    s.save("bad_footprint.svg", top=30)


def fig_bad_rats_nest():
    s = S(840, 230)

    def header(x, y, n=4):
        s.box(x, y, 36, 22 * n + 10); s.text(x, y - 8, "P1")
        for i in range(n):
            s.text(x + 18, y + 24 + 22 * i, str(i + 1), size=12, anchor="middle")
        return [y + 20 + 22 * i for i in range(n)]

    def mcu(x, y, names):
        s.box(x, y, 90, 22 * len(names) + 10); s.text(x, y - 8, "U2")
        for i, n in enumerate(names):
            s.text(x + 8, y + 24 + 22 * i, n, size=12)
        return [y + 20 + 22 * i for i in range(len(names))]

    names = ["SWDIO", "SWCLK", "NRST", "SWO"]
    ys = header(30, 40); ms = mcu(250, 60, names)
    for a, b, xm in [(0, 2, 110), (1, 0, 150), (2, 3, 130), (3, 1, 170)]:
        s.line(66, ys[a], xm, ys[a], xm, ms[b], 250, ms[b])
    s.line(110, ys[0], 110, 190, 200, 190, 200, ms[2], 250, ms[2])
    s.caption(170, 222, "Wires across the sheet (avoid)", False)
    ys = header(440, 40); ms = mcu(730, 60, names)
    nm = ["DBG-SWDIO", "DBG-SWCLK", "DBG-NRST", "DBG-SWO"]
    for i, y in enumerate(ys):
        s.line(476, y, 580, y); s.label(482, y, nm[i])
    for i, y in enumerate(ms):
        s.line(620, y, 730, y); s.label(722, y, nm[i], anchor="end")
    s.caption(640, 222, "Net labels (use)", True)
    s.save("bad_rats_nest.svg")


def fig_bad_text():
    s = S(720, 230)
    s.line(40, 60, 200, 60); s.dot(90, 60); s.dot(150, 60)
    s.res_v(90, 60, 150); s.cap_v(150, 60, 150)
    s.text(100, 100, "R1", P); s.text(100, 118, "10k", P); s.text(130, 118, "C1", P); s.text(130, 136, "100nF", P)
    s.line(90, 150, 90, 160, 150, 160, 150, 150); s.line(120, 160, 120, 165); s.gnd(120, 165)
    s.caption(120, 222, "Overlapping (avoid)", False)
    s.line(280, 60, 440, 60); s.dot(330, 60); s.dot(390, 60)
    s.res_v(330, 60, 150); s.cap_v(390, 60, 150)
    s.text(318, 125, "R1  10k", P, rot=-90); s.text(378, 130, "C1  100nF", P, rot=-90)
    s.line(330, 150, 330, 160, 390, 160, 390, 150); s.line(360, 160, 360, 165); s.gnd(360, 165)
    s.caption(360, 222, "Rotated (avoid)", False)
    s.line(510, 60, 700, 60); s.dot(550, 60); s.dot(640, 60)
    s.res_v(550, 60, 150); s.cap_v(640, 60, 150)
    s.text(562, 100, "R1", P); s.text(562, 118, "10k", P)
    s.text(652, 100, "C1", P); s.text(652, 118, "100nF", P); s.text(652, 136, "16V", P)
    s.line(550, 150, 550, 160, 640, 160, 640, 150); s.line(595, 160, 595, 165); s.gnd(595, 165)
    s.caption(600, 222, "Horizontal and clear (use)", True)
    s.save("bad_text.svg")


# ======================================================================
# Examples: the same circuit badly and well drawn
# ======================================================================

def fig_bad_example():
    s = S(480, 370)
    s.box(20, 80, 40, 50); s.text(20, 72, "P1")
    s.text(40, 100, "1", size=12, anchor="middle"); s.text(40, 120, "2", size=12, anchor="middle")
    s.box(260, 60, 140, 50); s.text(260, 52, "U1"); s.text(330, 82, "LM1117", size=13, anchor="middle")
    for x, n, p in [(290, "GND", 1), (330, "VOUT", 2), (370, "VIN", 3)]:
        s.line(x, 110, x, 140, c=IC_S, sw=2); s.text(x, 104, n, size=10, anchor="middle"); s.text(x + 5, 128, str(p), size=10)
    s.line(60, 95, 200, 95, 200, 170, 370, 170, 370, 140); s.dot(120, 95)
    s.cap_v(120, 95, 165, plus=True); s.gnd(120, 165)
    s.text(100, 160, "C1 10uF", P, rot=-90)
    s.line(60, 115, 80, 115, 80, 250, 290, 250, 290, 140)
    s.line(330, 140, 330, 230, 150, 230); s.dot(240, 230)
    s.cap_v(240, 230, 190); s.gnd(240, 190, up=True); s.text(258, 214, "C2", P)
    s.res_v(240, 230, 280, zig=True); s.text(252, 258, "R1", P)
    s.led_v(240, 280, 310, colour="none"); s.gnd(240, 310)
    s.text(250, 296, "D1", P); s.text(256, 300, "1k", P)
    s.pwr(150, 230, "3V3", down=True)
    s.save("bad_example.svg", top=10, border=RED)


def fig_good_example():
    s = S(690, 290)
    s.box(20, 80, 40, 50); s.text(20, 72, "P1")
    s.text(40, 100, "1", size=12, anchor="middle"); s.text(40, 120, "2", size=12, anchor="middle")
    s.text(20, 150, "VIN 5-12V", N, size=12)
    s.line(60, 95, 260, 95); s.dot(130, 95)
    s.cap_v(130, 95, 200); s.text(150, 140, "C1"); s.text(150, 158, "10uF"); s.text(150, 176, "25V")
    s.line(60, 115, 90, 115, 90, 200, 560, 200)
    for xx in (130, 330, 370, 460):
        s.dot(xx, 200)
    s.gnd(330, 200)
    s.box(260, 75, 140, 70); s.text(260, 67, "U1"); s.text(260, 162, "LM1117-3.3", size=13)
    s.text(268, 100, "VIN", size=13); s.text(392, 100, "VOUT", size=13, anchor="end"); s.text(370, 139, "GND", size=13, anchor="middle")
    s.text(250, 90, "3", size=11, anchor="end"); s.text(410, 90, "2", size=11)
    s.line(370, 145, 370, 200, c=IC_S, sw=2); s.text(376, 160, "1", size=11)
    s.line(400, 95, 620, 95); s.dot(460, 95); s.dot(560, 95)
    s.cap_v(460, 95, 200); s.text(480, 140, "C2"); s.text(480, 158, "10uF"); s.text(480, 176, "10V")
    s.res_v(560, 95, 150); s.led_v(560, 150, 200)
    s.text(574, 120, "R1"); s.text(574, 138, "1k"); s.text(574, 172, "LD1"); s.text(574, 190, "GREEN")
    s.pwr(620, 95, "3V3")
    s.save("good_example.svg", top=10, border=GREEN)


if __name__ == "__main__":
    figs = [v for k, v in sorted(globals().items()) if k.startswith("fig_")]
    for f in figs:
        f()
    print(f"wrote {len(figs)} figures to {OUT}")
