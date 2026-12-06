# Counts words, minutes, drawings, Liar and Little Monster mentions and kinds of lust per chapter, in reading order.
# Feeds editorial/BOOK-MAP.md. Usage: python3 tools/book_map.py [out.json]
import re,json,sys
y=open('_bookdown.yml').read().split('latex:')[1].split('epub')[0]
files=['chapters/00-introduction.md']+[f for f in re.findall(r'"(.*?)"',y) if f!='index.Rmd']
lust={'porn':r'\bporn','apps/dating':r'\b(app|apps|dating|swipe|swiping|match|matches|tinder)\b','texting':r'\btext(ing|s|ed)?\b','second look':r'second look|\bstare|\bglance','scrolling':r'scroll','fantasy':r'fantas','hookups/chase':r'hook ?up|\bchase','paying':r'paying for sex|paid for sex|escort|massage parlor','masturbation':r'masturbat|\bhand\b|jerk'}
rows=[];n=0;part=''
for f in files:
    raw=open(f).read(); t=re.sub(r'<!--.*?-->','',raw,flags=re.S)
    heads=re.findall(r'^# (.+?)\s*(\{.*\})?$',t,re.M)
    title=None
    for h,a in heads:
        if h.startswith('(PART'): part=h.split(') ',1)[1]
        else: title=h
    imgs=len(re.findall(r'!\[',t))
    body=re.sub(r'!\[.*?\]\(.*?\)(\{.*?\})?','',t); body=re.sub(r'^#.*$','',body,flags=re.M)
    w=len(re.findall(r"\S+",body))
    paras=[p.strip() for p in body.split('\n\n') if p.strip() and not p.strip().startswith(('```','<'))]
    first=paras[0][:160] if paras else ''; last=paras[-1][-200:] if paras else ''
    numbered = title and not re.search(r'\{-|unnumbered', dict(heads).get(title) or '')
    if numbered: n+=1
    lo=body.lower()
    lr={k:len(re.findall(v,lo)) for k,v in lust.items()}
    rows.append(dict(file=f,part=part,num=n if numbered else '',title=title,words=w,min=round(w/150,1),drawings=imgs,
      sections=len(re.findall(r'^## ',t,re.M)),liar=lo.count('liar'),lm=lo.count('little monster')+lo.count('pest'),
      lust=[k for k,v in lr.items() if v],first=first,last=last))
json.dump(rows,open(sys.argv[1] if len(sys.argv)>1 else '/tmp/book-map.json','w'),indent=1)
for r in rows: print(r['num'] or '-',r['title'],r['words'],r['drawings'],r['liar'],r['lm'],len(r['lust']),sep=' | ')
print(sum(r['words'] for r in rows))
