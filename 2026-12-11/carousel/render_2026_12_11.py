#!/usr/bin/env python3
"""2026-12-11 carousel: Strength training for pickleball players over 50. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-11")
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
    ("kicker", "Strength training for pickleball players over 50"),
    ("gap", 30),
    ("big", "Pickleball over 50:\nwhat do studies\nreport?", 104),
    ("gap", 36),
    ("card", [("head", "Trials, injury data and strength training research", 52), ("rule",),
              ("body", "No trial found for this post tested strength training in pickleball players. So it reports pickleball studies and strength and balance studies side by side.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "Webber 2023: 53 recreational players, mean age 62"),
    ("gap", 24),
    ("big", "70%+", 170),
    ("sub", "of singles and doubles playing time fell in moderate to vigorous heart rate zones."),
    ("gap", 36),
    ("card", [("lead", "Mean heart rate was about 70% of predicted maximum."),
              ("body", "Singles players took more steps per hour than doubles players (3,322 vs 2,791)."),
              ("line",), ("src", "Webber et al., J Aging Phys Act, 2023.")]),
], "02-intensity.png"))
S.append(slide(2, [
    ("kicker", "Sheikhbahaie 2026: 36 women aged 60 to 75"),
    ("gap", 24),
    ("card", [("head", "8 weeks of pickleball, 3 times a week", 56),
              ("rows", [("+28.48%", "Mini-BESTest balance score"), ("+13.13%", "stride velocity"), ("+5.40%", "stride length")]),
              ("body", "Cadence rose 7.19% and double-support time fell 23.80%. The control group, doing routine activities, declined in balance and gait."),
              ("line",), ("src", "Sheikhbahaie et al., J Aging Phys Act, 2026.")]),
], "03-women-trial.png"))
S.append(slide(3, [
    ("kicker", "Zeng 2026: 72 pre-frail older adults, median age 67"),
    ("gap", 24),
    ("card", [("head", "Moved from pre-frailty to non-frailty after 8 weeks", 54),
              ("compare", "Pickleball", "42%", "Usual lifestyle", "8%", "of each group"),
              ("body", "The pickleball group improved more on the 30-second chair stand, 30-second arm curl, back scratch test and 6-minute walk."),
              ("line",), ("src", "Zeng et al., Int J Nurs Stud, 2026.")]),
], "04-prefrailty.png"))
S.append(slide(4, [
    ("kicker", "Ghattas 2024: US emergency departments, 2002 to 2022"),
    ("gap", 24),
    ("card", [("head", "Who had pickleball-related fractures", 56),
              ("rows", [("87%", "were aged over 60"), ("69%", "were women"), ("92%", "of fractures were caused by falls")]),
              ("body", "66% of fractures were in the upper limb. 397 fractures were recorded, a weighted estimate of about 5,400 a year."),
              ("line",), ("src", "Ghattas et al., Orthop J Sports Med, 2024. NEISS data.")]),
], "05-fractures.png"))
S.append(slide(5, [
    ("kicker", "Lee 2025: 1,714 US emergency department pickleball injuries"),
    ("gap", 30),
    ("card", [("head", "Among players aged 60 or older", 56), ("rule",),
              ("rows", [("32.8%", "of injuries were fractures"), ("56.1%", "were caused by impact with the floor"), ("16.2%", "were exertional chest pain")]),
              ("body", "Each was the highest proportion of any age group. 13.0% involved the wrist."),
              ("line",), ("src", "Lee et al., Arthrosc Sports Med Rehabil, 2025. 2004 to 2023.")]),
], "06-injuries-60.png"))
S.append(slide(6, [
    ("kicker", "Sherrington 2019, Cochrane: 108 trials, adults 60+, 77% women"),
    ("gap", 24),
    ("card", [("head", "Exercise and the rate of falls", 56),
              ("rows", [("−24%", "balance and functional exercises (high certainty)"), ("−34%", "multiple types, mostly balance and functional plus resistance (moderate certainty)")]),
              ("body", "The authors were uncertain of the effect of programmes that were primarily resistance training. Participants averaged 76 years."),
              ("line",), ("src", "Sherrington et al., Cochrane Database Syst Rev, 2019. Compared with control.")]),
], "07-falls.png"))
S.append(slide(7, [
    ("kicker", "Watson 2018, LIFTMOR: 101 postmenopausal women, average age 65"),
    ("gap", 30),
    ("card", [("head", "8 months of supervised high-intensity training", 54),
              ("rows", [("+2.9%", "lumbar spine bone density, training group"), ("−1.2%", "lumbar spine bone density, low-intensity control group")]),
              ("body", "Twice a week, 30 minutes, 5 sets of 5 reps above 85% of one-rep max, vs a home low-intensity programme. Better on all functional performance measures."),
              ("line",), ("src", "Watson et al., J Bone Miner Res, 2018. Women with low bone mass.")]),
], "08-liftmor.png"))
S.append(slide(8, [
    ("kicker", "WHO 2020 guidelines, older adults aged 65 and older"),
    ("gap", 30),
    ("big", "3+ days", 170),
    ("sub", "a week of varied multicomponent activity that emphasises functional balance and strength training."),
    ("gap", 36),
    ("card", [("lead", "For all adults: muscle-strengthening activities for all major muscle groups on 2 or more days a week."),
              ("body", "The limits: none of the studies tested strength training in pickleball players, and the pickleball trials were small and lasted 8 weeks."),
              ("line",), ("src", "Bull et al., Br J Sports Med, 2020. Limits as stated in the post.")]),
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
    y = a3.draw_lines(im, M, y, a3.wrap("Live strength and conditioning coaching, wherever you are in the world.", fs, W - 2 * M), fs, (215, 225, 255, 255), 1.3, width=W - 2 * M) + 70
    top = y
    a3.rounded_card(im, (M - 8, top, W - M + 8, top + 370), radius=28, fill=WHITE)
    fh = F(640, 40)
    a3.draw_lines(im, CX, top + 44, a3.wrap("All eight sources, every number and who was studied:", fh, CW), fh, INK, 1.25, width=CW)
    a3.rounded_pill(im, (CX, top + 186), (CX + CW, top + 276), BLUE, "Read the full post on the blog", F(640, 38), WHITE)
    fu = F(500, 24)
    a3.draw_lines(im, CX, top + 296, a3.wrap("onlinefitnessworldwide.com/blog/strength-training-for-pickleball-players-over-50", fu, CW), fu, MIST, 1.2, width=CW)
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
