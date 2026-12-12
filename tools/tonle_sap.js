(function(){
/* Tonle Sap (owner 2026-12-11): one card; inside, a tidy photo grid for each village (Chong Khneas, Mechrey),
   each photo with a Buy button. Clicking a photo also opens the buy popup. */
var R='https://angkorlens-photos.samnangloy01.workers.dev/';
function T(f){return 'https://wsrv.nl/?url='+encodeURIComponent(R+f)+'&w=640&q=82&output=jpg';}
function TH(f){return /^sf-/.test(f)?R+f.replace(/\.jpg$/,'-t.jpg'):T(f);}
var CK=['IMG_7689.JPG','IMG_7683.jpg','IMG_7686.jpg','IMG_7688.jpg','IMG_7690.jpg','IMG_7691.jpg','IMG_7692.jpg','IMG_7696.jpg','IMG_7697.jpg','IMG_7698.jpg'];
var MC=['sf-tonlesap-1.jpg','sf-tonlesap-2.jpg','sf-tonlesap-3.jpg','sf-tonlesap-4.jpg','sf-tonlesap-5.jpg','sf-tonlesap-6.jpg','sf-tonlesap-7.jpg','sf-tonlesap-8.jpg','sf-tonlesap-9.jpg','sf-tonlesap-10.jpg','IMG_7411.jpg','IMG_7412.jpg','IMG_7417.jpg','IMG_7452.jpg','IMG_7453.jpg'];
function e(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');}
var CSS='#altl{position:fixed;inset:0;z-index:120;background:#F6F1E9;overflow-y:auto;display:none;-webkit-overflow-scrolling:touch}#altl.open{display:block}'+
'#altl .tlw{max-width:1180px;margin:0 auto;padding:0 20px 60px}#altl .tlbar{position:sticky;top:0;z-index:2;background:#F6F1E9;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 0;border-bottom:1px solid #e6dccb}'+
'#altl .tlbar h2{margin:0;font:700 26px/1.15 Georgia,serif;color:#221F1C}#altl .tlbar h2 span{display:block;font-size:15px;font-weight:400;line-height:1.5;color:#8A5A2B;margin-top:2px}'+
'#altl .tlx{flex:none;width:42px;height:42px;border-radius:50%;border:0;background:#221F1C;color:#fff;font-size:22px;cursor:pointer}'+
'#altl .tlin{color:#4a4339;font-size:15px;line-height:1.65;max-width:760px;margin:16px 0 4px}'+
'#altl h3{margin:30px 0 4px;font:700 22px/1.2 Georgia,serif;color:#221F1C}#altl h3 small{font-size:15px;font-weight:400;color:#8A5A2B;margin-left:8px}#altl .tlc{color:#8c8478;font-size:13px;margin:0 0 12px}'+
'#altl .tlg{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}'+
'#altl .tlt{margin:0;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 4px 14px rgba(0,0,0,.07)}#altl .tlt img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;cursor:pointer;background:#e9e2d6}'+
'#altl .tlt div{display:flex;align-items:center;justify-content:space-between;padding:9px 12px;font-size:13px;color:#6b6256}'+
'#altl .tlb{border:0;border-radius:999px;background:#C9A55A;color:#221F1C;font-weight:700;font-size:13px;padding:7px 14px;cursor:pointer}#altl .tlb:hover{background:#b8913f}';
function grid(list,name){return '<div class="tlg">'+list.map(function(f,i){return '<figure class="tlt"><img src="'+TH(f)+'" data-buy="'+R+f+'" alt="'+e(name)+', Tonle Sap, Cambodia — photo '+(i+1)+'" loading="lazy" decoding="async"><div><span>'+e(name)+' · '+(i+1)+'</span><button type="button" class="tlb" data-buy="'+R+f+'">Buy · $4.99</button></div></figure>';}).join('')+'</div>';}
function build(){var A=window.ALSF_A||{},D=(A.tonlesap&&A.tonlesap.d)||[];
 return '<div class="tlw"><div class="tlbar"><h2>Floating Villages · Tonle Sap<span>ភូមិបណ្តែតទឹក ទន្លេសាប</span></h2><button type="button" class="tlx" aria-label="Close">×</button></div>'+
 (D[0]?'<p class="tlin">'+e(D[0])+'</p>':'')+
 '<h3>Chong Khneas<small>ចុងឃ្នៀស</small></h3><p class="tlc">'+CK.length+' photos · tap a photo to buy it</p>'+grid(CK,'Chong Khneas')+
 '<h3>Mechrey<small>មេជ្រៃ</small></h3><p class="tlc">'+MC.length+' photos · tap a photo to buy it</p>'+grid(MC,'Mechrey')+'</div>';}
var O=null;
function close(){if(!O)return;O.classList.remove('open');document.body.style.overflow='';if(location.hash==='#tonlesap')history.replaceState(null,'',location.pathname+location.search);}
function open(){if(!O){var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);O=document.createElement('div');O.id='altl';O.setAttribute('role','dialog');O.setAttribute('aria-label','Floating Villages, Tonle Sap');document.body.appendChild(O);
  O.addEventListener('click',function(ev){var b=ev.target.closest('[data-buy]');if(b){if(typeof window.openPhotoMembership==='function')window.openPhotoMembership(b.getAttribute('data-buy'));return;}if(ev.target.closest('.tlx'))close();});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&O.classList.contains('open')){var m=document.getElementById('photoMembershipModal');if(!m||m.classList.contains('hidden'))close();}});}
 O.innerHTML=build();O.scrollTop=0;O.classList.add('open');document.body.style.overflow='hidden';return true;}
function hook(){var o=window.alsfStory;if(o&&!o.__tl){var w=function(k){if(k==='tonlesap'&&open())return;return o.apply(this,arguments);};w.__tl=1;window.alsfStory=w;}
 var oh=window.openHeritageIndexItem;if(typeof oh==='function'&&!oh.__tl){var wh=function(it){if(it&&/^floating village$/i.test(String(it.name||'').trim())&&open())return;return oh.apply(this,arguments);};wh.__tl=1;window.openHeritageIndexItem=wh;}
 function hc(){if(location.hash==='#tonlesap')open();}window.addEventListener('hashchange',hc);setTimeout(hc,300);
 document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href="/#tonlesap"]');if(a&&open()){ev.preventDefault();var r=document.getElementById('alSR');if(r)r.style.display='none';}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',hook);else hook();
})();
