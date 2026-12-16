# python3 tools/update_home.py
# Rebuilds the homepage "New Temples" rows from tools/new_temples.json and sets the temple count.
# Every 50 new temples make one book and one row: temples 1-50 = Book 3, 51-100 = Book 4, ...
# The newest book's row is on top; inside each row the newest temple is first.
import json,html,os,re,glob
from urllib.parse import quote
T=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.dirname(T[:-1])+'/'
PER_BOOK=50; FIRST_BOOK=3
KM='០១២៣៤៥៦៧៨៩'
def kmn(n): return ''.join(KM[int(c)] for c in str(n))
d=json.load(open(T+'new_temples.json'))
# Temple groups (tools/groups.json, built by tools/make_groups.py): the members of a group show as ONE card,
# placed where the group's newest member would be. The book counts still count every temple.
GROUPS=json.load(open(T+'groups.json')) if os.path.exists(T+'groups.json') else {}
def href(e): return f'/group-{e["gslug"]}.html' if e.get('gslug') else f'/temple-{e["slug"]}.html'
def badge(e): return (f'<span style="position:absolute;left:10px;top:10px;z-index:2;background:#221F1C;color:#fff;font-size:13px;font-weight:700;padding:5px 10px;border-radius:999px">'
                      f'{e["gn"]} {e.get("gu",("temples",""))[0]} · {e.get("gu",("","ប្រាសាទ"))[1]} {kmn(e["gn"])}</span>') if e.get('gslug') else ''
def collapse(lst):
    seen=set(); out=[]
    for e in lst:
        g=e.get('group')
        if g and g in GROUPS:
            if g in seen: continue
            seen.add(g); G=GROUPS[g]
            out.append({'gslug':g,'gu':(G.get('unit_en','temples'),G.get('unit_km','ប្រាសាទ')),'gn':len([x for x in d if x.get('group')==g]),'slug':g,'name':G['name'],'km':G['km'],'sub':G['sub'],'h':G['h'],'i':[G['cover']]})
        else: out.append(e)
    return out
def im(f,w): return 'https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev/'+f,safe='')+'&w=%d&q=75&output=jpg'%w
def imc(f,w,h): return 'https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev/'+f,safe='')+f'&w={w}&h={h}&fit=cover&a=centre&q=85&output=jpg'
def srcset(f,r,ws): return ', '.join(f'{imc(f,w,round(w*r))} {w}w' for w in ws)
# Sharp card photos: each card asks for a photo already cut to the card shape (square / 4:3),
# in 3 sizes, so phones and Retina screens get enough pixels and nothing is stretched.
def loc(e):
    return e['sub'].split(' · ')[-1]
PIN='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
def card(e): return f'<a class="alrow-c" href="{href(e)}"><span class="alrow-i"><img loading="lazy" decoding="async" src="{imc(e["i"][0],800,600)}" srcset="{srcset(e["i"][0],0.75,(480,800,1100))}" sizes="(max-width:860px) 78vw, 300px" alt="{html.escape(e["name"])}">{badge(e)}</span><b>{html.escape(e["name"])}</b><i>{html.escape(e["km"])}</i><span class="alrow-p">{PIN}{html.escape(loc(e))}</span></a>'
TITLES=['Explore our temple collection · ស្វែងរកបណ្តុំប្រាសាទរបស់យើង','My favorite temple collection · បណ្តុំប្រាសាទដែលខ្ញុំចូលចិត្ត']
STYLE='''<style>
.alrow-c b{margin-top:14px;font-weight:700;letter-spacing:-.01em;white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.alrow-i{border-radius:14px}
.alrow-p{display:inline-flex;align-items:center;gap:6px;margin-top:12px;padding:6px 12px;border:1.5px solid #7A5A1E;border-radius:8px;color:#5b4314;font-size:14px;font-weight:600;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.alrow-p svg{flex:0 0 auto}
</style>
'''
# Books 3 and 4 hold 50 temples each. Book 5 is the last book and has no limit (owner decided 2026-12-05):
# every new temple from no. 101 on goes into Book 5.
LAST_BOOK_START=2*PER_BOOK
books=[d[i:i+PER_BOOK] for i in range(0,min(len(d),LAST_BOOK_START),PER_BOOK)]+([d[LAST_BOOK_START:]] if len(d)>LAST_BOOK_START else [])
COLL=['collection-explore.html','collection-favorite.html']
def collpage(k):  # newest book first: 0 = explore, 1 = favorite, 2+ = more
    j=len(books)-1-k
    return COLL[j] if j<len(COLL) else f'collection-book{FIRST_BOOK+k}.html'
def blurb(e):
    t=re.sub(r'<[^>]+>',' ',e['h'].split('<hr')[0]); t=re.sub(r'\s+',' ',t).strip()
    t=t[len(e['name']):].strip() if t.startswith(e['name']) else t
    t=re.sub(r'^\([^)]*\)\s*','',t)  # drop a "(Other name)" left over from the heading
    m=re.match(r'(.{40,170}?[.!?])\s',t+' '); t=m.group(1) if m else t[:150].rsplit(' ',1)[0]+'…'
    return t
def fcard(e): return (f'<a class="alfx-c" href="{href(e)}"><span class="alfx-i"><img loading="lazy" decoding="async" src="{imc(e["i"][0],800,800)}" srcset="{srcset(e["i"][0],1,(480,800,1100))}" sizes="(max-width:860px) 78vw, 320px" alt="{html.escape(e["name"])}">{badge(e)}</span>'
    f'<b>{html.escape(e["name"])}</b><i>{html.escape(e["km"])}</i><span class="alrow-p">{PIN}{html.escape(loc(e))}</span><p>{html.escape(blurb(e))}</p></a>')
# Featured temples (owner asked 2026-12-10): shown first in "Explore our Temple Collection" and on its collection page.
# They are older temple pages, not in new_temples.json, so the book counts don't change; the "See all" number includes them.
FEATURED=[
 {'slug':'bakong-temple','i':'sf-bakong-1.jpg','name':'Bakong Temple','km':'ប្រាសាទបាគង','loc':'Roluos, Siem Reap',
  'p':'Built by King Indravarman I and dedicated to Shiva in 881 CE, a five-level sandstone temple-mountain at Roluos, the ancient Hariharalaya.'},
 {'slug':'banteay-srei','i':'sf-banteaysrei-1.jpg','name':'Banteay Srei','km':'ប្រាសាទបន្ទាយស្រី','loc':'Siem Reap',
  'p':'Founded in 967 CE and dedicated to Shiva, built by the Brahmin advisor Yajnavaraha and his brother Vishnukumara in pink sandstone.'}]
def ffcard(e): return (f'<a class="alfx-c" href="/temple-{e["slug"]}.html"><span class="alfx-i"><img loading="lazy" decoding="async" src="{imc(e["i"],800,800)}" srcset="{srcset(e["i"],1,(480,800,1100))}" sizes="(max-width:860px) 78vw, 320px" alt="{html.escape(e["name"])}"></span>'
    f'<b>{html.escape(e["name"])}</b><i>{html.escape(e["km"])}</i><span class="alrow-p">{PIN}{html.escape(e["loc"])}</span><p>{html.escape(e["p"])}</p></a>')
FSTYLE='''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Pacifico&display=swap" rel="stylesheet">
<style>
.alfx{max-width:1280px;margin:0 auto;padding:56px 24px 40px;display:grid;grid-template-columns:minmax(260px,.9fr) 2.1fr;gap:40px;align-items:start}
.alfx-l .eb{font-size:14px;font-weight:800;letter-spacing:.18em;color:#3f7a3a;text-transform:uppercase;margin:6px 0 10px}
.alfx-l h2{margin:0;line-height:1.02}
.alfx-l h2 .t1{display:block;font-size:clamp(40px,4.6vw,64px);font-weight:900;color:#1d1b19;letter-spacing:-.02em}
.alfx-l h2 .t2{display:block;font-family:Pacifico,'Brush Script MT',cursive;font-weight:400;font-size:clamp(36px,4.2vw,58px);color:#c8452c;margin-top:4px}
.alfx-l .kmt{font-family:'Noto Serif Khmer','Khmer OS',serif;color:#7A5A1E;font-size:18px;margin:12px 0 0}
.alfx-l .ds{font-size:18px;line-height:1.65;color:#3a3633;margin:18px 0 24px}
.alfx-btn{display:inline-block;background:#24485c;color:#fff;font-weight:800;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;padding:16px 30px;border-radius:4px}
.alfx-btn:hover{background:#1a3747}
.alfx-r{position:relative;min-width:0}
.alfx-s{display:flex;gap:28px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:6px 4px 10px}
.alfx-s::-webkit-scrollbar{display:none}
.alfx-c{flex:0 0 min(320px,78vw);scroll-snap-align:start;text-decoration:none;color:#221F1C}
.alfx-i{display:block;aspect-ratio:1/1;overflow:hidden;background:#e8e0d2;position:relative}
.alfx-i img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .4s}
.alfx-c:hover .alfx-i img{transform:scale(1.04)}
.alfx-c b{display:block;font-size:26px;font-weight:900;line-height:1.15;margin-top:18px;letter-spacing:-.01em}
.alfx-c:hover b{color:#c8452c;text-decoration:underline}
.alfx-c i{display:block;font-style:normal;font-family:'Noto Serif Khmer','Khmer OS',serif;color:#7A5A1E;font-size:15px;margin-top:4px}
.alfx-c p{font-size:16px;line-height:1.6;color:#3a3633;margin:12px 0 0}
.alfx-a{position:absolute;left:-26px;top:40px;display:flex;flex-direction:column;gap:6px;z-index:3}
.alfx-a button{width:52px;height:52px;border:0;background:#b9d7e6;color:#24485c;font-size:22px;cursor:pointer;border-radius:2px}
.alfx-a button:disabled{opacity:.45;cursor:default}
@media(max-width:860px){.alfx{grid-template-columns:1fr;gap:24px;padding-top:36px}.alfx-a{display:none}.alfx-c:first-child .alfx-i{transform:none;margin:0}}
</style>
'''
rows=STYLE+FSTYLE
for k in range(len(books)-1,-1,-1):
    b=books[k]; no=FIRST_BOOK+k; n=len(b)
    sid='new-temples' if k==len(books)-1 else f'new-temples-book{no}'
    t=TITLES[len(books)-1-k] if len(books)-1-k < len(TITLES) else 'More temples · ប្រាសាទផ្សេងទៀត'
    cp=collpage(k)
    if k==len(books)-1:
        rows+=(f'<div style="background:#fff;width:100%"><section class="alfx" id="{sid}" aria-label="Explore our temple collection">\n'
               ' <div class="alfx-l"><p class="eb">The collection · ទើបបន្ថែមថ្មី</p>'
               '<h2><span class="t1">Explore our</span><span class="t2">Temple Collection</span></h2>'
               '<p class="kmt">ស្វែងរកបណ្តុំប្រាសាទរបស់យើង</p>'
               '<p class="ds">From hidden brick towers in the forest to bridges and gates of the Khmer Empire, these are the newest temples I have photographed and written about. Each one has its history in English and Khmer, photos and a GPS map.</p>'
               f'<a class="alfx-btn" href="/{cp}">See all ({n+len(FEATURED)}) · មើលទាំងអស់</a></div>\n'
               ' <div class="alfx-r"><div class="alfx-a"><button type="button" class="r" aria-label="Next">→</button><button type="button" class="l" aria-label="Previous" disabled>←</button></div>\n'
               '  <div class="alfx-s">'+''.join(ffcard(x) for x in FEATURED)+''.join(fcard(e) for e in collapse(reversed(b)))+'</div></div>\n</section></div>\n')
        continue
    rows+=(f'<div style="background:#fafafa;width:100%;padding:1px 0 30px"><section class="alrow" id="{sid}" aria-label="{html.escape(t.split(" · ")[0])}">\n'
           f' <div class="alrow-h"><h2>{html.escape(t)} ({n})</h2><a href="/{cp}">View all</a></div>\n'
           ' <div class="alrow-w">\n  <button type="button" class="alrow-b l" aria-label="Scroll left" disabled>‹</button>\n'
           '  <div class="alrow-s">'+''.join(card(e) for e in collapse(reversed(b)))+'</div>\n'
           '  <button type="button" class="alrow-b r" aria-label="Scroll right">›</button>\n </div>\n</section></div>\n')
rows+='''<script>
document.querySelectorAll('.alrow-w').forEach(function(w){var s=w.querySelector('.alrow-s'),l=w.querySelector('.l'),r=w.querySelector('.r');
function pos(){var img=s.querySelector('.alrow-i');if(img){var t=img.offsetHeight/2-28+'px';l.style.top=t;r.style.top=t;}l.disabled=s.scrollLeft<5;r.disabled=s.scrollLeft+s.clientWidth>=s.scrollWidth-5;}
l.onclick=function(){s.scrollBy({left:-s.clientWidth*0.9,behavior:'smooth'});};r.onclick=function(){s.scrollBy({left:s.clientWidth*0.9,behavior:'smooth'});};
s.addEventListener('scroll',pos,{passive:true});window.addEventListener('resize',pos);setTimeout(pos,300);pos();});
document.querySelectorAll('.alfx-r').forEach(function(w){var s=w.querySelector('.alfx-s'),l=w.querySelector('.l'),r=w.querySelector('.r');
function pos(){l.disabled=s.scrollLeft<5;r.disabled=s.scrollLeft+s.clientWidth>=s.scrollWidth-5;}
l.onclick=function(){s.scrollBy({left:-s.clientWidth*0.8,behavior:'smooth'});};r.onclick=function(){s.scrollBy({left:s.clientWidth*0.8,behavior:'smooth'});};
s.addEventListener('scroll',pos,{passive:true});window.addEventListener('resize',pos);setTimeout(pos,300);pos();});
</script>'''
# collection pages: built from temples.html (same look), only that collection's temples
tp=open(R+'temples.html').read()
allc={m.group(1):m.group(0) for m in re.finditer(r'<a class="c" href="/temple-([a-z0-9-]+)\.html">.*?</a>',tp)}
CT=[('Explore our temple collection','ស្វែងរកបណ្តុំប្រាសាទរបស់យើង'),('My favorite temple collection','បណ្តុំប្រាសាទដែលខ្ញុំចូលចិត្ត')]
for k in range(len(books)):
    b=books[k]; j=len(books)-1-k; en,kmT=CT[j] if j<len(CT) else ('More temples','ប្រាសាទផ្សេងទៀត')
    cards=''.join(allc[e['slug']] for e in reversed(b) if e['slug'] in allc)
    nb=len(b)
    if j==0: cards=''.join(allc[x['slug']] for x in FEATURED if x['slug'] in allc)+cards; nb+=len(FEATURED)
    pg=re.sub(r'<!--TMAP-->.*?<!--/TMAP-->','',tp,1,flags=re.S)  # the all-temples map is only for temples.html
    pg=re.sub(r'<title>.*?</title>',f'<title>{en} – {nb} Khmer Temples | AngkorLens</title>',pg,1)
    pg=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="https://www.angkorlens.com/{collpage(k)}">',pg,1)
    pg=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{en}: {nb} Khmer temples photographed by AngkorLens, with history in English and Khmer.">',pg,1)
    pg=re.sub(r'<p class="crumb">.*?</p>',f'<p class="crumb"><a href="/">Home</a> › <a href="/temples.html">Temple guides</a> › {en}</p>',pg,1)
    pg=re.sub(r'<h1>.*?</h1><p class="km">.*?</p><p class="sub">.*?</p>',f'<h1>{en}</h1><p class="km">{kmT}</p><p class="sub">{nb} temples · <a href="/temples.html">See all temples</a></p>',pg,1)
    pg=re.sub(r'<div class="list">.*?</div></main>','<div class="list">'+cards.replace('\\','\\\\')+'</div></main>',pg,1,flags=re.S)
    open(R+collpage(k),'w').write(pg)
f=R+'index.html'; s=open(f).read()
i=s.index('<!--NEWROWS-->')+14; j=s.index('<!--/NEWROWS-->'); s=s[:i]+rows+s[j:]
n=len([p for p in glob.glob(R+'temple-*.html') if 'http-equiv="refresh"' not in open(p).read()])
s=re.sub(r'Explore \d+ Khmer',f'Explore {n} Khmer',s)
s=re.sub(r'All temple guides \(\d+\)',f'All temple guides ({n})',s)
s=re.sub(r'See all \d+ temple',f'See all {n} temple',s)
open(f,'w').write(s); print('index.html updated, count =',n,'new temples =',len(d),'rows =',len(books))

# ---- homepage search: index of ALL temple pages (English + Khmer), shown as a dropdown under the search box ----
idx=[]
thumbs={m.group(1):m.group(2) for m in re.finditer(r'<a class="c" href="/temple-([a-z0-9-]+)\.html"><img[^>]*?src="([^"]+)"',tp)}
for p in sorted(glob.glob(R+'temple-*.html')):
    slug=p.split('/temple-')[1][:-5]; t=open(p).read()
    if 'http-equiv="refresh"' in t: continue
    g=lambda rx:(re.search(rx,t,re.S).group(1) if re.search(rx,t,re.S) else '')
    name=html.unescape(g(r'<h1>(.*?)</h1>')); km=html.unescape(g(r'<p class="km">(.*?)</p>')); sub=html.unescape(g(r'<p class="sub">(.*?)</p>'))
    story=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',g(r'<section class="story">(.*?)</section>'))))[:260]
    idx.append({'u':'/temple-'+slug+'.html','n':name,'k':km,'s':sub if sub!=name else '','t':thumbs.get(slug,''),'x':(slug.replace('-',' ')+' '+story).lower()})
# Search also finds the Tonle Sap floating villages story on the homepage (owner, 2026-12-11)
idx.append({'u':'/#tonlesap','n':'Floating Villages · Tonle Sap','k':'ភូមិបណ្តែតទឹក ទន្លេសាប','s':'Chong Khneas · Mechrey','t':'https://angkorlens-photos.samnangloy01.workers.dev/sf-tonlesap-1-t.jpg','x':'floating village villages tonle sap lake chong khneas mechrey boats ចុងឃ្នៀស មេជ្រៃ'})
SJS=('<!--ALSEARCH--><style>#alSR{position:absolute;left:0;right:0;top:100%;margin-top:8px;background:#fff;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.25);'
 'text-align:left;max-height:420px;overflow:auto;z-index:60;display:none}#alSR a{display:flex;gap:12px;align-items:center;padding:9px 12px;color:#221F1C;text-decoration:none;border-bottom:1px solid #f1ece4}'
 '#alSR a:hover,#alSR a.on{background:#FBF7F0}#alSR img{width:56px;height:42px;object-fit:cover;border-radius:8px;flex:none;background:#eee}#alSR b{display:block;font-size:15px}'
 '#alSR i{display:block;font-style:normal;font-size:13px;color:#8A5A2B}#alSR small{display:block;font-size:12px;color:#8c8478}#alSR .none{padding:14px;color:#8c8478;font-size:14px}'
 '#alSR .all{display:block;text-align:center;font-weight:600;color:#8A5A2B}</style>'
 '<script>window.AL_SEARCH='+json.dumps(idx,ensure_ascii=False).replace('</','<\\/')+';'
 '(function(){var inp=document.getElementById("searchInput");if(!inp)return;var box=inp.parentNode;box.style.position="relative";'
 'var r=document.createElement("div");r.id="alSR";box.appendChild(r);var cur=-1,list=[];'
 'function norm(s){return(s||"").toLowerCase().replace(/[\\u200b\\u200c\\u200d]/g,"").replace(/\\s+/g," ").trim()}'
 'function esc(s){return s.replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
 'function score(e,q){var n=norm(e.n),k=norm(e.k),w=q.split(" "),s=0;for(var i=0;i<w.length;i++){var t=w[i];if(!t)continue;'
 'if(n.indexOf(t)==0||k.indexOf(t)==0)s+=5;else if(n.indexOf(t)>=0||k.indexOf(t)>=0)s+=3;else if(norm(e.s).indexOf(t)>=0)s+=2;else if(e.x.indexOf(t)>=0)s+=1;else return 0}return s}'
 'function show(){var q=norm(inp.value);cur=-1;if(q.length<1){r.style.display="none";return}'
 'list=AL_SEARCH.map(function(e){return[score(e,q),e]}).filter(function(a){return a[0]>0}).sort(function(a,b){return b[0]-a[0]}).map(function(a){return a[1]});'
 'var h=list.slice(0,8).map(function(e){return\'<a href="\'+e.u+\'">\'+(e.t?\'<img loading="lazy" src="\'+e.t+\'" alt="">\':"")+\'<span><b>\'+esc(e.n)+\'</b><i>\'+esc(e.k)+\'</i>\'+(e.s?\'<small>\'+esc(e.s)+\'</small>\':"")+\'</span></a>\'}).join("");'
 'if(!list.length)h=\'<div class="none">No temple found · រកមិនឃើញប្រាសាទ</div>\';'
 'h+=\'<a class="all" href="/temples.html">\'+(list.length>8?("See all "+list.length+" results · "):"")+\'All temples · ប្រាសាទទាំងអស់</a>\';r.innerHTML=h;r.style.display="block"}'
 'function mark(){var a=r.querySelectorAll("a");for(var i=0;i<a.length;i++)a[i].classList.toggle("on",i==cur)}'
 'inp.addEventListener("input",show);inp.addEventListener("focus",show);'
 'inp.addEventListener("keydown",function(ev){var a=r.querySelectorAll("a");if(ev.key=="ArrowDown"){cur=Math.min(cur+1,a.length-1);mark();ev.preventDefault()}'
 'else if(ev.key=="ArrowUp"){cur=Math.max(cur-1,0);mark();ev.preventDefault()}else if(ev.key=="Enter"){var t=a[cur>=0?cur:0];if(t&&list.length){location.href=t.href;ev.preventDefault()}}else if(ev.key=="Escape"){r.style.display="none"}});'
 'document.addEventListener("click",function(ev){if(!box.contains(ev.target))r.style.display="none"});'
 'var btn=box.querySelector("button");if(btn)btn.addEventListener("click",function(){show();if(list.length)location.href=list[0].u})})();</script><!--/ALSEARCH-->')
s=open(f).read()
if '<!--ALSEARCH-->' in s:
    s=s[:s.index('<!--ALSEARCH-->')]+SJS+s[s.index('<!--/ALSEARCH-->')+16:]
else:
    s=s.replace('</body>',SJS+'\n</body>',1)
s=s.replace('placeholder="Search temples, ruins, architecture..."','placeholder="Search a temple · ស្វែងរកប្រាសាទ (e.g. Kravan, ក្រវ៉ាន់, Koh Ker)"')
open(f,'w').write(s); print('search index:',len(idx),'temples')

# ---- homepage popups: show the same GPS map box as the temple guide pages (same 5-free-maps limit) ----
from urllib.parse import unquote
def _nk(x): x=unquote(unquote(str(x))).split('?')[0].split('/')[-1]; return re.sub(r'[.](jpe?g|png)$','',x.strip(),flags=re.I).lower()
PM={}  # image file -> [slug, dms, lat, lon]
for p in sorted(glob.glob(R+'temple-*.html')):
    t=open(p).read()
    if 'http-equiv="refresh"' in t or 'class="mapbtn"' not in t: continue
    slug=p.split('/temple-')[1][:-5]
    m=re.search(r'class="mapbtn" data-slug="[^"]*" href="https://www\.google\.com/maps\?q=([-0-9.]+),([-0-9.]+)"',t)
    dm=re.search(r'GPS · ទីតាំង:</strong> (.*?)(?:<span|</span>)',t)
    if not m or not dm: continue
    v=[slug,html.unescape(dm.group(1).strip()),m.group(1),m.group(2)]
    for f_ in re.findall(r'url=https%3A%2F%2F(?:www\.angkorlens\.com|photos\.angkorlens\.com|angkorlens-photos\.samnangloy01\.workers\.dev)%2F([^&"]+)&',t):
        PM.setdefault(_nk(f_),v)
# names -> map (for popups whose photos differ from the guide page): English names always, Khmer name only if unique
SLUGV={}
for v in PM.values(): SLUGV[v[0]]=v
for p in sorted(glob.glob(R+'temple-*.html')):
    t=open(p).read(); sl=p.split('/temple-')[1][:-5]
    if sl in SLUGV or 'class="mapbtn"' not in t: continue
    m=re.search(r'class="mapbtn" data-slug="[^"]*" href="https://www\.google\.com/maps\?q=([-0-9.]+),([-0-9.]+)"',t); dm=re.search(r'GPS · ទីតាំង:</strong> (.*?)(?:<span|</span>)',t)
    if m and dm: SLUGV[sl]=[sl,html.unescape(dm.group(1).strip()),m.group(1),m.group(2)]
def _en(s_):
    s_=s_.strip(); parts=[x.strip() for x in re.split(r'\s+[-–—]\s+',s_)]
    n_=parts[1] if len(parts)>1 and re.search(r'(Century|Period|Possibly|Late|Early|\d)',parts[0]) else parts[0]
    return n_.split(' / ')[0].strip()
def _sl(n_): n_=re.sub(r'\(.*?\)','',n_).replace('’','').replace("'",''); return re.sub(r'[^a-z0-9]+','-',n_.lower()).strip('-')
def _nn(x): return re.sub(r'\s+',' ',re.sub(r'[\u200b\u200c\u200d]|[.…]+$','',str(x))).strip().lower()
MERGE_=eval(re.search(r'^MERGE=(\{.*?\})$',open(T+'make.py').read(),re.M).group(1))
OLD=json.load(open(T+'temples.json')); KMC={}
for x in OLD: KMC[_nn(x['t'])]=KMC.get(_nn(x['t']),0)+1
for e in d: KMC[_nn(e['km'])]=KMC.get(_nn(e['km']),0)+1
PN={}
for x in OLD:
    v=SLUGV.get(_sl(_en(x['s'])))
    if not v: v=SLUGV.get(MERGE_.get(_sl(_en(x['s'])),''))
    if not v: continue
    for k_ in (x['s'],_en(x['s'])): PN.setdefault(_nn(k_),v)
    if KMC.get(_nn(x['t']))==1: PN.setdefault(_nn(x['t']),v)
for old_,new_ in {'Phnom Tompon Temple':'prasat-phnom-tompon','Ta Tout Temple (Preah Pithu X) - Angkor Thom':'ta-tuot-temple','Ta Tout Temple':'ta-tuot-temple','Prasat Leak Neang — North of Phnom Bok':'prasat-leak-neang-north-of-phnom-bok'}.items():
    if new_ in SLUGV: PN[_nn(old_)]=SLUGV[new_]
for e in d:
    v=SLUGV.get(e['slug'])
    if not v: continue
    PN.setdefault(_nn(e['name']),v)
    if KMC.get(_nn(e['km']))==1: PN.setdefault(_nn(e['km']),v)
# popups on the homepage that have no guide page of their own (keyed by popup title)
PT={'ប្រាសាទភ្នំបន្ទាយ ខ្វាវ សៀមរាប':['popup-phnom-banteay-khvav','13°24\'48.8"N 104°33\'18.8"E','13.4135509','104.5552218'],
    'ប្រាសាទប្រាំ (ខ្វាវ)':['popup-prasat-pram-khvav','13°24\'54.4"N 104°28\'27.7"E','13.4151201','104.4743476'],
    'ប្រាសាទសុភាព ខាងត្បូង':['popup-sopheap-south','13°24\'31.9"N 104°36\'37.3"E','13.4088599','104.610368'],
    'ប្រាសាទតានប់':['popup-ta-noub','13°42\'31.2"N 104°07\'43.7"E','13.708676','104.128816'],
    'ប្រាសាទស្រឡៅ':['popup-sralao','13°29\'26.5"N 103°49\'27.0"E','13.4906999','103.824162'],
    'ប្រាសាទគោកពង្រ':['popup-kouk-pongro','13°29\'08.4"N 103°50\'25.1"E','13.4856725','103.8403008'],
    'ស្រះដំរី':['srah-damrei-temple-site','13°30\'20.6"N 104°07\'38.0"E','13.5057132','104.1272351']}
OLDSL=[sl for sl in sorted({(_sl(_en(x['s']))) for x in OLD}|{MERGE_.get(_sl(_en(x['s'])),'') for x in OLD}) if sl and os.path.exists(R+'temple-'+sl+'.html') and 'http-equiv="refresh"' not in open(R+'temple-'+sl+'.html').read()]
ALCSS='<style id="al-hcss">.al-h{color:#2b2722;line-height:1.75;font-size:15.5px}.al-h .al-kt{font-family:"Noto Serif Khmer","Noto Sans Khmer",serif;font-size:24px;font-weight:700;line-height:1.5;color:#221f1c}.al-h .al-en{font-size:15px;color:#8a5a2b;font-weight:600;letter-spacing:.01em;margin:2px 0 16px}.al-h .al-facts{display:grid;grid-template-columns:1fr;gap:0;margin:0 0 22px;border:1px solid #eadfcd;border-radius:14px;background:#fffdf8;overflow:hidden}.al-h .al-facts>div{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;padding:9px 14px;border-top:1px solid #f1e8da}.al-h .al-facts>div:first-child{border-top:0}.al-h dt{font-weight:600;font-size:13.5px;color:#5b4a36}.al-h dt span{font-weight:400;color:#9a8670}.al-h dd{margin:0;font-size:14.5px}.al-h .al-lang{display:flex;align-items:center;gap:12px;margin:26px 0 6px;font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a5a2b}.al-h .al-lang.al-km{text-transform:none;letter-spacing:0;font-size:15px}.al-h .al-lang::after{content:"";flex:1;height:1px;background:#eadfcd}.al-h h4{font-size:15px;font-weight:700;color:#221f1c;margin:16px 0 4px}.al-h p{margin:0 0 6px;text-align:left}.al-h .al-km{font-family:"Noto Sans Khmer",sans-serif;line-height:1.95}@media(max-width:600px){.al-h .al-facts>div{grid-template-columns:1fr;gap:2px}}</style>'
PJS=('<!--ALPOPMAP-->'+ALCSS+'<div id="mapPayModal" class="photo-membership-overlay hidden" role="dialog" aria-modal="true" aria-labelledby="mapPayTitle"><div class="photo-membership-card">'
 '<div class="photo-membership-top"><div><span class="photo-membership-badge">🗺️ Temple Maps</span><h2 id="mapPayTitle">Unlock all temple maps</h2>'
 '<p class="photo-membership-subtitle">You have used your 5 free temple maps. Unlock the GPS map for every AngkorLens temple with one payment.<br>អ្នកបានប្រើផែនទីឥតគិតថ្លៃគ្រប់ ៥ ប្រាសាទហើយ។ បង់ម្តង ដើម្បីប្រើផែនទីប្រាសាទទាំងអស់។</p></div>'
 '<button class="photo-membership-close" onclick="closeMapPay()" aria-label="Close">&times;</button></div>'
 '<div class="photo-plan yearly" style="margin-top:18px"><h3>All Temple Maps</h3><div class="photo-plan-price">$10.99 <span>/ one time</span></div>'
 '<ul><li>GPS map for every temple</li><li>Use as many times as you like</li><li>Support Khmer heritage documentation</li></ul>'
 '<button class="photo-pay-btn" onclick="try{localStorage.setItem(\'al_maps_ret\',location.pathname)}catch(e){}alPay(\'maps\')">Unlock all maps — $10.99</button></div>'
 '<p class="photo-membership-note"><strong>Secure payment by Stripe.</strong> AngkorLens never sees or stores your card details. After payment, the download page opens right away. Questions: WhatsApp +85593496561 or Telegram @samnang676.</p></div></div>'
 '<script>window.AL_PM='+json.dumps(PM,ensure_ascii=False).replace('</','<\\/')+';window.AL_PT='+json.dumps(PT,ensure_ascii=False)+';window.AL_PN='+json.dumps(PN,ensure_ascii=False)+';'+'window.AL_OLD='+json.dumps(OLDSL)+';'+'window.AL_PH='+json.dumps(json.load(open(R+'tools/popup_hist.json')),ensure_ascii=False).replace('</','<\\/')+';'
 '(function(){var K="al_maps_v1",U="al_maps_unlocked",F=5,m=document.getElementById("mapPayModal");'
 'function get(){try{var a=JSON.parse(localStorage.getItem(K)||"[]");return Array.isArray(a)?a:[]}catch(e){return[]}}'
 'function save(a){try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}}function un(){try{return localStorage.getItem(U)==="1"}catch(e){return false}}'
 'window.closeMapPay=function(){m.classList.add("hidden");};function openPay(){m.classList.remove("hidden");}'
 'm.addEventListener("click",function(e){if(e.target===m)closeMapPay()});'
 'function nk(x){x=String(x||"");try{x=decodeURIComponent(x)}catch(e){}try{x=decodeURIComponent(x)}catch(e){}return x.split("?")[0].split("/").pop().trim().replace(/[.](jpe?g|png)$/i,"").toLowerCase()}'
 'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
 'function find(title,imgs,sub){title=String(title||"").replace(/[\\u200b\\u200c\\u200d]/g,"").trim();if(AL_PT[title])return AL_PT[title];var c={},best=null,n=0;(imgs||[]).forEach(function(i){var v=AL_PM[nk(i)];if(v){c[v[0]]=(c[v[0]]||0)+1;if(c[v[0]]>n){n=c[v[0]];best=v}}});if(best)return best;var nn=function(x){return String(x||"").replace(/[\\u200b\\u200c\\u200d]/g,"").replace(/[.…]+$/,"").replace(/\\s+/g," ").trim().toLowerCase()};return AL_PN[nn(sub)]||AL_PN[nn(title)]||null}'
 'function box(v){var s=v[0],d=document.createElement("div");d.className="mapbox";d.style.cssText="margin:0 0 18px;padding:12px 16px;background:#fff;border:1px solid #E6DCCB;border-radius:14px;";'
 'd.innerHTML=\'<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;"><span>📍 <strong>GPS · ទីតាំង:</strong> \'+esc(v[1])+\'</span>\'+'
 '\'<a class="mapbtn" href="https://www.google.com/maps?q=\'+v[2]+\',\'+v[3]+\'" target="_blank" rel="noopener" style="display:inline-block;padding:7px 14px;border-radius:999px;background:#8A5A2B;color:#fff;text-decoration:none;font-weight:700;font-size:14px;">Open in Google Maps · បើកផែនទី</a></div>\'+'
 '\'<div class="mapLeft" style="margin-top:6px;color:#7a6a55;font-size:12px"></div>\';var b=d.querySelector(".mapbtn"),L=d.querySelector(".mapLeft");'
 'function upd(){var a=get();if(un()||a.indexOf(s)>=0){L.textContent="";return}var r=Math.max(0,F-a.length);L.textContent=r>0?(r+" of "+F+" free temple maps left · នៅសល់ផែនទីឥតគិតថ្លៃ "+r+"/"+F):"Your 5 free temple maps are used · ផែនទីឥតគិតថ្លៃ ៥ អស់ហើយ"}'
 'b.addEventListener("click",function(e){var a=get();if(un()||a.indexOf(s)>=0)return;if(a.length<F){a.push(s);save(a);setTimeout(upd,300);return}e.preventDefault();openPay()});upd();return d}'
 'var CACHE={};function fill(h,sl){var go=function(t){if(!t||!h.isConnected)return;var mb=h.querySelector(".mapbox");h.innerHTML="";if(mb)h.appendChild(mb);var d=document.createElement("div");d.innerHTML=t;h.appendChild(d)};if((window.AL_PH||{})[sl]){go(AL_PH[sl]);return}if(CACHE[sl]!==undefined){go(CACHE[sl]);return}fetch("/temple-"+sl+".html").then(function(r){return r.ok?r.text():""}).then(function(x){var m=x.match(/<section class="story">([\\s\\S]*?)<\\/section>/);var t=(m&&m[1].indexOf("al-h")>=0)?m[1]:"";CACHE[sl]=t;go(t)}).catch(function(){})}'
 'function wrap(){var o=window.openModal;if(typeof o!=="function"||o.alM)return;var w=function(title,sub,imgs){var r=o.apply(this,arguments);try{var v=find(title,imgs,sub);if(v){var g=document.getElementById("modalGallery"),h=g&&g.querySelector(".heritage-large-history");'
 'if(h)h.insertBefore(box(v),h.firstChild);else if(g)g.appendChild(box(v));if(h&&(AL_OLD.indexOf(v[0])>=0||(window.AL_PH||{})[v[0]]))fill(h,v[0])}}catch(e){}return r};w.alM=1;window.openModal=w;try{openModal=w}catch(e){}}'
 'wrap();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",wrap);window.addEventListener("load",wrap);})();</script><!--/ALPOPMAP-->')
s=open(f).read()
if '<!--ALPOPMAP-->' in s:
    s=s[:s.index('<!--ALPOPMAP-->')]+PJS+s[s.index('<!--/ALPOPMAP-->')+16:]
else:
    s=s.replace('</body>',PJS+'\n</body>',1)
open(f,'w').write(s); print('popup maps:',len(PM),'photos ->',len(set(v[0] for v in PM.values())),'temples, +',len(PT),'popup-only')

# Bottom ad banner + corner photo box on the other main pages (temple, SF, Reno and group pages get it from their generators)
_PROMO=open(R+'tools/promo.html',encoding='utf-8').read().rstrip('\n')
import glob as _glob
for _f in ['index.html','temples.html','san-francisco.html','reno-lake-tahoe.html','new-york.html']+sorted(_glob.glob(R+'collection-*.html')):
    _p=_f if _f.startswith(R) else R+_f
    if not os.path.exists(_p): continue
    _s=open(_p,encoding='utf-8').read()
    if '<!--alPromo-->' in _s:
        _a=_s.index('<!--alPromo-->'); _b=_s.index('</script>',_s.index('<script>(function(){function alInit',_a))+9
        _s=_s[:_a]+_PROMO+_s[_b:]
    else:
        _i=_s.rfind('</body>')
        if _i<0: continue
        _s=_s[:_i]+_PROMO+'\n'+_s[_i:]
    # San Francisco and Reno hubs: same local photos in the corner ad as their place pages (owner, 2026-12-11)
    for _hub,_pat,_re in (('san-francisco.html','san-francisco-*.html','\nif(/^[/]san-francisco/'),('reno-lake-tahoe.html','reno-*.html','\nif(/^[/]reno/'),('new-york.html','new-york-*.html','\nif(/^[/]new-york/')):
        if _p.endswith('/'+_hub) or _p==R+_hub:
            for _q in sorted(_glob.glob(R+_pat)):
                if _q.endswith(_hub): continue
                _t=open(_q,encoding='utf-8').read()
                if _re in _t:
                    _o=_t[_t.index(_re):_t.index('];',_t.index(_re))+2]
                    if _o not in _s:
                        _k=_s.index('P=[[WS("al-feature-angkor-wat.jpg")',_s.index('<!--alPromo-->'));_k=_s.index('];',_k)+2
                        _s=_s[:_k]+_o+_s[_k:]
                    break
    open(_p,'w',encoding='utf-8').write(_s)
print('promo on main pages: done')

# ---- Homepage layout (owner approved 2026-12-10) ----
# Travel Photos menu, Europe book names, full-width "Travel Photos" tiles, Cambodia-only "Places" circles.
# Safe to run again: each step looks for its marker or the old text first.
f=R+'index.html'; s=open(f).read()
TRNAV=('<!--ALTRNAV--><div class="angkor-nav-item">\n'
 '                    <button type="button" class="angkor-nav-trigger">Travel Photos 🌍 <span class="chevron">⌄</span></button>\n'
 '                    <div class="angkor-dropdown">\n'
 '                        <span class="dropdown-label">Europe · 5 countries</span>\n'
 '                        <a href="/europe.html">All of Europe</a>\n'
 '                        <a href="/europe.html#eu-oppenheim">Germany</a>\n'
 '                        <a href="/europe.html#eu-zaandam">The Netherlands</a>\n'
 '                        <a href="/europe.html#eu-ghent">Belgium</a>\n'
 '                        <a href="/europe.html#eu-strasbourg">France</a>\n'
 '                        <a href="/europe.html#eu-basel">Switzerland</a>\n'
 '                        <span class="dropdown-label">USA</span>\n'
 '                        <a href="/san-francisco.html">San Francisco</a>\n'
 '                        <a href="/reno-lake-tahoe.html">Reno &amp; Lake Tahoe</a>\n'
 '                        <a href="/new-york.html">New York City</a>\n'
 '                    </div>\n'
 '                </div><!--/ALTRNAV-->')
if '<!--ALTRNAV-->' in s:
    s=s[:s.index('<!--ALTRNAV-->')]+TRNAV+s[s.index('<!--/ALTRNAV-->')+15:]
else:
    k=s.index('<button type="button" class="angkor-nav-trigger">Books'); k=s.rindex('<div class="angkor-nav-item">',0,k)
    s=s[:k]+TRNAV+'\n                '+s[k:]
s=s.replace('<a href="#book-eu1">Rivers, Castles &amp; Old Cities — Book One</a>','<a href="#book-eu1">Europe Book One: Rivers, Castles &amp; Old Cities</a>')
s=s.replace('<a href="#book-eu2">Rivers, Castles &amp; Old Cities — Book Two</a>','<a href="#book-eu2">Europe Book Two: Rivers, Castles &amp; Old Cities</a>')
TILES=[('eu','Europe','5 countries · ៥ ប្រទេស','/europe.html','europe-1.jpg','50% 0%','Cologne Cathedral and Hohenzollern Bridge, Germany'),
 ('de','Germany','Oppenheim · Katharinenkirche','/europe.html#eu-oppenheim','eu-oppenheim-katharinen-7.jpg','50% 55%',"St. Catherine's Church, Oppenheim, Germany"),
 ('nl','The Netherlands','Zaanse Schans windmills','/europe.html#eu-zaandam','eu-zaandam-windmills-8.jpg','55% 45%','Windmills at Zaanse Schans, the Netherlands'),
 ('be','Belgium',"Ghent · St Nicholas' Church",'/europe.html#eu-ghent','eu-ghent-nicholas-1.jpg','55% 45%',"St Nicholas' Church and the Belfry, Ghent, Belgium"),
 ('fr','France','Strasbourg','/europe.html#eu-strasbourg','eu-strasbourg-cathedral-1.jpg','50% 20%','Strasbourg Cathedral, France'),
 ('ch','Switzerland','Basel','/europe.html#eu-basel','eu-basel-minster-1.jpg','50% 25%','Basel Minster, Switzerland'),
 ('sf','San Francisco','USA','/san-francisco.html','sf-painted-1.jpg','50% 60%','Painted Ladies and the San Francisco skyline'),
 ('rn','Reno &amp; Lake Tahoe','USA','/reno-lake-tahoe.html','reno-1.jpg','50% 40%','Reno Arch, Nevada'),
 ('ny','New York City','USA','/new-york.html','nyc-timessq-1b.jpg','50% 50%','Times Square, New York City')]
TR=('<!--ALTRAVEL--><style>.alh.altr{max-width:none;padding:64px 10px 8px}.altr-g{display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:42vh 42vh 46vh;gap:10px;'
 "grid-template-areas:'eu eu eu eu eu eu de de de nl nl nl' 'eu eu eu eu eu eu be be be fr fr fr' 'ch ch ch sf sf sf rn rn rn ny ny ny'}"
 '.altr-g a{position:relative;border-radius:14px;overflow:hidden;display:block;color:#fff;text-decoration:none;background:#221F1C;min-height:220px}'
 '.altr-g img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s}.altr-g a:hover img{transform:scale(1.04)}'
 '.altr-g a::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.6),rgba(0,0,0,0) 45%)}'
 '.altr-g .tx{position:absolute;left:24px;bottom:20px;z-index:1}.altr-g b{display:block;font-size:clamp(22px,2.2vw,30px);font-weight:600}.altr-g .eu b{font-size:clamp(30px,3vw,42px)}'
 '.altr-g small{display:block;font-size:16px;opacity:.9}'
 "@media (max-width:860px){.altr-g{grid-template-columns:1fr 1fr;grid-template-rows:none;grid-auto-rows:240px;grid-template-areas:'eu eu' 'de nl' 'be fr' 'ch ny' 'sf rn'}.altr-g .eu{min-height:320px}}</style>\n"
 '<section class="alh altr" aria-label="Travel Photos">\n <h2>Travel Photos · ដំណើរកម្សាន្ត</h2><p class="sub">Europe and the USA through my lens</p>\n <div class="altr-g">\n'
 +''.join(f'  <a href="{u}" class="{a}" style="grid-area:{a}"><img src="{im(f_,1600 if a=="eu" else 1100)}" alt="{html.escape(al)}" loading="lazy" decoding="async" style="object-position:{p_}"><span class="tx"><b>{t}</b><small>{html.escape(sb)}</small></span></a>\n' for a,t,sb,u,f_,p_,al in TILES)
 +' </div>\n</section><!--/ALTRAVEL-->')
# Angkor first (owner 2026-12-15): Travel Photos sits after the temple rows, before Museum spotlight
_MS='<section class="alh" style="padding-bottom:40px" aria-label="Museum spotlight">'
if '<!--ALTRAVEL-->' in s and _MS in s:
    s=s[:s.index('<!--ALTRAVEL-->')]+s[s.index('<!--/ALTRAVEL-->')+16:]
    s=s.replace(_MS,TR+'\n'+_MS,1)
elif '<!--ALTRAVEL-->' in s:
    s=s[:s.index('<!--ALTRAVEL-->')]+TR+s[s.index('<!--/ALTRAVEL-->')+16:]
elif '<section class="alh" aria-label="Dive into">' in s:
    a_=s.index('<section class="alh" aria-label="Dive into">'); b_=s.index('</section>',a_)+10
    s=s[:a_]+TR+s[b_:]
# Places circles: Cambodia only (Reno, San Francisco and Europe now live in Travel Photos)
s=s.replace('<section class="alh" aria-label="Places I have photographed">\n <h2>Places I\'ve photographed</h2><p class="sub">Where do you want to visit today?</p>',
 '<section class="alh" aria-label="Places I have photographed in Cambodia">\n <h2>Places I\'ve photographed in Cambodia</h2><p class="sub">Temples and heritage · ប្រាសាទ និងបេតិកភណ្ឌ</p>')
for href_ in ('/reno-lake-tahoe.html','/san-francisco.html','/europe.html'):
    s=re.sub(r'\n  <a href="'+re.escape(href_)+r'"><div class="c">.*?</a>(?=\n)','',s,count=1)
open(f,'w').write(s); print('homepage layout: travel menu, travel tiles, Cambodia circles')

# ---- Homepage top: wide hero photo, coloured icons, gold "Book a tour" (owner approved 2026-12-11) ----
# CSS only. Photos are not changed; the dark layer is only behind the title and search box.
# Safe to run again: replaces the block between its markers.
HEROJS='(function(){\n/* Hero slideshow (owner 2026-12-11): full screen; a wide photo alone, tall photos 2 or 3 side by side.\n   Loads only the photos it needs. PORT = the tall photos in the slideshow. */\nvar PORT=["IMG_9605.JPG","0011222.jpg","100114459.jpg","1010007.jpg","20100071.jpg","IMG_0091.JPG","IMG_3134.jpg","IMG_7885.JPG","IMG_8523.JPG","IMG_9396.JPG","IMG_9421.JPG","IMG_9489.JPG","sf-sakkraob-4.jpg","IMG_34054 2.jpeg"];\nfunction fname(u){var m=(u||"").match(/url=([^&]*)/);return decodeURIComponent(m?m[1]:u).split("/").pop()}\nfunction go(){\nvar sec=document.querySelector("section.hero-banner");if(!sec||sec.querySelector(".al-hs"))return;\nvar sl=[].slice.call(sec.querySelectorAll("img.slide"));if(!sl.length)return;\nvar L=sl.map(function(im){return im.getAttribute("data-src")||im.getAttribute("src")});\nvar tall=L.map(function(u){return PORT.indexOf(fname(u))>=0});\nvar a=(sec.clientWidth||1200)/(sec.clientHeight||700),n=a<1?1:Math.max(2,Math.min(3,Math.floor(a/0.7)));\nvar F=[],used={},i,j;\nfor(i=0;i<L.length;i++){if(used[i])continue;used[i]=1;\n if(!tall[i]||n<2){F.push([i]);continue}\n var g=[i];for(j=i+1;j<L.length&&g.length<n;j++)if(tall[j]&&!used[j]){g.push(j);used[j]=1}\n for(j=0;j<L.length&&g.length<n;j++)if(tall[j]&&g.indexOf(j)<0)g.push(j);\n F.push(g)}\nvar hs=document.createElement("div");hs.className="al-hs";hs.innerHTML=\'<div class="fr on"></div><div class="fr"></div>\';sec.insertBefore(hs,sec.firstChild);\nsec.classList.add("al-hs-on");\nvar frs=hs.querySelectorAll(".fr"),front=0,k=-1,cache={};\nfunction load(x){if(!cache[x])cache[x]=new Promise(function(res){var im=new Image();im.decoding="async";im.alt=sl[x].alt||"Temple photo";im.onload=function(){res(im)};im.onerror=function(){res(null)};im.src=L[x]});return cache[x]}\nfunction pre(f){F[f%F.length].forEach(load)}\nfunction show(ims){ims=ims.filter(Boolean);if(!ims.length)return;var back=frs[1-front];back.innerHTML="";ims.forEach(function(im){back.appendChild(im.cloneNode())});\n if(ims.length===1&&ims[0].naturalHeight>ims[0].naturalWidth)back.classList.add("one");else back.classList.remove("one");\n frs[front].classList.remove("on");back.classList.add("on");front=1-front}\nvar busy=0;function tick(){if(busy)return;busy=1;k=(k+1)%F.length;Promise.all(F[k].map(load)).then(show).then(function(){busy=0;pre(k+1)},function(){busy=0})}\ntick();setInterval(function(){if(!document.hidden)tick()},5000);\n}\nif(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();\n})();'
f=R+'index.html'; s=open(f).read()
HT=('<!--ALHEROTOP--><style id="al-herotop">'
 'section.hero-banner{max-width:none!important;border-radius:0!important;margin:0!important;padding-top:0!important;padding-bottom:0!important;height:calc(100vh - 80px);height:calc(100svh - 80px);min-height:520px}section.hero-banner.al-hs-on img.slide{display:none!important}.al-hs{position:absolute;inset:0;z-index:1;background:#15130f}.al-hs .fr{position:absolute;inset:0;display:flex;gap:4px;opacity:0;transition:opacity 1s}.al-hs .fr.on{opacity:1}.al-hs .fr img{flex:1 1 0;min-width:0;width:100%;height:100%;object-fit:cover;display:block}.al-hs .fr.one img{object-fit:contain}'
 'section.hero-banner>.absolute.inset-0.z-10{background:radial-gradient(ellipse 55% 45% at 50% 50%,rgba(0,0,0,.45),rgba(0,0,0,.12) 70%,rgba(0,0,0,0) 100%)!important}'
 'section.hero-banner h1{text-shadow:0 2px 14px rgba(0,0,0,.55)}'
 'header .al-soc{color:#fff!important;border:none!important}'
 'header a.al-soc[href*=youtube]{background:#FF0000!important}'
 'header a.al-soc[href*=facebook]{background:#1877F2!important}'
 'header a.al-soc[href*=instagram]{background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fd5949 45%,#d6249f 60%,#285AEB 90%)!important}'
 'header button.al-soc{background:#B8862F!important}'
 'header .al-tour-btn{background:#B8862F!important;color:#fff!important;border-color:#B8862F!important}'
 'header nav{margin-left:12px!important;margin-right:8px!important}'
 'header nav>*+*{margin-left:12px!important}header .al-soc+.al-soc,header .al-soc+.al-tour-btn{margin-left:6px!important}'
 '</style><link rel="preconnect" href="https://wsrv.nl" crossorigin><script>'+HEROJS+'</script><!--/ALHEROTOP-->')
if '<!--ALHEROTOP-->' in s:
    s=s[:s.index('<!--ALHEROTOP-->')]+HT+s[s.index('<!--/ALHEROTOP-->')+17:]
else:
    s=s.replace('</head>',HT+'\n</head>',1)
# Slideshow photos load only when needed: keep the first one, the others wait in data-src
_a=s.index('<section class="hero-banner'); _b=s.index('</section>',_a)
_h=s[_a:_b]; _n=[0]
def _ds(m):
    _n[0]+=1
    t=m.group(0)
    if _n[0]==1: return t.replace(' loading="lazy"','').replace('<img ','<img fetchpriority="high" ',1) if 'fetchpriority' not in t else t
    return t.replace(' src="',' data-src="',1)
_h=re.sub(r'<img [^>]*class="slide[^"]*"[^>]*>',_ds,_h)
s=s[:_a]+_h+s[_b:]
# Photo ad in the temple popup: load its next photos together, and get the first ones ready early
_o='function frame(){var start=pos;return load(start).then('
if _o in s: s=s.replace(_o,'function frame(){var start=pos;for(var x=start;x<start+6;x++)load(x);return load(start).then(',1)
_o='var slideTimer=null,bookTimer=null;\nfunction build(){'
if _o in s and 'al-ad-warm' not in s:
    s=s.replace(_o,'var slideTimer=null,bookTimer=null;\n/* al-ad-warm */setTimeout(function(){if(member())return;for(var i=0;i<4&&i<PH.length;i++){var im=new Image();im.src=ws(PH[i][0],1200)}},3000);\nfunction build(){',1)
# Easier to find (owner, 2026-12-11): Khmer words in the title, a share picture, links to Samnang's accounts for Google
_T_OLD='AngkorLens | Khmer Temples, Architecture & Heritage'
_T_NEW='AngkorLens | Khmer Temples · ប្រាសាទខ្មែរ · Architecture & Heritage'
s=s.replace('<title>'+_T_OLD+'</title>','<title>'+_T_NEW+'</title>',1)
s=s.replace('property="og:title" content="'+_T_OLD+'"','property="og:title" content="'+_T_NEW+'"',1)
s=s.replace('name="twitter:title" content="'+_T_OLD+'"','name="twitter:title" content="'+_T_NEW+'"',1)
if 'property="og:image"' not in s:
    _oi='https://wsrv.nl/?url=https%3A%2F%2Fangkorlens-photos.samnangloy01.workers.dev%2Fal-feature-angkor-wat.jpg&w=1200&h=630&fit=cover&output=jpg'
    _i=s.index('<meta property="og:title"')
    s=s[:_i]+'<meta property="og:image" content="'+_oi+'"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Angkor Wat, Cambodia, photographed by Samnang Loy"><meta name="twitter:image" content="'+_oi+'">\n    '+s[_i:]
_o='"url": "https://www.angkorlens.com/"\n        }\n      ]'
if _o in s and '"sameAs"' not in s:
    s=s.replace(_o,'"url": "https://www.angkorlens.com/",\n          "sameAs": ["https://www.youtube.com/@Urbanwalkstudio","https://www.facebook.com/UrbanExplorer4K","https://www.instagram.com/samnang_2022"]\n        }\n      ]',1)
# Tour cards: Samnang's own photos where he has that temple (owner, 2026-12-11). Other tours keep their credited photos.
_TOWN={'big':'sf-preahkhan-6c.jpg','beng':'sf-bengmealea-8.jpg','kulen':'sf-thousandlinga-2.jpg','roluos':'sf-bakong-2.jpg','srei':'sf-banteaysrei-1.jpg','chong':'IMG_7689.JPG'}
for _k,_f in _TOWN.items():
    _u='https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev/'+_f,safe='')+'&w=900&q=85&output=jpg'
    s=re.sub(r"(\n\['"+_k+r"',(?:'[^'\n]*'|\d+),(?:'[^'\n]*'|\d+),(?:'[^'\n]*'|\d+),(?:'[^'\n]*'|\d+),'[^'\n]*'),'[^'\n]*'(?:,'[^'\n]*','[^'\n]*')?\]",lambda m:m.group(1)+",'"+_u+"']",s,count=1)
# Tour cards (owner, 2026-12-11): descriptions show 3 lines so the cards line up; the full text shows in the booking popup.
s=re.sub(r'<style id="al-tourclamp">.*?</style>\n','',s,flags=re.S)
if 'al-tourclamp' not in s:
    s=s.replace('</head>','<style id="al-tourclamp">.altr-desc{display:-webkit-box;-webkit-line-clamp:3;line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;flex:0 0 auto;max-height:4.8em}.altr-foot{margin-top:auto}.altr-fd{font-size:13px;line-height:1.55;color:#6b6256;margin:-4px 0 12px}</style>\n</head>',1)
_o='<p class="altr-ft" id="altrTourName"></p>'
if _o in s and 'id="altrTourDesc"' not in s:
    s=s.replace(_o,_o+'\n  <p class="altr-fd" id="altrTourDesc"></p>',1)
_o="document.getElementById('altrTourName').textContent=t[2];}"
if _o in s:
    s=s.replace(_o,"document.getElementById('altrTourName').textContent=t[2];var _d=document.getElementById('altrTourDesc');if(_d)_d.textContent=t[5];}",1)
# TikTok @angkorlens next to the other icons (owner, 2026-12-11)
_tt_d='<a href="https://www.tiktok.com/@angkorlens" target="_blank" rel="noopener noreferrer" class="w-9 h-9 rounded-full al-soc flex items-center justify-center transition" title="TikTok: @angkorlens">\n                        <i class="fa-brands fa-tiktok text-sm"></i>\n                    </a>\n                    '
_ig_d='<a href="https://www.instagram.com/samnang_2022" target="_blank" rel="noopener noreferrer" class="w-9 h-9 rounded-full al-soc'
if 'title="TikTok: @angkorlens"' not in s and _ig_d in s:
    _i=s.index(_ig_d); _j=s.index('</a>',_i)+4
    s=s[:_j]+'\n                    '+_tt_d.rstrip()+s[_j:]
_ig_m='<a href="https://www.instagram.com/samnang_2022" target="_blank" class="w-8 h-8 rounded-full'
if 'aria-label="TikTok"' not in s and _ig_m in s:
    _i=s.index(_ig_m); _j=s.index('</a>',_i)+4
    s=s[:_j]+'\n                <a href="https://www.tiktok.com/@angkorlens" target="_blank" aria-label="TikTok" class="w-8 h-8 rounded-full bg-black text-white flex items-center justify-center"><i class="fa-brands fa-tiktok text-xs"></i></a>'+s[_j:]
if '"https://www.tiktok.com/@angkorlens"]' not in s:
    s=s.replace('"https://www.instagram.com/samnang_2022"]','"https://www.instagram.com/samnang_2022","https://www.tiktok.com/@angkorlens"]',1)
if 'a.al-soc[href*=tiktok]' not in s:
    s=s.replace('header button.al-soc{background:#B8862F!important}','header a.al-soc[href*=tiktok]{background:#000!important}header button.al-soc{background:#B8862F!important}',1)
# Tonle Sap (owner, 2026-12-11): one Khmer Life card; inside, Chong Khneas and Mechrey each with their own photos (tools/tonle_sap.js)
_fv='<button type="button" class="almc-c" data-h="Floating Village">'
_ts='<button type="button" class="almc-c" data-s="tonlesap">'
_new=_ts+'<img src="https://angkorlens-photos.samnangloy01.workers.dev/sf-tonlesap-1-t.jpg" alt="Floating villages on the Tonle Sap, Cambodia" loading="lazy" decoding="async"><span class="almc-cap"><small>Tonle Sap · 2 villages</small><b>Floating Villages</b><span>ភូមិបណ្តែតទឹក ទន្លេសាប</span><i>EXPLORE →</i></span></button>'
_g=s.find('id="khmerLifeGrid"')
if _g>0 and _fv in s[_g:]:
    _a=s.index(_fv,_g); _b=s.index('</button>',_a)+9
    s=s[:_a]+s[_b:].lstrip(' ')
if _g>0 and _ts in s[_g:]:
    _a=s.index(_ts,_g); _b=s.index('</button>',_a)+9
    s=s[:_a]+_new+s[_b:]
_tj=open(R+'tools/tonle_sap.js',encoding='utf-8').read().strip()
s=re.sub(r'<!--ALTONLE-->.*?<!--/ALTONLE-->\n?','',s,flags=re.S)
_i=s.rfind('</body>'); s=s[:_i]+'<!--ALTONLE--><script>'+_tj+'</script><!--/ALTONLE-->\n'+s[_i:]
open(f,'w').write(s); print('homepage top: wide hero, coloured icons')
