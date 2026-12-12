import json,re,os
R='/workspace/batch53/repo/tools/blog/data/'
T='/workspace/batch53/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
import sys
for l in langs: exec(open(T+(l if os.path.exists(T+l+'.py') else 'en')+'.py').read(),tr[l])
base=json.load(open(R+'posts/strength-training-for-pickleball-players-over-50.json'))
S=lambda c,u:{"cite":c,"url":u}
for l in langs: tr[l]['AUTHOR']=base['copy'][l]['authorLine']; tr[l]['P']['credentialsNote']=base['copy'][l]['credentialsNote']
SRC=[
 S("Bull FC, Al-Ansari SS, Biddle S, et al. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451–1462.","https://doi.org/10.1136/bjsports-2020-102955"),
 S("Peterson MD, Rhea MR, Sen A, Gordon PM. Resistance exercise for muscular strength in older adults: a meta-analysis. Ageing Res Rev. 2010;9(3):226–237.","https://doi.org/10.1016/j.arr.2010.03.004"),
 S("Peterson MD, Sen A, Gordon PM. Influence of resistance exercise on lean body mass in aging adults: a meta-analysis. Med Sci Sports Exerc. 2011;43(2):249–258.","https://doi.org/10.1249/MSS.0b013e3181eb6265"),
 S("Borde R, Hortobágyi T, Granacher U. Dose-response relationships of resistance training in healthy old adults: a systematic review and meta-analysis. Sports Med. 2015;45(12):1693–1720.","https://doi.org/10.1007/s40279-015-0385-9"),
 S("Lemmer JT, Hurlbut DE, Martel GF, et al. Age and gender responses to strength training and detraining. Med Sci Sports Exerc. 2000;32(8):1505–1512.","https://doi.org/10.1097/00005768-200008000-00021"),
 S("Fiatarone MA, Marks EC, Ryan ND, Meredith CN, Lipsitz LA, Evans WJ. High-intensity strength training in nonagenarians: effects on skeletal muscle. JAMA. 1990;263(22):3029–3034.","https://pubmed.ncbi.nlm.nih.gov/2342214/"),
 S("Kryger AI, Andersen JL. Resistance training in the oldest old: consequences for muscle strength, fiber types, fiber size, and MHC isoforms. Scand J Med Sci Sports. 2007;17(4):422–430.","https://doi.org/10.1111/j.1600-0838.2006.00575.x"),
 S("Fragala MS, Cadore EL, Dorgo S, et al. Resistance training for older adults: position statement from the National Strength and Conditioning Association. J Strength Cond Res. 2019;33(8):2019–2052.","https://doi.org/10.1519/JSC.0000000000003230"),
]
slug='starting-strength-training-at-60-or-later'; about='Starting resistance training at 60 or later: meta-analyses of strength (Peterson 2010; 47 studies, 1,079 adults aged 50+) and lean body mass (Peterson 2011; 49 studies, 1,328 adults aged 50+), a meta-analysis of 25 randomised trials in healthy adults with a mean age of 65+ (Borde 2015), a trial comparing strength gains and detraining in men and women aged 20 to 30 and 65 to 75 (Lemmer 2000), trials in adults aged 85 to 97 (Fiatarone 1990, Kryger 2007), the NSCA position statement on resistance training for older adults (Fragala 2019) and the WHO 2020 guidelines'
see=['strength-training-for-women-over-50-and-60','best-strength-exercises-for-over-60s','sarcopenia-in-women-and-resistance-training','chair-exercise-for-women-over-60']
UP={'en': 'Updated 12 December 2026', 'ar': 'حدّث في 12 ديسمبر 2026', 'hi': 'अपडेट 12 दिसंबर 2026', 'es': 'Actualizado el 12 de diciembre de 2026', 'zh': '更新于2026年12月12日', 'ja': '2026年12月12日更新', 'gu': 'અપડેટ 12 ડિસેમ્બર 2026'}
KEYS=['metaTitle','metaDescription','h1','dek','intro','sections','listHeading','items','enoughHeading','enough','sectionsAfter','safety','faq']
order=json.load(open(R+'order.json')); eb=json.load(open(R+'ebooks.json'))
copy={}
en={x:tr['en']['P'][x] for x in KEYS}
tags=lambda o:re.findall(r'\{\d+\}',json.dumps(o,ensure_ascii=False))
for l in langs:
    t=tr[l]['P']; k=base['copy'][l]
    c={x:t[x] for x in KEYS}
    c['updated']=UP[l]
    c['credentialsNote']=t['credentialsNote']
    labels=dict(k['labels']); labels['whatsappText']=t['whatsappText']; labels['crumb']=t['crumb']
    c['labels']=labels; c['authorLine']=tr[l]['AUTHOR']
    copy[l]=c
    js=json.dumps(c,ensure_ascii=False)
    for m in re.findall(r'\{(\d+)\}',js): assert 1<=int(m)<=len(SRC),(l,m)
    for x in ['intro','items','enough','safety','faq']:
        assert len(c[x])==len(en[x]),(l,x)
        for a,b in zip(c[x],en[x]): assert tags(a)==tags(b),(l,x,a[:60],tags(a),tags(b))
    for x in ['sections','sectionsAfter']:
        assert len(c[x])==len(en[x]),(l,x)
        for a,b in zip(c[x],en[x]):
            assert len(a['paras'])==len(b['paras']),(l,x)
            for pa,pb in zip(a['paras'],b['paras']): assert tags(pa)==tags(pb),(l,x,pa[:60],tags(pa),tags(pb))
    assert len(c['metaTitle'])<=78 and len(c['metaDescription'])<=160,l
    assert not re.search(r'Jalan PT|Pune|पुणे|\bIST\b',js),l
    assert not re.search(r'\d\s*[$₹€£]|[$₹€£]\s*\d',js),l
    print(l,len(c['metaTitle']),len(c['metaDescription']))
used={int(m) for m in re.findall(r'\{(\d+)\}',json.dumps(copy['en']))}
assert used==set(range(1,len(SRC)+1)),sorted(set(range(1,len(SRC)+1))-used)
for s in see: assert os.path.exists(R+'posts/'+s+'.json') or s in order,s
post={"slug":slug,"published":"2026-12-12","modified":"2026-12-12","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'].setdefault(slug,None)
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

