import re, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from header import build, head_tags
ROOT=os.path.join(os.path.dirname(__file__),'..')
TOK=re.compile(r'<(/?)(div|header)\b[^>]*>')
def span(s, start, tag):
    depth=0
    for m in TOK.finditer(s, start):
        if m.group(2)!=tag: continue
        depth += -1 if m.group(1) else 1
        if depth==0: return m.end()
    raise ValueError
done=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/ar/*.html')+glob.glob(ROOT+'/fr/*.html')):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<header\b[^>]*id="site-header"[^>]*>', s)
    if not m or 'data-eph' in m.group(0): continue
    lang='ar' if '/ar/' in f else 'fr' if '/fr/' in f else 'en'
    rel=os.path.basename(f)
    end=span(s,m.start(),'header')
    d=re.compile(r'\s*<div id="nav-drawer"[^>]*>').match(s,end)
    if d: end=span(s,d.end()-len(d.group(0).lstrip()) if False else s.index('<div id="nav-drawer"',end),'div')
    s=s[:m.start()]+build(lang,rel)+s[end:]
    if 'ep-header.css' not in s: s=s.replace('</head>',head_tags(lang)+'</head>',1)
    open(f,'w',encoding='utf-8').write(s); done+=1
print('updated',done)
