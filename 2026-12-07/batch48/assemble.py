import json,re,os
R='/workspace/batch48/repo/tools/blog/data/'
T='/workspace/batch48/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
for l in langs: exec(open(T+l+'.py').read(),tr[l])
base=json.load(open(R+'posts/sarcopenia-in-women-and-resistance-training.json'))
S=lambda c,u:{"cite":c,"url":u}
SRC=[
 S("McNulty KL, Elliott-Sale KJ, Dolan E, et al. The effects of menstrual cycle phase on exercise performance in eumenorrheic women: a systematic review and meta-analysis. Sports Med. 2020;50(10):1813–1827.","https://doi.org/10.1007/s40279-020-01319-3"),
 S("Blagrove RC, Bruinvels G, Pedlar CR. Variations in strength-related measures during the menstrual cycle in eumenorrheic women: a systematic review and meta-analysis. J Sci Med Sport. 2020;23(12):1220–1227.","https://doi.org/10.1016/j.jsams.2020.04.022"),
 S("Niering M, Wolf-Belala N, Seifert J, et al. The influence of menstrual cycle phases on maximal strength performance in healthy female adults: a systematic review with meta-analysis. Sports (Basel). 2024;12(1):31.","https://doi.org/10.3390/sports12010031"),
 S("Thompson B, Almarjawi A, Sculley D, Janse de Jonge X. The effect of the menstrual cycle and oral contraceptives on acute responses and chronic adaptations to resistance training: a systematic review of the literature. Sports Med. 2020;50(1):171–185.","https://doi.org/10.1007/s40279-019-01219-1"),
 S("Meignié A, Duclos M, Carling C, et al. The effects of menstrual cycle phase on elite athlete performance: a critical and systematic review. Front Physiol. 2021;12:654585.","https://doi.org/10.3389/fphys.2021.654585"),
 S("Colenso-Semple LM, D'Souza AC, Elliott-Sale KJ, Phillips SM. Current evidence shows no influence of women's menstrual cycle phase on acute strength performance or adaptations to resistance exercise training. Front Sports Act Living. 2023;5:1054542.","https://doi.org/10.3389/fspor.2023.1054542"),
 S("Harlow SD, Gass M, Hall JE, et al. Executive summary of the Stages of Reproductive Aging Workshop + 10: addressing the unfinished agenda of staging reproductive aging. Menopause. 2012;19(4):387–395.","https://doi.org/10.1097/gme.0b013e31824d8f40"),
]
slug='menstrual-cycle-phase-and-training'; about='Menstrual cycle phase and exercise performance and resistance training: six systematic reviews and meta-analyses (McNulty 2020, 78 studies, 1,193 women aged 18 to 40; Blagrove 2020; Niering 2024; Thompson 2020; Meignie 2021; Colenso-Semple 2023 umbrella review), all in premenopausal women with regular cycles, and STRAW+10 (2012) criteria for cycle changes in the menopausal transition'
see=['best-strength-exercises-for-menopause','strength-training-for-women-over-50-and-60','best-strength-exercises-for-pcos']
UP={'en': 'Updated 7 December 2026', 'ar': 'حدّث في 7 ديسمبر 2026', 'hi': 'अपडेट 7 दिसंबर 2026', 'es': 'Actualizado el 7 de diciembre de 2026', 'zh': '更新于2026年12月7日', 'ja': '2026年12月7日更新', 'gu': 'અપડેટ 7 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-07","modified":"2026-12-07","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'][slug]=None
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

