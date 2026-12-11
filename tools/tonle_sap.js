(function(){
/* Tonle Sap (owner 2026-12-11): one card, two floating villages inside, each with its own photos. */
var R='https://angkorlens-photos.samnangloy01.workers.dev/';
function W(f,w){return 'https://wsrv.nl/?url='+encodeURIComponent(R+f)+'&w='+w+'&q=85&output=jpg';}
function U(f,w){return /^sf-/.test(f)?R+(w<900?f.replace(/\.jpg$/,'-t.jpg'):f):W(f,w);}
var CK=['IMG_7689.JPG','IMG_7683.jpg','IMG_7686.jpg','IMG_7688.jpg','IMG_7690.jpg','IMG_7691.jpg','IMG_7692.jpg','IMG_7696.jpg','IMG_7697.jpg','IMG_7698.jpg'];
var MC=['sf-tonlesap-1.jpg','sf-tonlesap-2.jpg','sf-tonlesap-3.jpg','sf-tonlesap-4.jpg','sf-tonlesap-5.jpg','sf-tonlesap-6.jpg','sf-tonlesap-7.jpg','sf-tonlesap-8.jpg','sf-tonlesap-9.jpg','sf-tonlesap-10.jpg','IMG_7411.jpg','IMG_7412.jpg','IMG_7417.jpg','IMG_7452.jpg','IMG_7453.jpg'];
function e(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');}
function hero(bg,h2,km,p,by,last){return '<section class="alst-sl alst-hero"><div class="alst-bg" style="background-image:url('+bg+')"></div><h2>'+e(h2)+'</h2><div class="km">'+km+'</div><p>'+e(p)+'</p>'+(by?'<div class="by">'+e(by)+'</div>':'')+(last?'<button type="button" class="alst-down" data-close="1" style="width:auto;padding:0 18px;border-radius:999px;font-size:15px">Back · ត្រឡប់ក្រោយ</button>':'<button type="button" class="alst-down" aria-label="Next">↓</button>')+'</section>';}
function slide(f,name,i,n,cap){return '<section class="alst-sl"><div class="alst-bg" style="background-image:url('+U(f,600)+')"></div><img src="'+U(f,1600)+'" data-buy="'+U(f,1600)+'" alt="'+e(name)+', Tonle Sap, Cambodia — photo '+i+'" loading="lazy" style="cursor:pointer"><span class="alst-cr">'+e(name)+' · '+i+' / '+n+'</span>'+(cap?'<div class="alst-cap"><h3>'+e(cap[0])+'</h3><p>'+e(cap[1])+'</p></div>':'')+'<button type="button" class="alst-zoom" data-z="'+U(f,2000)+'">⤢ Full size</button></section>';}
function build(){var A=window.ALSF_A||{},T=A.tonlesap||{},D=T.d||[],L=T.l||'';var h='';
 h+=hero(U('IMG_7689.JPG',1600),'Tonle Sap','ទន្លេសាប · ភូមិបណ្តែតទឹក','Two floating villages: Chong Khneas and Mechrey','Photographs by Samnang Loy · Tonle Sap, Cambodia');
 h+=hero(U(CK[0],1600),'Chong Khneas','ភូមិបណ្តែតទឹក ចុងឃ្នៀស',CK.length+' photos','');
 CK.forEach(function(f,i){var c=i===0&&D[0]?['Life on the water',D[0]]:i===1&&D[2]?['Boats',D[2]]:null;h+=slide(f,'Chong Khneas',i+1,CK.length,c);});
 h+=hero(U(MC[0],1600),'Mechrey','ភូមិបណ្តែតទឹក មេជ្រៃ',MC.length+' photos','');
 MC.forEach(function(f,i){var c=i===0&&D[1]?['Rainy season and dry season',D[1]]:i===1&&D[3]?['Look at the roofs',D[3]]:i===2&&L?['Look closely',L]:null;h+=slide(f,'Mechrey',i+1,MC.length,c);});
 h+=hero(U(MC[1],1600),'Tonle Sap','ទន្លេសាប','Chong Khneas · Mechrey','',1);
 return h;}
function open(){var O=document.getElementById('alst'),SC=document.getElementById('alstSc');if(!O||!SC)return false;
 SC.innerHTML=build();SC.scrollTop=0;O.classList.add('open');document.body.style.overflow='hidden';SC.dispatchEvent(new Event('scroll'));return true;}
function hook(){var o=window.alsfStory;if(!o||o.__tl)return;
 var w=function(k){if(k==='tonlesap'&&open())return;return o.apply(this,arguments);};w.__tl=1;window.alsfStory=w;
 var oh=window.openHeritageIndexItem;if(typeof oh==='function'&&!oh.__tl){var wh=function(it){if(it&&/^floating village$/i.test(String(it.name||'').trim())&&open())return;return oh.apply(this,arguments);};wh.__tl=1;window.openHeritageIndexItem=wh;}
 function hc(){if(location.hash==='#tonlesap')open();}window.addEventListener('hashchange',hc);setTimeout(hc,300);
 document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href="/#tonlesap"]');if(a&&open()){ev.preventDefault();var r=document.getElementById('alSR');if(r)r.style.display='none';}});
 var SC=document.getElementById('alstSc');if(SC)SC.addEventListener('click',function(ev){var im=ev.target.closest('img[data-buy]');if(im&&typeof window.openPhotoMembership==='function')window.openPhotoMembership(im.getAttribute('data-buy'));});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',hook);else hook();
})();
