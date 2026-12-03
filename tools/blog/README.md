# Blog generator for the cPanel site

> **Active branch: grokbot/blog-on-latest**. All ongoing edits and pushes belong here only. Do not push to `main`, the fork or `grokbot/seo-theme-blog`.

Renders the long-form blog posts as static HTML in the design of the cPanel upload zip
(`cpanel/online-fitness-worldwide-cpanel.zip` on `cpanel-white-theme`, commit b34b305: black, white and logo blue).

## Why this exists

The cPanel site is a prerendered static site. The git source on `cpanel-white-theme` is still the older app: the black/white/blue
theme and the six blog posts exist only inside the zip, as built HTML and CSS. So the posts can't be added to a source tree.
This generator writes the same kind of pages directly and leaves the zip's own files alone.

- 6 posts already in the zip stay exactly as they are: cool-down, strength and conditioning for beginners, warm-up, women over 40,
  getting back after a long break, desk workers.
- 50 new posts × 7 languages (en, ar RTL, hi, es, zh, ja, gu) = **350 new pages**, written to `cpanel-overlay/`.
- The 7 blog indexes list all 56 posts (new first, the 6 existing cards unchanged), with the new posts added to their JSON-LD. The new posts' card button says "Read the article" in the page language (`EVIDENCE_READ_LABEL`; the zip's "Read the list" stays on its 6 cards only), and `verify.mjs` fails if a generated evidence card still says "Read the list". Their meta/Open Graph/Twitter description is replaced with a short, current one from `INDEX_DESCRIPTION` in `data/shared.json` (the zip's lists only its 6 posts and runs past 160 characters); `INDEX_TITLE` shortens an over-long `<title>` (Spanish). `BREADCRUMB_LABEL` gives the breadcrumb `<nav>` an `aria-label` in the page language on the indexes and on every generated post (the zip's template says "Breadcrumb" in all languages). `SITE_NAV_LABEL` does the same for the header `<nav>` (the zip says "Site" in all languages); `verify.mjs` fails if a non-English page still carries either English label. `FOOTER_BLOG_LABEL` localises the footer "Read the blog" button and points it at the page language's blog index (the zip's button is English and links to `/blog` in every language); `verify.mjs` fails on an English footer button on a non-English page, a `<title>` over 78 characters or a meta description over 160. `localizeHeader` (in `build.mjs`) fixes two header issues from the zip on every generated page, the indexes and the fat-loss page: the logo link's `aria-label` said the brand twice ("Online Fitness Worldwide, Online Fitness Worldwide: Home") and now says it once; on non-English pages the "Programs" link (English, `lang="en"`) uses `PROGRAMS_LABEL` in the page language, with `hreflang="en"` because it still points at the English home section (`/#programs`; there are no language homes). `verify.mjs` fails on a repeated brand in that label, an English "Programs" link on a non-English page, or a missing Programs link.
- `sitemap.xml` has 401 URLs (51 before, plus 350), each with reciprocal `hreflang` and `x-default`.
- "More from the blog" on each post lists the 6 posts published just before it (then the nearest newer ones), skipping its race cluster and its "See also" posts. It is anchored to the post's own place in `data/order.json`, so adding a new post at the top changes only the new pages, the indexes, the fat-loss page and the sitemap, not every older post.
- The fat-loss page's "Read next" shows five posts: the type 2 diabetes post, the beginners post, then the newest posts outside the race cluster.

Every URL is `https://onlinefitnessworldwide.com/...` with no trailing slash (canonical, hreflang, Open Graph URL, JSON-LD, sitemap).

## Build

Needs Node 18 or newer. `build.mjs` has no dependencies.

```bash
cd tools/blog
node build.mjs        # writes ../../cpanel-overlay/
node verify.mjs       # checks every generated page
```

`data/` is now the source of truth. It carries the physio safety pass (November 2026) and the Online Fitness Worldwide brand in all 7 languages, which the TypeScript sources on `grokbot/seo-theme-blog` do not have. Edit `data/posts/*.json` directly. Re-exporting would overwrite those edits, so only do it after the same changes are made in the `.ts` sources (needs `npm install` once, for esbuild):

### Historical export command — do not run for ongoing work

The command below describes the initial migration only. Import a new post individually and apply the safety and brand edits in `data/`; never re-export the other posts.

```bash
npm install
node export-posts.mjs --src /path/to/repo/src/content/blog   # HISTORICAL ONLY: from branch grokbot/seo-theme-blog
```

If the zip's design changes (new CSS, header, footer, a new blog index), refresh `template/` from the current zip, then rebuild:

```bash
mkdir /tmp/zip && cd /tmp/zip && unzip /path/to/online-fitness-worldwide-cpanel.zip
for l in ar hi es zh ja gu; do cp $l/blog/index.html            <repo>/tools/blog/template/index/$l.html
                                cp $l/blog/best-exercises-for-desk-workers/index.html <repo>/tools/blog/template/sample/$l.html; done
cp blog/index.html <repo>/tools/blog/template/index/en.html
cp blog/best-exercises-for-desk-workers/index.html <repo>/tools/blog/template/sample/en.html
cp personal-trainer-for-fat-loss/index.html sitemap.xml <repo>/tools/blog/template/   # sitemap.xml next to the folder, not inside it
```

## Put it on the site (cPanel `public_html`)

Nothing here deploys anything. To publish:

1. Restore and extract the zip from `cpanel-white-theme` into `public_html` as usual
   (`node scripts/restore-binaries.mjs` writes it; the zip on this branch is the older one from `main`, so use the `cpanel-white-theme` zip).
2. Copy the **contents** of `cpanel-overlay/` over `public_html`, replacing files when asked.
   It adds `assets/blog-extra-<hash>.css`, the 308 post pages, and replaces the 7 blog indexes, `personal-trainer-for-fat-loss/index.html` and `sitemap.xml`.
   It touches none of the six existing posts or any other file. The existing `.htaccess` already serves each folder's `index.html` at its slash-less URL.

## What is in this folder

| File | What it is |
| --- | --- |
| `build.mjs` | the generator |
| `verify.mjs` | per-page checks: title, description, h1, canonical = sitemap URL, 8 hreflang links, JSON-LD parses, citations and internal links resolve, no prices, no old brand or location, `dir="rtl"` on Arabic, no English advice phrases in the `<article>` of English posts or the `<main>` of the fat-loss page, FAQPage JSON-LD = visible FAQ, no time-zone claim ("On IST" or a translation), ebook block at most once per page with `rel="sponsored nofollow noopener"` Amazon links, no placeholder ebook value, no price or rating in the block, header and footer logo `<img>` sized to the file's ratio (184 × 33) |
| `export-posts.mjs` | turns the TypeScript posts into `data/` (needs esbuild) |
| `data/` | the 44 posts (copy in 7 languages, sources), the post order, shared labels, the ebook map |
| `template/` | pages copied from the zip: 7 blog indexes, one existing post per language (head, header, footer, byline), the fat-loss page, `sitemap.xml` |
| `blog-extra.css` | the few rules the zip's compiled stylesheet lacks (jump chips, highlighted source, "Before you start" rule, `font-normal`) in the zip's blue |
| `existing-posts.json` | the 6 posts that are already in the zip and are not re-rendered |
| `data/ebooks.json` | which ebook each post shows in the ebook block, and the ebooks (placeholders until real ebooks exist) |
| `ebooks/` | ebook covers and sample-chapter PDFs, copied to `/ebooks/` on the site when a block uses them |

## Copy rules applied while rendering

The generator still strips leftover copy from the retired brand if it appears in post data: it substitutes Online Fitness Worldwide for the old business name, drops the old city sentence in all 7 languages, and keeps the zip's own byline. A post can override the byline per language with `copy.<lang>.authorLine` (used by the batch 34 posts: "By Susmit Jalan, strength and conditioning coach at Online Fitness Worldwide."); posts without it keep the shared byline.
The build stops if the retired brand name, the old city, or that city's name in the other six languages remains in any page. Program facts are unchanged: Iron Hour 60 min 1:1,
Lean Reset 20 sessions a month 1:1, Return 45 min with 12 alternate-day sessions a month, Open Floor small group,
Consultation 30 min (not training). No prices. ASCA Level 1 and ACE are named with "neither body endorses this business or this article".

## Editorial rule: data only (20 November 2026)

Every post reports data; it does not advise. The owner's rule: "No gray area. No suggestions. No decision on reader's behalf for every blog. We only give data to consume so people can draw their own conclusions instead of giving our opinion."

- All 31 posts use `"format": "evidence"`. Each statement is an attributed finding from a named, numbered source ("A 2017 meta-analysis of 14 trials found…", "WHO's 2020 guidelines state…"). No figure appears that is not in its source.
- No advice, imperatives, coach voice ("I", "we recommend"), sample weeks or plans, rankings ("best", "top"), or calls to action inside the article. Safety lines are phrased as "guideline X states…".
- The exercise list ("In the sources") names only exercises used in the cited studies or set by the cited rulebook; items carry `name` and `why` only (the build throws on `how` or `dose`).
- Event posts (HYROX, DEKA, ATHX, CrossFit) set the list, figures and safety headings to "The format, as the official rules state it" / "Figures from official and third-party sources" / "What the rules and guidelines state on safety".
- Headings left null in a post fall back to `EVIDENCE` in `data/shared.json` (`evidenceDefaults()` in `build.mjs`). The service line is neutral and has no prices; the disclaimer follows the safety block.
- Titles at most 78 characters, meta descriptions at most 160; slugs never change.
- The fat-loss page's advice sentences are rewritten at build time (`FATLOSS_NEUTRAL` in `build.mjs`); the build stops if a sentence to rewrite is missing from the template.
- `verify.mjs` fails on English advice phrases ("you should", "try ", "aim for", "we recommend", "stop if", "start with", "see your", …) in English post articles and the fat-loss page. Cited source titles and link text are skipped. Non-English copy is checked when it is written, not by verify.

## Bone-density import (6 November 2026)

Imported only `boneDensityPost` from `src/content/blog/bone-density.ts` at `e78125e`; existing post JSON and shared labels were not re-exported. All 7 copies retain the 9 sources and supervised-clinic LIFTMOR caveat. Added 1–3 RIR, the existing traffic-light pain check, a conservative 16-step-up session cap with supported sit-to-stand regression, and zero jumps/jump-landings in the sample week. These sample caps are coaching choices, not universal research limits. Removed the nonexistent old landing-page link; the production programs CTA remains. Native-speaker review and a doctor/physio review are still needed before publication.

## Desk neck/shoulders import (7 November 2026)

Added `best-strength-exercises-for-desk-neck-and-shoulders` in 7 languages with 10 sources (WHO, NHS neck, NHS shoulder, Andersen 2008 MSSE office RCT, Andersen 2008 Arthritis Rheum trapezius myalgia, Cochrane Gross 2015 mechanical neck, Chen 2018 workplace meta-analysis, Andersen CH 2014 scapular function, ACSM progression, Riebe ACSM screening). Physio-safety: RIR 1–3, traffic-light pain check, raises capped near 90°, no overhead presses in the sample week, wall push-up plus before floor. Flag for physio/doctor review of neck/shoulder safety wording and translation review before publication. Complements the existing zip post on desk workers without replacing it.

## High blood pressure post (8 November 2026)

Added `best-strength-exercises-for-high-blood-pressure` in 7 languages with 9 sources (WHO 2020, NHS high blood pressure, Edwards 2023 BJSM network meta-analysis, Cornelissen & Smart 2013 JAHA, Pescatello 2019 MSSE umbrella review, Paluch 2024 AHA statement, 2024 ESC hypertension guidelines, ACSM progression, Riebe ACSM screening). Physio-safety: RIR 1–3 on dynamic moves, effort 5–7/10 on holds, traffic-light pain check, breathe out on the effort with no breath-holding, wall sit kept well short of 90° at first, no max lifts, heavy overhead pressing or sprints in the sample week, rise slowly after floor work (some BP medicines cause light-headedness on standing). The 3 to 4 × 30–60 s hold dose and the one-third grip effort are coaching choices, not trial protocols. The type 2 diabetes post now lists it under "See also". **Medical post: needs a doctor's review of the safety wording, plus native-speaker review, before publication.**

## Mood, stress and sleep post (10 November 2026)

Added `best-strength-exercises-for-mood-stress-and-sleep` in 7 languages with 10 sources (WHO 2020, NHS Exercise for depression, NICE NG222, Gordon 2018 JAMA Psychiatry depressive symptoms meta-analysis, Gordon 2017 Sports Med anxiety meta-analysis, Noetel 2024 BMJ network meta-analysis, Kovacevic 2018 Sleep Med Rev, Tele MANAS (Government of India helpline), ACSM progression, Riebe ACSM screening). Physio-safety: RIR 1–3, traffic-light pain check, load cap (no maximal lifts, no failure, sessions under about 45 minutes), regressions on every move, rise slowly after floor work. Copy states the limits of the evidence (blinded trials smaller effects; BMJ confidence low to very low; sleep self-reported only) and that exercise sits alongside, not instead of, therapy and medicine; crisis line: local emergency number (112 in India) or Tele-MANAS 14416 / 1-800-891-4416. Time-of-day advice is labelled a coaching call. **Mental-health post: needs review by a doctor or mental-health professional, plus native-speaker review, before publication.**

## Menopause post (11 November 2026)

Added `best-strength-exercises-for-menopause` in 7 languages with 10 sources (WHO 2020, NHS menopause and perimenopause "things you can do", NICE NG23, Berin 2019 Maturitas hot-flush RCT, Cochrane Daley 2014 exercise for vasomotor symptoms, González-Gálvez 2024 Climacteric meta-analysis, Brooke-Wavell 2022 BJSM osteoporosis consensus, Cochrane Dumoulin 2018 pelvic floor muscle training, ACSM progression, Riebe ACSM screening). Copy says plainly that the hot-flush evidence is one small trial against a Cochrane review that found insufficient evidence, and that NICE offers HRT and menopause-specific CBT for hot flushes. Physio-safety: RIR 1–3, traffic-light pain check, hinge with a long spine and no loaded deep forward bends, impact capped at 2 × 10 heel drops (skipped with osteoporosis or a past fracture until a physio okays them; a coaching choice, not a research limit), regressions on every move, pelvic floor red flags (worsening leaks, heaviness, a bulge). The Arabic copy addresses the reader in the feminine, including this post's screening paragraph, programme lines and sample label. **Medical post: needs a doctor's or women's-health physio's review, plus native-speaker review, before publication.**

## Knee and hip osteoarthritis post (12 November 2026)

Added `best-strength-exercises-for-knee-and-hip-osteoarthritis` in 7 languages with 10 sources (WHO 2020, NHS osteoarthritis treatment, NICE NG226, Cochrane Fransen 2015 exercise for knee OA, Cochrane Fransen 2014 exercise for hip OA, Skou & Roos 2017 GLA:D registry, Juhl 2014 Arthritis Rheumatol exercise type and dose meta-regression, OARSI 2019 Bannuru, ACSM progression, Riebe ACSM screening). Copy states the limits: the hip evidence is smaller than the knee evidence, and the GLA:D figures are a before-and-after registry with no control group. Physio-safety: RIR 1–3, an explicit traffic-light pain check (0–2 green, 3–5 amber if settled by next morning, above 5 or worse next morning red; labelled a coaching rule of thumb, with NICE's note that pain may rise when starting exercise), no running or jumping and step height capped at a normal stair (a coaching choice, not a research limit), regressions on every move, "check with your doctor or physio before you start" in the intro, red flags (hot, red, swollen joint, especially with fever; pain after a fall; can't bear weight; locking or giving way) and joint replacement/surgery first-plan rule. **Medical post: needs a doctor's or physio's review, plus native-speaker review, before publication.**

## Fat loss post (13 November 2026)

Added `best-strength-exercises-for-fat-loss` in 7 languages with 10 sources (WHO 2020, NHS overweight and obesity in adults, NICE NG246 physical activity and diet, Cochrane Shaw 2006 exercise for overweight or obesity, Wewege 2022 Sports Med resistance training and body fat meta-analysis, Willis 2012 J Appl Physiol STRRIDE AT/RT, Donnelly 2009 ACSM weight-loss position stand, Villareal 2017 NEJM dieting obese older adults, ACSM progression, Riebe ACSM screening). Copy is plain that fat loss needs an energy deficit, that strength training alone gives small fat loss, that aerobic work cuts more weight, and that lifting protects lean mass. Physio-safety: RIR 1–3, traffic-light pain check (labelled a coaching rule of thumb), no jumping or running and no maximal lifts in the sample week (a coaching choice, not a research limit), regressions on every move, NHS "see a GP" list and weight-loss medicines line, coach not doctor or dietitian. The fat-loss page's "Read next" now includes it. **Health-related post: a doctor's or physio's review of the safety wording, plus native-speaker review, is recommended before publication.**

## PCOS post (14 November 2026)

Added `best-strength-exercises-for-pcos` in 7 languages with 10 sources (WHO 2020, NHS PMOS page (previously PCOS), Teede 2023 international PCOS guideline, Teede 2026 Lancet name-change consensus, Cochrane Lim 2019 lifestyle changes in PCOS, Kite 2019 Syst Rev exercise meta-analysis, Sabag 2024 ESSA position statement, Kogure 2016 MSSE resistance training, ACSM progression, Riebe ACSM screening). Copy explains the May 2026 rename to polyendocrine metabolic ovarian syndrome (PMOS), says lifting does not cure PCOS, that exercise effects are modest and low-certainty, that no trial measured live birth or period regularity, and that the one resistance-only study is single-arm. Physio-safety: RIR 1–3, traffic-light pain check (labelled a coaching rule of thumb), strength on non-consecutive days, no jumping or running and no maximal lifts in the sample week (a coaching choice, not a research limit), regressions on every move, NHS "see a GP" lines, pregnancy/fertility treatment: ask your doctor, coach not doctor or dietitian. Arabic addresses the reader in the feminine. **Health-related post: a doctor's or women's-health physio's review of the safety wording, plus native-speaker review, is recommended before publication.**

## Fatty liver (MASLD) post (15 November 2026)

Added `best-strength-exercises-for-fatty-liver` in 7 languages with 10 sources (WHO 2020, NHS NAFLD page (also known as MASLD), EASL–EASD–EASO 2024 MASLD guideline executive summary, Keating 2012 J Hepatol exercise meta-analysis, Stine 2023 Am J Gastroenterol MRI liver-fat meta-analysis, Hashida 2017 J Hepatol aerobic vs resistance review, Hallsworth 2011 Gut resistance exercise study, Zelber-Sagi 2014 World J Gastroenterol resistance training RCT, ACSM progression, Riebe ACSM screening). Copy explains the MASLD name (previously NAFLD), says exercise lowers liver fat even with little or no weight loss but did not change ALT, that the strength-specific studies are small, and that evidence for effects on fibrosis or long-term liver outcomes is less robust. Physio-safety: RIR 1–3, traffic-light pain check (labelled a coaching rule of thumb), strength on non-consecutive days, no jumping, running, maximal lifts or breath-holding in the sample week (a coaching choice, not a research limit), regressions on every move, NHS "see a GP" and yearly check-up lines, alcohol advice from the guideline, cirrhosis/swelling/varices: ask the liver team first, coach not doctor or dietitian. The fat-loss page's "Read next" now includes it. **Health-related post: a doctor's (hepatologist or GP) or physio's review of the safety wording, plus native-speaker review, is recommended before publication.**

## Postpartum recovery post (16 November 2026)

Added `best-strength-exercises-for-postpartum-recovery` in 7 languages with 10 sources (WHO 2020 (pregnant and postpartum women recommendations), NHS "Your post-pregnancy body", ACOG Committee Opinion 804 (2020, reaffirmed 2023), NICE NG210 pelvic floor dysfunction, Cochrane Woodley 2020 pelvic floor muscle training in antenatal and postnatal women, Sperstad 2016 BJSM diastasis recti prevalence, Gluppe 2018 Phys Ther postpartum training RCT, Goom/Donnelly/Brockwell 2019 returning to running postnatal guideline, ACSM progression, Riebe ACSM screening). Copy states the limits: the Cochrane review found the effect of pelvic floor training started after birth on later leaking uncertain; evidence that exercise closes a tummy gap is mixed (ACOG cites studies that reduced it; the Gluppe RCT did not change prevalence); the return-to-running guideline is based on evidence and clinical experience, not validated. Physio-safety: RIR 1–3, traffic-light pain check with leaking/heaviness/doming counted as amber (labelled a coaching rule of thumb), no running or jumping for at least 3 months and no impact, sit-ups, front planks, maximal lifts or breath-holding in the sample week, light loads (start no heavier than the baby in the car seat), regressions on every move, NHS "see a GP or health visitor" lines, NICE supervised pelvic floor training referral, caesarean: wound and doctor set the pace, low mood: tell the doctor or health visitor, red flags (heavy bleeding, chest pain, painful swollen leg). Arabic addresses the reader in the feminine. **Health-related post: a doctor's (GP or obstetrician) or women's-health/pelvic-health physio's review of the safety wording, plus native-speaker review, is recommended before publication.**

## Cancer survivors post (17 November 2026)

Added `best-strength-exercises-for-cancer-survivors` in 7 languages with 10 sources (WHO 2020 (people living with chronic conditions, including cancer), Macmillan Cancer Support "Exercising safely when you have cancer" (reviewed 1 November 2023), Campbell 2019 ACSM international roundtable exercise guidelines for cancer survivors, Ligibel 2022 ASCO guideline on exercise, diet and weight management during cancer treatment, Cormie 2018 COSA position statement, Cochrane Mishra 2012 exercise during active treatment, Schmitz 2009 NEJM weight lifting with breast-cancer-related lymphedema, Campbell 2022 bone metastases expert consensus, ACSM progression, Riebe ACSM screening). Copy states the limits: strength work does not treat cancer; the Cochrane review asks for cautious reading (heterogeneous programmes, high risk of bias); effects on chemo nerve damage and cognition are uncertain; WHO's survival finding in breast and colorectal cancer survivors is described as a link, not a promise; the roundtable found supervised start-low, progress-slow resistance training safe with lymphoedema and not enough evidence on unsupervised starts. Physio-safety: RIR 1–3, traffic-light check for pain and tiredness (labelled a coaching rule of thumb) with new or unusual bone, back or muscle pain always a stop, no impact, maximal lifts, failure, breath-holding or sit-ups in the sample week, regressions and line/lymphoedema/stoma/neuropathy notes on the moves, the roundtable's NCCN-adapted triage (who needs a medical check or clearance first), Macmillan's precautions (low white cells, low platelets, central/PICC lines) and stop-and-see-a-doctor symptoms, bone metastases: specialist plan only, fever or infection during treatment: call the hospital's emergency contact. **Health-related post: an oncologist's or oncology nurse's and a cancer-rehab physio's or exercise physiologist's review of the safety wording, plus native-speaker review, is recommended before publication.**

Added `best-strength-exercises-for-teenagers` in 7 languages with 10 sources (WHO 2020 (children and adolescents 5–17), NHS physical activity guidelines for children and young people (reviewed 23 October 2024), Stricker 2020 AAP clinical report on resistance training for children and adolescents (reaffirmed November 2024), Faigenbaum 2009 NSCA position statement, Lloyd 2014 international consensus, Faigenbaum and Myer 2010 safety and injury review, Behringer 2010 meta-analysis, Lesinski 2016 youth-athlete meta-analysis, Smith 2014 muscular fitness and health meta-analysis, Emery 2015 neuromuscular training injury-prevention meta-analysis). Copy states the limits: the health findings are associations, not proof of cause; links with pain and cognition are inconsistent or uncertain; the knee-injury estimate was not statistically significant; the heavy, low-rep doses from youth-athlete studies are not for home training. Safety: a parent or guardian knows and agrees (under 18) and is there for set-up; the NHS's qualified-adult supervision condition for weights; the AAP's see-a-doctor list (uncontrolled hypertension or seizures, certain heart conditions, previous anthracycline chemotherapy; paediatric cardiologist for complex congenital heart disease) and advice against resistance training with hypertrophic cardiomyopathy, pulmonary hypertension or Marfan syndrome; most reported lifting injuries happen on home equipment, unsupervised (so no heavy lifting alone, no max attempts); body-image and eating concerns go to a doctor; no performance-enhancing substances. Physio-safety: RIR 1–3, traffic-light pain check (labelled a coaching rule of thumb; joint, heel or below-kneecap pain is always a stop), small, few jumps with no box jumps or drop jumps, light loads, no failure, max tests or timed workouts in the sample week, total weekly training load counted with 1–2 days off sport. **Youth post: a paediatric sports-medicine doctor's or paediatric physio's review of the safety wording, plus native-speaker review, is recommended before publication, and the owner should confirm the under-18 booking and supervision wording.**

## Cyclists post (19 November 2026)

Added `best-strength-exercises-for-cyclists` in 7 languages with 10 sources (WHO 2020 guidelines (adults), Rønnestad and Mujika 2014 review (running and cycling), Beattie 2014 systematic review (26 studies, endurance athletes), Yamamoto 2010 systematic review (5 RCTs, highly trained road cyclists), Rønnestad, Hansen and Raastad 2011 (12 weeks, 5-min all-out after 185 min), Vikmoen 2016 (19 female cyclists, 11 weeks), Mujika, Rønnestad and Martin 2016 review (maintenance in season), Clarsen 2010 (overuse injuries, 109 professional road cyclists), Olmedillas 2012 systematic review (cycling and bone, 31 studies), Lauersen 2018 meta-analysis (strength training and sports injuries, not cyclist-specific)). Copy states the limits: the trials are small groups of well-trained riders; 2 of 5 RCTs in highly trained cyclists found no gain (both added lifting on top of the usual riding); the injury meta-analysis is not in cyclists; the heavy 4–10 RM doses of the trials are not the starting point. Physio-safety: RIR 1–3 (the trials' RM loads are not copied), traffic-light pain check (labelled a coaching rule of thumb; anterior knee pain that builds on the bike, back pain spreading down a leg, or pain that changes movement is always a stop), impact capped at 3 × 10 small hops, no drop jumps, hops left out with heel/Achilles/shin pain or diagnosed low bone density, regressions for every lift (split squat with the back foot on the floor, lower step, bent-knee side plank). Safety: see a doctor or physio first with a heart condition, high blood pressure, diabetes, a recent crash, fracture or concussion, or low bone density. **Recommended before publication: a sports physio's review of the safety wording, plus native-speaker review.**

## Patellofemoral pain post (20 November 2026)

Added `patellofemoral-pain-and-exercise` in 7 languages, data-only (`"format": "evidence"`), with 9 sources: Willy 2019 JOSPT clinical practice guideline (Academy of Orthopaedic Physical Therapy, APTA), Collins 2018 consensus statement (5th International Patellofemoral Pain Research Retreat), van der Heijden 2015 Cochrane review (31 trials, 1,690 participants), Lack 2015 systematic review (14 studies), Smith 2018 incidence and prevalence review (23 studies), Neal 2019 risk-factor meta-analysis (18 prospective studies), Lankhorst 2016 5–8-year follow-up, NHS knee pain page (last reviewed 21 December 2023), Riebe 2015 ACSM screening. The guideline's recommendations are quoted as the guideline's wording ("clinicians should…"), with its grade where given. The Cochrane review's very low evidence quality and the 19.3% follow-up response are stated. `enoughHeading` is overridden in every language ("What the guideline and consensus state on exercise and other treatments"). DEKA guide: the two uncited sources (Dubai and Bangkok past-event pages, whose lines were dropped in the data-only rewrite) were removed and later sources renumbered; source 1 (Spartan DEKA page) is now cited with the rulebook on the first intro sentence.

## FAQ section and the power outage, blackout and lockdown posts (21 November 2026)

- **FAQ (optional, any post):** `copy[lang].faq` is a list of `{ "q": ..., "a": ... }`. It renders a "Frequently asked questions" section
  (heading from `FAQ_HEADING` in `data/shared.json`, or `copy[lang].faqHeading`) just before the source list, and a `FAQPage` JSON-LD block
  whose questions and answers are the visible text word for word (answers without their `{n}` citation marks). Answers follow the data-only
  rule like the rest of the post. `verify.mjs` fails on a blog post whose FAQPage JSON-LD does not match the visible questions, or whose
  answers are empty or contain a raw `{n}`. Posts without `faq` are unchanged.
- **Three posts, data-only:** `fitness-during-a-power-outage` (short or scheduled outages, such as load-shedding: short-bout and
  no-equipment training studies, outage guidance on food storage, lighting and carbon monoxide), `fitness-during-a-blackout` (long or
  unplanned outages: low light and falls, candles, carbon monoxide from generators and indoor burners, heat, cold, drinking water and
  fluids), `fitness-during-a-lockdown` (COVID-19 lockdown studies on activity, sitting and mood, a live-streamed home-exercise trial, WHO's
  home-activity guidance). The first two link to each other under "See also" (and name each other in an FAQ answer) and use different titles, H1s, metas and FAQ
  questions so they do not compete. Each has a safety section attributed to the CDC, Ready.gov, NHS, WHO and ACSM (Riebe 2015).

## Ebook block (21 November 2026)

A reusable block halfway through every generated post, in all 7 languages, on the current design: it sits after the item list (and
after the mid-article "About OnlineFitnessWorldwide" box on the race posts that have one), before the "enough" section. It is an
`<aside data-ebook-block="<id>">` inside the `<article>`, set apart by a border, the card background and a blue start edge (mirrors
in RTL), and headed "From OnlineFitnessWorldwide · Ebook" in the page language.

It shows: the cover (`.ebook-cover`), the title, a one- or two-line description, a "Get the Kindle ebook" button to Amazon
(`target="_blank" rel="sponsored nofollow noopener"`, with the localised "opens in a new tab" for screen readers) and an optional
"Free sample chapter (PDF)" link. Labels are `EBOOK_LABELS` in `data/shared.json` (from, kind, button, sample, coverAlt). No price,
rating or review count is ever rendered.

**Data.** `data/ebooks.json`:

```json
{
 "posts": { "fitness-during-a-power-outage": "home-strength", "what-is-hyrox": "hyrox-guide", "best-exercises-for-desk-workers": null },
 "ebooks": {
  "home-strength": {
   "title": { "en": "…", "ar": "…", "hi": "…", "es": "…", "zh": "…", "ja": "…", "gu": "…" },
   "description": { "en": "One or two factual lines: what the ebook contains.", "ar": "…" },
   "amazonUrl": "https://www.amazon.com/dp/XXXXXXXXXX",
   "coverPath": "covers/home-strength.jpg",
   "samplePdfPath": "samples/home-strength.pdf"
  }
 }
}
```

- `posts` maps a post slug to an ebook id; `null` or a missing slug means no block. Several posts can share one ebook.
- `title` / `description`: per language; a missing language falls back to English, marked `lang="en" dir="ltr"`.
- `amazonUrl`: the full `https://` Amazon product URL (amazon.com, .co.uk, .in, .de, .co.jp and the other Amazon stores, or amzn.to).
  Anything else that is not a placeholder stops the build.
- `coverPath`, `samplePdfPath`: paths inside `tools/blog/ebooks/`; the build copies the used files to `cpanel-overlay/ebooks/`
  (served as `/ebooks/...`). A path outside that folder stops the build.

**What renders.** An ebook marked `"placeholder": true`, and any value that is empty or contains `PLACEHOLDER`, is ignored.
Then, piece by piece: no real `amazonUrl`, no Kindle button; no sample PDF file on disk, no PDF link; no cover file on disk, no image;
no real description, no description line. With no real title, or with neither a Kindle button nor a PDF link, the block is not
rendered at all, so the page is byte-for-byte what it was without the block.

**Today.** No ebook exists yet: `data/ebooks.json` maps every generated post to one entry, `PLACEHOLDER-ebook`, marked
`"placeholder": true`, so no page shows a block. The 6 posts that live only in the zip (`existing-posts.json`) are listed as `null`:
the generator does not render those pages, so it cannot put a block in them; the build stops with an error if one of them is mapped to a
real ebook (bring the post into `data/posts/` first).

**To add a real ebook.**
1. Put the cover (JPG/PNG/WebP, about 2:3, at least 600 px wide) in `tools/blog/ebooks/covers/` and, if there is one, the sample
   chapter PDF in `tools/blog/ebooks/samples/`. Binary files can't go through the GitHub connector used for this branch; add them with
   git or the GitHub web upload.
2. In `data/ebooks.json`, add an entry under `ebooks` (or rename `PLACEHOLDER-ebook`), fill in the fields above, and delete
   `"placeholder": true` and every `PLACEHOLDER` value.
3. Point the posts at it in `posts`.
4. `node build.mjs && node verify.mjs`. `verify.mjs` fails on: more than one block on a page, a block outside the `<article>`, any Amazon
   link without `rel="sponsored"` (or without `nofollow`, `noopener`, `target="_blank"`), the word PLACEHOLDER or any placeholder value
   from `data/ebooks.json` in a page, price/rating/review wording in the block, a missing cover or PDF file.

To preview with dummy data without touching `data/`: `EBOOKS_FILE=/path/to/dummy.json EBOOKS_ASSETS=/path/to/dummy-ebooks node build.mjs`
(run it in a copy of the repo, since it rewrites `cpanel-overlay/`).

## Copy scrub: "In Hindi or English. On IST." (21 November 2026)

The sentence and its translations are gone from the generator data and from every page in `cpanel-overlay/`:

- `data/shared.json` `EVIDENCE.coached[0]` (the "About OnlineFitnessWorldwide" box on every post), 7 languages, and the lockdown
  post's FAQ answer "Does OnlineFitnessWorldwide run live online sessions?", 7 languages, now say: live online by video call (Google
  Meet, Zoom or FaceTime); session times are agreed when you book. No language pair, no hours, no time zone.
- The zip's templates carry it in the Organization JSON-LD of every page, and in the fat-loss page's meta, Open Graph and Twitter
  descriptions and its "On Google Meet, Zoom or FaceTime. In Hindi or English. On IST." line. The templates stay exact zip copies;
  `ZIP_COPY_NEUTRAL` in `build.mjs` replaces those strings on every page it writes.
- `build.mjs` stops and `verify.mjs` fails if `IST`, "India(n) Standard Time" or its zh, ja, hi, gu, ar forms reach a page
  (`TIMEZONE_CLAIM`).
- Not covered: the 6 posts that live only in the zip (42 pages) and the zip's home page are not generated here, so they still carry
  the old wording until the zip itself is rebuilt.

## Achilles and patellar tendon pain post and logo size fix (21 November 2026)

Added `achilles-and-patellar-tendon-pain` in 7 languages, data-only (`"format": "evidence"`), with 14 sources: Cook & Purdam 2009
(BJSM, continuum model), Cook et al. 2016 (BJSM, continuum revisited), the 2024 JOSPT midportion Achilles tendinopathy clinical
practice guideline (Chimenti et al., Academy of Orthopaedic Physical Therapy, APTA; revision of Martin et al. 2018), de Jonge 2011,
van der Vlist 2021, Beyer 2015, Silbernagel 2007, Lian 2005, Kongsgaard 2009, Breda 2021, Rio 2015, Challoumas 2021, Challoumas 2023
and the NHS tendonitis page (page last reviewed 9 June 2023, accessed 21 November 2026). Medical topic: needs clinician review.

`fixLogoSize` (in `build.mjs`): the zip's header logo `<img>` says `width="160" height="44"` (ratio 3.6) and the footer logo has no
size, but `ofw-logo-Dh5_mZHL.png` is 1840 × 330 px (ratio 5.6). Browsers reserve space from these attributes before the image loads,
so the header shifted when the logo arrived and the footer logo had no reserved box (cumulative layout shift). Both now carry
`width="184" height="33"` (the file's ratio; CSS still sets the displayed height), and the footer copy is `loading="lazy"`. Applied to
every generated post, the 7 indexes and the fat-loss page. `verify.mjs` fails on a logo `<img>` without those dimensions.

## Neck hump and tech neck post, and optional extra sections (28 November 2026)

New post `neck-hump-and-tech-neck-exercises`, mapped to no ebook (`"neck-hump-and-tech-neck-exercises": null` in `data/ebooks.json`, so no block renders). A post's copy can now carry two optional arrays, `sections` (rendered after the intro and "See also", before the exercise list) and `sectionsAfter` (after the "enough" section, before the CTA/safety block when `ctaMid` is not set): each entry is `{ "heading": "...", "paras": ["... {n} ..."] }`, rendered as an H2 with cited paragraphs. Posts without them are unchanged. It is linked both ways with the desk neck and shoulders post through `seeAlso`.
