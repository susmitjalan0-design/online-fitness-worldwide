import sys,urllib.request,urllib.parse,json,re,xml.etree.ElementTree as ET,time
B='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(u,timeout=30).read()
        except Exception as e: time.sleep(2)
    raise
def search(q,n=5):
    r=json.loads(get(B+'esearch.fcgi?db=pubmed&retmode=json&retmax=%d&term='%n+urllib.parse.quote(q)))
    return r['esearchresult']['idlist']
def fetch(ids,full=True):
    x=ET.fromstring(get(B+'efetch.fcgi?db=pubmed&retmode=xml&id='+','.join(ids)))
    for a in x.findall('.//PubmedArticle'):
        m=a.find('MedlineCitation'); art=m.find('Article')
        pmid=m.findtext('PMID'); t=''.join(art.find('ArticleTitle').itertext())
        au=[ (x.findtext('LastName') or '')+' '+(x.findtext('Initials') or '') for x in art.findall('AuthorList/Author')]
        j=art.findtext('Journal/ISOAbbreviation'); ji=art.find('Journal/JournalIssue')
        y=ji.findtext('PubDate/Year') or ji.findtext('PubDate/MedlineDate'); v=ji.findtext('Volume'); iss=ji.findtext('Issue'); pg=art.findtext('Pagination/MedlinePgn')
        doi=[e.text for e in a.findall('.//ArticleIdList/ArticleId') if e.get('IdType')=='doi']
        print(f'PMID {pmid} | {", ".join(au[:3])}{" et al" if len(au)>3 else ""}. {t} {j}. {y};{v}({iss}):{pg}. doi:{doi[0] if doi else None}')
        if full:
            ab=' '.join(((e.get('Label')+': ') if e.get('Label') else '')+''.join(e.itertext()) for e in art.findall('Abstract/AbstractText'))
            print('  ABSTRACT:',ab); print()
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='s':
        for q in sys.argv[2:]:
            ids=search(q); print('##',q); 
            if ids: fetch(ids,full=False)
    else: fetch(sys.argv[2:])
