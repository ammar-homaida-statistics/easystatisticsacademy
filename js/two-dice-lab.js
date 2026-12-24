/* Batch #132: two fair dice. The 36 ordered pairs are equally likely; the 11 sums are not.
   An event is a set of pairs, so its probability is (number of pairs)/36.
   Pure math is exposed on window.esaDice before any DOM work. Bilingual:
   a page may set data-locale="ar" on #esa-dice-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={event:"equal",k:7,n:3600,seed:132};
const EVENTS={equal:(a,b,k)=>a+b===k,atleast:(a,b,k)=>a+b>=k,double:(a,b)=>a===b,six:(a,b)=>a===6||b===6};
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const usesK=e=>e==="equal"||e==="atleast";
function valid(event,k,n,seed){return Object.prototype.hasOwnProperty.call(EVENTS,event)&&(!usesK(event)||(Number.isInteger(k)&&k>=2&&k<=12))&&Number.isInteger(n)&&n>=10&&n<=100000&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;}
function pairs(event,k){const out=[];for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)if(EVENTS[event](a,b,k))out.push([a,b]);return out;}
function analyze(event,k,n,seed){
 if(!valid(event,k,n,seed))return null;
 const list=pairs(event,k),r=rng(seed),sums=new Array(13).fill(0);let hits=0;
 for(let i=0;i<n;i++){const a=1+Math.floor(6*r()),b=1+Math.floor(6*r());sums[a+b]++;if(EVENTS[event](a,b,k))hits++;}
 return {count:list.length,exact:list.length/36,hits,share:hits/n,pairs:list,
  rows:Array.from({length:11},(_,i)=>({sum:i+2,pairs:6-Math.abs(i-5),exact:(6-Math.abs(i-5))/36,share:sums[i+2]/n}))};
}
window.esaDice={DEFAULTS,valid,pairs,analyze};

const root=document.getElementById("esa-dice-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":String(v);
const TX=AR?{
 invalid:"أدخل مجموعًا صحيحًا من 2 إلى 12، وعدد رميات صحيحًا من 10 إلى 100000، وبذرة صحيحة من 1 إلى 2147483646.",
 grid:c=>"شبكة الأزواج الستة والثلاثين. ينتمي إلى الحدث "+iso(c)+" منها",
 result:(c,p,s,n)=>"عدد الأزواج في الحدث: "+iso(c)+" من "+iso(36)+". الاحتمال الدقيق: "+iso(p)+". النسبة في "+iso(n)+" رمية: "+iso(s)+"."
}:{
 invalid:"Enter a whole-number sum from 2 to 12, a whole number of rolls from 10 to 100000 and a whole-number seed from 1 to 2147483646.",
 grid:c=>"Grid of the 36 pairs; "+c+" belong to the event",
 result:(c,p,s,n)=>"Pairs in the event: "+c+" of 36. Exact probability: "+p+". Share in "+n+" rolls: "+s+"."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={event:$("esa-dice-event"),k:$("esa-dice-k"),n:$("esa-dice-n"),seed:$("esa-dice-seed")};
const status=$("esa-dice-status"),body=$("esa-dice-table"),svg=$("esa-dice-grid");
const num=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>(100*v).toFixed(1)+"%",whole=v=>v.toLocaleString("en-US");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r){
 const S=36,L=40,set=new Set(r.pairs.map(p=>p.join()));svg.setAttribute("aria-label",TX.grid(r.count));
 for(let i=1;i<=6;i++){const c=L+(i-0.5)*S;
  svg.appendChild(el("text",{x:c,y:28,"text-anchor":"middle","font-size":14,"font-weight":700,fill:"currentColor"},i));
  svg.appendChild(el("text",{x:24,y:c+5,"text-anchor":"middle","font-size":14,"font-weight":700,fill:"currentColor"},i));}
 for(let a=1;a<=6;a++)for(let b=1;b<=6;b++){const on=set.has(a+","+b),x=L+(b-1)*S,y=L+(a-1)*S;
  svg.appendChild(el("rect",{x:x+2,y:y+2,width:S-4,height:S-4,rx:4,fill:on?"#1d4ed8":"#f1f5f9",stroke:on?"#0f172a":"#94a3b8","stroke-width":on?2.5:1,"data-on":on?1:0}));
  svg.appendChild(el("text",{x:x+S/2,y:y+S/2+5,"text-anchor":"middle","font-size":14,"font-weight":on?700:400,fill:on?"#ffffff":"#334155"},a+b));}
}
function render(){
 body.replaceChildren();svg.replaceChildren();F.k.disabled=!usesK(F.event.value);
 const n=num(F.n),r=analyze(F.event.value,num(F.k),n,num(F.seed));
 if(!r){status.textContent=TX.invalid;return;}
 for(const v of r.rows){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.dir="ltr";th.textContent=v.sum;tr.appendChild(th);
  for(const c of [v.pairs,pct(v.exact),pct(v.share)]){const td=document.createElement("td");td.dir="ltr";td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
 draw(r);status.textContent=TX.result(r.count,pct(r.exact),pct(r.share),whole(n));
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
$("esa-dice-new").addEventListener("click",()=>{const s=num(F.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-dice-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
