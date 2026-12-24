"""Builds the website into _site: python3 tools/site.py
Everything comes from the repository: the version, the gallery and site/. Nothing is installed."""
import html,json,os,re,shutil,struct
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VERSION=open('VERSION').read().strip(); GITHUB='https://github.com/GENERAL868/Moonspire'
D=json.load(open('docs/gallery/designs.json')); T=json.load(open('site/text.json')); E=html.escape
readme=open('README.md').read(); DOWNLOAD=re.search(r'https://\S+?/releases/download/v%s/[\w.-]+\.apk'%re.escape(VERSION),readme).group()
NIGHTS=[('#0d131c','#34424f','#f2b65c'),('#16070c','#64202c','#f3a878'),('#07120e','#285044','#d3de84'),('#110b1d','#4b3866','#e9b4c4')]   # as in core/Art.java
def size(p):
    b=open(p,'rb').read(64); k=b[12:16]
    if k==b'VP8X': return 1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')
    if k==b'VP8 ': w,h=struct.unpack('<HH',b[26:30]); return w&0x3fff,h&0x3fff
    v=int.from_bytes(b[21:25],'little'); return 1+(v&0x3fff),1+(v>>14&0x3fff)
shutil.rmtree('_site',ignore_errors=True); shutil.copytree('site','_site',ignore=shutil.ignore_patterns('page.html','text.json')); shutil.copytree('docs/gallery','_site/gallery',ignore=shutil.ignore_patterns('*.json'))
for a in('assets/icon.png','assets/social-preview.png','docs/screenshots/demo.webp','docs/screenshots/still.webp'): shutil.copy(a,'_site/img/')
page=open('site/page.html').read()
for lang,t in T.items():
    ar=lang=='ar'; root='../' if ar else ''; name=(lambda d:d['ar']) if ar else (lambda d:d['en']); says=(lambda d:d.get('says_ar','')) if ar else (lambda d:d.get('says',''))
    def frame(i,d):
        w,h=size('docs/gallery/%s.webp'%d['key']); return f'<li data-room="{d["room"]}" data-says="{E(says(d))}"><button><img src="{root}gallery/{d["key"]}.webp" width="{w}" height="{h}" alt="{E(name(d))}"{" loading=lazy" if i>2 else ""}>{E(name(d))}</button></li>'
    have=[r for r in t['rooms'] if any(d['room']==r for d in D)]
    v=dict(t['words'],lang=lang,dir='rtl' if ar else 'ltr',root=root,path='ar/' if ar else '',other='../' if ar else 'ar/',otherlang='en' if ar else 'ar',othername='English' if ar else 'العربية',github=GITHUB,download=DOWNLOAD,changelog='CHANGELOG.ar.md' if ar else 'CHANGELOG.md',
        panes=''.join(f'<button role="radio" aria-label="{E(n)}" title="{E(n)}" style="--a:{c[0]};--b:{c[1]};--c:{c[2]}"></button>' for n,c in zip(t['nights'],NIGHTS)),
        rooms=f'<button value="" aria-pressed="true">{E(t["all"])}</button>'+''.join(f'<button value="{r}" aria-pressed="false">{E(t["rooms"][r])}</button>' for r in have),
        frames=''.join(frame(i,d) for i,d in enumerate(D)),steps=''.join('<li>%s</li>'%s for s in t['steps']))
    out=re.sub(r'\{(\w+)\}',lambda m:v[m[1]],page); p='_site/'+v['path']; os.makedirs(p,exist_ok=True); open(p+'index.html','w').write(out)
print('_site, version',VERSION,'with',len(D),'designs')
