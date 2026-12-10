#!/usr/bin/env python3
"""2026-12-10 carousel: Chair exercise for women over 60. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-10")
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
    ("kicker", "Chair exercise and chair stretches, after 50 and 60"),
    ("gap", 30),
    ("big", "Does chair\nexercise work?", 120),
    ("gap", 36),
    ("card", [("head", "What reviews and trials report on chair-based exercise", 54), ("rule",),
              ("body", "Seated, or standing with a chair for support: stretches, chair yoga and resistance bands.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "Robinson 2014: Delphi study, 16 health care experts"),
    ("gap", 40),
    ("card", [("head", "What counts as chair-based exercise", 58), ("rule",),
              ("lead", "Mainly seated. The chair gives stability, sitting and standing."),
              ("body", "Where possible, the experts agreed it is a starting point to progress to standing programmes."),
              ("line",), ("src", "Robinson et al., BMC Geriatrics, 2014.")]),
], "02-definition.png"))
S.append(slide(2, [
    ("kicker", "Klempel 2021: 25 studies, 1,388 people aged 50+"),
    ("gap", 24),
    ("card", [("head", "Chair-based exercise vs control", 56),
              ("rows", [("+2.10", "handgrip strength"), ("+2.82", "30-second arm curl"), ("+2.25", "30-second chair stand")]),
              ("body", "No significant difference in balance, Timed Up and Go or gait speed."),
              ("line",), ("src", "Klempel et al., Int J Environ Res Public Health, 2021. Mean differences.")]),
], "03-strength.png"))
S.append(slide(3, [
    ("kicker", "Gao 2025: 10 trials, 509 postmenopausal women"),
    ("gap", 24),
    ("card", [("head", "Flexibility vs control", 56),
              ("rows", [("+6.25", "back scratch test (upper body)"), ("+3.15", "chair sit-and-reach (lower body)")]),
              ("body", "Muscle endurance and dynamic balance also improved. No change in handgrip or static balance. Mean ages 73 to 83."),
              ("line",), ("src", "Gao et al., BMC Geriatrics, 2025. Mean differences.")]),
], "04-flexibility.png"))
S.append(slide(4, [
    ("kicker", "Stojanović 2021: 168 women, mean age about 75"),
    ("gap", 40),
    ("card", [("head", "12 weeks of seated band training", 58), ("rule",),
              ("lead", "Better than control on all seven fitness tests."),
              ("body", "Twice a week, 2 sets of 12 to 15 reps at 40% to 60% of one-rep max. Adherence was over 90%."),
              ("line",), ("src", "Stojanović et al., J Sports Sci Med, 2021.")]),
], "05-bands.png"))
S.append(slide(5, [
    ("kicker", "Park 2017: 131 older adults with lower-limb osteoarthritis"),
    ("gap", 40),
    ("card", [("head", "8 weeks of chair yoga vs health education", 56), ("rule",),
              ("lead", "Pain interference fell more, and stayed lower 3 months later."),
              ("body", "Gains in pain, gait speed and fatigue were not sustained afterwards. No effect on balance."),
              ("line",), ("src", "Park et al., J Am Geriatr Soc, 2017.")]),
], "06-chair-yoga.png"))
S.append(slide(6, [
    ("kicker", "WHO 2020 guidelines, adults aged 65 and older"),
    ("gap", 30),
    ("big", "2+ days", 170),
    ("sub", "a week of muscle-strengthening work for all major muscle groups, at moderate or greater intensity."),
    ("gap", 36),
    ("card", [("lead", "Plus varied activity with balance and strength on 3 or more days a week."),
              ("body", "\"As physically active as their functional ability allows.\""),
              ("line",), ("src", "Bull et al., Br J Sports Med, 2020.")]),
], "07-who.png"))
S.append(slide(7, [
    ("kicker", "Who was studied, and the limits"),
    ("gap", 40),
    ("card", [("head", "Women in their 50s and 60s are a small part of this evidence", 52), ("rule",),
              ("body", "The women-only studies were mostly in their 70s and 80s, many living in institutions. Programmes varied widely."),
              ("lead", "The expert consensus sees the chair as a starting point to progress to standing work where possible."),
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
    a3.draw_lines(im, CX, top + 304, ["onlinefitnessworldwide.com/blog/chair-exercise-for-women-over-60"], fu, MIST, 1.2, width=CW)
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
