#!/usr/bin/env python3
"""2026-12-06 carousel: Strength training in pregnancy. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-06")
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
    ("kicker", "Pregnant and want to keep lifting?"),
    ("gap", 34),
    ("big", "Strong\nfor two?", 150),
    ("gap", 36),
    ("card", [("head", "What the research reports on strength training in pregnancy", 54), ("rule",),
              ("body", "ACOG, WHO 2020, a 2025 meta-analysis of 50 studies, a trial and two surveys.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "ACOG Committee Opinion 804"),
    ("gap", 16),
    ("big", "\u201c", 130),
    ("card", [("head", "Women with uncomplicated pregnancies should be encouraged to engage in aerobic and strength-conditioning exercises before, during, and after pregnancy.\u201d", 46), ("rule",),
              ("body", "Resistance exercises (weights, elastic bands) are on its list of exercises studied and found safe and beneficial."),
              ("line",), ("src", "ACOG Committee Opinion No. 804, Obstetrics & Gynecology, 2020. Reaffirmed 2023.")]),
], "02-acog.png"))
S.append(slide(2, [
    ("kicker", "WHO 2020: pregnant and postpartum women"),
    ("gap", 30),
    ("big", "150 min", 190),
    ("sub", "of moderate-intensity aerobic activity a week, at least"),
    ("gap", 36),
    ("card", [("lead", "Plus a variety of aerobic and muscle-strengthening activities."),
              ("body", "For women without contraindication. WHO grades it a strong recommendation."),
              ("line",), ("src", "Bull et al., WHO 2020 guidelines, British Journal of Sports Medicine, 2020.")]),
], "03-who.png"))
S.append(slide(3, [
    ("kicker", "50 studies, 47,619 participants, 14 countries"),
    ("gap", 24),
    ("card", [("head", "Lower odds with resistance training", 52),
              ("rows", [("0.42", "gestational hypertension"), ("0.62", "gestational diabetes"), ("0.48", "perinatal mood disorders"), ("0.67", "macrosomia (large baby)")]),
              ("body", "Odds ratios vs control. 90% of studies also included other exercise."),
              ("src", "Prevett et al., British Journal of Sports Medicine, 2025.")]),
], "04-meta-analysis.png"))
S.append(slide(4, [
    ("kicker", "A randomised trial: 160 previously sedentary women"),
    ("gap", 40),
    ("card", [("head", "Light resistance training, baby\u2019s size unchanged", 56), ("rule",),
              ("body", "Light resistance and toning exercise, 3 times a week for 35\u201340 minutes, in the second and third trimesters."),
              ("lead", "No difference in birth weight, length, head size, Apgar score or gestational age."),
              ("line",), ("src", "Barakat, Lucia and Ruiz, International Journal of Obesity, 2009. All P > 0.1.")]),
], "05-trial.png"))
S.append(slide(5, [
    ("kicker", "What about heavy lifting?"),
    ("gap", 24),
    ("card", [("head", "Two surveys of women who lifted heavy while pregnant", 50),
              ("rows", [("679", "lifted 80%+ of their one-rep max"), ("359", "kept lifting in the first trimester")]),
              ("body", "The 2026 authors: first-trimester lifting was well tolerated by those already lifting before conception."),
              ("lead", "Self-reported, with no randomised comparison group."),
              ("line",), ("src", "Prevett et al., Int Urogynecol J, 2023; Prevett and Davenport, Med Sci Sports Exerc, 2026.")]),
], "06-heavy-lifting.png"))
S.append(slide(6, [
    ("kicker", "Safety notes from ACOG"),
    ("gap", 40),
    ("card", [("head", "Get checked, then keep listening", 58), ("rule",),
              ("body", "A thorough clinical evaluation should come before an exercise programme."),
              ("body", "After 20 weeks, avoid long periods lying flat on your back."),
              ("lead", "Stop if you notice warning signs such as vaginal bleeding, abdominal pain, dizziness, chest pain, or calf pain or swelling."),
              ("line",), ("src", "ACOG Committee Opinion No. 804, 2020. The full list of 10 warning signs is in the post.")]),
], "07-safety.png"))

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
    a3.draw_lines(im, CX, top + 44, a3.wrap("All six sources, the safety notes and the full numbers:", fh, CW), fh, INK, 1.25, width=CW)
    a3.rounded_pill(im, (CX, top + 186), (CX + CW, top + 276), BLUE, "Read the full post on the blog", F(640, 38), WHITE)
    fu = F(500, 28)
    a3.draw_lines(im, CX, top + 304, ["onlinefitnessworldwide.com/blog/strength-training-in-pregnancy"], fu, MIST, 1.2, width=CW)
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
