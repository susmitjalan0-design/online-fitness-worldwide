#!/usr/bin/env python3
"""2026-12-08 carousel: Nordic walking for women over 50. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-08")
W, H, M, BAND = a3.W, a3.H, a3.MARGIN, a3.BAND_H
WHITE, INK, BLUE, MIST, LINE = a3.WHITE, a3.INK_DEEP, a3.BLUE, a3.MIST, a3.LINE
F = a3.font
TOTAL = 8
CX, CW = M - 8 + 40, (W - M + 8) - (M - 8) - 80   # card text box

def band(im, i):
    d = ImageDraw.Draw(im)
    d.rectangle((0, H - BAND, W, H), fill=WHITE)
    logo = a3.logo_plain(500)
    a3.paste(im, logo, ((W - logo.width) // 2, H - BAND + 30))
    a3.dots(im, i, total=TOTAL, y=H - 46)

# ---- block engine: each block returns height; draw when im given ----
def blk(im, kind, y, *a):
    d = ImageDraw.Draw(im) if im is not None else None
    if kind == "kicker":
        f = F(500, 34); lines = a3.wrap(a[0], f, W - 2 * M)
        h = 7 + 22 + a3.measure(lines, f, 1.25)
        if d: d.rectangle((M, y, M + 64, y + 7), fill=WHITE); a3.draw_lines(im, M, y + 29, lines, f, WHITE, 1.25, width=W - 2 * M)
        return h
    if kind == "big":
        f = F(800, a[1]); lines = a[0].split("\n")
        h = a3.measure(lines, f, 0.95)
        if d: a3.draw_lines(im, M - 6, y - int(a[1] * 0.12), lines, f, WHITE, 0.95, tracking=-0.02, width=W - 2 * M)
        return h - int(a[1] * 0.12)
    if kind == "sub":
        f = F(500, 36); lines = a3.wrap(a[0], f, W - 2 * M)
        h = a3.measure(lines, f, 1.25)
        if d: a3.draw_lines(im, M, y, lines, f, (215, 225, 255, 255), 1.25, width=W - 2 * M)
        return h
    if kind == "card":
        items = a[0]
        inner = sum(citem(None, it, 0) for it in items) + 44 + 40
        if d:
            a3.rounded_card(im, (M - 8, y, W - M + 8, y + inner), radius=28, fill=WHITE)
            yy = y + 44
            for it in items: yy += citem(im, it, yy)
        return inner
    if kind == "gap":
        return a[0]
    raise ValueError(kind)

def citem(im, it, y):
    k = it[0]; d = ImageDraw.Draw(im) if im is not None else None
    def txt(text, w, s, col, lead, gap_after, track=0.0):
        f = F(w, s); lines = a3.wrap(text, f, CW)
        if d: a3.draw_lines(im, CX, y, lines, f, col, lead, tracking=track, width=CW)
        return a3.measure(lines, f, lead) + gap_after
    if k == "head":  return txt(it[1], 800, it[2] if len(it) > 2 else 58, INK, 1.1, 22, -0.015)
    if k == "body":  return txt(it[1], 500, 38, INK, 1.32, 20)
    if k == "lead":  return txt(it[1], 640, 40, BLUE, 1.25, 16)
    if k == "src":   return txt(it[1], 400, 26, MIST, 1.3, 0)
    if k == "rule":
        if d: d.rectangle((CX, y, CX + 88, y + 6), fill=BLUE)
        return 6 + 26
    if k == "line":
        if d: d.rectangle((CX, y, CX + CW, y + 2), fill=LINE)
        return 2 + 24
    if k == "rows":   # [(big, label)]
        tot = 0
        for n, (big, lab) in enumerate(it[1]):
            fb, fl = F(800, 64), F(500, 34)
            bw = 300
            ll = a3.wrap(lab, fl, CW - bw - 10)
            hh = max(a3.measure([big], fb, 1.0), a3.measure(ll, fl, 1.25))
            if d:
                a3.draw_lines(im, CX, y + tot - 6, [big], fb, BLUE, 1.0, tracking=-0.02, width=bw)
                lh = a3.measure(ll, fl, 1.25)
                a3.draw_lines(im, CX + bw + 10, y + tot + max(0, (hh - lh) // 2), ll, fl, INK, 1.25, width=CW - bw - 10)
            tot += hh
            if n < len(it[1]) - 1:
                if d: d.rectangle((CX, y + tot + 20, CX + CW, y + tot + 22), fill=LINE)
                tot += 44
        return tot + 28
    if k == "compare":  # (labelA, valA, labelB, valB, unit)
        la, va, lb, vb, unit = it[1:]
        colw = (CW - 40) // 2
        fl, fv, fu = F(640, 28), F(800, 92), F(500, 30)
        h = 34 + 100 + 14 + 16 + 40
        mx = max(float(va.rstrip('%')), float(vb.rstrip('%')))
        if d:
            for j, (lab, val, col) in enumerate(((la, va, BLUE), (lb, vb, INK))):
                x = CX + j * (colw + 40)
                d.text((x, y), lab.upper(), font=fl, fill=col)
                d.text((x, y + 30), val, font=fv, fill=col)
                bw = int(colw * float(val.rstrip('%')) / mx)
                d.rounded_rectangle((x, y + 148, x + bw, y + 162), radius=7, fill=col)
                d.text((x, y + 172), unit, font=fu, fill=MIST)
        return h + 30 + 28
    raise ValueError(k)

def slide(i, blocks, name, center=True):
    im = a3.bg_diagonal_gradient()
    top, bottom = 84, H - BAND - 60
    total = sum(blk(None, b[0], 0, *b[1:]) for b in blocks)
    if total > bottom - top: raise SystemExit(f"{name}: overflow {total} > {bottom-top}")
    y = top + ((bottom - top - total) // 2 if center else 0)
    y = max(top, y - 20)
    for b in blocks: y += blk(im, b[0], y, *b[1:])
    band(im, i)
    p = OUT / name
    im.convert("RGB").save(p, "PNG")
    return p, total

S = []
S.append(slide(0, [
    ("kicker", "Walking with poles, after 50"),
    ("gap", 30),
    ("big", "Should you\nwalk with\npoles?", 122),
    ("gap", 36),
    ("card", [("head", "What reviews and trials report on Nordic walking", 54), ("rule",),
              ("body", "Including the one randomised trial that enrolled only women, aged over 55.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "Bullo 2018: 15 studies, aged 60 to 92"),
    ("gap", 24),
    ("card", [("head", "Nordic walking vs staying sedentary", 52),
              ("rows", [("0.92", "aerobic capacity"), ("0.66", "upper-limb strength"), ("0.43", "lower-limb strength")]),
              ("body", "Effect sizes. One went the other way: static balance, \u22120.72."),
              ("line",), ("src", "Bullo et al., Rejuvenation Research, 2018.")]),
], "02-older-adults.png"))
S.append(slide(2, [
    ("kicker", "Liu and Kim 2025: 22 trials, 1,271 people"),
    ("gap", 30),
    ("big", "\u22122.92", 190),
    ("sub", "Systolic blood pressure, mean difference. Average age 62.21."),
    ("gap", 36),
    ("card", [("lead", "Maximal oxygen consumption went up (SMD 0.60)."),
              ("body", "Body weight, waist circumference and body fat percentage also fell."),
              ("line",), ("src", "Liu and Kim, Archives of Gerontology and Geriatrics, 2025.")]),
], "03-blood-pressure.png"))
S.append(slide(3, [
    ("kicker", "The one trial in women only"),
    ("gap", 24),
    ("card", [("head", "74 women over 55, for 12 weeks", 54),
              ("rows", [("38", "Nordic walking"), ("36", "conventional walking")]),
              ("lead", "Both groups improved aerobic capacity and lowered total cholesterol."),
              ("body", "The authors observed no difference between the two groups."),
              ("line",), ("src", "Witkowska et al., J Phys Act Health, 2021.")]),
], "04-women-over-55.png"))
S.append(slide(4, [
    ("kicker", "Takeshima 2013: 65 older adults, 12 weeks"),
    ("gap", 24),
    ("card", [("head", "Upper-body strength gain", 52),
              ("compare", "Band resistance", "22.3%", "Nordic walking", "11.6%", "vs walking and control"),
              ("body", "Cardiorespiratory fitness: +10.9% with Nordic walking, +10.6% with walking. No group improved on balance."),
              ("line",), ("src", "Takeshima et al., J Sports Sci Med, 2013.")]),
], "05-poles-vs-bands.png"))
S.append(slide(5, [
    ("kicker", "Bieler 2017: 152 people aged 60+ with hip osteoarthritis"),
    ("gap", 24),
    ("card", [("head", "Strength training, Nordic walking or home exercise", 50),
              ("rows", [("+1.4", "more chair stands at 12 months with Nordic walking than strength training")]),
              ("body", "At 4 months, the gain in 30-second chair stands was similar in all three groups."),
              ("line",), ("src", "Bieler et al., Scand J Med Sci Sports, 2017. 95% CI 0.02 to 2.8.")]),
], "06-hip-oa.png"))
S.append(slide(6, [
    ("kicker", "Who was studied, and the limits"),
    ("gap", 40),
    ("card", [("head", "Only one trial enrolled women alone", 58), ("rule",),
              ("body", "Most studies mixed older men and women, or people with health conditions."),
              ("lead", "Low bone density (3 trials): very low certainty, and not enough data on fractures or falls."),
              ("line",), ("src", "Rodrigues et al., J Aging Phys Act, 2021.")]),
], "07-limits.png"))

def cta():
    im = a3.bg_diagonal_gradient()
    d = ImageDraw.Draw(im)
    y = 120
    d.rectangle((M, y, M + 64, y + 7), fill=WHITE)
    y += 40
    f = F(800, 76)
    lines = a3.wrap("Train live online with OnlineFitnessWorldwide", f, W - 2 * M)
    y = a3.draw_lines(im, M, y, lines, f, WHITE, 1.05, tracking=-0.02, width=W - 2 * M) + 30
    fs = F(500, 38)
    y = a3.draw_lines(im, M, y, a3.wrap("Live strength and conditioning coaching, wherever you are in the world.", fs, W - 2 * M), fs, (215, 225, 255, 255), 1.3, width=W - 2 * M) + 70
    top = y
    a3.rounded_card(im, (M - 8, top, W - M + 8, top + 370), radius=28, fill=WHITE)
    fh = F(640, 40)
    a3.draw_lines(im, CX, top + 44, a3.wrap("All eight sources, every number and who was studied:", fh, CW), fh, INK, 1.25, width=CW)
    a3.rounded_pill(im, (CX, top + 186), (CX + CW, top + 276), BLUE, "Read the full post on the blog", F(640, 38), WHITE)
    fu = F(500, 24)
    a3.draw_lines(im, CX, top + 304, ["onlinefitnessworldwide.com/blog/nordic-walking-for-women-over-50"], fu, MIST, 1.2, width=CW)
    band(im, 7)
    p = OUT / "08-cta.png"
    im.convert("RGB").save(p, "PNG")
    return p, 0
S.append(cta())
for p, t in S: print(p, t)
imgs = [Image.open(p) for p, _ in S]
tw = 2160 // 4; th = int(tw * H / W)
sheet = Image.new("RGB", (tw * 4 + 50, th * 2 + 30), (240, 240, 240))
for n, im in enumerate(imgs):
    sheet.paste(im.resize((tw, th)), (10 + (n % 4) * (tw + 10), 10 + (n // 4) * (th + 10)))
sheet.save(OUT / "contact-sheet.png")
