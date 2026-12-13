#!/usr/bin/env python3
"""2026-12-13 carousel: Sticking with exercise after 50. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-13")
W, H, M, BAND = a3.W, a3.H, a3.MARGIN, a3.BAND_H
WHITE, INK, BLUE, MIST, LINE = a3.WHITE, a3.INK_DEEP, a3.BLUE, a3.MIST, a3.LINE
F = a3.font
TOTAL = 10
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
    ("kicker", "Sticking with exercise after 50"),
    ("gap", 24),
    ("big", "Starting is\none thing.\nKeeping going?", 104),
    ("gap", 32),
    ("card", [("head", "What reviews of older adults report on adherence", 50), ("rule",),
              ("body", "Most enrolled men and women together. One study of community classes in England was 90.7% women.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "Picorelli 2014: 9 prospective studies, older people"),
    ("gap", 24),
    ("card", [("head", "How many kept going", 56),
              ("rows", [("65-86%", "completed the programme"), ("58-77%", "of sessions attended"), ("1.5-3", "home sessions done a week")]),
              ("lead", "Adherence was generally higher in supervised programmes."),
              ("line",), ("src", "Picorelli et al., J Physiother, 2014.")]),
], "02-how-many.png"))
S.append(slide(2, [
    ("kicker", "Nyman and Victor 2012: 99 falls-prevention trials, adults 60+"),
    ("gap", 24),
    ("big", "About half", 150),
    ("sub", "of participants were estimated to still be adhering at 12 months."),
    ("gap", 36),
    ("card", [("rows", [("70%+", "adherence for walking and class-based exercise"), ("52%", "for individually targeted exercise")]),
              ("line",), ("src", "Nyman and Victor, Age Ageing, 2012. Estimate refers to trial participants.")]),
], "03-half.png"))
S.append(slide(3, [
    ("kicker", "Falls-prevention programmes: home vs group"),
    ("gap", 24),
    ("card", [("head", "Two reviews, two pictures", 56),
              ("rows", [("21%", "fully adherent to home programmes (23 trials)"), ("74%", "of group sessions attended (18 trials, adults 60+)")]),
              ("body", "The reviews measured adherence differently, so the numbers are not directly comparable. In both, adherence was not linked to how well falls were prevented."),
              ("line",), ("src", "Simek et al., Prev Med, 2012. McPhate et al., J Physiother, 2013.")]),
], "04-home-vs-group.png"))
S.append(slide(4, [
    ("kicker", "What the programme looked like mattered"),
    ("gap", 24),
    ("card", [("head", "Group attendance was lower with", 46),
              ("body", "programmes of 20+ weeks, two or fewer sessions a week, or a flexibility component."),
              ("line",),
              ("head", "Full home adherence was higher with", 46),
              ("body", "balance or walking exercise, moderate home-visit support, physiotherapist-led delivery and no flexibility training."),
              ("line",), ("src", "McPhate et al., 2013. Simek et al., 2012.")]),
], "05-programme.png"))
S.append(slide(5, [
    ("kicker", "Hawley-Hague 2014: 193 aged 60 to 100, 90.7% women"),
    ("gap", 24),
    ("big", "8.8%", 170),
    ("sub", "dropped out of community exercise classes in England over 6 months."),
    ("gap", 36),
    ("card", [("lead", "Group cohesion, mental well-being and attitudes predicted attendance."),
              ("body", "So did housing and education. Instructors' age, gender, experience, motivational training and personality were also linked."),
              ("line",), ("src", "Hawley-Hague et al., Gerontologist, 2014. 26 classes, 16 instructors.")]),
], "06-classes.png"))
S.append(slide(6, [
    ("kicker", "Collado-Mateo 2021: an umbrella review of 55 reviews"),
    ("gap", 24),
    ("card", [("head", "Factors named by at least ten reviews include", 50), ("rule",),
              ("body", "Supervision. Social support. Enjoyment. Fitting it into daily life. Monitoring progress. Self-efficacy. Goal setting."),
              ("lead", "36 of the 55 reviews found health status or previous habits relevant to adherence."),
              ("line",), ("src", "Collado-Mateo et al., Int J Environ Res Public Health, 2021. Older adults and people with chronic diseases.")]),
], "07-factors.png"))
S.append(slide(7, [
    ("kicker", "Room 2017: 11 randomised trials, mean age 65+"),
    ("gap", 24),
    ("big", "4 of 11", 170),
    ("sub", "trials of adherence interventions reported a positive result. 3 of those used feedback and monitoring."),
    ("gap", 36),
    ("card", [("lead", "\"...although there is insufficient evidence to recommend their use currently.\""),
              ("body", "Risk of bias was moderate to high."),
              ("line",), ("src", "Room et al., BMJ Open, 2017.")]),
], "08-interventions.png"))
S.append(slide(8, [
    ("kicker", "WHO 2020 guidelines"),
    ("gap", 30),
    ("big", "Some > none", 140),
    ("sub", "\"For all populations, doing some physical activity is better than doing none.\""),
    ("gap", 36),
    ("card", [("lead", "Activity can begin with small amounts and increase gradually."),
              ("body", "Older adults: varied multicomponent activity with balance and strength training on 3 or more days a week."),
              ("line",), ("src", "Bull et al., Br J Sports Med, 2020.")]),
], "09-who.png"))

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
    y = a3.draw_lines(im, M, y, a3.wrap("Live strength and conditioning coaching by video call, wherever you are in the world.", fs, W - 2 * M), fs, (215, 225, 255, 255), 1.3, width=W - 2 * M) + 70
    top = y
    a3.rounded_card(im, (M - 8, top, W - M + 8, top + 370), radius=28, fill=WHITE)
    fh = F(640, 40)
    a3.draw_lines(im, CX, top + 44, a3.wrap("All eight sources, every number and who was studied:", fh, CW), fh, INK, 1.25, width=CW)
    a3.rounded_pill(im, (CX, top + 186), (CX + CW, top + 276), BLUE, "Read the full post on the blog", F(640, 38), WHITE)
    fu = F(500, 24)
    a3.draw_lines(im, CX, top + 296, a3.wrap("onlinefitnessworldwide.com/blog/sticking-with-exercise-after-50", fu, CW), fu, MIST, 1.2, width=CW)
    band(im, 9)
    p = OUT / "10-cta.png"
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
