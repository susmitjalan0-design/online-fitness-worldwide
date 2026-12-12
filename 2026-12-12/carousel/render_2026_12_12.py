#!/usr/bin/env python3
"""2026-12-12 carousel: Starting strength training at 60 or later. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-12")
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
    ("kicker", "Starting strength training at 60 or later"),
    ("gap", 24),
    ("big", "Too late to\nstart lifting\nat 60?", 108),
    ("gap", 32),
    ("card", [("head", "What studies of people aged 50 to 97 report", 52), ("rule",),
              ("body", "Meta-analyses and trials of resistance training. Men and women were studied together; none reported women over 60 alone.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "Peterson 2010: 47 studies, 1,079 people aged 50+"),
    ("gap", 24),
    ("card", [("head", "Average strength gains", 56),
              ("rows", [("+29%", "leg press"), ("+24%", "chest press"), ("+33%", "knee extension"), ("+25%", "lat pull")]),
              ("body", "Higher-intensity training was linked to greater gains. Results varied between studies."),
              ("line",), ("src", "Peterson et al., Ageing Res Rev, 2010.")]),
], "02-strength.png"))
S.append(slide(2, [
    ("kicker", "Peterson 2011: 49 studies, 1,328 men and women aged 50+"),
    ("gap", 24),
    ("big", "+1.1 kg", 170),
    ("sub", "average gain in lean body mass with resistance exercise."),
    ("gap", 36),
    ("card", [("lead", "Higher-volume programmes were linked to larger gains."),
              ("body", "Older participants gained less. The authors suggest starting earlier in life may be more effective."),
              ("line",), ("src", "Peterson, Sen and Gordon, Med Sci Sports Exerc, 2011.")]),
], "03-lean-mass.png"))
S.append(slide(3, [
    ("kicker", "Borde 2015: 25 randomised trials, mean age 65+"),
    ("gap", 24),
    ("card", [("head", "Resistance training vs control groups", 56),
              ("rows", [("1.57", "large effect on muscle strength (SMD)"), ("0.42", "small effect on muscle size (SMD)")]),
              ("body", "The largest strength effects came with 50 to 53 weeks of training and intensities of 70 to 79% of one-rep max. The authors rated overall study quality as poor."),
              ("line",), ("src", "Borde, Hortobágyi and Granacher, Sports Med, 2015.")]),
], "04-dose.png"))
S.append(slide(4, [
    ("kicker", "Lemmer 2000: the same 9-week programme at two ages"),
    ("gap", 24),
    ("card", [("head", "One-rep max strength gain", 56),
              ("compare", "Ages 20 to 30", "34%", "Ages 65 to 75", "28%", "knee extension, one leg"),
              ("body", "No significant difference between men and women. After 31 weeks without training, strength fell 8% in the young group and 14% in the older group."),
              ("line",), ("src", "Lemmer et al., Med Sci Sports Exerc, 2000. 41 men and women.")]),
], "05-young-vs-older.png"))
S.append(slide(5, [
    ("kicker", "Fiatarone 1990: nursing-home residents aged 90 ± 1"),
    ("gap", 24),
    ("big", "+174%", 170),
    ("sub", "average strength gain after 8 weeks of high-intensity resistance training."),
    ("gap", 36),
    ("card", [("lead", "Tandem gait speed rose 48%. Mid-thigh muscle area rose 9.0%."),
              ("body", "Results are for the 9 of 10 residents who completed it. The study had no control group."),
              ("line",), ("src", "Fiatarone et al., JAMA, 1990.")]),
], "06-age-90.png"))
S.append(slide(6, [
    ("kicker", "Kryger 2007: adults aged 85 to 97, 12 weeks"),
    ("gap", 24),
    ("card", [("head", "Heavy training at 80% of one-rep max", 56),
              ("rows", [("+37%", "isometric knee extensor strength"), ("+9.8%", "lean quadriceps cross-sectional area"), ("+22%", "growth of type 2 muscle fibres")]),
              ("body", "11 people trained and 12 were a control group. Both trials in people aged 85 to 97 were small and supervised."),
              ("line",), ("src", "Kryger and Andersen, Scand J Med Sci Sports, 2007.")]),
], "07-age-85-97.png"))
S.append(slide(7, [
    ("kicker", "WHO 2020 guidelines"),
    ("gap", 30),
    ("big", "2+ days", 170),
    ("sub", "a week of muscle-strengthening activities for all major muscle groups, for adults."),
    ("gap", 36),
    ("card", [("lead", "\"For all populations, doing some physical activity is better than doing none.\""),
              ("body", "Activity can begin with small amounts and increase gradually. Adults 65+: balance and strength-focused activity on 3 or more days a week."),
              ("line",), ("src", "Bull et al., Br J Sports Med, 2020.")]),
], "08-who.png"))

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
    a3.draw_lines(im, CX, top + 296, a3.wrap("onlinefitnessworldwide.com/blog/starting-strength-training-at-60-or-later", fu, CW), fu, MIST, 1.2, width=CW)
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
