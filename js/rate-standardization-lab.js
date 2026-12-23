/* Batch #125: crude and directly standardized rates for two regions and two age groups.
   Rate in an age group: cases / people. Crude rate: all cases / all people.
   Directly standardized rate with a share w of older people in the standard population:
     (1 - w) * rate(under 65) + w * rate(65 and over).
   A crude rate is the same weighted average with the region's own share of older people as w.
   Pure math is exposed on window.esaRates before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-rates-lab and reuse the same element IDs. */
(function(){
"use strict";
// [people under 65, cases under 65, people 65+, cases 65+]
const PRESETS={same:{a:[8000,24,2000,48],b:[4000,8,6000,120]},cross:{a:[8000,40,2000,30],b:[4000,8,6000,120]}};
const DEFAULTS={preset:"same",share:40},MAX=1000000;
function validRegion(r){return r.length===4&&r.every(Number.isInteger)&&r[0]>=1&&r[2]>=1&&r[0]<=MAX&&r[2]<=MAX&&r[1]>=0&&r[3]>=0&&r[1]<=r[0]&&r[3]<=r[2];}
function region(r,w){
 const young=r[1]/r[0],old=r[3]/r[2],n=r[0]+r[2];
 return {young,old,own:r[2]/n,crude:(r[1]+r[3])/n,standard:(1-w)*young+w*old};
}
// Share of older people at which both standardized rates agree, or null if none lies strictly between 0 and 1.
function crossing(a,b){
 const d0=a.young-b.young,d1=a.old-b.old;if(d0*d1>=0)return null;
 return d0/(d0-d1);
}
function analyze(a,b,share){
 if(!validRegion(a)||!validRegion(b)||!Number.isFinite(share)||share<0||share>100)return null;
 const A=region(a,share/100),B=region(b,share/100);
 return {a:A,b:B,crossing:crossing(A,B)};
}
window.esaRates={PRESETS,DEFAULTS,region,crossing,analyze};

const root=document.getElementById("esa-rates-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل أعدادًا صحيحة: عدد السكان من 1 إلى 1,000,000، والحالات من 0 إلى عدد السكان، وحصة كبار السن بين 0 و100.",
 rows:["أقل من 65","65 فأكثر","المعدل الخام","المعدل المعياري"],chart:"المعدل المعياري للمنطقتين بحسب حصة كبار السن",axis:"حصة كبار السن في المجتمع المعياري (%)",
 higher:(k,x)=>x===0?k+" متساوٍ في المنطقتين":k+" أعلى في المنطقة "+(x>0?"أ":"ب"),crude:"المعدل الخام",standard:"المعدل المعياري",
 cross:v=>" يتبدّل ترتيب المنطقتين عند حصة "+iso(v)+"، فالنتيجة تعتمد على المجتمع المعياري المختار.",
 stable:" ولا يغيّر اختيار المجتمع المعياري هذا الترتيب.",sep:"، و",end:".",up:"تم التحديث: "
}:{
 invalid:"Enter whole numbers: people from 1 to 1,000,000, cases from 0 to the number of people, and a share of older people from 0 to 100.",
 rows:["Under 65","65 and over","Crude rate","Standardized rate"],chart:"Standardized rate of both regions by the share of older people",axis:"older people in the standard population (%)",
 higher:(k,x)=>x===0?k+" is equal in both regions":k+" is higher in Region "+(x>0?"A":"B"),crude:"the crude rate",standard:"the standardized rate",
 cross:v=>" The order of the regions changes at a share of "+v+", so the answer depends on the chosen standard.",
 stable:" No choice of standard changes this order.",sep:", and ",end:".",up:"Updated: "
};
const $=id=>document.getElementById(id);
const fields={a:["esa-rates-a-yn","esa-rates-a-yc","esa-rates-a-on","esa-rates-a-oc"].map($),b:["esa-rates-b-yn","esa-rates-b-yc","esa-rates-b-on","esa-rates-b-oc"].map($)};
const shareIn=$("esa-rates-share"),status=$("esa-rates-status"),body=$("esa-rates-table"),svg=$("esa-rates-chart");
const NS="http://www.w3.org/2000/svg",per=v=>(1000*v).toFixed(1);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(d,w){
 const W=360,H=230,L=40,R=12,T=12,B=38,top=1.08*Math.max(d.a.young,d.a.old,d.b.young,d.b.old,1e-6),X=v=>L+v*(W-L-R),Y=v=>H-B-v*(H-T-B)/top;
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:T,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const v of [0,0.25,0.5,0.75,1])svg.appendChild(el("text",{x:X(v),y:H-B+14,"text-anchor":v===1?"end":"middle","font-size":"11",fill:"currentColor"},String(100*v)));
 for(const v of [0,top/1.08])svg.appendChild(el("text",{x:L-4,y:(Y(v)+4).toFixed(1),"text-anchor":"end","font-size":"11",fill:"currentColor"},per(v)));
 svg.appendChild(el("text",{x:(L+W-R)/2,y:H-6,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.axis));
 svg.appendChild(el("line",{x1:X(w).toFixed(1),x2:X(w).toFixed(1),y1:T,y2:H-B,stroke:"currentColor","stroke-opacity":".45","stroke-dasharray":"2 3"}));
 for(const [k,color,dash] of [["a","#2563eb",""],["b","#b45309","7 4"]]){
  const r=d[k],y=v=>Y((1-v)*r.young+v*r.old).toFixed(1);
  svg.appendChild(el("line",{x1:X(0),x2:X(1),y1:y(0),y2:y(1),stroke:color,"stroke-width":"2.4","stroke-dasharray":dash||"none","data-series":k}));
  svg.appendChild(el("circle",{cx:X(w).toFixed(1),cy:y(w),r:"4.5",fill:color}));
  svg.appendChild(el("rect",{x:(X(r.own)-4.5).toFixed(1),y:(Y(r.crude)-4.5).toFixed(1),width:"9",height:"9",fill:"none",stroke:color,"stroke-width":"2","data-crude":k}));
 }
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const all=[...fields.a,...fields.b,shareIn],num=l=>l.map(e=>Number(e.value));
 const d=all.every(e=>e.value.trim())?analyze(num(fields.a),num(fields.b),Number(shareIn.value)):null;
 if(!d){status.textContent=TX.invalid;return;}
 ["young","old","crude","standard"].forEach((k,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const r of [d.a,d.b]){const td=document.createElement("td");td.textContent=per(r[k]);tr.appendChild(td);}
  body.appendChild(tr);
 });
 draw(d,Number(shareIn.value)/100);
 const sign=v=>Math.abs(v)<1e-12?0:v,ds=sign(d.a.standard-d.b.standard);
 status.textContent=TX.up+TX.higher(TX.crude,sign(d.a.crude-d.b.crude))+TX.sep+TX.higher(TX.standard,ds)+TX.end+(d.crossing!==null?TX.cross((100*d.crossing).toFixed(1)+"%"):ds!==0?TX.stable:"");
}
function load(name){for(const k of ["a","b"])fields[k].forEach((e,i)=>{e.value=String(PRESETS[name][k][i]);});shareIn.value=String(DEFAULTS.share);render();}
[...fields.a,...fields.b,shareIn].forEach(e=>e.addEventListener("change",render));
$("esa-rates-cross").addEventListener("click",()=>load("cross"));
$("esa-rates-reset").addEventListener("click",()=>load("same"));
render();
})();
