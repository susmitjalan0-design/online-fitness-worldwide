import json,re,os
R='/workspace/batch51/repo/tools/blog/data/'
T='/workspace/batch51/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
for l in langs: exec(open(T+l+'.py').read(),tr[l])
base=json.load(open(R+'posts/aquatic-exercise-for-women-over-60.json'))
S=lambda c,u:{"cite":c,"url":u}
for l in langs: tr[l]['AUTHOR']=base['copy'][l]['authorLine']; tr[l]['P']['credentialsNote']=base['copy'][l]['credentialsNote']
SRC=[
 S("Bull FC, Al-Ansari SS, Biddle S, et al. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451–1462.","https://doi.org/10.1136/bjsports-2020-102955"),
 S("Robinson KR, Leighton P, Logan P, et al. Developing the principles of chair based exercise for older people: a modified Delphi study. BMC Geriatr. 2014;14:65.","https://doi.org/10.1186/1471-2318-14-65"),
 S("Anthony K, Robinson K, Logan P, et al. Chair-based exercises for frail older people: a systematic review. Biomed Res Int. 2013;2013:309506.","https://doi.org/10.1155/2013/309506"),
 S("Klempel N, Blackburn NE, McMullan IL, et al. The effect of chair-based exercise on physical function in older adults: a systematic review and meta-analysis. Int J Environ Res Public Health. 2021;18(4):1902.","https://doi.org/10.3390/ijerph18041902"),
 S("Gao Y, Zhang L, Wei Y, et al. The effect of chair-based exercise on physical functioning in postmenopausal women: a meta-analysis. BMC Geriatr. 2025;25(1):931.","https://doi.org/10.1186/s12877-025-06571-8"),
 S("Cordes T, Schoene D, Kemmler W, et al. Chair-based exercise interventions for nursing home residents: a systematic review. J Am Med Dir Assoc. 2021;22(4):733–740.","https://doi.org/10.1016/j.jamda.2020.09.042"),
 S("Stojanović MDM, Mikić MJ, Milošević Z, et al. Effects of chair-based, low-load elastic band resistance training on functional fitness and metabolic biomarkers in older women. J Sports Sci Med. 2021;20(1):133–141.","https://doi.org/10.52082/jssm.2021.133"),
 S("Park J, McCaffrey R, Newman D, et al. A pilot randomized controlled trial of the effects of chair yoga on pain and physical function among community-dwelling older adults with lower extremity osteoarthritis. J Am Geriatr Soc. 2017;65(3):592–597.","https://doi.org/10.1111/jgs.14717"),
]
slug='chair-exercise-for-women-over-60'; about='Chair-based (seated) exercise in older adults and postmenopausal women: a Delphi definition (Robinson 2014), systematic reviews and meta-analyses in frail adults aged 65+ (Anthony 2013), adults aged 50+ (Klempel 2021, 25 studies, 1,388 participants), postmenopausal women (Gao 2025, 10 RCTs, 509 women, mean ages 73 to 83) and nursing home residents (Cordes 2021), randomised trials of seated elastic band training in 168 older women (Stojanovic 2021) and chair yoga in older adults with lower-limb osteoarthritis (Park 2017), and the WHO 2020 guidelines for adults aged 65 and over'
see=['best-strength-exercises-for-over-60s','best-exercises-for-balance-and-fall-prevention','strength-training-for-women-over-50-and-60','aquatic-exercise-for-women-over-60']
UP0={'en': 'Updated 8 December 2026', 'ar': 'حدّث في 8 ديسمبر 2026', 'hi': 'अपडेट 8 दिसंबर 2026', 'es': 'Actualizado el 8 de diciembre de 2026', 'zh': '更新于2026年12月8日', 'ja': '2026年12月8日更新', 'gu': 'અપડેટ 8 ડિસેમ્બર 2026'}
UP={'en': 'Updated 10 December 2026', 'ar': 'حدّث في 10 ديسمبر 2026', 'hi': 'अपडेट 10 दिसंबर 2026', 'es': 'Actualizado el 10 de diciembre de 2026', 'zh': '更新于2026年12月10日', 'ja': '2026年12月10日更新', 'gu': 'અપડેટ 10 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-10","modified":"2026-12-10","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'][slug]=None
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

