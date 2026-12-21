# Europe hub + place pages (owner, 2026-12-08). Run from make_sf.py (uses head, img, out, html, json, quote, S, PROMO, LB, SF_URLS).
EU=json.load(open(S+'europe_places.json'))
_k=PROMO.index('P=[[WS("al-feature-angkor-wat.jpg")');_k=PROMO.index('];',_k)+2
PROMO=PROMO[:_k]+'\nif(/^[/]europe/.test(location.pathname))P=[[WS("eu-strasbourg-cathedral-1.jpg"),"Strasbourg Cathedral","/europe-strasbourg-cathedral.html"],[WS("eu-basel-minster-1.jpg"),"Basel Minster","/europe-basel-basel-minster.html"],[WS("eu-amsterdam-canals-1.jpg"),"Amsterdam canals","/europe-amsterdam-canal-ring.html"],[WS("eu-middle-rhine-marksburg-1.jpg"),"Marksburg Castle","/europe-middle-rhine-marksburg-castle.html"],[WS("eu-strasbourg-river-1.jpg"),"Strasbourg, River Ill","/europe-strasbourg-river-ill.html"],[WS("eu-zaandam-gracht-1.jpg"),"Zaandam","/europe-zaandam-gedempte-gracht.html"],[WS("eu-basel-rathaus-1.jpg"),"Basel Town Hall","/europe-basel-basel-town-hall.html"],[WS("eu-strasbourg-christmas-1.jpg"),"Strasbourg Christmas Market","/europe-strasbourg-christmas-market.html"],[WS("eu-middle-rhine-martinsburg-1.jpg"),"Martinsburg Castle","/europe-middle-rhine-martinsburg-castle.html"],[WS("eu-amsterdam-canals-3.jpg"),"Amsterdam canals","/europe-amsterdam-canal-ring.html"],[WS("eu-strasbourg-saintpierre-4.jpg"),"Saint-Pierre-le-Jeune","/europe-strasbourg-saint-pierre-le-jeune-catholic-church.html"],[WS("eu-basel-spalentor-1.jpg"),"Spalentor, Basel","/europe-basel-spalentor-gate.html"]];'+PROMO[_k:]
EUCSS='''<style>main{max-width:1400px}
.eurow{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin:0 0 44px}
.eurow a{text-decoration:none;color:#221F1C}.eurow img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;display:block;background:#e8e0d2}
.eurow b{display:block;font-size:22px;margin-top:8px}.eurow i{font-style:normal;color:#7A5A1E;font-size:14px}
.eurow .eusoon img{filter:grayscale(1) brightness(.85)}.eurow .eusoon b{color:#8a8173}
.eublk{display:grid;grid-template-columns:1fr 2.2fr;gap:34px;align-items:start;margin:0 0 50px}
.eublk .k{color:#3f7d3a;letter-spacing:.18em;font-weight:800;font-size:13px}
.eublk h2{font-size:clamp(34px,4vw,54px);line-height:1.05;margin:8px 0 14px}
.eublk h2 em{display:block;font-family:Georgia,serif;color:#C4472B}
.eublk>div{min-width:0}.rrtabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.rrtabs button{border:1px solid #C4472B;background:#fff;color:#C4472B;border-radius:20px;padding:7px 14px;font-weight:700;cursor:pointer;font-size:14px}.rrtabs button.on{background:#C4472B;color:#fff}.eusc{position:relative}.euc{display:flex;flex-wrap:nowrap;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding-bottom:10px;-webkit-overflow-scrolling:touch}.euc a{flex:0 0 min(300px,72vw);scroll-snap-align:start}.eunav{position:absolute;top:calc(min(300px,72vw)/2 - 22px);width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.92);box-shadow:0 2px 8px rgba(0,0,0,.25);font-size:26px;line-height:44px;cursor:pointer;color:#222;z-index:2}.eunav.l{left:-10px}.eunav.r{right:-10px}
.euc a{text-decoration:none;color:#221F1C}.euc img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:6px;display:block;background:#e8e0d2}
.euc b{display:block;font-size:21px;margin:12px 0 4px;line-height:1.2}.euc span{display:block;font-size:15px;color:#4a4540}.euc i{display:block;font-style:normal;color:#7A5A1E;font-size:14px;margin-top:4px}
.eublk{padding:30px;border-radius:22px;background:var(--bg);border-left:8px solid var(--ac)}
.eublk .k{color:var(--ac)!important}.eublk h2 em{color:var(--ac)!important}
.eublk .euc b,.eublk .euc h3{color:#1f1a17}
.eublk.c0{--bg:#fbe3df;--ac:#b8321c}.eublk.c1{--bg:#dfeaf8;--ac:#1f5fa8}.eublk.c2{--bg:#e2f1df;--ac:#2f7a2a}
.eublk.c3{--bg:#fbf0d6;--ac:#a86a00}.eublk.c4{--bg:#ece2f6;--ac:#6b3fa0}.eublk.c5{--bg:#dcf2f0;--ac:#137a72}.eublk.c6{--bg:#fde4ef;--ac:#b0306a}.eublk.c7{--bg:#e6ebef;--ac:#34566b}.eublk.c8{--bg:#fdeadb;--ac:#c2551a}.eublk.c9{--bg:#e4f3e6;--ac:#4a7a1d}
html{scroll-behavior:smooth}.eublk{scroll-margin-top:70px}
.eujump{background:#fffaf2ee;backdrop-filter:blur(6px);border:1px solid #E6DCCB;border-radius:14px;padding:10px 14px;margin:0 0 26px;display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center;font-size:14px}
.eujump>b{width:100%;font-size:13px;color:#7A5A1E;letter-spacing:.04em}.eujump div{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.eujump span{font-weight:800;color:#3b332b;margin-right:2px}
.eujump a{padding:4px 10px;border-radius:999px;background:#fff;border:1px solid #E6DCCB;text-decoration:none;color:#221F1C;white-space:nowrap}.eujump a:hover{background:#C4472B;color:#fff}
.eumap{margin:0 0 44px}.eumap h2,.euabout h2{font-family:Georgia,serif}#eumap{height:440px;border-radius:18px;border:1px solid #E6DCCB;background:#e8e0d2}
.euabout{margin:10px 0 40px;padding:28px;border-radius:22px;background:#fff;border:1px solid #E6DCCB}.euabtn{display:flex;flex-wrap:wrap;gap:10px}.euabtn a{padding:9px 14px;border-radius:12px;background:#221F1C;color:#fff;text-decoration:none;font-weight:700;font-size:14px}
@media(max-width:900px){.eujump{position:static;padding:10px}.eujump div{width:100%}#eumap{height:320px}.eunav{display:none}.euabout{padding:20px}}
@media(max-width:900px){.eublk{padding:20px}.eurow{grid-template-columns:repeat(2,1fr)}.eublk{grid-template-columns:1fr}}
</style>'''
EU_URL='https://www.angkorlens.com/europe.html'; SF_URLS.append(EU_URL)
EULB=LB.replace('Unlock Original Temple Photos','Unlock the Original Photo').replace('Support AngkorLens and unlock access to original-resolution temple photographs. Your membership supports heritage documentation and research.','After payment you can download the full-resolution JPG right away, for personal use or printing. Membership unlocks every photo on AngkorLens.').replace('Support Khmer heritage documentation','Support AngkorLens photography').replace('After payment, Samnang Loy will email you within 24 hours.','After payment, the download page opens right away. Questions: WhatsApp +85593496561 or Telegram @samnang676.')
PRICE='<p class="lockmsg">🔒 Tap any photo to see it larger. <strong>Original photo $4.99</strong> – download the full-resolution JPG right after payment. Or every photo: $15/month · $150/year.<br>ចុចលើរូប ដើម្បីមើលធំ។ <strong>រូបដើម $4.99</strong> – ទាញយករូប JPG ទំហំពេញភ្លាមៗ ក្រោយបង់ប្រាក់។ ឬរូបទាំងអស់៖ $15/ខែ · $150/ឆ្នាំ។</p>'
ALL=[]
for c in EU['countries']:
    for ci in c['cities']:
        for p in ci['places']: ALL.append((c,ci,p))
def eufile(ci,p): return f"europe-{ci['key']}-{p['slug']}.html"
def eupics(ci,p): return [f"eu-{ci['key']}-{p['key']}-{i}.jpg" for i in (p.get('pick') or range(1,p['n']+1))]  # optional 'pick': photo numbers to show (others stay in R2)
for j,(c,ci,p) in enumerate(ALL):
    n=p['name']; ims=eupics(ci,p)
    url='https://www.angkorlens.com/'+eufile(ci,p); SF_URLS.append(url)
    desc=p['short']; ogi=img(ims[0],1200)[0]
    ld={"@context":"https://schema.org","@type":"TouristAttraction","name":n,"alternateName":p['km'],"description":desc,"url":url,"image":ogi,
        "containedInPlace":{"@type":"City","name":ci['name'],"containedInPlace":{"@type":"Country","name":c['name']}}}
    facts=''.join(f'<span><strong>{html.escape(a)}:</strong> {html.escape(b)}</span>' for a,b in p['facts'])
    en=''.join(f'<p>{html.escape(x)}</p>' for x in p['d']); km=''.join(f'<p>{html.escape(x)}</p>' for x in p['dk'])
    thumbs=''.join(f'<figure class="ph"><img loading="lazy" decoding="async" draggable="false" src="{img(s0,480)[0]}" {gset(s0)} alt="{html.escape(n)}, {ci["name"]} – photo {i+2}"><span class="wm">© AngkorLens</span></figure>' for i,s0 in enumerate(ims[1:]))
    more=''.join(f'<a href="/{eufile(ci2,o)}">{html.escape(o["name"])}</a>' for (_,ci2,o) in ALL if o is not p and ci2 is ci)
    maps='https://www.google.com/maps/search/?api=1&query='+quote(n+', '+ci['name']+', '+c['name'])
    out[eufile(ci,p)]=head(f"{n}, {ci['name']} ({p['km']}) – Photos | AngkorLens",desc,url,ogi,ld)+f'''
<p class="crumb"><a href="/">Home</a> › <a href="/europe.html">Europe</a> › {html.escape(ci['name'])} › {html.escape(n)}</p>
<h1>{html.escape(n)}</h1><p class="km">{html.escape(p['km'])}</p><p class="sub">{html.escape(p['sub'])} · {html.escape(ci['region'])}</p>
<figure class="ph hero-w">{hero_img(ims[0],html.escape(n)+', '+html.escape(ci['name']))}<span class="wm">© AngkorLens · Samnang Loy</span></figure>
<p class="by">Photographs by Samnang Loy · AngkorLens</p>
<div class="mapbox" style="margin:6px 0 18px;padding:12px 16px;background:#fff;border:1px solid #E6DCCB;border-radius:14px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px"><span>📍 <strong>{html.escape(n)}</strong> · {html.escape(ci['region'])}</span><a href="{maps}" target="_blank" rel="noopener" style="font-weight:700">Open in Google Maps →</a></div>
<section class="story"><div class="facts">{facts}</div>{en}<p style="font-size:14px;color:#6b6258"><em>Sources: {html.escape(p['src'])}</em></p>
<hr><div class="kmtxt">{km}</div></section>
{PROMO}
{'' if p.get('free') or thumbs else PRICE}{'<p class="lockmsg" style="font-weight:700">🕯️ This memorial photo is shared free, in remembrance. It is not for sale. · រូបរំលឹកនេះចែកជូនដោយឥតគិតថ្លៃ ដើម្បីការចងចាំ។ មិនមែនសម្រាប់លក់ទេ។</p>' if p.get('free') else ''}{'<h2 style="font-family:Georgia,serif">More photos · រូបថតបន្ថែម</h2>'+PRICE+'<div class="grid">'+thumbs+'</div>' if thumbs else ''}
<a class="cta" href="/europe.html">← All of Europe</a>
<h2 style="font-family:Georgia,serif;margin-top:34px">More in {html.escape(ci['name'])}</h2><nav class="more">{more}</nav>
</main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer>'''+('' if p.get('free') else EULB)+'</body></html>'
# "The Romantic Rhine": small Middle Rhine towns shown as ONE section on europe.html (owner asked 2026-12-11).
# Place pages and photo names keep their own city keys; only the hub page groups them. Old #eu-<city> links still work.
RRG=['middle-rhine','boppard','stgoar','kestert','oberwesel','bacharach','trechtingshausen']
RRCAT={'castle':['marksburg','martinsburg','lahneck','rheinfels','schoenburg','stahleck','fuerstenberg','burgreichenstein','sooneck'],'view':['lahneckview','along']}
def rrcat(p): return next((k for k,v in RRCAT.items() if p['key'] in v),'town')
def anchor(ci): return 'eu-romantic-rhine' if ci['key'] in RRG else 'eu-'+ci['key']
_rr=[ci for c in EU['countries'] for ci in c['cities'] if ci['key'] in RRG]
# hub
ALLC=[('netherlands','The Netherlands','ហូឡង់'),('belgium','Belgium','បែលហ្សិក'),('germany','Germany','អាល្លឺម៉ង់'),('france','France','បារាំង'),('switzerland','Switzerland','ស្វីស')]
have={c['key']:c for c in EU['countries']}
row=''
for k,nm,kmn in ALLC:
    if k in have:
        ci=have[k]['cities'][0]; p0=ci['places'][0]
        row+=f'<a href="#{anchor(ci)}"><img loading="lazy" src="{img(eupics(ci,p0)[0],600)[0]}" alt="{html.escape(nm)}"><b>{html.escape(nm)}</b><i>{html.escape(kmn)} · {html.escape(" · ".join(x["name"] for x in have[k]["cities"]))}</i></a>'
    else:
        row+=f'<a class="eusoon" href="#" onclick="return false"><img loading="lazy" src="{img(EU["hero"],600)[0]}" alt="{html.escape(nm)}"><b>{html.escape(nm)}</b><i>{html.escape(kmn)} · Photos coming soon</i></a>'
blocks='';_bi=-1
for c in EU['countries']:
    for ci in c['cities']:
        _bi+=1; _cc=ci.get('col',_bi)%10
        if ci['key'] in RRG:
            if ci is not _rr[0]: continue
            cards=''.join(f'<a href="/{eufile(cj,p)}" data-cat="{rrcat(p)}"><img loading="lazy" src="{img(eupics(cj,p)[0],600)[0]}" alt="{html.escape(p["name"])}, {html.escape(cj["name"])}"><b>{html.escape(p["name"])}</b><span>{html.escape(p["short"])}</span><i>{html.escape(cj["name"])} · {html.escape(p["km"])}</i></a>' for cj in _rr for p in cj['places'])
            tabs=''.join(f'<button type="button" data-f="{k}"{" class=on" if k=="all" else ""}>{t}</button>' for k,t in [('all','All'),('castle','Castles · ប្រាសាទ'),('town','Towns · ទីក្រុង'),('view','Views · ទេសភាព')])
            anchors=''.join(f'<span id="eu-{cj["key"]}"></span>' for cj in _rr)
            blocks+=f'''<section class="eublk c{_cc} rrblk" id="eu-romantic-rhine"><div>{anchors}<div class="k">GERMANY</div><h2>The Romantic <em>Rhine</em></h2>
<p>Castles, wine villages and river views on the Middle Rhine between Koblenz and Bingen, photographed from the river ship where I work: {html.escape(", ".join(cj["name"] for cj in _rr))}.</p><p class="kmtxt">ប្រាសាទ ភូមិស្រា និងទេសភាពទន្លេ នៅលើទន្លេ Rhine កណ្តាល ចន្លោះ Koblenz និង Bingen ថតពីកប៉ាល់ទន្លេដែលខ្ញុំធ្វើការ។</p><div class="rrtabs">{tabs}</div></div><div class="eusc"><button class="eunav l" aria-label="Scroll left">‹</button><div class="euc">{cards}</div><button class="eunav r" aria-label="Scroll right">›</button></div></section>'''
            continue
        cards=''.join(f'<a href="/{eufile(ci,p)}"><img loading="lazy" src="{img(eupics(ci,p)[0],600)[0]}" alt="{html.escape(p["name"])}, {html.escape(ci["name"])}"><b>{html.escape(p["name"])}</b><span>{html.escape(p["short"])}</span><i>{html.escape(p["km"])}</i></a>' for p in ci['places'])
        blocks+=f'''<section class="eublk c{_cc}" id="eu-{ci['key']}"><div><div class="k">{html.escape(c['name'].upper())}</div><h2>Must-See <em>{html.escape(ci['name'])}</em></h2>
<p>{html.escape(ci['intro'])}</p><p class="kmtxt">{html.escape(ci['introkm'])}</p></div><div class="eusc"><button class="eunav l" aria-label="Scroll left">‹</button><div class="euc">{cards}</div><button class="eunav r" aria-label="Scroll right">›</button></div></section>'''
JUMP='<nav class="eujump" aria-label="Jump to a city"><b>Jump to a city · ទៅកាន់ទីក្រុង</b>'+''.join('<div><span>'+html.escape(c['name'])+'</span>'+''.join(('<a href="#eu-romantic-rhine">The Romantic Rhine</a>' if ci is _rr[0] else '') if ci['key'] in RRG else f'<a href="#eu-{ci["key"]}">{html.escape(ci["name"])}</a>' for ci in c['cities'])+'</div>' for c in EU['countries'])+'</nav>'
_pts=json.dumps([[ci['ll'][0],ci['ll'][1],ci['name'],'#'+anchor(ci),len(ci['places'])] for c in EU['countries'] for ci in c['cities'] if ci.get('ll')],ensure_ascii=False)
MAP='<section class="eumap"><h2>Where the photos were taken · ទីតាំងថតរូប</h2><div id="eumap"></div><p class="kmtxt">Tap a pin to jump to that city. · ចុចលើចំណុច ដើម្បីទៅកាន់ទីក្រុងនោះ។</p></section><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"><script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script><script>(function(){var P='+_pts+';if(!window.L)return;var m=L.map("eumap",{scrollWheelZoom:false});L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:18,attribution:"&copy; OpenStreetMap"}).addTo(m);var b=[];P.forEach(function(p){b.push([p[0],p[1]]);L.circleMarker([p[0],p[1]],{radius:8,color:"#b8321c",fillColor:"#C4472B",fillOpacity:.9,weight:2}).addTo(m).bindPopup("<b>"+p[2]+"</b><br>"+p[4]+" places<br><a href=\\""+p[3]+"\\">See photos →</a>")});m.fitBounds(b,{padding:[25,25]})})()</script>'
ABOUT='<section class="euabout" id="about"><h2>About the photographer · អំពីអ្នកថតរូប</h2><p><strong>Samnang Loy</strong>: I have always loved taking pictures. A photo keeps a memory and shows that I was there. When I look back at old photos of places I have been, the memories come back.</p><p>I love old buildings and history. I fell deeply in love with Angkor Wat the first time I saw it, and it has stayed in my mind ever since. Cambodia is a country full of history, and I grew up hearing about and seeing temples all the time. That made me want to learn and know more, so I photograph every temple I visit. I can\'t remember exactly when I started. Ever since I had a phone or a camera, my first thought at a temple has been to take a picture and keep it, to look at when I have free time or when I am far from home.</p><p class="kmtxt"><strong>សំណាង ឡយ</strong>៖ ខ្ញុំតែងតែចូលចិត្តថតរូប។ រូបថតរក្សាទុកនូវអនុស្សាវរីយ៍ ហើយបញ្ជាក់ថាខ្ញុំធ្លាប់បានទៅទីនោះ។ ពេលខ្ញុំមើលរូបចាស់ៗ នៃកន្លែងដែលខ្ញុំធ្លាប់ទៅ អនុស្សាវរីយ៍ទាំងនោះក៏ត្រឡប់មកវិញ។</p><p class="kmtxt">ខ្ញុំស្រលាញ់អគារចាស់ៗ និងប្រវត្តិសាស្ត្រ។ ខ្ញុំលង់ស្នេហ៍យ៉ាងជ្រាលជ្រៅ ពេលឃើញប្រាសាទអង្គរវត្តជាលើកដំបូង ហើយវានៅក្នុងចិត្តខ្ញុំជានិច្ច។ កម្ពុជាជាប្រទេសដែលពោរពេញដោយប្រវត្តិសាស្ត្រ ខ្ញុំធំឡើងដោយបានឮ និងឃើញប្រាសាទជាច្រើន។ រឿងនេះធ្វើឲ្យខ្ញុំចង់រៀន និងចង់ដឹងបន្ថែម ដូច្នេះខ្ញុំថតរូបគ្រប់ប្រាសាទដែលខ្ញុំទៅ។ ខ្ញុំមិនចាំច្បាស់ថាចាប់ផ្តើមពីពេលណាទេ។ តាំងពីមានទូរស័ព្ទ ឬកាមេរ៉ា ពេលទៅដល់ប្រាសាទ រឿងដំបូងដែលខ្ញុំគិតគឺថតរូបទុក ដើម្បីមើលពេលទំនេរ ឬពេលនៅឆ្ងាយពីផ្ទះ។</p><p class="euabtn"><a href="/#book-eu1">📚 Books: Rivers, Castles &amp; Old Cities</a><a href="https://wa.me/85593496561" target="_blank" rel="noopener">💬 WhatsApp +855 93 496 561</a><a href="https://t.me/samnang676" target="_blank" rel="noopener">✈️ Telegram @samnang676</a><a href="https://www.instagram.com/samnang_2022" target="_blank" rel="noopener">📷 Instagram</a></p></section>'
_hs=EU.get('hero_slides') or [[EU['hero'],'Europe']]
hd='Photographs of Europe by Samnang Loy: Amsterdam, Rotterdam, Hoorn, Antwerp, Ghent, Cologne, Worms, Koblenz, Frankfurt, Mainz, Oppenheim, Ludwigshafen, Breisach, Rüdesheim, the German castles, Strasbourg, Basel and Lucerne, with history in English and Khmer.'
ld={"@context":"https://schema.org","@type":"CollectionPage","name":"Europe Through My Lens","description":hd,"url":EU_URL,
    "hasPart":[{"@type":"TouristAttraction","name":p['name'],"url":'https://www.angkorlens.com/'+eufile(ci,p)} for (c,ci,p) in ALL]}
out['europe.html']=head('Europe Through My Lens – Photos | AngkorLens',hd,EU_URL,img(EU['hero'],1200)[0],ld)+EUCSS+HERO_CSS+f'''
<p class="crumb"><a href="/">Home</a> › Europe</p>
{hero_html(_hs,'Europe','Rivers, cathedrals and old cities from the Netherlands to Switzerland, photographed by Samnang Loy.<br>ទន្លេ វិហារ និងទីក្រុងចាស់ៗ ពីប្រទេសហូឡង់ ដល់ប្រទេសស្វីស។')}
<div class="eurow">{row}</div>
{JUMP}{MAP}
{blocks}
{ABOUT}
<a class="cta" href="/">← Back to AngkorLens</a></main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer><script>document.querySelectorAll(".rrtabs button").forEach(function(b){{b.onclick=function(){{var f=b.dataset.f,s=b.closest(".rrblk");s.querySelectorAll(".rrtabs button").forEach(function(x){{x.classList.toggle("on",x===b)}});s.querySelectorAll(".euc>a").forEach(function(a){{a.style.display=(f=="all"||a.dataset.cat==f)?"":"none"}});var c=s.querySelector(".euc");c.scrollLeft=0;c.dispatchEvent(new Event("scroll"))}}}});document.querySelectorAll(".eusc").forEach(function(w){{var c=w.querySelector(".euc");function st(){{var l=w.querySelector(".l"),r=w.querySelector(".r");l.style.display=c.scrollLeft>5?"":"none";r.style.display=c.scrollLeft+c.clientWidth<c.scrollWidth-5?"":"none"}}w.querySelector(".l").onclick=function(){{c.scrollBy({{left:-c.clientWidth*0.8}})}};w.querySelector(".r").onclick=function(){{c.scrollBy({{left:c.clientWidth*0.8}})}};c.addEventListener("scroll",st);addEventListener("resize",st);st()}})</script>{HERO_JS}</body></html>'''
