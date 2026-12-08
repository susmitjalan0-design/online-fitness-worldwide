import json,re,os
R='/workspace/batch49/repo/tools/blog/data/'
T='/workspace/batch49/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
for l in langs: exec(open(T+l+'.py').read(),tr[l])
base=json.load(open(R+'posts/sarcopenia-in-women-and-resistance-training.json'))
S=lambda c,u:{"cite":c,"url":u}
SRC=[
 S("Tschentscher M, Niederseer D, Niebauer J. Health benefits of Nordic walking: a systematic review. Am J Prev Med. 2013;44(1):76–84.","https://doi.org/10.1016/j.amepre.2012.09.043"),
 S("Bullo V, Gobbo S, Vendramin B, et al. Nordic walking can be incorporated in the exercise prescription to increase aerobic capacity, strength, and quality of life for elderly: a systematic review and meta-analysis. Rejuvenation Res. 2018;21(2):141–161.","https://doi.org/10.1089/rej.2017.1921"),
 S("Liu J, Kim JH. The effects of Nordic walking on the cardiovascular risk factors in older adults: a systematic review and meta-analysis. Arch Gerontol Geriatr. 2025;129:105663.","https://doi.org/10.1016/j.archger.2024.105663"),
 S("Rodrigues IB, Ponzano M, Butt DA, et al. The effects of walking or Nordic walking in adults 50 years and older at elevated risk of fractures: a systematic review and meta-analysis. J Aging Phys Act. 2021;29(5):886–899.","https://doi.org/10.1123/japa.2020-0262"),
 S("Witkowska A, Grabara M, Kopeć D, et al. The effects of Nordic walking compared to conventional walking on aerobic capacity and lipid profile in women over 55 years of age. J Phys Act Health. 2021;18(6):669–676.","https://doi.org/10.1123/jpah.2020-0182"),
 S("Takeshima N, Islam MM, Rogers ME, et al. Effects of Nordic walking compared to conventional walking and band-based resistance exercise on fitness in older adults. J Sports Sci Med. 2013;12(3):422–430.","https://pubmed.ncbi.nlm.nih.gov/24149147/"),
 S("Bieler T, Siersma V, Magnusson SP, et al. In hip osteoarthritis, Nordic Walking is superior to strength training and home-based exercise for improving function. Scand J Med Sci Sports. 2017;27(8):873–886.","https://doi.org/10.1111/sms.12694"),
 S("Church TS, Earnest CP, Morss GM. Field testing of physiological responses associated with Nordic Walking. Res Q Exerc Sport. 2002;73(3):296–300.","https://doi.org/10.1080/02701367.2002.10609023"),
]
slug='nordic-walking-for-women-over-50'; about='Nordic walking (walking with poles) in older adults: systematic reviews and meta-analyses (Tschentscher 2013; Bullo 2018, aged 60 to 92; Liu and Kim 2025, 22 trials, mean age 62.21; Rodrigues 2021, adults 50+ with low bone density), randomised trials (Witkowska 2021, 74 women over 55; Takeshima 2013; Bieler 2017, hip osteoarthritis aged 60+) and an energy-cost field study in younger adults (Church 2002)'
see=['strength-training-for-walkers-and-hikers-over-50','best-strength-exercises-for-knee-and-hip-osteoarthritis','strength-training-for-women-over-50-and-60']
UP={'en': 'Updated 8 December 2026', 'ar': 'حدّث في 8 ديسمبر 2026', 'hi': 'अपडेट 8 दिसंबर 2026', 'es': 'Actualizado el 8 de diciembre de 2026', 'zh': '更新于2026年12月8日', 'ja': '2026年12月8日更新', 'gu': 'અપડેટ 8 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-08","modified":"2026-12-08","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'][slug]=None
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

