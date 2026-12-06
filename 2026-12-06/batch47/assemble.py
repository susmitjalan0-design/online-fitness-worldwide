import json,re,os
R='/workspace/batch47/repo/tools/blog/data/'
T='/workspace/batch47/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
for l in langs: exec(open(T+l+'.py').read(),tr[l])
base=json.load(open(R+'posts/sarcopenia-in-women-and-resistance-training.json'))
S=lambda c,u:{"cite":c,"url":u}
SRC=[
 S("Bull FC, Al-Ansari SS, Biddle S, et al. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451–1462.","https://doi.org/10.1136/bjsports-2020-102955"),
 S("American College of Obstetricians and Gynecologists. Physical activity and exercise during pregnancy and the postpartum period: ACOG Committee Opinion No. 804. Obstet Gynecol. 2020;135(4):e178–e188. Reaffirmed 2023.","https://doi.org/10.1097/AOG.0000000000003772"),
 S("Prevett C, Gingerich J, Sivak A, et al. Resistance training in pregnancy: systematic review and meta-analysis of pregnancy, delivery, fetal and pelvic floor outcomes and call to action. Br J Sports Med. 2025;59(16):1173–1182.","https://doi.org/10.1136/bjsports-2024-109123"),
 S("Barakat R, Lucia A, Ruiz JR. Resistance exercise training during pregnancy and newborn's birth size: a randomised controlled trial. Int J Obes (Lond). 2009;33(9):1048–1057.","https://doi.org/10.1038/ijo.2009.150"),
 S("Prevett C, Kimber ML, Forner L, et al. Impact of heavy resistance training on pregnancy and postpartum health outcomes. Int Urogynecol J. 2023;34(2):405–411.","https://doi.org/10.1007/s00192-022-05393-1"),
 S("Prevett C, Davenport MH. High-load resistance training in the first trimester, a retrospective survey: implications for exercise professionals and obstetrical providers. Med Sci Sports Exerc. 2026;58(6):1236–1245.","https://doi.org/10.1249/MSS.0000000000003956"),
]
slug='strength-training-in-pregnancy'; about='Resistance training during pregnancy: ACOG Committee Opinion 804 (2020, reaffirmed 2023), WHO 2020 guidelines for pregnant and postpartum women, a 2025 meta-analysis of 50 studies (47,619 participants), a randomised trial of light resistance training in 160 sedentary pregnant women, and surveys of 679 and 359 people who lifted heavy loads while pregnant'
see=['best-strength-exercises-for-postpartum-recovery','best-strength-exercises-for-pcos','best-strength-exercises-for-menopause']
UP={'en': 'Updated 6 December 2026', 'ar': 'حدّث في 6 ديسمبر 2026', 'hi': 'अपडेट 6 दिसंबर 2026', 'es': 'Actualizado el 6 de diciembre de 2026', 'zh': '更新于2026年12月6日', 'ja': '2026年12月6日更新', 'gu': 'અપડેટ 6 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-06","modified":"2026-12-06","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'][slug]=None
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

