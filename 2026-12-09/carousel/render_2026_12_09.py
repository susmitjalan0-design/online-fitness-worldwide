#!/usr/bin/env python3
"""2026-12-09 carousel: Pool exercise for women over 60. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-09")
W, H, M, BAND = a3.W, a3.H, a3.MARGIN, a3.BAND_H
WHITE, INK, BLUE, MIST, LINE = a3.WHITE, a3.INK_DEEP, a3.BLUE, a3.MIST, a3.LINE
F = a3.font
TOTAL = 9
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
    ("kicker", "Exercise in the pool, after 50 and 60"),
    ("gap", 30),
    ("big", "Is the pool\nworth it?", 128),
    ("gap", 36),
    ("card", [("head", "What reviews and trials report on aquatic exercise", 54), ("rule",),
              ("body", "Four of the eight sources enrolled only postmenopausal women.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "Cochrane 2016: 13 trials, 1,190 people"),
    ("gap", 24),
    ("card", [("head", "Knee or hip osteoarthritis: pool vs control", 52),
              ("rows", [("\u22120.31", "pain"), ("\u22120.32", "disability"), ("\u22120.25", "quality of life")]),
              ("body", "Small, short-term gains: about 5 points on a 0 to 100 scale for pain and disability. 75% female, average age 68."),
              ("line",), ("src", "Bartels et al., Cochrane Database Syst Rev, 2016. Standardised mean differences.")]),
], "02-osteoarthritis.png"))
S.append(slide(2, [
    ("kicker", "Moreira 2013: 108 postmenopausal women, mean age 58.8"),
    ("gap", 24),
    ("card", [("head", "24 weeks of high-intensity pool training", 52),
              ("compare", "Falls before", "2.00", "Falls after", "0.29", "mean falls, aquatic group"),
              ("lead", "44% fewer women who fell. Falls did not change in the control group."),
              ("body", "Both groups took calcium and vitamin D."),
              ("line",), ("src", "Moreira et al., Menopause, 2013.")]),
], "03-falls.png"))
S.append(slide(3, [
    ("kicker", "Kim 2020: adults aged 65+, 10 trials pooled"),
    ("gap", 40),
    ("card", [("head", "Pool vs land for balance", 60), ("rule",),
              ("lead", "Dynamic balance improved to a comparable extent in both."),
              ("body", "No statistically significant difference between groups. Older men and women were studied together."),
              ("line",), ("src", "Kim et al., BMC Geriatrics, 2020.")]),
], "04-balance.png"))
S.append(slide(4, [
    ("kicker", "Simas 2017: 11 studies, 629 postmenopausal women"),
    ("gap", 24),
    ("card", [("head", "Bone density: pool vs sedentary control", 52),
              ("rows", [("+0.03", "g/cm\u00b2 at the lumbar spine"), ("+0.04", "g/cm\u00b2 at the femoral neck")]),
              ("body", "Against land exercise, the lumbar spine change favoured land (\u22120.04 g/cm\u00b2)."),
              ("line",), ("src", "Simas et al., Open Access J Sports Med, 2017.")]),
], "05-bone-density.png"))
S.append(slide(5, [
    ("kicker", "Murtezani 2014: 58 women aged 50 to 70 with osteoporosis"),
    ("gap", 40),
    ("card", [("head", "10 months: land vs pool", 60), ("rule",),
              ("lead", "Strength, flexibility, gait time, pain and lumbar spine bone density improved more on land."),
              ("body", "Balance did not differ between the groups."),
              ("line",), ("src", "Murtezani et al., Ortop Traumatol Rehabil, 2014.")]),
], "06-land-vs-pool.png"))
S.append(slide(6, [
    ("kicker", "Andrade 2026: 15 studies in older adults"),
    ("gap", 30),
    ("big", "+5.18", 190),
    ("sub", "ml/kg/min cardiorespiratory capacity vs control. Muscle strength +3.03 kg."),
    ("gap", 36),
    ("card", [("lead", "Gains in fitness were similar to aerobic exercise on land."),
              ("body", "Reichert 2018: upright pool training lowered blood pressure vs no training. The systolic drop was significant only with hypertension."),
              ("line",), ("src", "Andrade et al., J Aging Phys Act, 2026. Reichert et al., Sports Med, 2018.")]),
], "07-fitness-bp.png"))
S.append(slide(7, [
    ("kicker", "Who was studied, and the limits"),
    ("gap", 40),
    ("card", [("head", "Women over 60 are only part of these groups", 56), ("rule",),
              ("body", "Programmes differed in length, intensity and content. The falls result comes from one trial."),
              ("lead", "None of the eight sources is a safety guideline. Cochrane reported no serious adverse events from pool exercise."),
              ("line",), ("src", "Sources 1 to 8 as listed in the full post.")]),
], "08-limits.png"))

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
    a3.draw_lines(im, CX, top + 304, ["onlinefitnessworldwide.com/blog/aquatic-exercise-for-women-over-60"], fu, MIST, 1.2, width=CW)
    band(im, 8)
    p = OUT / "09-cta.png"
    im.convert("RGB").save(p, "PNG")
    return p, 0
S.append(cta())
for p, t in S: print(p, t)
imgs = [Image.open(p) for p, _ in S]
tw = 2160 // 5; th = int(tw * H / W)
sheet = Image.new("RGB", (tw * 5 + 60, th * 2 + 30), (240, 240, 240))
for n, im in enumerate(imgs):
    sheet.paste(im.resize((tw, th)), (10 + (n % 5) * (tw + 10), 10 + (n // 5) * (th + 10)))
sheet.save(OUT / "contact-sheet.png")
