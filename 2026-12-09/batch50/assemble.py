import json,re,os
R='/workspace/batch50/repo/tools/blog/data/'
T='/workspace/batch50/tr/'
langs=['en','ar','hi','es','zh','ja','gu']
tr={l:{} for l in langs}
for l in langs: exec(open(T+l+'.py').read(),tr[l])
base=json.load(open(R+'posts/sarcopenia-in-women-and-resistance-training.json'))
S=lambda c,u:{"cite":c,"url":u}
OLD={l:{} for l in langs}
for l in langs: exec(open('/workspace/batch49/tr/'+l+'.py').read(),OLD[l])
for l in langs: tr[l]['AUTHOR']=OLD[l]['AUTHOR']; tr[l]['P']['credentialsNote']=OLD[l]['P']['credentialsNote']
SRC=[
 S("Bartels EM, Juhl CB, Christensen R, et al. Aquatic exercise for the treatment of knee and hip osteoarthritis. Cochrane Database Syst Rev. 2016;3:CD005523.","https://doi.org/10.1002/14651858.CD005523.pub3"),
 S("Kim Y, Vakula MN, Waller B, Bressel E. A systematic review and meta-analysis comparing the effect of aquatic and land exercise on dynamic balance in older adults. BMC Geriatr. 2020;20(1):302.","https://doi.org/10.1186/s12877-020-01702-9"),
 S("Simas V, Hing W, Pope R, Climstein M. Effects of water-based exercise on bone health of middle-aged and older adults: a systematic review and meta-analysis. Open Access J Sports Med. 2017;8:39–60.","https://doi.org/10.2147/OAJSM.S129182"),
 S("Moreira LDF, Fronza FCAO, dos Santos RN, et al. High-intensity aquatic exercises (HydrOS) improve physical function and reduce falls among postmenopausal women. Menopause. 2013;20(10):1012–1019.","https://doi.org/10.1097/GME.0b013e3182850138"),
 S("Murtezani A, Nevzati A, Ibraimi Z, et al. The effect of land versus aquatic exercise program on bone mineral density and physical function in postmenopausal women with osteoporosis: a randomized controlled trial. Ortop Traumatol Rehabil. 2014;16(3):319–325.","https://doi.org/10.5604/15093492.1112533"),
 S("Reichert T, Costa RR, Barroso BM, et al. Aquatic training in upright position as an alternative to improve blood pressure in adults and elderly: a systematic review and meta-analysis. Sports Med. 2018;48(7):1727–1737.","https://doi.org/10.1007/s40279-018-0918-0"),
 S("Binkley HM, Rudd LE. Head-out aquatic exercise for generally healthy postmenopausal women: a systematic review. J Phys Act Health. 2019;16(1):76–97.","https://doi.org/10.1123/jpah.2017-0598"),
 S("Andrade LS, Botton CE, Carvalho MTX, et al. Effects of water-based aerobic exercises on physical fitness in older adults: a systematic review with meta-analysis of randomized and nonrandomized trials. J Aging Phys Act. 2026;34(6):740–759.","https://doi.org/10.1123/japa.2024-0182"),
]
slug='aquatic-exercise-for-women-over-60'; about='Aquatic (pool) exercise in older adults and postmenopausal women: a Cochrane review in knee and hip osteoarthritis (Bartels 2016, 13 trials, 75% female, mean age 68), meta-analyses on balance (Kim 2020, aged 65+), bone (Simas 2017, postmenopausal women), blood pressure (Reichert 2018) and fitness (Andrade 2026), a systematic review in postmenopausal women aged 50 to 70 (Binkley and Rudd 2019) and randomised trials in postmenopausal women (Moreira 2013, 108 women, mean age 58.8; Murtezani 2014, 58 women aged 50 to 70 with osteoporosis)'
see=['best-strength-exercises-for-knee-and-hip-osteoarthritis','best-exercises-for-balance-and-fall-prevention','best-strength-exercises-for-bone-density','strength-training-for-women-over-50-and-60']
UP0={'en': 'Updated 8 December 2026', 'ar': 'حدّث في 8 ديسمبر 2026', 'hi': 'अपडेट 8 दिसंबर 2026', 'es': 'Actualizado el 8 de diciembre de 2026', 'zh': '更新于2026年12月8日', 'ja': '2026年12月8日更新', 'gu': 'અપડેટ 8 ડિસેમ્બર 2026'}
UP={'en': 'Updated 9 December 2026', 'ar': 'حدّث في 9 ديسمبر 2026', 'hi': 'अपडेट 9 दिसंबर 2026', 'es': 'Actualizado el 9 de diciembre de 2026', 'zh': '更新于2026年12月9日', 'ja': '2026年12月9日更新', 'gu': 'અપડેટ 9 ડિસેમ્બર 2026'}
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
post={"slug":slug,"published":"2026-12-09","modified":"2026-12-09","about":about,"sources":SRC,"seeAlso":see,"ctaMid":True,"copy":copy,"format":"evidence"}
with open(R+'posts/'+slug+'.json','w') as f: json.dump(post,f,ensure_ascii=False,indent=1); f.write('\n')
if slug not in order: order.insert(0,slug)
eb['posts'][slug]=None
with open(R+'order.json','w') as f: json.dump(order,f,indent=1); f.write('\n')
with open(R+'ebooks.json','w') as f: json.dump(eb,f,ensure_ascii=False,indent=1); f.write('\n')
print('wrote',slug)

