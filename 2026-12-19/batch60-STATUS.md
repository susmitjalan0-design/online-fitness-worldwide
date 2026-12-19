# Batch 60 (19 Dec 2026 IST): STAGED, NOT PUSHED (blocked on cover image; the parent run generates the cover, runs finish-cover.sh and pushes)
Post: "Strength training and cognition in women over 50: the evidence", slug strength-training-and-cognition-in-women-over-50, 7 languages (en, ar RTL, hi, es, zh, ja, gu), 8 sources.
Meta description (en, 152 chars): "Strength training and cognition in women over 50 and 60: trials in women aged 65 to 80, reviews in older adults, and what the WHO 2020 guidelines state."
Titles (chars): en 62, ar 55, hi 67, es 73, zh 20, ja 31, gu 74 — all <= 78. Meta descriptions (chars): en 152, ar 155, hi 153, es 158, zh 55, ja 68, gu 148 — all <= 160.
Base: grokbot/blog-on-latest 295a943 (local only; nothing pushed). Design check (parent): newest zip commit ba352fb (27 Oct 2026); tools/blog/template/ unchanged.
Duplicate check: no existing post on strength training and cognition (cognition appears only in passing in pilates-for-women-over-50, best-strength-exercises-for-teenagers and others).

## Verified sources (PubMed abstracts, Nagamatsu full text, WHO 2020 quotes saved in /workspace/batch60/abs.txt)
1. Bull FC, et al. WHO 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451–1462. PMID 33239350 (full text PMC7719906). Quoted: adults' benefits list "cognitive health"; adult aerobic and muscle-strengthening recommendations; older-adult falls/bone/function sentence and multicomponent recommendation; pre-exercise clearance and new-symptoms sentences.
2. Liu-Ambrose T, et al. Resistance training and executive functions: a 12-month RCT. Arch Intern Med. 2010;170(2):170–178. PMID 20101012 (155 community-dwelling women aged 65–75, Vancouver; Stroop +12.6% once-weekly, +10.9% twice-weekly, −0.5% balance and tone, P ≤ .03; whole-brain volume reductions in both RT groups, P ≤ .03)
3. Nagamatsu LS, et al. Resistance training promotes cognitive and functional brain plasticity in seniors with probable MCI: a 6-month RCT. Arch Intern Med. 2012;172(8):666–668. PMID 22529236, PMC3514552 full text (PubMed has no abstract) (86 women aged 70–80 with probable MCI; RT vs balance and tone: Stroop P = 0.04, associative memory P = 0.03; adverse effects: shortness of breath n=2, non-injurious falls n=4, no between-group difference P = 0.54)
4. Best JR, et al. Long-term effects of resistance exercise training on cognition and brain volume in older women: results from a RCT. J Int Neuropsychol Soc. 2015;21(10):745–756. PMID 26581787 (155 older women; 2-year follow-up: executive function d = .31–.48 both frequencies; twice-weekly: memory d = .45, cortical white matter atrophy d = .45, peak muscle power d = .27)
5. Li Z, et al. The effect of resistance training on cognitive function in the older adults: SR of RCTs. Aging Clin Exp Res. 2018;30(11):1259–1273. PMID 30006762 (12 articles; older adults with and without MCI; mixed-sex/sex mix not stated in abstract)
6. Landrigan JF, et al. Lifting cognition: a meta-analysis of effects of resistance exercise on cognition. Psychol Res. 2020;84(5):1167–1183. PMID 30627769 (24 studies; age and sex mix not stated in abstract; composite SMD 0.71, screening 1.28, executive functions 0.39, working memory 0.151 n.s.; high heterogeneity)
7. Coelho-Júnior HJ, et al. Resistance training improves cognitive function in older adults with different cognitive status: SR/MA. Aging Ment Health. 2022;26(2):213–224. PMID 33325273 (18 studies, older adults ≥60; CH SMD 0.54 P = 0.047, CI SMD 0.60 P = 0.005; short-term memory only in CH, MD −0.20; sex mix not stated in abstract)
8. Gallardo-Gómez D, et al. Optimal dose and type of exercise to improve cognitive function in older adults: SR and Bayesian NMA of RCTs. Ageing Res Rev. 2022;76:101591. PMID 35182742 (44 RCTs, 4,793 participants, aged ≥50; 724 METs-min/week minimal dose; superior effects of resistance exercises; sex mix not stated in abstract)
Considered and not used: Barha 2017 (sex differences; PMID 28442274, no women-specific numbers in abstract), Wu & Huang 2025 (PMID 41503279, 17 RCTs, mixed results vs Landrigan on working memory/executive function), Liu-Ambrose 2012 Neurobiol Aging (PMID 21741129, fMRI; abstract gives no sample size).

## Editorial
- Data only: every figure attributed; populations stated (3 trials women-only, aged 65–75 / 70–80 with probable MCI / older women; 4 reviews in older adults or adults ≥50, sex mix not given in abstracts, stated on the page). Mixed findings on memory reported. Safety = WHO 2020 wording + the Nagamatsu trial's adverse-effects report.
- See also: strength-training-for-women-over-50-and-60, best-strength-exercises-for-mood-stress-and-sleep, walking-for-women-over-50, pilates-for-women-over-50, sarcopenia-in-women-and-resistance-training.
- ebooks.json: "strength-training-and-cognition-in-women-over-50": null (no mid-post ebook block; rendered pages contain no ebook block).
- No "Jalan PT", "Pune", prices or time-zone claims.

## Verify (throwaway placeholder cover, since removed)
Build: 66 posts x 7 languages = 462 post pages, 7 blog indexes, fat-loss page, sitemap.
verify.mjs: "OK: 470 pages, 513 sitemap URLs", exit 0, no warnings.
Placeholder b64 files and decoded placeholder jpgs removed. The built overlay pages still reference the cover path; finish-cover.sh rebuilds them with the real image.

## Clinician review
Flag for clinician review: yes. The post covers cognition, mild cognitive impairment (a dementia risk factor) and brain-volume findings in older women, and reports adverse effects (shortness of breath, non-injurious falls) from one trial.

## Cover image prompt (16:9)
"Photorealistic marketing photo: a smiling woman in her sixties with short grey hair doing a seated dumbbell shoulder-press exercise on a sturdy chair in a bright, airy living room, holding a light dumbbell in each hand, wearing comfortable athletic clothes with a logo-blue (#1f4fd8-ish) top, soft natural window light, shallow depth of field, no text, no logos."
(covers.json en alt: "A smiling woman in her sixties in a blue athletic top doing a seated dumbbell exercise on a chair in a bright living room")

## To finish
1. Generate the cover with the prompt above.
2. bash /workspace/batch60/finish-cover.sh <image>  (writes /workspace/blog-covers originals + tools/blog/covers/*.b64, rebuilds, verifies; log /tmp/b60-build.log)
3. Push the 22 files in /workspace/batch60/files.txt (<=4 per call, 6 calls) to grokbot/blog-on-latest, message pattern "Blog batch 60 (n/6): Strength training and cognition in women over 50: the evidence — <part>".

## Files (22), grouped like batch 59
(1/6) post data
tools/blog/data/posts/strength-training-and-cognition-in-women-over-50.json
tools/blog/data/order.json
tools/blog/data/ebooks.json
tools/blog/data/covers.json
(2/6) covers + EN/AR pages
tools/blog/covers/strength-training-and-cognition-in-women-over-50.jpg.b64
tools/blog/covers/strength-training-and-cognition-in-women-over-50-sm.jpg.b64
cpanel-overlay/blog/strength-training-and-cognition-in-women-over-50/index.html
cpanel-overlay/ar/blog/strength-training-and-cognition-in-women-over-50/index.html
(3/6) pages 1
cpanel-overlay/es/blog/strength-training-and-cognition-in-women-over-50/index.html
cpanel-overlay/hi/blog/strength-training-and-cognition-in-women-over-50/index.html
cpanel-overlay/zh/blog/strength-training-and-cognition-in-women-over-50/index.html
cpanel-overlay/ja/blog/strength-training-and-cognition-in-women-over-50/index.html
(4/6) pages 2
cpanel-overlay/gu/blog/strength-training-and-cognition-in-women-over-50/index.html
cpanel-overlay/blog/index.html
cpanel-overlay/ar/blog/index.html
cpanel-overlay/hi/blog/index.html
(5/6) blog indexes
cpanel-overlay/es/blog/index.html
cpanel-overlay/zh/blog/index.html
cpanel-overlay/ja/blog/index.html
cpanel-overlay/gu/blog/index.html
(6/6) fat-loss page + sitemap
cpanel-overlay/personal-trainer-for-fat-loss/index.html
cpanel-overlay/sitemap.xml
(cpanel-overlay/assets/covers/*.jpg are untracked build output decoded from the b64 files; not committed, as in batch 59.)
