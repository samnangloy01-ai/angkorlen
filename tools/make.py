import json,re,html,os
from urllib.parse import quote
# Run from anywhere:  python3 tools/make.py
# Reads tools/*.json, writes temple-*.html, temples.html and sitemap.xml into the repo root.
S=os.path.dirname(os.path.abspath(__file__))+'/'
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
d=json.load(open(S+'temples.json'))
def eng_name(t,s):
    s=s.strip()
    parts=[p.strip() for p in re.split(r'\s+[-–—]\s+',s)]
    if len(parts)>1 and re.search(r'(Century|Period|Possibly|Late|Early|\d)',parts[0]): name=parts[1]
    else: name=parts[0]
    return name.split(' / ')[0].strip()
def slug(n):
    n=re.sub(r'\(.*?\)','',n); n=n.replace('’',"").replace("'","")
    return re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
def plain(h): 
    t=re.sub(r'<br\s*/?>',' ',h); t=re.sub(r'<[^>]+>','',t); return html.unescape(re.sub(r'\s+',' ',t)).strip()
def eng_desc(h):
    p=plain(h)
    sents=re.findall(r'[A-Z][^.!?]{40,}?[.!?]',p)
    for x in sents:
        if sum(c.isascii() for c in x)/len(x)>0.95 and not re.search(r'History|English|Khmer:',x[:20]): return x
    return ''
def img(src,w): 
    u='/'+src.lstrip('/'); return 'https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev'+u,safe='')+'&w=%d&q=75&output=jpg'%w, 'https://angkorlens-photos.samnangloy01.workers.dev'+u
pages={}
for x in d:
    n=eng_name(x['t'],x['s']); sl=slug(n)
    if not sl or not x['i']: continue
    if sl in pages and len(pages[sl]['h'])>=len(x['h']): continue
    x['name']=n; pages[sl]=x
COVER={'preah-khan-kampong-svay':'IMG_0018.JPG'}
EX=json.load(open(S+'extra.json'))
for key,slug_ in (('bakong','bakong-temple'),('banteaysrei','banteay-srei')):
    e=EX[key]
    facts=' · '.join(f'<strong>{html.escape(k)}:</strong> {html.escape(v)}' for k,v in e['f'])
    body=facts+'<br><br>'+'<br><br>'.join(html.escape(x) for x in e['d'])+'<br><br><strong>Look for:</strong> '+html.escape(e['l'])
    sub=next((v for k,v in e['f'] if k in('Where',)),'Cambodia')
    pages[slug_]={'t':e['km'],'s':sub,'name':e['t'],'h':body,'i':[f"sf-{key}-{i}.jpg" for i in range(1,e['n']+1)],'gps':e.get('gps')}
NEW=json.load(open(S+'new_temples.json'))
for e in NEW:
    pages[e['slug']]={'t':e['km'],'s':e['sub'],'name':e['name'],'h':e['h'],'i':e['i'],'gps':e.get('gps')}
for k,c in COVER.items():
    if k in pages: pages[k]['i']=[c]+[i for i in pages[k]['i'] if i!=c]
# Merge duplicate pages: old slug -> kept slug. Old URL becomes a small redirect page.
MERGE={'preah-khan-kampong-svay':'preah-khan-kampong-svay-temple','ta-tout-temple':'ta-tuot-temple','phnom-tompon-temple':'prasat-phnom-tompon'}
MERGE_IMGS={'preah-khan-kampong-svay-temple':['IMG_0018.JPG','01012482.JPG','IMG_0038.JPG','IMG_0045.JPG','IMG_0032.JPG','IMG_64248.jpg',
 'IMG_42487.jpg','IMG_642482.jpg','IMG_42489.jpg','IMG_42481.jpg','IMG_42482.jpg','IMG_42483.jpg','IMG_42484.jpg','sf-pkks-z1.jpg',
 'IMG_42486.jpg','IMG_14248.jpg','IMG_642481.jpg','sf-pkks-z2.jpg','IMG_44248.jpg','IMG_54248.jpg','sf-pkks-1.jpg','sf-pkks-2.jpg','sf-pkks-3.jpg','sf-pkks-4.jpg','sf-pkks-5.jpg','sf-pkks-6.jpg','sf-pkks-7.jpg']}
for old,new in MERGE.items():
    pages.pop(old,None)
    if new in pages and new in MERGE_IMGS: pages[new]['i']=MERGE_IMGS[new]
    open(R+f'temple-{old}.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved – AngkorLens</title>
<link rel="canonical" href="https://www.angkorlens.com/temple-{new}.html"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=/temple-{new}.html"><script>location.replace('/temple-{new}.html'+location.hash)</script></head>
<body><p>This page has moved: <a href="/temple-{new}.html">continue</a>.</p></body></html>''')
# Old Preah Vihear pages (and the 'more' part, removed 2026-12-08): their photos moved into the Preah Vihear group (owner, 2026-12-07). Old URL redirects to the group page.
for old,url in {'preah-vihear':'/group-preah-vihear-group.html','preah-vihear-more':'/group-preah-vihear-group.html'}.items():
    pages.pop(old,None)
    open(R+f'temple-{old}.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved – AngkorLens</title>
<link rel="canonical" href="https://www.angkorlens.com{url}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={url}"><script>location.replace('{url}'+location.hash)</script></head>
<body><p>This page has moved: <a href="{url}">continue</a>.</p></body></html>''')
LB='<style>.photo-membership-overlay{position:fixed;inset:0;z-index:10001;background:rgba(15,23,42,.72);backdrop-filter:blur(5px);display:flex;align-items:center;justify-content:center;padding:18px}.photo-membership-overlay.hidden{display:none}.photo-membership-card{width:min(560px,100%);max-height:92vh;overflow-y:auto;background:#fff;border:1px solid #e5e7eb;border-radius:28px;box-shadow:0 25px 80px rgba(0,0,0,.35);padding:28px}.photo-membership-top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}.photo-membership-badge{display:inline-flex;align-items:center;gap:7px;padding:6px 10px;border-radius:999px;background:#ecfeff;color:#0e7490;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}.photo-membership-close{border:0;background:transparent;color:#737373;font-size:30px;line-height:1;cursor:pointer;padding:2px 7px}.photo-membership-card h2{margin:12px 0 8px;color:#171717;font-size:25px;font-weight:800}.photo-membership-subtitle{margin:0;color:#525252;font-size:14px;line-height:1.6}.photo-membership-preview{margin:20px 0;border-radius:18px;overflow:hidden;background:#f5f5f5;position:relative}.photo-membership-preview img{width:100%;height:220px;object-fit:cover;display:block;filter:blur(3px);transform:scale(1.02);opacity:.72}.photo-membership-preview-lock{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.18)}.photo-membership-lock-circle{width:58px;height:58px;border-radius:50%;background:rgba(17,24,39,.86);color:#fff;display:flex;align-items:center;justify-content:center;font-size:22px}.photo-plan-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}.photo-plan{border:1px solid #e5e7eb;border-radius:18px;padding:18px;background:#fff}.photo-plan.yearly{border-color:#0891b2;box-shadow:0 5px 20px rgba(8,145,178,.10)}.photo-plan h3{margin:0;color:#171717;font-size:15px;font-weight:800}.photo-plan-price{margin:7px 0 12px;color:#0891b2;font-size:25px;font-weight:900}.photo-plan-price span{font-size:12px;color:#737373;font-weight:600}.photo-plan ul{margin:0;padding-left:18px;color:#525252;font-size:12px;line-height:1.75}.photo-pay-btn{width:100%;margin-top:14px;border:0;border-radius:12px;padding:11px 14px;background:#171717;color:#fff;font-size:12px;font-weight:800;letter-spacing:.04em;cursor:pointer}.photo-plan.yearly .photo-pay-btn{background:#0891b2}.photo-pay-btn:hover{opacity:.9}.photo-membership-note{margin:16px 0 0;text-align:center;color:#737373;font-size:11px;line-height:1.5}.photo-membership-note strong{color:#525252}@media(max-width:640px){.photo-membership-card{padding:20px;border-radius:22px}.photo-plan-grid{grid-template-columns:1fr}.photo-membership-preview img{height:180px}}.hidden{display:none!important}</style>\n    <div id="photoMembershipModal" class="photo-membership-overlay hidden" role="dialog" aria-modal="true" aria-labelledby="photoMembershipTitle">\n        <div class="photo-membership-card">\n            <div class="photo-membership-top">\n                <div>\n                    <span class="photo-membership-badge">🔒 Photo Membership</span>\n                    <h2 id="photoMembershipTitle">Unlock Original Temple Photos</h2>\n                    <p class="photo-membership-subtitle">Support AngkorLens and unlock access to original-resolution temple photographs. Your membership supports heritage documentation and research.</p>\n                </div>\n                <button class="photo-membership-close" onclick="closePhotoMembership()" aria-label="Close">&times;</button>\n            </div>\n            <div class="photo-membership-preview">\n                <img id="photoMembershipPreview" src="" alt="Membership photo preview" loading="lazy" decoding="async">\n                <div class="photo-membership-preview-lock"><div class="photo-membership-lock-circle">🔒</div></div>\n            </div>\n            \n            <div class="photo-plan-grid">\n<div class="photo-plan">\n                    <h3>Buy One Picture</h3>\n                    <div class="photo-plan-price">$4.99 <span>/ picture</span></div>\n                    <ul><li>One original-resolution photograph</li><li>Purchase this picture only</li></ul>\n                    <button class="photo-pay-btn" onclick="alPay(\'single\')">Buy This Picture — $4.99</button>\n                </div>\n<div class="photo-plan">\n                    <h3>Monthly Membership</h3>\n                    <div class="photo-plan-price">$15.00 <span>/ month</span></div>\n                    <ul><li>Unlimited photo access</li><li>Original-resolution photographs</li><li>Support Khmer heritage documentation</li></ul>\n                    <button class="photo-pay-btn" onclick="alPay(\'monthly\')">Continue — $15.00/month</button>\n                </div>\n<div class="photo-plan yearly">\n                    <h3>Yearly Membership</h3>\n                    <div class="photo-plan-price">$150.00 <span>/ year</span></div>\n                    <ul><li>Unlimited photo access</li><li>Original-resolution photographs</li><li>Support Khmer heritage documentation</li></ul>\n                    <button class="photo-pay-btn" onclick="alPay(\'yearly\')">Continue — $150.00/year</button>\n                </div>\n        </div>\n            <p class="photo-membership-note"><strong>Secure payment by Stripe.</strong> AngkorLens never sees or stores your card details. After payment, the download page opens right away. Questions: WhatsApp +85593496561 or Telegram @samnang676.</p><script>window.alPay=function(p){};(function(){var L={single:"https://buy.stripe.com/cNi3cx1R6aQWfvjcyt1Jm00",monthly:"https://buy.stripe.com/cNiaEZ2Vaf7c6YNfKF1Jm01",yearly:"https://buy.stripe.com/dRmaEZ7bq8IO82RdCx1Jm02",maps:"https://buy.stripe.com/bJe28t67m2kq5UJbup1Jm03"};function key(s){s=String(s||"");var m=s.match(/[?&]url=([^&]+)/);if(m){try{s=decodeURIComponent(m[1])}catch(e){}}s=s.split("#")[0].split("?")[0];var k=s.split("/").pop()||"";try{k=decodeURIComponent(k)}catch(e){}return k.replace(/-t[.]jpg$/,".jpg")}function g(n){try{return localStorage.getItem(n)}catch(e){return null}}function st(n,v){try{localStorage.setItem(n,v)}catch(e){}}function member(){return +(g("al_member_until")||0)>Date.now()}function bought(k){try{return JSON.parse(g("al_bought")||"[]").indexOf(k)>=0}catch(e){return false}}var H="www.angkorlens.com";function okk(k){return/^[A-Za-z0-9 ._()-]+[.](jpe?g|png)$/i.test(k)}window.alPay=function(p,k0){var u=L[p];if(!u)return;var r=location.pathname;if(!/^[/][A-Za-z0-9._-]*$/.test(r))r="/";var k="";if(p==="single"){k=k0||window.alPhotoKey||"";if(!k){var i=document.getElementById("photoMembershipPreview");k=key(i&&i.getAttribute("src"))}if(!okk(k))k=""}if(location.hostname!==H){window.location.href="https://"+H+r+"?alpay="+encodeURIComponent(p)+(k?"&alk="+encodeURIComponent(k):"");return}st("al_ret",r);if(p==="single"){if(k){st("al_buy",k);u+="?client_reference_id="+encodeURIComponent(k.replace(/[^A-Za-z0-9_-]/g,"_").slice(0,190))}else{try{localStorage.removeItem("al_buy")}catch(e){}}}window.location.href=u};(function(){try{var q=new URLSearchParams(location.search),p=q.get("alpay");if(p&&L[p]&&location.hostname===H){var k=q.get("alk")||"";try{history.replaceState(null,"",location.pathname)}catch(e){}if(p!=="single"||okk(k))window.alPay(p,k)}}catch(e){}})();function dl(k){var m=document.getElementById("photoMembershipModal");if(!m)return;var d=document.getElementById("alDl");if(!k||!(member()||bought(k))){if(d)d.style.display="none";return}if(!d){d=document.createElement("div");d.id="alDl";d.style.cssText="margin:14px 0;padding:14px 16px;border-radius:14px;background:#ecfdf5;border:1px solid #a7f3d0;text-align:center";var c=m.querySelector(".photo-plan-grid");if(c)c.parentNode.insertBefore(d,c);else m.firstElementChild.appendChild(d)}d.style.display="block";d.innerHTML="";var t=document.createElement("div");t.style.cssText="font-weight:700;color:#065f46;margin-bottom:8px";t.textContent=member()?"✅ Member — download this photo · សមាជិក អាចទាញយករូបនេះ":"✅ You bought this photo · អ្នកបានទិញរូបនេះ";var a=document.createElement("a");a.href="https://angkorlens-photos.samnangloy01.workers.dev/"+encodeURIComponent(k)+"?dl=1";a.setAttribute("download","AngkorLens-"+k);a.textContent="Download photo · ទាញយករូប";a.style.cssText="display:inline-block;padding:10px 20px;border-radius:999px;background:#047857;color:#fff;font-weight:700;text-decoration:none";d.appendChild(t);d.appendChild(a)}function wrap(){var o=window.openPhotoMembership;if(typeof o!=="function"||o.alW)return;var w=function(src){window.alPhotoKey=key(src);var r=o.apply(this,arguments);dl(window.alPhotoKey);return r};w.alW=1;window.openPhotoMembership=w}wrap();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",wrap);window.addEventListener("load",wrap);})();</script>\n        </div>\n<script>\n(function(){var m=document.getElementById(\'photoMembershipModal\');\nwindow.openPhotoMembership=function(src){document.getElementById(\'photoMembershipPreview\').src=src||\'\';var n=document.getElementById(\'photoComingSoon\');if(n)n.style.display=\'none\';m.classList.remove(\'hidden\');document.body.style.overflow=\'hidden\';};\nwindow.closePhotoMembership=function(){m.classList.add(\'hidden\');document.body.style.overflow=\'\';};\nwindow.startMembershipCheckout=function(){var n=document.getElementById(\'photoComingSoon\');if(n){n.style.display=\'block\';n.scrollIntoView({behavior:\'smooth\',block:\'nearest\'});}};\nm.addEventListener(\'click\',function(e){if(e.target===m)closePhotoMembership();});\ndocument.addEventListener(\'keydown\',function(e){if(e.key===\'Escape\')closePhotoMembership();});\ndocument.querySelectorAll(\'.ph\').forEach(function(el){el.addEventListener(\'click\',function(){var i=el.querySelector(\'img\');openPhotoMembership(i?i.currentSrc||i.src:\'\');});});\ndocument.addEventListener(\'contextmenu\',function(e){if(e.target.closest(\'.ph\'))e.preventDefault();});\ndocument.addEventListener(\'dragstart\',function(e){if(e.target.tagName===\'IMG\')e.preventDefault();});\n})();\n</script>'
ALCSS='.al-h{color:#2b2722;line-height:1.75;font-size:15.5px}.al-h .al-kt{font-family:"Noto Serif Khmer","Noto Sans Khmer",serif;font-size:24px;font-weight:700;line-height:1.5;color:#221f1c}.al-h .al-en{font-size:15px;color:#8a5a2b;font-weight:600;letter-spacing:.01em;margin:2px 0 16px}.al-h .al-facts{display:grid;grid-template-columns:1fr;gap:0;margin:0 0 22px;border:1px solid #eadfcd;border-radius:14px;background:#fffdf8;overflow:hidden}.al-h .al-facts>div{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;padding:9px 14px;border-top:1px solid #f1e8da}.al-h .al-facts>div:first-child{border-top:0}.al-h dt{font-weight:600;font-size:13.5px;color:#5b4a36}.al-h dt span{font-weight:400;color:#9a8670}.al-h dd{margin:0;font-size:14.5px}.al-h .al-lang{display:flex;align-items:center;gap:12px;margin:26px 0 6px;font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a5a2b}.al-h .al-lang.al-km{text-transform:none;letter-spacing:0;font-size:15px}.al-h .al-lang::after{content:"";flex:1;height:1px;background:#eadfcd}.al-h h4{font-size:15px;font-weight:700;color:#221f1c;margin:16px 0 4px}.al-h p{margin:0 0 6px;text-align:left}.al-h .al-km{font-family:"Noto Sans Khmer",sans-serif;line-height:1.95}@media(max-width:600px){.al-h .al-facts>div{grid-template-columns:1fr;gap:2px}}'
CSS='''*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans Khmer",sans-serif;background:#F6F1E7;color:#221F1C;line-height:1.7}
a{color:#7A5A1E}header{background:#221F1C;padding:14px 16px}header a{color:#C9A55A;text-decoration:none;font-family:Georgia,serif;letter-spacing:.18em;text-transform:uppercase;font-size:18px}
main{max-width:960px;margin:0 auto;padding:28px 16px 60px}.crumb{font-size:14px;margin:0 0 10px}h1{font-family:Georgia,serif;font-size:clamp(28px,5vw,42px);line-height:1.15;margin:0 0 6px}
.km{color:#7A5A1E;font-size:20px;margin:0 0 4px}.sub{color:#6b625a;margin:0 0 22px}.hero{width:100%;max-height:70vh;object-fit:contain;background:#e8e0d2;border-radius:18px;display:block}
.story{background:#fff;border-radius:18px;padding:22px 20px;margin:24px 0;font-size:16px;overflow-wrap:anywhere}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}
.grid img{width:100%;height:200px;object-fit:cover;border-radius:12px;display:block;background:#e8e0d2}.by{color:#6b625a;font-size:14px;margin:8px 0 0}.cta{display:inline-block;margin-top:26px;background:#C9A55A;color:#221F1C;font-weight:700;text-decoration:none;padding:12px 22px;border-radius:999px}
.more{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.more a{border:1px solid #d6cbb8;border-radius:999px;padding:6px 12px;text-decoration:none;font-size:14px}
footer{text-align:center;color:#6b625a;font-size:14px;padding:24px 16px}
.ph{position:relative;margin:0;cursor:pointer;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none}.ph img{pointer-events:none}
.ph::after{content:"";position:absolute;inset:0}.wm{position:absolute;right:10px;bottom:8px;color:rgba(255,255,255,.85);font-size:12px;text-shadow:0 1px 3px rgba(0,0,0,.7);pointer-events:none;z-index:1}
.lk img{filter:blur(6px) saturate(.8);transform:scale(1.08)}.lk{overflow:hidden;border-radius:12px}.lock{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:30px;z-index:1;background:rgba(34,31,28,.25)}
.lockmsg{background:#fff;border-radius:12px;padding:10px 14px;color:#5a4316}.lbbox{background:#fff;color:#221F1C;border-radius:20px;max-width:560px;width:100%;padding:26px 22px;position:relative;text-align:left}
.lbbox h2{font-family:Georgia,serif;margin:4px 0 8px}.lbk{color:#7A5A1E;font-weight:800;letter-spacing:.12em;font-size:12px;margin:0}.lbbox .lbx{color:#221F1C;font-size:32px;top:8px;right:12px}
@media print{.ph img{display:none}}
.lb{position:fixed;inset:0;background:rgba(15,13,11,.94);z-index:50;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:16px}.lb[hidden]{display:none}
.lb img{max-width:100%;max-height:68vh;object-fit:contain;border-radius:10px}.lbx{position:absolute;top:10px;right:14px;background:none;border:0;color:#fff;font-size:40px;cursor:pointer;line-height:1}
.lbt{margin:0 0 14px;font-size:15px;color:#4E4740}.plans{display:flex;flex-direction:column;gap:8px}
.plans button{background:#C9A55A;color:#221F1C;border:0;border-radius:999px;padding:10px 16px;font-weight:700;cursor:pointer;font-size:14px}.plans button:hover{background:#E2C98F}
.soon{background:#fff7e6;color:#5a4316;border-radius:12px;padding:12px 14px;margin:12px 0 0;font-size:14px;text-align:left}.soon[hidden]{display:none}.soon a{color:#7A5A1E}
/* Full-width photo wall: 4 per row, whole photos, nothing cut (owner 2026-12-16) */main .grid{display:block!important;column-count:4;column-gap:12px;width:calc(100vw - 40px);max-width:none;margin-left:calc(50% - 50vw + 20px);margin-right:0}main .grid>.ph{break-inside:avoid;margin:0 0 12px;display:block}main .grid img{min-height:180px;width:100%!important;height:auto!important;aspect-ratio:auto!important;object-fit:contain!important;border-radius:12px}@media(max-width:900px){main .grid{column-count:2;column-gap:8px;width:calc(100vw - 16px);margin-left:calc(50% - 50vw + 8px)}main .grid>.ph{margin-bottom:8px}}html,body{overflow-x:clip}'''

# Map box + "5 free temple maps" limit (only for pages that have a 'gps' field in new_temples.json)
def mapbox(k,g):
    note=f' <span style="color:#7a6a55;font-size:13px">({html.escape(g["note"])})</span>' if g.get('note') else ''
    return (f'<div class="mapbox" style="margin:6px 0 18px;padding:12px 16px;background:#fff;border:1px solid #E6DCCB;border-radius:14px;">'
            f'<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;">'
            f'<span>📍 <strong>GPS · ទីតាំង:</strong> {html.escape(g["dms"])}{note}</span>'
            f'<a class="mapbtn" data-slug="{k}" href="https://www.google.com/maps?q={g["lat"]},{g["lon"]}" target="_blank" rel="noopener" '
            f'style="display:inline-block;padding:7px 14px;border-radius:999px;background:#8A5A2B;color:#fff;text-decoration:none;font-weight:700;font-size:14px;">Open in Google Maps · បើកផែនទី</a></div>'
            f'<div id="mapLeft" style="margin-top:6px;color:#7a6a55;font-size:12px"></div></div>')
MAPGATE = """<div id="mapPayModal" class="photo-membership-overlay hidden" role="dialog" aria-modal="true" aria-labelledby="mapPayTitle"><div class="photo-membership-card">
<div class="photo-membership-top"><div><span class="photo-membership-badge">🗺️ Temple Maps</span><h2 id="mapPayTitle">Unlock all temple maps</h2>
<p class="photo-membership-subtitle">You have used your 5 free temple maps. Unlock the GPS map for every AngkorLens temple with one payment.<br>អ្នកបានប្រើផែនទីឥតគិតថ្លៃគ្រប់ ៥ ប្រាសាទហើយ។ បង់ម្តង ដើម្បីប្រើផែនទីប្រាសាទទាំងអស់។</p></div>
<button class="photo-membership-close" onclick="closeMapPay()" aria-label="Close">&times;</button></div>

<div class="photo-plan yearly" style="margin-top:18px"><h3>All Temple Maps</h3><div class="photo-plan-price">$10.99 <span>/ one time</span></div>
<ul><li>GPS map for every temple</li><li>Use as many times as you like</li><li>Support Khmer heritage documentation</li></ul>
<button class="photo-pay-btn" onclick="try{localStorage.setItem('al_maps_ret',location.pathname)}catch(e){}alPay('maps')">Unlock all maps — $10.99</button></div>
<p class="photo-membership-note"><strong>Secure payment by Stripe.</strong> AngkorLens never sees or stores your card details. After payment, the download page opens right away. Questions: WhatsApp +85593496561 or Telegram @samnang676.</p><script>window.alPay=function(p){};(function(){var L={single:"https://buy.stripe.com/cNi3cx1R6aQWfvjcyt1Jm00",monthly:"https://buy.stripe.com/cNiaEZ2Vaf7c6YNfKF1Jm01",yearly:"https://buy.stripe.com/dRmaEZ7bq8IO82RdCx1Jm02",maps:"https://buy.stripe.com/bJe28t67m2kq5UJbup1Jm03"};function key(s){s=String(s||"");var m=s.match(/[?&]url=([^&]+)/);if(m){try{s=decodeURIComponent(m[1])}catch(e){}}s=s.split("#")[0].split("?")[0];var k=s.split("/").pop()||"";try{k=decodeURIComponent(k)}catch(e){}return k.replace(/-t[.]jpg$/,".jpg")}function g(n){try{return localStorage.getItem(n)}catch(e){return null}}function st(n,v){try{localStorage.setItem(n,v)}catch(e){}}function member(){return +(g("al_member_until")||0)>Date.now()}function bought(k){try{return JSON.parse(g("al_bought")||"[]").indexOf(k)>=0}catch(e){return false}}var H="www.angkorlens.com";function okk(k){return/^[A-Za-z0-9 ._()-]+[.](jpe?g|png)$/i.test(k)}window.alPay=function(p,k0){var u=L[p];if(!u)return;var r=location.pathname;if(!/^[/][A-Za-z0-9._-]*$/.test(r))r="/";var k="";if(p==="single"){k=k0||window.alPhotoKey||"";if(!k){var i=document.getElementById("photoMembershipPreview");k=key(i&&i.getAttribute("src"))}if(!okk(k))k=""}if(location.hostname!==H){window.location.href="https://"+H+r+"?alpay="+encodeURIComponent(p)+(k?"&alk="+encodeURIComponent(k):"");return}st("al_ret",r);if(p==="single"){if(k){st("al_buy",k);u+="?client_reference_id="+encodeURIComponent(k.replace(/[^A-Za-z0-9_-]/g,"_").slice(0,190))}else{try{localStorage.removeItem("al_buy")}catch(e){}}}window.location.href=u};(function(){try{var q=new URLSearchParams(location.search),p=q.get("alpay");if(p&&L[p]&&location.hostname===H){var k=q.get("alk")||"";try{history.replaceState(null,"",location.pathname)}catch(e){}if(p!=="single"||okk(k))window.alPay(p,k)}}catch(e){}})();function dl(k){var m=document.getElementById("photoMembershipModal");if(!m)return;var d=document.getElementById("alDl");if(!k||!(member()||bought(k))){if(d)d.style.display="none";return}if(!d){d=document.createElement("div");d.id="alDl";d.style.cssText="margin:14px 0;padding:14px 16px;border-radius:14px;background:#ecfdf5;border:1px solid #a7f3d0;text-align:center";var c=m.querySelector(".photo-plan-grid");if(c)c.parentNode.insertBefore(d,c);else m.firstElementChild.appendChild(d)}d.style.display="block";d.innerHTML="";var t=document.createElement("div");t.style.cssText="font-weight:700;color:#065f46;margin-bottom:8px";t.textContent=member()?"✅ Member — download this photo · សមាជិក អាចទាញយករូបនេះ":"✅ You bought this photo · អ្នកបានទិញរូបនេះ";var a=document.createElement("a");a.href="https://angkorlens-photos.samnangloy01.workers.dev/"+encodeURIComponent(k)+"?dl=1";a.setAttribute("download","AngkorLens-"+k);a.textContent="Download photo · ទាញយករូប";a.style.cssText="display:inline-block;padding:10px 20px;border-radius:999px;background:#047857;color:#fff;font-weight:700;text-decoration:none";d.appendChild(t);d.appendChild(a)}function wrap(){var o=window.openPhotoMembership;if(typeof o!=="function"||o.alW)return;var w=function(src){window.alPhotoKey=key(src);var r=o.apply(this,arguments);dl(window.alPhotoKey);return r};w.alW=1;window.openPhotoMembership=w}wrap();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",wrap);window.addEventListener("load",wrap);})();</script></div></div>
<script>(function(){var K='al_maps_v1',U='al_maps_unlocked',F=5,m=document.getElementById('mapPayModal'),b=document.querySelector('.mapbtn'),L=document.getElementById('mapLeft');
function get(){try{var a=JSON.parse(localStorage.getItem(K)||'[]');return Array.isArray(a)?a:[]}catch(e){return []}}
function save(a){try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}}
function un(){try{return localStorage.getItem(U)==='1'}catch(e){return false}}
window.closeMapPay=function(){m.classList.add('hidden');document.body.style.overflow='';};
function openPay(){m.classList.remove('hidden');document.body.style.overflow='hidden';}
if(!b)return;var s=b.getAttribute('data-slug');
function upd(){var a=get();if(un()||a.indexOf(s)>=0){L.textContent=(un()&&location.hash==='#maps-unlocked')?'✅ All temple maps unlocked — thank you! · ផែនទីទាំងអស់បានបើកហើយ សូមអរគុណ!':'';return}var r=Math.max(0,F-a.length);L.textContent=r>0?(r+' of '+F+' free temple maps left · នៅសល់ផែនទីឥតគិតថ្លៃ '+r+'/'+F):'Your 5 free temple maps are used · ផែនទីឥតគិតថ្លៃ ៥ អស់ហើយ';}
b.addEventListener('click',function(e){var a=get();if(un()||a.indexOf(s)>=0)return;if(a.length<F){a.push(s);save(a);setTimeout(upd,300);return}e.preventDefault();openPay();});
m.addEventListener('click',function(e){if(e.target===m)closeMapPay();});document.addEventListener('keydown',function(e){if(e.key==='Escape')closeMapPay();});upd();})();</script>"""

# Sharp hero (srcset for retina) + fast thumbnails (use the small -t.jpg file directly when it exists)
PROMO=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'promo.html'),encoding='utf-8').read().rstrip('\n')
import subprocess as _sp
try: REPO=set(_sp.run(['git','-C',R,'ls-tree','-r','--name-only','HEAD'],capture_output=True,text=True).stdout.split())
except Exception: REPO=set()
def heroq(src,w):
    return 'https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev/'+src.lstrip('/'),safe='')+'&w=%d&q=85&output=jpg'%w
def thumbq(src):
    t=src.lstrip('/').rsplit('.',1)[0]+'-t.jpg'
    if t in REPO: return 'https://angkorlens-photos.samnangloy01.workers.dev/'+t
    return 'https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev/'+src.lstrip('/'),safe='')+'&w=600&q=80&output=jpg'
def gset(src):  # sharp photos for the full-width 4-per-row wall (owner 2026-12-16)
    return f'srcset="{heroq(src,600)} 600w, {heroq(src,900)} 900w, {heroq(src,1400)} 1400w" sizes="(max-width:900px) 50vw, 25vw" onload="this.style.minHeight=0"'
FB="onerror=\"if(!this.dataset.f){this.dataset.f=1;this.src=this.dataset.o}\""
out={}
keys=sorted(pages)
for k in keys:
    x=pages[k]; n=x['name']; km=x['t'].strip(); sub=x['s'].strip()
    desc=eng_desc(x['h']) or f"Photographs and history of {n}, a Khmer temple site in Cambodia, by Samnang Loy."
    desc=desc[:155]
    url=f'https://www.angkorlens.com/temple-{k}.html'
    h0,o0=img(x['i'][0],900)
    ogi=img(x['i'][0],1200)[0]
    def lockurl(s0): return 'https://wsrv.nl/?url='+quote('https://angkorlens-photos.samnangloy01.workers.dev/'+s0.lstrip('/'),safe='')+'&w=60&blur=8&q=40&output=jpg'
    rest=x['i'][1:]
    thumbs=''
    if rest: thumbs+=f'<figure class="ph"><img loading="lazy" decoding="async" draggable="false" src="{thumbq(rest[0])}" {gset(rest[0])} alt="{html.escape(n)} photo 2"><span class="wm">© AngkorLens</span></figure>'
    thumbs+=''.join(f'<figure class="ph"><img loading="lazy" decoding="async" draggable="false" src="{thumbq(s0)}" {gset(s0)} alt="{html.escape(n)} photo {i+3}"><span class="wm">© AngkorLens</span></figure>' for i,s0 in enumerate(rest[1:]))
    nlock=max(0,len(rest)-1)
    idx=keys.index(k); others=[keys[(idx+j)%len(keys)] for j in range(1,7)]
    more=''.join(f'<a href="/temple-{o}.html">{html.escape(pages[o]["name"])}</a>' for o in others)
    ld={"@context":"https://schema.org","@type":"TouristAttraction","name":n,"alternateName":km,"description":desc,"url":url,"image":ogi,"isAccessibleForFree":True,"touristType":"Cultural heritage","containedInPlace":{"@type":"Country","name":"Cambodia"}}
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(n)} ({html.escape(km)}) – Photos &amp; History | AngkorLens</title>
<meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}"><link rel="icon" href="/favicon.ico">
<meta property="og:title" content="{html.escape(n)} – AngkorLens"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{ogi}"><meta property="og:url" content="{url}"><meta property="og:type" content="article">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><style>{CSS}{ALCSS if 'al-h' in x['h'] else ''}</style><script>/* Google tag GTM-KRG6W6QM: loads only after the visitor accepts cookies */
function alLoadGA(){{if(window.alGA)return;window.alGA=1;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=GTM-KRG6W6QM';document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments);}};gtag('js',new Date());}}
try{{if(localStorage.getItem('angkorLensCookieConsent')==='accepted')alLoadGA();}}catch(e){{}}
document.addEventListener('DOMContentLoaded',function(){{var c;try{{c=localStorage.getItem('angkorLensCookieConsent')}}catch(e){{}}if(c==='accepted'||c==='dismissed')return;
var b=document.createElement('div');b.id='alCookieBar';b.setAttribute('role','dialog');b.setAttribute('aria-label','Cookie notice');
b.style.cssText='position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;max-width:640px;margin:0 auto;background:#fff;color:#221F1C;border:1px solid #e5ded2;border-radius:14px;box-shadow:0 8px 30px rgba(0,0,0,.15);padding:12px 14px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;font:14px/1.45 -apple-system,Segoe UI,Roboto,sans-serif';
b.innerHTML='<span style="flex:1 1 260px">We use cookies to see how visitors use AngkorLens. See our <a href="/privacy.html#cookies" style="color:#7A5A1E;text-decoration:underline">cookie policy</a>.</span><span style="display:flex;gap:8px"><button type="button" id="alCkClose" style="border:1px solid #ccc;background:#fff;border-radius:999px;padding:7px 14px;cursor:pointer;font:inherit">Close</button><button type="button" id="alCkOk" style="border:0;background:#221F1C;color:#fff;border-radius:999px;padding:7px 16px;cursor:pointer;font:inherit">Accept</button></span>';
document.body.appendChild(b);
function set(v){{try{{localStorage.setItem('angkorLensCookieConsent',v)}}catch(e){{}}b.remove();if(v==='accepted')alLoadGA();}}
document.getElementById('alCkOk').onclick=function(){{set('accepted')}};document.getElementById('alCkClose').onclick=function(){{set('dismissed')}};}});</script></head><body>
<header><a href="/">AngkorLens</a></header><main>
<p class="crumb"><a href="/">Home</a> › <a href="/temples.html">Temple guides</a> › {html.escape(n)}</p>
<h1>{html.escape(n)}</h1><p class="km">{html.escape(km)}</p><p class="sub">{html.escape(sub)}</p>
<figure class="ph hero-w"><img class="hero" draggable="false" fetchpriority="high" src="{heroq(x['i'][0],1400)}" srcset="{heroq(x['i'][0],900)} 900w, {heroq(x['i'][0],1400)} 1400w, {heroq(x['i'][0],2000)} 2000w" sizes="(max-width:960px) 100vw, 928px" alt="{html.escape(n)}, Cambodia"><span class="wm">© AngkorLens · Samnang Loy</span></figure>
<p class="by">Photographs by Samnang Loy · AngkorLens</p>
{mapbox(k,x['gps']) if x.get('gps') else ''}<section class="story">{x['h']}</section>
{PROMO}
<h2 style="font-family:Georgia,serif">More photos · រូបថតបន្ថែម</h2><p class="lockmsg">🔒 Tap any photo to see it full size or buy the original. · ចុចលើរូប ដើម្បីមើលទំហំធំ ឬទិញរូបដើម។</p><div class="grid">{thumbs}</div>
<a class="cta" href="/">← Explore all of AngkorLens</a>
<h2 style="font-family:Georgia,serif;margin-top:34px">More temples</h2><nav class="more">{more}</nav>
</main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer>'''+(MAPGATE if x.get('gps') else '')+LB+'''</body></html>'''
    out[f'temple-{k}.html']=page
# index page
cards=''.join(f'<a class="c" href="/temple-{k}.html"><img loading="lazy" src="{img(pages[k]["i"][0],480)[0]}" data-o="{img(pages[k]["i"][0],480)[1]}" {FB} alt="{html.escape(pages[k]["name"])}"><b>{html.escape(pages[k]["name"])}</b><span>{html.escape(pages[k]["t"].strip())}</span></a>' for k in keys)
# Map of all temples with GPS (owner 2026-12-10: map on the temples page, pins with Google Maps directions)
_tpts=json.dumps([[pages[k]['gps']['lat'],pages[k]['gps']['lon'],pages[k]['name'],k] for k in keys if pages[k].get('gps')],ensure_ascii=False).replace('</','<\\/')
TMAP=('<!--TMAP--><style>.tmap{margin:0 0 30px}.tmap h2{font-family:Georgia,serif}#tmap{height:480px;border-radius:18px;border:1px solid #E6DCCB;background:#e8e0d2}@media(max-width:900px){#tmap{height:360px}}</style>'
 '<section class="tmap"><h2>Temple map · ផែនទីប្រាសាទ</h2><div id="tmap"></div><p class="kmtxt">Tap a pin to see the temple, open its page or get directions in Google Maps. · ចុចលើចំណុច ដើម្បីមើលប្រាសាទ បើកទំព័ររបស់វា ឬរកផ្លូវក្នុង Google Maps។</p></section>'
 '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"><script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>'
 '<script>(function(){var P='+_tpts+';if(!window.L)return;var m=L.map("tmap",{scrollWheelZoom:false});L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:18,attribution:"&copy; OpenStreetMap"}).addTo(m);var b=[];function e(t){var d=document.createElement("div");d.textContent=t;return d.innerHTML}P.forEach(function(p){b.push([p[0],p[1]]);L.circleMarker([p[0],p[1]],{radius:6,color:"#8A5A2B",fillColor:"#C4472B",fillOpacity:.9,weight:2}).addTo(m).bindPopup("<b>"+e(p[2])+"</b><br><a href=\\"/temple-"+p[3]+".html\\">See photos &amp; history →</a><br><a href=\\"https://www.google.com/maps?q="+p[0]+","+p[1]+"\\" target=\\"_blank\\" rel=\\"noopener\\">📍 Directions in Google Maps</a>")});m.fitBounds(b,{padding:[20,20]})})()</script><!--/TMAP-->')
out['temples.html']=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Khmer Temple Guides – {len(keys)} Temples in Cambodia | AngkorLens</title>
<meta name="description" content="Photo guides to {len(keys)} ancient Khmer temples across Cambodia, from Preah Vihear and Koh Ker to Preah Khan Kampong Svay, photographed by Samnang Loy.">
<link rel="canonical" href="https://www.angkorlens.com/temples.html"><link rel="icon" href="/favicon.ico"><style>{CSS}
.list{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px}}.c{{background:#fff;border-radius:16px;overflow:hidden;text-decoration:none;color:#221F1C}}.c img{{width:100%;height:160px;object-fit:cover;display:block;background:#e8e0d2}}.c b{{display:block;padding:10px 12px 0;font-family:Georgia,serif}}.c span{{display:block;padding:0 12px 12px;color:#7A5A1E;font-size:14px}}</style><script>/* Google tag GTM-KRG6W6QM: loads only after the visitor accepts cookies */
function alLoadGA(){{if(window.alGA)return;window.alGA=1;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=GTM-KRG6W6QM';document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments);}};gtag('js',new Date());}}
try{{if(localStorage.getItem('angkorLensCookieConsent')==='accepted')alLoadGA();}}catch(e){{}}
document.addEventListener('DOMContentLoaded',function(){{var c;try{{c=localStorage.getItem('angkorLensCookieConsent')}}catch(e){{}}if(c==='accepted'||c==='dismissed')return;
var b=document.createElement('div');b.id='alCookieBar';b.setAttribute('role','dialog');b.setAttribute('aria-label','Cookie notice');
b.style.cssText='position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;max-width:640px;margin:0 auto;background:#fff;color:#221F1C;border:1px solid #e5ded2;border-radius:14px;box-shadow:0 8px 30px rgba(0,0,0,.15);padding:12px 14px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;font:14px/1.45 -apple-system,Segoe UI,Roboto,sans-serif';
b.innerHTML='<span style="flex:1 1 260px">We use cookies to see how visitors use AngkorLens. See our <a href="/privacy.html#cookies" style="color:#7A5A1E;text-decoration:underline">cookie policy</a>.</span><span style="display:flex;gap:8px"><button type="button" id="alCkClose" style="border:1px solid #ccc;background:#fff;border-radius:999px;padding:7px 14px;cursor:pointer;font:inherit">Close</button><button type="button" id="alCkOk" style="border:0;background:#221F1C;color:#fff;border-radius:999px;padding:7px 16px;cursor:pointer;font:inherit">Accept</button></span>';
document.body.appendChild(b);
function set(v){{try{{localStorage.setItem('angkorLensCookieConsent',v)}}catch(e){{}}b.remove();if(v==='accepted')alLoadGA();}}
document.getElementById('alCkOk').onclick=function(){{set('accepted')}};document.getElementById('alCkClose').onclick=function(){{set('dismissed')}};}});</script></head><body>
<header><a href="/">AngkorLens</a></header><main><p class="crumb"><a href="/">Home</a> › Temple guides</p>
<h1>Khmer Temple Guides</h1><p class="km">មគ្គុទ្ទេសក៍ប្រាសាទខ្មែរ</p><p class="sub">{len(keys)} temples photographed by Samnang Loy, each with history in English and Khmer.</p>
{TMAP}<div class="list">{cards}</div></main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer></body></html>'''
exec(open(S+'make_sf.py').read())
for f,c in out.items(): open(R+f,'w').write(c)
sm=['https://www.angkorlens.com/','https://www.angkorlens.com/temples.html','https://www.angkorlens.com/collection-explore.html','https://www.angkorlens.com/collection-favorite.html','https://www.angkorlens.com/collection-book3.html','https://www.angkorlens.com/privacy.html']+[f'https://www.angkorlens.com/temple-{k}.html' for k in keys]+SF_URLS
open(R+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{__import__('datetime').date.today().isoformat()}</lastmod></url>\n' for u in sm)+'</urlset>\n')
print(len(out),'pages written')
