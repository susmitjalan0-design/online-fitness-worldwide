import json,re,os
R='/workspace/batch52/repo/tools/blog/data/'
T='/workspace/batch52/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
for l in langs: exec(open(T+l+'.py').read(),tr[l])
base=json.load(open(R+'posts/chair-exercise-for-women-over-60.json'))
S=lambda c,u:{"cite":c,"url":u}
for l in langs: tr[l]['AUTHOR']=base['copy'][l]['authorLine']; tr[l]['P']['credentialsNote']=base['copy'][l]['credentialsNote']
SRC=[
 S("Bull FC, Al-Ansari SS, Biddle S, et al. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451–1462.","https://doi.org/10.1136/bjsports-2020-102955"),
 S("Webber SC, Anderson S, Biccum L, et al. Physical activity intensity of singles and doubles pickleball in older adults. J Aging Phys Act. 2023;31(3):365–370.","https://doi.org/10.1123/japa.2022-0194"),
 S("Sheikhbahaie S, Sahebozamani M, Bahiraei S, et al. The effect of 8 weeks of pickleball program on balance, spatiotemporal gait parameters, and psychosocial factors in older adult women: a single-blinded randomized controlled trial. J Aging Phys Act. 2026;34(4):452–462.","https://doi.org/10.1123/japa.2025-0100"),
 S("Zeng Z, Zheng X, Sit CH, et al. Effects of pickleball on pre-frailty, physical fitness, 24-hour movement behaviors, and quality of life in older adults: a randomized controlled trial. Int J Nurs Stud. 2026;180:105549.","https://doi.org/10.1016/j.ijnurstu.2026.105549"),
 S("Ghattas YS, Zeblisky P, Cassinat J, et al. Pickleball-related fractures in the United States from 2002 to 2022: an analysis using the NEISS database. Orthop J Sports Med. 2024;12(6):23259671241255674.","https://doi.org/10.1177/23259671241255674"),
 S("Lee PM, Nishi R, Obana KK, et al. Pickleball-related geriatric fractures and pediatric equipment-related injuries are increasing in emergency departments across the United States. Arthrosc Sports Med Rehabil. 2025;7(5):101228.","https://doi.org/10.1016/j.asmr.2025.101228"),
 S("Sherrington C, Fairhall NJ, Wallbank GK, et al. Exercise for preventing falls in older people living in the community. Cochrane Database Syst Rev. 2019;1(1):CD012424.","https://doi.org/10.1002/14651858.CD012424.pub2"),
 S("Watson SL, Weeks BK, Weis LJ, et al. High-intensity resistance and impact training improves bone mineral density and physical function in postmenopausal women with osteopenia and osteoporosis: the LIFTMOR randomized controlled trial. J Bone Miner Res. 2018;33(2):211–220.","https://doi.org/10.1002/jbmr.3284"),
]
slug='strength-training-for-pickleball-players-over-50'; about='Pickleball and strength training in adults over 50 and 60: heart rate and activity intensity in 53 recreational players with a mean age of 62 (Webber 2023), randomised trials of 8-week pickleball programmes in 36 women aged 60 to 75 (Sheikhbahaie 2026) and 72 pre-frail older adults (Zeng 2026), US NEISS emergency department data on pickleball fractures (Ghattas 2024, 87% over 60, 69% women) and injuries by age group (Lee 2025), the Cochrane review of exercise for preventing falls in 23,407 community-dwelling adults aged 60+ (Sherrington 2019, 77% women), the LIFTMOR trial of high-intensity resistance and impact training in 101 postmenopausal women with low bone mass (Watson 2018), and the WHO 2020 guidelines'
see=['best-exercises-for-balance-and-fall-prevention','best-strength-exercises-for-bone-density','strength-training-for-women-over-50-and-60','strength-training-for-walkers-and-hikers-over-50']
UP0={'en': 'Updated 8 December 2026', 'ar': 'حدّث في 8 ديسمبر 2026', 'hi': 'अपडेट 8 दिसंबर 2026', 'es': 'Actualizado el 8 de diciembre de 2026', 'zh': '更新于2026年12月8日', 'ja': '2026年12月8日更新', 'gu': 'અપડેટ 8 ડિસેમ્બર 2026'}
UP={'en': 'Updated 11 December 2026', 'ar': 'حدّث في 11 ديسمبر 2026', 'hi': 'अपडेट 11 दिसंबर 2026', 'es': 'Actualizado el 11 de diciembre de 2026', 'zh': '更新于2026年12月11日', 'ja': '2026年12月11日更新', 'gu': 'અપડેટ 11 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-11","modified":"2026-12-11","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'].setdefault(slug,None)
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

