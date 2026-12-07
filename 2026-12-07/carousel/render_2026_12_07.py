#!/usr/bin/env python3
"""2026-12-07 carousel: Menstrual cycle phase and training. A3 system (ink->blue gradient, white cards, white logo band, Outfit)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/workspace/carousel")
import render_a_variants as a3

OUT = Path("/workspace/carousel/2026-12-07")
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
    ("kicker", "Should you train by your cycle?"),
    ("gap", 34),
    ("big", "Does your\ncycle change\nyour strength?", 118),
    ("gap", 36),
    ("card", [("head", "What six systematic reviews report", 54), ("rule",),
              ("body", "Plus what STRAW+10 says about cycle changes in the menopausal transition.")]),
], "01-hook.png"))
S.append(slide(1, [
    ("kicker", "McNulty 2020: 78 studies, 1,193 women"),
    ("gap", 30),
    ("big", "\u22120.06", 190),
    ("sub", "Effect size, early follicular phase vs all other phases. The authors call it trivial."),
    ("gap", 36),
    ("card", [("lead", "Quality of evidence: rated low."),
              ("body", "\u201cA personalised approach should be taken based on each individual\u2019s response.\u201d"),
              ("line",), ("src", "McNulty et al., Sports Medicine, 2020. 51 studies, 709 participants for this comparison.")]),
], "02-performance.png"))
S.append(slide(2, [
    ("kicker", "Blagrove 2020: 21 studies of strength"),
    ("gap", 40),
    ("card", [("head", "Early follicular, ovulation, mid-luteal: no significant difference", 52), ("rule",),
              ("body", "Maximal, isokinetic and explosive strength. Every difference between phases was small or trivial."),
              ("lead", "The authors urge caution: the studies had methodological shortcomings."),
              ("line",), ("src", "Blagrove, Bruinvels and Pedlar, J Sci Med Sport, 2020. Hedges g of 0.35 or less.")]),
], "03-strength.png"))
S.append(slide(3, [
    ("kicker", "Niering 2024: 22 studies, 433 women"),
    ("gap", 24),
    ("card", [("head", "Higher strength than the early follicular phase", 50),
              ("rows", [("0.60", "isometric, late follicular (7 studies)"), ("0.39", "isokinetic, ovulation (5 studies)"), ("0.14", "dynamic, late follicular (3 studies)")]),
              ("body", "Standardised mean differences. Heterogeneity for the 0.60 result: I\u00b2 = 95%."),
              ("src", "Niering et al., Sports (Basel), 2024.")]),
], "04-max-strength.png"))
S.append(slide(4, [
    ("kicker", "Timing training to your cycle phase"),
    ("gap", 24),
    ("card", [("head", "Thompson 2020: 17 studies, 418 participants", 50),
              ("rows", [("3", "found follicular-phase training superior"), ("1", "found no difference")]),
              ("lead", "The authors: findings were conflicting, often with small numbers and methodological issues."),
              ("line",), ("src", "Thompson et al., Sports Medicine, 2020. Participants aged 18 to 38.")]),
], "05-timed-training.png"))
S.append(slide(5, [
    ("kicker", "The umbrella review: five reviews assessed"),
    ("gap", 24),
    ("card", [("rows", [("12 of 13", "papers finding a phase effect were low or very low quality"), ("9 of 10", "moderate-to-high quality studies found no difference")]),
              ("body", "\u201cIt is premature to conclude that short-term fluctuations in reproductive hormones appreciably influence\u201d strength or muscle gains from resistance training."),
              ("line",), ("src", "Colenso-Semple et al., Front Sports Act Living, 2023.")]),
], "06-umbrella.png"))
S.append(slide(6, [
    ("kicker", "And for women 50 and over?"),
    ("gap", 40),
    ("card", [("head", "None of these reviews included women 50+", 58), ("rule",),
              ("body", "They enrolled women with regular cycles, aged 18 to 40 where reported."),
              ("lead", "STRAW+10: early menopausal transition means cycle length varying by 7+ days. Late transition: 60+ days without a period."),
              ("line",), ("src", "Harlow et al., STRAW+10, Menopause, 2012.")]),
], "07-over-50.png"))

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
    a3.draw_lines(im, CX, top + 44, a3.wrap("All seven sources, the full numbers and who was studied:", fh, CW), fh, INK, 1.25, width=CW)
    a3.rounded_pill(im, (CX, top + 186), (CX + CW, top + 276), BLUE, "Read the full post on the blog", F(640, 38), WHITE)
    fu = F(500, 24)
    a3.draw_lines(im, CX, top + 304, ["onlinefitnessworldwide.com/blog/menstrual-cycle-phase-and-training"], fu, MIST, 1.2, width=CW)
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
