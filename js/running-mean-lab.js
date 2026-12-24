/* Batch #131: running means of three sequences from a fair coin, an exponential (mean 1) or a standard Cauchy distribution.
   Coin and exponential: finite mean mu and SD sigma, so SD(mean of n) = sigma/sqrt(n).
   Cauchy: no mean; the mean of n observations has the same standard Cauchy distribution for every n.
   "away" is the share of steps after the first tenth of the path at which the running mean moved farther from mu.
   Pure math is exposed on window.esaRunning before any DOM work.
   Bilingual: data-locale="ar" on #esa-running-lab; both pages use the same element IDs. */
(function(){
"use strict";
const DEFAULTS={dist:"coin",n:10000,seed:131},PATHS=3;
const DIST={coin:{mu:0.5,sd:0.5,draw:r=>r()<0.5?1:0},exponential:{mu:1,sd:1,draw:r=>-Math.log(1-r())},cauchy:{mu:null,sd:null,draw:r=>{let u;do{u=r();}while(u===0);return Math.tan(Math.PI*(u-0.5));}}};
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
function valid(dist,n,seed){return Object.prototype.hasOwnProperty.call(DIST,dist)&&Number.isInteger(n)&&n>=100&&n<=100000&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;}
function checkpoints(n){const c=[];for(let p=10;p<n;p*=10)c.push(p);c.push(n);return c;}
function analyze(dist,n,seed){
 if(!valid(dist,n,seed))return null;
 const D=DIST[dist],r=rng(seed),marks=checkpoints(n),grid=new Set(marks),paths=[],at=marks.map(()=>[]);let away=0,steps=0;
 for(let g=0;g<=160;g++)grid.add(Math.round(Math.pow(n,g/160)));
 for(let p=0;p<PATHS;p++){let sum=0,prev=0;const pts=[];
  for(let i=1;i<=n;i++){sum+=D.draw(r);const m=sum/i;
   if(D.mu!==null&&i>n/10){steps++;if(Math.abs(m-D.mu)>Math.abs(prev-D.mu))away++;}
   prev=m;if(grid.has(i))pts.push([i,m]);const k=marks.indexOf(i);if(k>=0)at[k].push(m);}
  paths.push(pts);}
 return {mu:D.mu,marks,at,se:marks.map(m=>D.sd===null?null:D.sd/Math.sqrt(m)),away:D.mu===null?null:away/steps,paths};
}
window.esaRunning={DEFAULTS,valid,analyze};

const root=document.getElementById("esa-running-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل عددًا صحيحًا من المشاهدات من 100 إلى 100,000 وبذرة صحيحة من 1 إلى 2147483646.",
 chart:"المتوسطات الجارية لثلاث متتاليات",
 finite:(m,a)=>"تتركز المسارات الثلاثة حول "+iso("μ = "+m)+"، لكن الاقتراب ليس في كل خطوة: ابتعد المتوسط الجاري عن μ في "+iso(a)+" من الخطوات بعد العُشر الأول.",
 cauchy:"لا يوجد متوسط يُقترب منه: قد تنقل مشاهدة واحدة ضخمة المتوسط الجاري مهما كبر n، فلا ينطبق قانون الأعداد الكبيرة."
}:{
 invalid:"Enter a whole number of observations from 100 to 100,000 and a whole-number seed from 1 to 2147483646.",
 chart:"Running means of three sequences",
 finite:(m,a)=>"The three paths gather around μ = "+m+", but not at every step: the running mean moved away from μ in "+a+" of the steps after the first tenth.",
 cauchy:"There is no mean to approach: one huge observation can move the running mean at any n, so the Law of Large Numbers does not apply."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={dist:$("esa-running-dist"),n:$("esa-running-n"),seed:$("esa-running-seed")};
const status=$("esa-running-status"),body=$("esa-running-table"),svg=$("esa-running-chart"),COLORS=["#2563eb","#b45309","#0f766e"],DASH=["none","7 3","2 3"];
const num=e=>e.value.trim()===""?NaN:Number(e.value),fmt=v=>{const s=Math.abs(v).toFixed(3);return (v<0&&Number(s)!==0?"−":"")+s;},big=v=>String(v).replace(/\B(?=(\d{3})+$)/g,",");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r,n){
 const W=360,H=230,L=40,R=10,T=10,B=26,lim=r.mu===null?[-6,6]:r.mu===0.5?[0,1]:[0,2],clip=v=>Math.max(lim[0],Math.min(lim[1],v));
 const X=i=>L+Math.log(i)/Math.log(n)*(W-L-R),Y=v=>T+(lim[1]-clip(v))/(lim[1]-lim[0])*(H-T-B);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("path",{d:"M"+L+" "+T+"V"+(H-B)+"H"+(W-R),fill:"none",stroke:"currentColor","stroke-opacity":.5}));
 for(const v of [lim[0],(lim[0]+lim[1])/2,lim[1]])svg.appendChild(el("text",{x:L-5,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},(v<0?"−":"")+Math.abs(v)));
 for(let p=1;p<=n;p*=10)svg.appendChild(el("text",{x:X(p),y:H-9,"text-anchor":p===n?"end":"middle","font-size":11,fill:"currentColor"},big(p)));
 if(r.mu!==null)svg.appendChild(el("line",{x1:L,x2:W-R,y1:Y(r.mu),y2:Y(r.mu),stroke:"currentColor","stroke-dasharray":"4 4","data-mu":""}));
 r.paths.forEach((p,i)=>svg.appendChild(el("polyline",{points:p.map(q=>X(q[0]).toFixed(1)+","+Y(q[1]).toFixed(1)).join(" "),fill:"none",stroke:COLORS[i],"stroke-width":1.8,"stroke-dasharray":DASH[i],"data-path":i+1})));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const n=num(F.n),r=analyze(F.dist.value,n,num(F.seed));
 if(!r){status.textContent=TX.invalid;return;}
 r.marks.forEach((m,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.dir="ltr";th.textContent=big(m);tr.appendChild(th);
  for(const v of r.at[i].map(fmt).concat(r.se[i]===null?"—":fmt(r.se[i]))){const td=document.createElement("td");td.dir="ltr";td.textContent=v;tr.appendChild(td);}body.appendChild(tr);});
 draw(r,n);status.textContent=r.mu===null?TX.cauchy:TX.finite(r.mu,(100*r.away).toFixed(0)+"%");
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
$("esa-running-new").addEventListener("click",()=>{const s=num(F.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-running-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
