# Europe hub + place pages (owner, 2026-12-08). Run from make_sf.py (uses head, img, out, html, json, quote, S, PROMO, LB, SF_URLS).
EU=json.load(open(S+'europe_places.json'))
_k=PROMO.index('P=[[WS("al-feature-angkor-wat.jpg")');_k=PROMO.index('];',_k)+2
PROMO=PROMO[:_k]+'\nif(/^[/]europe/.test(location.pathname))P=[[WS("eu-strasbourg-cathedral-1.jpg"),"Strasbourg Cathedral","/europe-strasbourg-cathedral.html"],[WS("eu-basel-minster-1.jpg"),"Basel Minster","/europe-basel-basel-minster.html"],[WS("eu-amsterdam-canals-1.jpg"),"Amsterdam canals","/europe-amsterdam-canal-ring.html"],[WS("eu-middle-rhine-marksburg-1.jpg"),"Marksburg Castle","/europe-middle-rhine-marksburg-castle.html"],[WS("eu-strasbourg-river-1.jpg"),"Strasbourg, River Ill","/europe-strasbourg-river-ill.html"],[WS("eu-zaandam-gracht-1.jpg"),"Zaandam","/europe-zaandam-gedempte-gracht.html"],[WS("eu-basel-rathaus-1.jpg"),"Basel Town Hall","/europe-basel-basel-town-hall.html"],[WS("eu-strasbourg-christmas-1.jpg"),"Strasbourg Christmas Market","/europe-strasbourg-christmas-market.html"],[WS("eu-middle-rhine-martinsburg-1.jpg"),"Martinsburg Castle","/europe-middle-rhine-martinsburg-castle.html"],[WS("eu-amsterdam-canals-3.jpg"),"Amsterdam canals","/europe-amsterdam-canal-ring.html"],[WS("eu-strasbourg-saintpierre-4.jpg"),"Saint-Pierre-le-Jeune","/europe-strasbourg-saint-pierre-le-jeune-catholic-church.html"],[WS("eu-basel-spalentor-1.jpg"),"Spalentor, Basel","/europe-basel-spalentor-gate.html"]];'+PROMO[_k:]
EUCSS='''<style>main{max-width:1400px}
html,body{overflow-x:hidden}
.euhero{position:relative;overflow:hidden;width:100vw;margin:6px 0 34px calc(50% - 50vw);height:100vh;height:100svh;min-height:480px;display:flex;align-items:flex-end;background:#151515}
.euhero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.08);transition:opacity 1.8s ease;will-change:transform,opacity}
.euhero img.on{opacity:1;animation:eukb 9s ease-out forwards}
@keyframes eukb{from{transform:scale(1)}to{transform:scale(1.08)}}
@media(prefers-reduced-motion:reduce){.euhero img,.euhero img.on{animation:none;transform:none}}
.euhero:after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(0,0,0,.05) 45%,rgba(0,0,0,.62))}
.euhero div{position:relative;z-index:2;padding:34px max(34px,calc(50vw - 670px));color:#fff;max-width:1100px}
.euhero small{letter-spacing:.2em;font-weight:700;font-size:13px}
.euhero h1{color:#fff;margin:6px 0 4px;font-size:clamp(38px,6vw,72px);line-height:1}
.euhero h1 em{font-family:Georgia,serif;color:#F2B880}
.euhero p{margin:10px 0 0;font-size:18px}
.eurow{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin:0 0 44px}
.eurow a{text-decoration:none;color:#221F1C}.eurow img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;display:block;background:#e8e0d2}
.eurow b{display:block;font-size:22px;margin-top:8px}.eurow i{font-style:normal;color:#7A5A1E;font-size:14px}
.eurow .eusoon img{filter:grayscale(1) brightness(.85)}.eurow .eusoon b{color:#8a8173}
.eublk{display:grid;grid-template-columns:1fr 2.2fr;gap:34px;align-items:start;margin:0 0 50px}
.eublk .k{color:#3f7d3a;letter-spacing:.18em;font-weight:800;font-size:13px}
.eublk h2{font-size:clamp(34px,4vw,54px);line-height:1.05;margin:8px 0 14px}
.eublk h2 em{display:block;font-family:Georgia,serif;color:#C4472B}
.eublk>div{min-width:0}.eusc{position:relative}.euc{display:flex;flex-wrap:nowrap;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding-bottom:10px;-webkit-overflow-scrolling:touch}.euc a{flex:0 0 min(300px,72vw);scroll-snap-align:start}.eunav{position:absolute;top:calc(min(300px,72vw)/2 - 22px);width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.92);box-shadow:0 2px 8px rgba(0,0,0,.25);font-size:26px;line-height:44px;cursor:pointer;color:#222;z-index:2}.eunav.l{left:-10px}.eunav.r{right:-10px}
.euc a{text-decoration:none;color:#221F1C}.euc img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:6px;display:block;background:#e8e0d2}
.euc b{display:block;font-size:21px;margin:12px 0 4px;line-height:1.2}.euc span{display:block;font-size:15px;color:#4a4540}.euc i{display:block;font-style:normal;color:#7A5A1E;font-size:14px;margin-top:4px}
.eublk{padding:30px;border-radius:22px;background:var(--bg);border-left:8px solid var(--ac)}
.eublk .k{color:var(--ac)!important}.eublk h2 em{color:var(--ac)!important}
.eublk .euc b,.eublk .euc h3{color:#1f1a17}
.eublk.c0{--bg:#fbe3df;--ac:#b8321c}.eublk.c1{--bg:#dfeaf8;--ac:#1f5fa8}.eublk.c2{--bg:#e2f1df;--ac:#2f7a2a}
.eublk.c3{--bg:#fbf0d6;--ac:#a86a00}.eublk.c4{--bg:#ece2f6;--ac:#6b3fa0}.eublk.c5{--bg:#dcf2f0;--ac:#137a72}.eublk.c6{--bg:#fde4ef;--ac:#b0306a}.eublk.c7{--bg:#e6ebef;--ac:#34566b}.eublk.c8{--bg:#fdeadb;--ac:#c2551a}.eublk.c9{--bg:#e4f3e6;--ac:#4a7a1d}
@media(max-width:900px){.eublk{padding:20px}.eurow{grid-template-columns:repeat(2,1fr)}.eublk{grid-template-columns:1fr}.euhero div{padding:24px}}
</style>'''
EU_URL='https://www.angkorlens.com/europe.html'; SF_URLS.append(EU_URL)
ALL=[]
for c in EU['countries']:
    for ci in c['cities']:
        for p in ci['places']: ALL.append((c,ci,p))
def eufile(ci,p): return f"europe-{ci['key']}-{p['slug']}.html"
for j,(c,ci,p) in enumerate(ALL):
    n=p['name']; ims=[f"eu-{ci['key']}-{p['key']}-{i}.jpg" for i in range(1,p['n']+1)]
    url='https://www.angkorlens.com/'+eufile(ci,p); SF_URLS.append(url)
    desc=p['short']; ogi=img(ims[0],1200)[0]
    ld={"@context":"https://schema.org","@type":"TouristAttraction","name":n,"alternateName":p['km'],"description":desc,"url":url,"image":ogi,
        "containedInPlace":{"@type":"City","name":ci['name'],"containedInPlace":{"@type":"Country","name":c['name']}}}
    facts=''.join(f'<span><strong>{html.escape(a)}:</strong> {html.escape(b)}</span>' for a,b in p['facts'])
    en=''.join(f'<p>{html.escape(x)}</p>' for x in p['d']); km=''.join(f'<p>{html.escape(x)}</p>' for x in p['dk'])
    thumbs=''.join(f'<figure class="ph"><img loading="lazy" decoding="async" draggable="false" src="{img(s0,480)[0]}" alt="{html.escape(n)}, {ci["name"]} – photo {i+2}"><span class="wm">© AngkorLens</span></figure>' for i,s0 in enumerate(ims[1:]))
    more=''.join(f'<a href="/{eufile(ci2,o)}">{html.escape(o["name"])}</a>' for (_,ci2,o) in ALL if o is not p and ci2 is ci)
    maps='https://www.google.com/maps/search/?api=1&query='+quote(n+', '+ci['name']+', '+c['name'])
    out[eufile(ci,p)]=head(f"{n}, {ci['name']} ({p['km']}) – Photos | AngkorLens",desc,url,ogi,ld)+f'''
<p class="crumb"><a href="/">Home</a> › <a href="/europe.html">Europe</a> › {html.escape(ci['name'])} › {html.escape(n)}</p>
<h1>{html.escape(n)}</h1><p class="km">{html.escape(p['km'])}</p><p class="sub">{html.escape(p['sub'])} · {html.escape(ci['region'])}</p>
<figure class="ph hero-w"><img class="hero" draggable="false" src="{img(ims[0],1400)[0]}" alt="{html.escape(n)}, {html.escape(ci['name'])}"><span class="wm">© AngkorLens · Samnang Loy</span></figure>
<p class="by">Photographs by Samnang Loy · AngkorLens</p>
<div class="mapbox" style="margin:6px 0 18px;padding:12px 16px;background:#fff;border:1px solid #E6DCCB;border-radius:14px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px"><span>📍 <strong>{html.escape(n)}</strong> · {html.escape(ci['region'])}</span><a href="{maps}" target="_blank" rel="noopener" style="font-weight:700">Open in Google Maps →</a></div>
<section class="story"><div class="facts">{facts}</div>{en}<p style="font-size:14px;color:#6b6258"><em>Sources: {html.escape(p['src'])}</em></p>
<hr><div class="kmtxt">{km}</div></section>
{PROMO}
{'<h2 style="font-family:Georgia,serif">More photos · រូបថតបន្ថែម</h2><p class="lockmsg">🔒 Tap any photo to see it full size or buy the original. · ចុចលើរូប ដើម្បីមើលទំហំធំ ឬទិញរូបដើម។</p><div class="grid">'+thumbs+'</div>' if thumbs else ''}
<a class="cta" href="/europe.html">← All of Europe</a>
<h2 style="font-family:Georgia,serif;margin-top:34px">More in {html.escape(ci['name'])}</h2><nav class="more">{more}</nav>
</main><footer>© AngkorLens · Samnang Loy</footer>'''+LB+'</body></html>'
# hub
ALLC=[('netherlands','The Netherlands','ហូឡង់'),('belgium','Belgium','បែលហ្សិក'),('germany','Germany','អាល្លឺម៉ង់'),('france','France','បារាំង'),('switzerland','Switzerland','ស្វីស')]
have={c['key']:c for c in EU['countries']}
row=''
for k,nm,kmn in ALLC:
    if k in have:
        ci=have[k]['cities'][0]; p0=ci['places'][0]
        row+=f'<a href="#eu-{ci["key"]}"><img loading="lazy" src="{img(f"eu-{ci["key"]}-{p0["key"]}-1.jpg",600)[0]}" alt="{html.escape(nm)}"><b>{html.escape(nm)}</b><i>{html.escape(kmn)} · {html.escape(" · ".join(x["name"] for x in have[k]["cities"]))}</i></a>'
    else:
        row+=f'<a class="eusoon" href="#" onclick="return false"><img loading="lazy" src="{img(EU["hero"],600)[0]}" alt="{html.escape(nm)}"><b>{html.escape(nm)}</b><i>{html.escape(kmn)} · Photos coming soon</i></a>'
blocks='';_bi=-1
for c in EU['countries']:
    for ci in c['cities']:
        _bi+=1; _cc=ci.get('col',_bi)%10
        cards=''.join(f'<a href="/{eufile(ci,p)}"><img loading="lazy" src="{img(f"eu-{ci["key"]}-{p["key"]}-1.jpg",600)[0]}" alt="{html.escape(p["name"])}, {html.escape(ci["name"])}"><b>{html.escape(p["name"])}</b><span>{html.escape(p["short"])}</span><i>{html.escape(p["km"])}</i></a>' for p in ci['places'])
        blocks+=f'''<section class="eublk c{_cc}" id="eu-{ci['key']}"><div><div class="k">{html.escape(c['name'].upper())}</div><h2>Must-See <em>{html.escape(ci['name'])}</em></h2>
<p>{html.escape(ci['intro'])}</p><p class="kmtxt">{html.escape(ci['introkm'])}</p></div><div class="eusc"><button class="eunav l" aria-label="Scroll left">‹</button><div class="euc">{cards}</div><button class="eunav r" aria-label="Scroll right">›</button></div></section>'''
_hs=EU.get('hero_slides') or [[EU['hero'],'Europe']]
HERO_IMGS=''.join((f'<img class="on" src="{img(f,1920)[0]}" alt="{html.escape(a)}" fetchpriority="high">' if i==0 else f'<img data-src="{img(f,1920)[0]}" alt="{html.escape(a)}">') for i,(f,a) in enumerate(_hs))
HERO_JS='<script>(function(){var s=document.querySelectorAll(".euhero img"),i=0;if(s.length<2)return;function ld(k){var m=s[k];if(m.dataset.src&&!m.src){m.src=m.dataset.src}}ld(1);setInterval(function(){var n=(i+1)%s.length;ld(n);ld((n+1)%s.length);if(!s[n].complete)return;s[i].classList.remove("on");void s[n].offsetWidth;s[n].classList.add("on");i=n},6500)})()</script>'
hd='Photographs of Europe by Samnang Loy: Amsterdam, Antwerp, Cologne, Breisach, the German castles, Strasbourg and Basel, with history in English and Khmer.'
ld={"@context":"https://schema.org","@type":"CollectionPage","name":"Europe Through My Lens","description":hd,"url":EU_URL,
    "hasPart":[{"@type":"TouristAttraction","name":p['name'],"url":'https://www.angkorlens.com/'+eufile(ci,p)} for (c,ci,p) in ALL]}
out['europe.html']=head('Europe Through My Lens – Photos | AngkorLens',hd,EU_URL,img(EU['hero'],1200)[0],ld)+EUCSS+f'''
<p class="crumb"><a href="/">Home</a> › Europe</p>
<section class="euhero">{HERO_IMGS}<div><small>EXPLORE</small><h1>Welcome to <em>Europe</em></h1><p>Rivers, cathedrals and old cities from the Netherlands to Switzerland, photographed by Samnang Loy.<br>ទន្លេ វិហារ និងទីក្រុងចាស់ៗ ពីប្រទេសហូឡង់ ដល់ប្រទេសស្វីស។</p></div></section>
<div class="eurow">{row}</div>
{blocks}
<a class="cta" href="/">← Back to AngkorLens</a></main><footer>© AngkorLens · Samnang Loy</footer><script>document.querySelectorAll(".eusc").forEach(function(w){{var c=w.querySelector(".euc");function st(){{var l=w.querySelector(".l"),r=w.querySelector(".r");l.style.display=c.scrollLeft>5?"":"none";r.style.display=c.scrollLeft+c.clientWidth<c.scrollWidth-5?"":"none"}}w.querySelector(".l").onclick=function(){{c.scrollBy({{left:-c.clientWidth*0.8}})}};w.querySelector(".r").onclick=function(){{c.scrollBy({{left:c.clientWidth*0.8}})}};c.addEventListener("scroll",st);addEventListener("resize",st);st()}})</script>{HERO_JS}</body></html>'''
