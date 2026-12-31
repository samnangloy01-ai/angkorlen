# San Francisco hub + place pages. Run from make.py (uses CSS, LB, img, out, html, json, quote, S).
SF=json.load(open(S+'sf_places.json'))
# Corner photo ad on San Francisco pages shows San Francisco photos (owner, 2026-12-11)
_U=[];[_U.append(f'[WS("sf-{q["key"]}-{i}.jpg"),{json.dumps(q["name"])},"/san-francisco-{q["slug"]}.html"]') for i in (1,2,3) for q in SF if i<=q['n'] and not q.get('free')]
_k=PROMO.index('P=[[WS("al-feature-angkor-wat.jpg")');_k=PROMO.index('];',_k)+2
PROMO_SF=PROMO[:_k]+'\nif(/^[/]san-francisco/.test(location.pathname))P=['+','.join(_U[:40])+'];'+PROMO[_k:]
_t=out['temples.html']; COOKIE=_t[_t.find('<script>/* Google tag'):_t.find('</script></head>')+9]
SFCSS='''.facts{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 6px}.facts span{background:#fff;border:1px solid #E6DCCB;border-radius:999px;padding:5px 12px;font-size:14px}
.look{background:#fff7e6;border-radius:14px;padding:12px 16px;margin-top:14px}.kmtxt{font-size:16px;line-height:1.9}
.list{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}.c{background:#fff;border-radius:16px;overflow:hidden;text-decoration:none;color:#221F1C;box-shadow:0 2px 10px rgba(0,0,0,.05)}
.c img{width:100%;height:170px;object-fit:cover;display:block;background:#e8e0d2}.c b{display:block;padding:10px 12px 0;font-family:Georgia,serif;font-size:17px}.c i{display:block;padding:0 12px;color:#7A5A1E;font-style:normal;font-size:14px}.c span{display:block;padding:2px 12px 12px;color:#6b625a;font-size:13px}'''
def head(title,desc,url,ogi,ld):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}"><link rel="icon" href="/favicon.ico">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{ogi}"><meta property="og:url" content="{url}"><meta property="og:type" content="article">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><style>{CSS}
{SFCSS}</style>{COOKIE}</head><body>
<header><a href="/">AngkorLens</a></header><main>'''
SF_URLS=['https://www.angkorlens.com/san-francisco.html']
def hero_img(f,alt):  # sharp page-top photo: big sizes for wide and retina screens (owner 2026-12-15)
    q=lambda w: img(f,w)[0].replace('&q=75','&q=85')
    return f'<img class="hero" draggable="false" fetchpriority="high" src="{q(1800)}" srcset="{q(1200)} 1200w, {q(1800)} 1800w, {q(2400)} 2400w, {q(3000)} 3000w" sizes="(max-width:960px) 100vw, 1500px" alt="{alt}">'
for j,p in enumerate(SF):
    k=p['key']; n=p['name']; cty=p.get('city','San Francisco'); ims=[f"sf-{k}-{i}.jpg" for i in range(1,p['n']+1)]
    url=f"https://www.angkorlens.com/san-francisco-{p['slug']}.html"; SF_URLS.append(url)
    desc=(p['d'][0][:150].rsplit(' ',1)[0]+'…') if len(p['d'][0])>155 else p['d'][0]
    ogi=img(ims[0],1200)[0]
    ld={"@context":"https://schema.org","@type":"TouristAttraction","name":n,"alternateName":p['km'],"description":desc,"url":url,"image":ogi,
        "containedInPlace":{"@type":"City","name":cty,"containedInPlace":{"@type":"State","name":"California"}}}
    facts=''.join(f'<span><strong>{html.escape(a)}:</strong> {html.escape(b)}</span>' for a,b in p['facts'])
    en=''.join(f'<p>{html.escape(x)}</p>' for x in p['d'])
    km=''.join(f'<p>{html.escape(x)}</p>' for x in p['dk'])
    thumbs=''.join(f'<figure class="ph"><img loading="lazy" decoding="async" draggable="false" src="{img(s0,480)[0]}" {gset(s0)} alt="{html.escape(n)}, {cty} – photo {i+2}"><span class="wm">© AngkorLens</span></figure>' for i,s0 in enumerate(ims[1:]))
    others=[SF[(j+m)%len(SF)] for m in range(1,len(SF))]
    more=''.join(f'<a href="/san-francisco-{o["slug"]}.html">{html.escape(o["name"])}</a>' for o in others)
    maps='https://www.google.com/maps/search/?api=1&query='+quote(n+', '+cty+', CA')
    out[f"san-francisco-{p['slug']}.html"]=head(f"{n}, {cty} ({p['km']}) – Photos | AngkorLens",desc,url,ogi,ld)+f'''
<p class="crumb"><a href="/">Home</a> › <a href="/san-francisco.html">San Francisco</a> › {html.escape(n)}</p>
<h1>{html.escape(n)}</h1><p class="km">{html.escape(p['km'])}</p><p class="sub">{html.escape(p['sub'])}</p>
<figure class="ph hero-w">{hero_img(ims[0],html.escape(n)+", "+cty)}<span class="wm">© AngkorLens · Samnang Loy</span></figure>
<p class="by">Photographs by Samnang Loy · AngkorLens</p>
<div class="mapbox" style="margin:6px 0 18px;padding:12px 16px;background:#fff;border:1px solid #E6DCCB;border-radius:14px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px"><span>📍 <strong>{html.escape(n)}</strong>, {cty}, California</span><a href="{maps}" target="_blank" rel="noopener" style="display:inline-block;padding:7px 14px;border-radius:999px;background:#8A5A2B;color:#fff;text-decoration:none;font-weight:700;font-size:14px">Open in Google Maps · បើកផែនទី</a></div>
<section class="story"><div class="facts">{facts}</div>{en}<p class="look"><strong>Look closely:</strong> {html.escape(p['look'])}</p>
<hr><div class="kmtxt">{km}<p class="look"><strong>សូមសង្កេតមើល៖</strong> {html.escape(p['lk'])}</p></div></section>
{PROMO_SF}
<h2 style="font-family:Georgia,serif">More photos · រូបថតបន្ថែម</h2>{('<p class="lockmsg" style="font-weight:700">🎨 These photos of public artworks are shared free, to enjoy. They are not for sale. · រូបថតស្នាដៃសិល្បៈសាធារណៈទាំងនេះ ចែកជូនដោយឥតគិតថ្លៃ សម្រាប់មើល។ មិនមែនសម្រាប់លក់ទេ។</p>' if p.get('free') else '<p class="lockmsg">🔒 Tap any photo to see it full size or buy the original. · ចុចលើរូប ដើម្បីមើលទំហំធំ ឬទិញរូបដើម។</p>')}<div class="grid">{thumbs}</div>
<a class="cta" href="/san-francisco.html">← All San Francisco places</a>
<h2 style="font-family:Georgia,serif;margin-top:34px">More in San Francisco</h2><nav class="more">{more}</nav>
</main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer>'''+('' if p.get('free') else LB)+'</body></html>'
# Shared full-screen moving banner (owner 2026-12-09: Europe, San Francisco and Reno look the same)
HERO_CSS='''<style>html,body{overflow-x:hidden}
.euhero{position:relative;overflow:hidden;width:100vw;margin:6px 0 34px calc(50% - 50vw);height:100vh;height:100svh;min-height:480px;display:flex;align-items:flex-end;background:#151515}
.euhero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.08);transition:opacity 1.2s ease;will-change:transform,opacity}
.euhero img.prev{opacity:1;transition:none}.euhero img.on{z-index:1}
.euhero img.on{opacity:1;animation:eukb 9s ease-out forwards}
@keyframes eukb{from{transform:scale(1)}to{transform:scale(1.08)}}
@media(prefers-reduced-motion:reduce){.euhero img,.euhero img.on{animation:none;transform:none}}
.euhero:after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(0,0,0,.05) 45%,rgba(0,0,0,.62))}
.euhero div{position:relative;z-index:2;padding:34px max(34px,calc(50vw - 670px));color:#fff;max-width:1100px}
.euhero small{letter-spacing:.2em;font-weight:700;font-size:13px}
.euhero h1{color:#fff;margin:6px 0 4px;font-size:clamp(38px,6vw,72px);line-height:1}
.euhero h1 em{font-family:Georgia,serif;color:#F2B880}
.euhero p{margin:10px 0 0;font-size:18px}
@media(max-width:900px){.euhero div{padding:24px}}
</style>'''
HERO_JS='<script>(function(){/* one photo at a time: the new photo fades in over the old one, and nothing moves while the page is hidden (owner 2026-12-11) */var s=document.querySelectorAll(".euhero img"),i=0;if(s.length<2)return;function ld(k){var m=s[k];if(m.dataset.src&&!m.src){m.src=m.dataset.src}}ld(1);setInterval(function(){if(document.hidden)return;var n=(i+1)%s.length;ld(n);ld((n+1)%s.length);if(!s[n].complete||!s[n].naturalWidth)return;for(var k=0;k<s.length;k++)if(k!==i&&k!==n)s[k].classList.remove("on","prev");var o=s[i];o.classList.remove("on");o.classList.add("prev");void s[n].offsetWidth;s[n].classList.add("on");i=n;setTimeout(function(){o.classList.remove("prev")},1300)},6500)})()</script>'
def hero_html(slides,name,ptext):
    ims=''.join((f'<img class="on" src="{img(f,2400)[0].replace('&q=75','&q=85')}" alt="{html.escape(a)}" fetchpriority="high">' if i==0 else f'<img data-src="{img(f,2400)[0].replace('&q=75','&q=85')}" alt="{html.escape(a)}">') for i,(f,a) in enumerate(slides))
    return f'<section class="euhero">{ims}<div><small>EXPLORE</small><h1>Welcome to <em>{html.escape(name)}</em></h1><p>{ptext}</p></div></section>'
SF_SLIDES=[["sf-goldengate-1.jpg","The Golden Gate Bridge"],["sf-painted-1.jpg","The Painted Ladies and the city skyline"],["sf-coit-5.jpg","Downtown San Francisco from Coit Tower"],["sf-lombard-3.jpg","Lombard Street"],["sf-palace-1.jpg","Palace of Fine Arts"],["sf-cityhall-14.jpg","San Francisco City Hall lit up at night"],["sf-teagarden-1.jpg","Japanese Tea Garden"],["sf-goldengate-13.jpg","The Golden Gate Bridge"]]
# Shared coloured sections + one-row scrolling cards (same look as Europe) — owner 2026-12-09
BLK_CSS='''<style>.eublk{display:grid;grid-template-columns:1fr 2.2fr;gap:34px;align-items:start;margin:0 0 50px;padding:30px;border-radius:22px;background:var(--bg);border-left:8px solid var(--ac)}
.eublk .k{color:var(--ac);letter-spacing:.18em;font-weight:800;font-size:13px}
.eublk h2{font-size:clamp(34px,4vw,54px);line-height:1.05;margin:8px 0 14px}
.eublk h2 em{display:block;font-family:Georgia,serif;color:var(--ac)}
.eublk>div{min-width:0}.eusc{position:relative}.euc{display:flex;flex-wrap:nowrap;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding-bottom:10px;-webkit-overflow-scrolling:touch}.euc a{flex:0 0 min(300px,72vw);scroll-snap-align:start}.eunav{position:absolute;top:calc(min(300px,72vw)/2 - 22px);width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.92);box-shadow:0 2px 8px rgba(0,0,0,.25);font-size:26px;line-height:44px;cursor:pointer;color:#222;z-index:2}.eunav.l{left:-10px}.eunav.r{right:-10px}
.euc a{text-decoration:none;color:#221F1C}.euc img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:6px;display:block;background:#e8e0d2}
.euc b{display:block;font-size:21px;margin:12px 0 4px;line-height:1.2;color:#1f1a17}.euc span{display:block;font-size:15px;color:#4a4540}.euc i{display:block;font-style:normal;color:#7A5A1E;font-size:14px;margin-top:4px}
.eublk.c0{--bg:#fbe3df;--ac:#b8321c}.eublk.c1{--bg:#dfeaf8;--ac:#1f5fa8}.eublk.c2{--bg:#e2f1df;--ac:#2f7a2a}.eublk.c3{--bg:#fbf0d6;--ac:#a86a00}.eublk.c4{--bg:#ece2f6;--ac:#6b3fa0}.eublk.c5{--bg:#dcf2f0;--ac:#137a72}.eublk.c6{--bg:#fde4ef;--ac:#b0306a}.eublk.c7{--bg:#e6ebef;--ac:#34566b}.eublk.c8{--bg:#fdeadb;--ac:#c2551a}.eublk.c9{--bg:#e4f3e6;--ac:#4a7a1d}
@media(max-width:900px){.eublk{padding:20px;grid-template-columns:1fr}}
</style>'''
BLK_JS='<script>document.querySelectorAll(".eusc").forEach(function(w){var c=w.querySelector(".euc");function st(){var l=w.querySelector(".l"),r=w.querySelector(".r");l.style.display=c.scrollLeft>5?"":"none";r.style.display=c.scrollLeft+c.clientWidth<c.scrollWidth-5?"":"none"}w.querySelector(".l").onclick=function(){c.scrollBy({left:-c.clientWidth*0.8})};w.querySelector(".r").onclick=function(){c.scrollBy({left:c.clientWidth*0.8})};c.addEventListener("scroll",st);addEventListener("resize",st);st()})</script>'
def blk_card(href,src,alt,name,line,km):
    return f'<a href="{href}"><img loading="lazy" src="{src}" alt="{html.escape(alt)}"><b>{html.escape(name)}</b><span>{html.escape(line)}</span><i>{html.escape(km)}</i></a>'
def blk_section(col,sid,kicker,title,intro,introkm,cards):
    return (f'<section class="eublk c{col}" id="{sid}"><div><div class="k">{html.escape(kicker)}</div><h2>Must-See <em>{html.escape(title)}</em></h2>'
            f'<p>{html.escape(intro)}</p><p class="kmtxt">{html.escape(introkm)}</p></div><div class="eusc"><button class="eunav l" aria-label="Scroll left">‹</button>'
            f'<div class="euc">{cards}</div><button class="eunav r" aria-label="Scroll right">›</button></div></section>')
SF_GROUPS=[
 (0,'golden-gate','THE BAY','Golden Gate & the Marina',['goldengate','palace'],
  'The red bridge over the Golden Gate strait and the Palace of Fine Arts by its lagoon in the Marina District.',
  'ស្ពានពណ៌ក្រហមឆ្លងកាត់ច្រកសមុទ្រ Golden Gate និងវិមានវិចិត្រសិល្បៈក្បែរបឹងរបស់វា នៅសង្កាត់ Marina។'),
 (1,'hills','HILLS & VIEWS','Hills & Views',['lombard','coit','painted','hills','castro'],
  'The winding curves of Lombard Street, the view from Coit Tower, the Victorian houses of Alamo Square, the city seen from Corona Heights Park and the rainbow streets of the Castro.',
  'ផ្លូវកោងៗ Lombard Street ទិដ្ឋភាពពីលើប៉ម Coit Tower ផ្ទះបុរាណ Victorian នៅ Alamo Square ទីក្រុងមើលពីលើសួន Corona Heights និងផ្លូវពណ៌ឥន្ទធនូនៃសង្កាត់ Castro។'),
 (3,'downtown','DOWNTOWN','Downtown, Chinatown & Nob Hill',['ferry','chinatown','california','grace','transamerica','stpatrick'],
  'The Ferry Building on the waterfront, the lanterns of Chinatown, the cable cars on California Street, Grace Cathedral on Nob Hill, the Transamerica Pyramid and St. Patrick\'s Church.',
  'អគារ Ferry Building នៅមាត់សមុទ្រ ចង្កៀងក្រហមនៅសង្កាត់ចិន រថភ្លើងខ្សែកាបនៅផ្លូវ California វិហារ Grace Cathedral លើភ្នំ Nob Hill អគារ Transamerica Pyramid និងវិហារ St. Patrick។'),
 (4,'civic-center','CIVIC CENTER','City Hall',['civic','cityhall','firstbaptist','firstuu'],
  'San Francisco City Hall with its great dome, by day and lit up in colours for Pride at night, the domed First Baptist Church nearby on Market Street, and the stone First Unitarian Universalist Church on Franklin Street.',
  'សាលាក្រុង San Francisco ដែលមានដំបូលមូលធំ ទាំងពេលថ្ងៃ និងពេលយប់ភ្លឺពណ៌ក្នុងពិធីបុណ្យ Pride វិហារ First Baptist ដែលមានដំបូលមូលនៅក្បែរផ្លូវ Market និងវិហារថ្ម First Unitarian Universalist នៅផ្លូវ Franklin។'),
 (8,'wharf','THE NORTHERN WATERFRONT',"Fisherman's Wharf & the Cable Cars",['wharf','cablecars'],
  "The crab sign of Fisherman's Wharf, the walkways of Pier 39 and Alcatraz in the fog, then the cable cars climbing Powell Street to Union Square.",
  'ស្លាកក្ដាមនៃ Fisherman\'s Wharf ផ្លូវដើររបស់ Pier 39 និងកោះ Alcatraz ក្នុងអ័ព្ទ បន្ទាប់មករថភ្លើងខ្សែកាបឡើងផ្លូវ Powell ទៅកាន់ទីលាន Union Square។'),
 (9,'st-ignatius','LONE MOUNTAIN · USF','St. Ignatius Church',['stignatius'],
  'The twin towers and dark dome of St. Ignatius Church on the hilltop campus of the University of San Francisco, and its long, bright nave inside.',
  'ប៉មភ្លោះ និងដំបូលមូលពណ៌ខ្មៅនៃវិហារ St. Ignatius លើកំពូលភ្នំក្នុងបរិវេណសាកលវិទ្យាល័យ University of San Francisco និងសាលវែងភ្លឺស្វាងនៅខាងក្នុង។'),
 (1,'noe-valley','NOE VALLEY',"St. Paul's Church",['stpauls'],
  "The grey granite church of St. Paul's in Noe Valley, with its two dark spires of different heights.",
  'វិហារថ្មក្រានីតពណ៌ប្រផេះ St. Paul នៅ Noe Valley ដែលមានកំពូលប៉មពណ៌ខ្មៅពីរ ខ្ពស់មិនស្មើគ្នា។'),
 (5,'public-art','PUBLIC ART · FREE PHOTOS','Public Art',['publicart'],
  'Modern sculptures in public places: R-Evolution, Cupid\'s Span, the Naga sea serpent, Rabbitwoman and Dogman, and the Lone Sailor. Shared free, not for sale.',
  'រូបចម្លាក់ទំនើបនៅទីសាធារណៈ៖ R-Evolution, Cupid\'s Span, ពស់សមុទ្រ Naga, Rabbitwoman និង Dogman និង The Lone Sailor។ ចែកជូនដោយឥតគិតថ្លៃ មិនមែនសម្រាប់លក់ទេ។'),
 (2,'golden-gate-park','GOLDEN GATE PARK','Golden Gate Park',['teagarden','pavilion','bandshell'],
  'The Japanese Tea Garden, the Chinese Pavilion at Stow Lake and the Music Concourse Bandshell, all inside Golden Gate Park.',
  'សួនតែជប៉ុន ពន្លាចិននៅបឹង Stow Lake និងឆាកតន្ត្រី Music Concourse ដែលសុទ្ធតែស្ថិតនៅក្នុងសួន Golden Gate Park។'),
 (5,'fruitvale','ACROSS THE BAY · OAKLAND','Fruitvale, Oakland',['fruitvalevillage','fruitvalexmas','americanbank','stelizabeth','fruitvalestreets'],
  'Fruitvale is a neighbourhood of Oakland, across the bay from San Francisco, named after the fruit orchards that once grew here. I photographed it in December: Fruitvale Village dressed for Christmas, an old bank, a church with turquoise domes and the busy streets.',
  'Fruitvale ជាសង្កាត់មួយនៃទីក្រុង Oakland នៅត្រើយម្ខាងនៃឈូងសមុទ្រពី San Francisco ដាក់ឈ្មោះតាមចម្ការផ្លែឈើដែលធ្លាប់ដុះនៅទីនេះ។ ខ្ញុំបានថតវានៅខែធ្នូ៖ Fruitvale Village តុបតែងសម្រាប់បុណ្យណូអែល ធនាគារចាស់ វិហារមានដំបូលមូលពណ៌ទឹកសមុទ្រ និងផ្លូវដ៏មមាញឹក។'),
 (6,'berkeley','ACROSS THE BAY · BERKELEY','Berkeley',['sathertower','doelibrary','californiahall','footballplayers','eucalyptusgrove','crescentart','berkeleycampus','downtownberkeley'],
  'Berkeley is a city on the east side of the bay, home of the University of California, Berkeley. I photographed the Campanile among pink magnolias, the Doe Library on its green lawn, the eucalyptus grove, statues and sculptures, and the streets of downtown.',
  'Berkeley ជាទីក្រុងមួយនៅខាងកើតឈូងសមុទ្រ ជាទីតាំងរបស់សាកលវិទ្យាល័យ University of California, Berkeley។ ខ្ញុំបានថតប៉ម Campanile ក្នុងចំណោមផ្កា magnolia ពណ៌ផ្កាឈូក បណ្ណាល័យ Doe លើវាលស្មៅបៃតង ព្រៃ eucalyptus រូបសំណាក និងរូបចម្លាក់ និងផ្លូវនៅកណ្ដាលទីក្រុង។'),
 (7,'san-bruno','SOUTH OF THE CITY · SAN BRUNO','San Bruno',['sanbruno'],
  'San Bruno is a small city on the peninsula south of San Francisco, next to the airport. I walked around El Camino Real and its quiet side streets on a clear December afternoon.',
  'San Bruno ជាទីក្រុងតូចមួយនៅលើឧបទ្វីបខាងត្បូង San Francisco ក្បែរព្រលានយន្តហោះ។ ខ្ញុំបានដើរជុំវិញផ្លូវ El Camino Real និងផ្លូវតូចៗស្ងាត់ៗរបស់វា ក្នុងរសៀលមេឃស្រឡះនៅខែធ្នូ។')]
cards=''.join(f'<a class="c" href="/san-francisco-{p["slug"]}.html"><img loading="lazy" src="{img(f"sf-{p["key"]}-1.jpg",480)[0]}" alt="{html.escape(p["name"])}, San Francisco"><b>{html.escape(p["name"])}</b><i>{html.escape(p["km"])}</i><span>{html.escape(p["sub"])} · {p["n"]} photos</span></a>' for p in SF)
hd='Photographs of San Francisco by Samnang Loy: Golden Gate Bridge, Painted Ladies, Lombard Street, Chinatown, City Hall, Palace of Fine Arts and more, in English and Khmer.'
ld={"@context":"https://schema.org","@type":"CollectionPage","name":"San Francisco Through My Lens","description":hd,"url":SF_URLS[0],
    "hasPart":[{"@type":"TouristAttraction","name":p['name'],"url":f"https://www.angkorlens.com/san-francisco-{p['slug']}.html"} for p in SF]}
_SP={p['key']:p for p in SF}
assert sorted(k for g in SF_GROUPS for k in g[4])==sorted(_SP)
SF_BLOCKS=''.join(blk_section(col,'sf-'+sid,kick,title,intro,ik,''.join(blk_card(f"/san-francisco-{_SP[k]['slug']}.html",img(f"sf-{k}-1.jpg",600)[0],_SP[k]['name']+', '+_SP[k].get('city','San Francisco'),_SP[k]['name'],f"{_SP[k]['sub']} · {_SP[k]['n']} photos",_SP[k]['km']) for k in keys)) for col,sid,kick,title,keys,intro,ik in SF_GROUPS)

# Map of the San Francisco sections (owner 2026-12-10: "put the map also in San Francisco like in Europe")
SF_LL={'golden-gate':[37.8105,-122.4640],'hills':[37.7960,-122.4180],'downtown':[37.7935,-122.4045],'civic-center':[37.7793,-122.4193],
 'golden-gate-park':[37.7700,-122.4700],'fruitvale':[37.7750,-122.2240],'berkeley':[37.8719,-122.2585],'san-bruno':[37.6177,-122.4083],'wharf':[37.8080,-122.4140],'st-ignatius':[37.7767,-122.4527],'noe-valley':[37.7444,-122.4268],'public-art':[37.7946,-122.3935]}
_sfpts=json.dumps([[SF_LL[sid][0],SF_LL[sid][1],title,'#sf-'+sid,len(keys)] for col,sid,kick,title,keys,intro,ik in SF_GROUPS],ensure_ascii=False)
SF_MAP=('<style>.eumap{margin:0 0 44px}.eumap h2{font-family:Georgia,serif}#eumap{height:440px;border-radius:18px;border:1px solid #E6DCCB;background:#e8e0d2}.eublk{scroll-margin-top:12px}html{scroll-behavior:smooth}@media(max-width:900px){#eumap{height:320px}}</style>'
 '<section class="eumap"><h2>Where the photos were taken · ទីតាំងថតរូប</h2><div id="eumap"></div><p class="kmtxt">Tap a pin to jump to that area. · ចុចលើចំណុច ដើម្បីទៅកាន់តំបន់នោះ។</p></section>'
 '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"><script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>'
 '<script>(function(){var P='+_sfpts+';if(!window.L)return;var m=L.map("eumap",{scrollWheelZoom:false});L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:18,attribution:"&copy; OpenStreetMap"}).addTo(m);var b=[];P.forEach(function(p){b.push([p[0],p[1]]);L.circleMarker([p[0],p[1]],{radius:8,color:"#b8321c",fillColor:"#C4472B",fillOpacity:.9,weight:2}).addTo(m).bindPopup("<b>"+p[2]+"</b><br>"+p[4]+" places<br><a href=\\""+p[3]+"\\">See photos →</a>")});m.fitBounds(b,{padding:[25,25]})})()</script>')
out['san-francisco.html']=head('San Francisco Through My Lens – Photos of 15 Places | AngkorLens',hd,SF_URLS[0],img('sf-goldengate-1.jpg',1200)[0],ld)+f'''
<style>main{{max-width:1500px}}.list{{grid-template-columns:repeat(4,1fr);gap:18px}}.c img{{height:auto;aspect-ratio:4/3}}.c b{{font-size:19px}}
@media(max-width:900px){{.list{{grid-template-columns:repeat(2,1fr);gap:12px}}.c b{{font-size:16px}}}}</style>
{HERO_CSS}<p class="crumb"><a href="/">Home</a> › San Francisco</p>
{hero_html(SF_SLIDES,'San Francisco','<strong>San Francisco Through My Lens</strong> · សាន់ហ្វ្រាន់ស៊ីស្កូ តាមកែវថតរបស់ខ្ញុំ<br>'+str(sum(1 for p in SF if 'city' not in p))+' places in San Francisco, California, photographed by Samnang Loy. Tap a place to see its photos and story in English and Khmer.<br>ចុចលើកន្លែងណាមួយ ដើម្បីមើលរូបថត និងរឿងរ៉ាវជាភាសាអង់គ្លេស និងខ្មែរ។')}
{SF_MAP}{BLK_CSS}{SF_BLOCKS}
<a class="cta" href="/">← Back to AngkorLens</a></main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer>{BLK_JS}{HERO_JS}</body></html>'''

exec(open(S+'make_reno.py').read())
exec(open(S+'make_nyc.py').read())
exec(open(S+'make_europe.py').read())
