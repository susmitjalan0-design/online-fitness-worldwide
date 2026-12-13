import json,re,os
R='/workspace/batch54/repo/tools/blog/data/'
T='/workspace/batch54/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
import sys
for l in langs: exec(open(T+(l if os.path.exists(T+l+'.py') else 'en')+'.py').read(),tr[l])
base=json.load(open(R+'posts/starting-strength-training-at-60-or-later.json'))
S=lambda c,u:{"cite":c,"url":u}
for l in langs: tr[l]['AUTHOR']=base['copy'][l]['authorLine']; tr[l]['P']['credentialsNote']=base['copy'][l]['credentialsNote']
SRC=[
 S("Bull FC, Al-Ansari SS, Biddle S, et al. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451–1462.","https://doi.org/10.1136/bjsports-2020-102955"),
 S("Picorelli AM, Pereira LS, Pereira DS, Felício D, Sherrington C. Adherence to exercise programs for older people is influenced by program characteristics and personal factors: a systematic review. J Physiother. 2014;60(3):151–156.","https://doi.org/10.1016/j.jphys.2014.06.012"),
 S("Nyman SR, Victor CR. Older people's participation in and engagement with falls prevention interventions in community settings: an augment to the Cochrane systematic review. Age Ageing. 2012;41(1):16–23.","https://doi.org/10.1093/ageing/afr103"),
 S("Simek EM, McPhate L, Haines TP. Adherence to and efficacy of home exercise programs to prevent falls: a systematic review and meta-analysis of the impact of exercise program characteristics. Prev Med. 2012;55(4):262–275.","https://doi.org/10.1016/j.ypmed.2012.07.007"),
 S("McPhate L, Simek EM, Haines TP. Program-related factors are associated with adherence to group exercise interventions for the prevention of falls: a systematic review. J Physiother. 2013;59(2):81–92.","https://doi.org/10.1016/S1836-9553(13)70160-7"),
 S("Hawley-Hague H, Horne M, Campbell M, Demack S, Skelton DA, Todd C. Multiple levels of influence on older adults' attendance and adherence to community exercise classes. Gerontologist. 2014;54(4):599–610.","https://doi.org/10.1093/geront/gnt075"),
 S("Room J, Hannink E, Dawes H, Barker K. What interventions are used to improve exercise adherence in older people and what behavioural techniques are they based on? A systematic review. BMJ Open. 2017;7(12):e019221.","https://doi.org/10.1136/bmjopen-2017-019221"),
 S("Collado-Mateo D, Lavín-Pérez AM, Peñacoba C, et al. Key factors associated with adherence to physical exercise in patients with chronic diseases and older adults: an umbrella review. Int J Environ Res Public Health. 2021;18(4):2023.","https://doi.org/10.3390/ijerph18042023"),
]
slug='sticking-with-exercise-after-50'; about='Sticking with exercise after 50 (adherence to exercise programmes in older adults): a systematic review of completion and attendance rates (Picorelli 2014), participation in 99 community falls-prevention trials in adults aged 60+ (Nyman and Victor 2012), adherence to home (Simek 2012; 23 trials) and group (McPhate 2013; 18 trials) falls-prevention exercise, a study of 193 people aged 60 to 100 (90.7% women) in community exercise classes in England (Hawley-Hague 2014), a review of interventions to improve adherence (Room 2017), an umbrella review of 55 reviews of adherence factors (Collado-Mateo 2021) and the WHO 2020 guidelines'
see=['group-vs-individual-exercise','best-exercises-for-balance-and-fall-prevention','starting-strength-training-at-60-or-later','strength-training-for-women-over-50-and-60']
UP={'en': 'Updated 13 December 2026', 'ar': 'حدّث في 13 ديسمبر 2026', 'hi': 'अपडेट 13 दिसंबर 2026', 'es': 'Actualizado el 13 de diciembre de 2026', 'zh': '更新于2026年12月13日', 'ja': '2026年12月13日更新', 'gu': 'અપડેટ 13 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-13","modified":"2026-12-13","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'].setdefault(slug,None)
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

