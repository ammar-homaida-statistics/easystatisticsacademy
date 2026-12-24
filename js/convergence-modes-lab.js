/* Batch #130: convergence in probability against almost sure convergence.
   X_n are independent, X_n = 1 with probability 1/n (rule 1) or 1/n^2 (rule 2), otherwise 0.
   Exact products, for 2 <= m <= N:
     P(no 1 in m..N) = (m - 1)/N                      for 1/n,
     P(no 1 in m..N) = (m - 1)(N + 1) / (m N)         for 1/n^2.
   Paths are simulated without a loop over n: given a 1 (or the start) at time a, the time T of the next 1
   satisfies P(T > b) = a/b, or a(b + 1)/((a + 1) b), and is drawn by inversion.
   Pure math is exposed on window.esaModes before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-modes-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
const PATHS=2000,SHOWN=20,DEFAULTS={rule:1,m:100,end:10000,seed:130};
function valid(rule,m,N){return (rule===1||rule===2)&&Number.isInteger(m)&&m>=2&&m<=1000&&Number.isInteger(N)&&N>=m&&N<=1000000;}
function tail(rule,m,N){
 if(!valid(rule,m,N))return null;
 return {at:rule===1?1/m:1/(m*m),later:1-(rule===1?(m-1)/N:(m-1)*(N+1)/(m*N)),limit:rule===1?1:1/m};
}
/* Time of the next 1 after time a, for a uniform draw u in (0, 1); Infinity if there is none. */
function next(rule,a,u){
 if(rule===1)return Math.max(a+1,Math.ceil(a/u));
 const c=a/(a+1);return u<=c?Infinity:Math.max(a+1,Math.ceil(c/(u-c)));
}
function analyze(rule,m,N,seed,paths){
 const t=tail(rule,m,N);
 if(!t||!Number.isInteger(seed)||seed<1||seed>999999)return null;
 const R=paths||PATHS,rand=mulberry32(seed),shown=[];let at=0,later=0;
 for(let r=0;r<R;r++){
  const times=[1];let a=1,hit=false;                     // X_1 = 1 always, because p_1 = 1
  for(;;){let u;do{u=rand();}while(u<=0);a=next(rule,a,u);if(a>N)break;times.push(a);if(a===m)at++;if(a>=m)hit=true;}
  if(hit)later++;
  if(r<SHOWN)shown.push(times);
 }
 return {...t,paths:R,simAt:at/R,simLater:later/R,shown};
}
window.esaModes={DEFAULTS,PATHS,SHOWN,tail,next,analyze};

const root=document.getElementById("esa-modes-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل زمن بداية صحيحًا m من 2 إلى 1000، وزمن نهاية صحيحًا N لا يقل عن m ولا يتجاوز 1,000,000، وبذرة صحيحة من 1 إلى 999999.",
 at:"عند الزمن m",later:"من m إلى N",chart:"أزمنة ظهور القيمة 1 في 20 مسارًا",
 msg:(m,a,N,b)=>"احتمال ظهور 1 عند الزمن "+iso(m)+" هو "+iso(a)+". واحتمال ظهور 1 مرة واحدة على الأقل من "+iso(m)+" إلى "+iso(N)+" هو "+iso(b)+". ",
 one:"وعندما يزداد N يقترب هذا الاحتمال من 1: لا يوجد تقارب شبه مؤكد.",
 two:l=>"وعندما يزداد N يقترب هذا الاحتمال من "+iso("1/m = "+l)+": المسارات تستقر، والتقارب شبه مؤكد."
}:{
 invalid:"Enter a whole-number start time m from 2 to 1000, a whole-number end time N from m to 1,000,000 and a whole-number seed from 1 to 999999.",
 at:"At time m",later:"From m to N",chart:"Times of the ones on 20 paths",
 msg:(m,a,N,b)=>"The chance of a 1 at time "+m+" is "+a+". The chance of at least one 1 from "+m+" to "+N+" is "+b+". ",
 one:"As N grows, this chance approaches 1: there is no almost sure convergence.",
 two:l=>"As N grows, this chance approaches 1/m = "+l+": the paths settle, and convergence is almost sure."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={rule:$("esa-modes-rule"),m:$("esa-modes-m"),end:$("esa-modes-end"),seed:$("esa-modes-seed")};
const status=$("esa-modes-status"),body=$("esa-modes-table"),svg=$("esa-modes-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value);
const fmt=v=>v>0&&v<0.00005?"<0.0001":v>0.99995&&v<1?">0.9999":v.toFixed(4);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r,m,N){
 const W=360,H=230,L=12,Rr=16,T=10,B=36,X=n=>L+Math.log(n)/Math.log(N)*(W-L-Rr),Y=i=>T+(i+0.5)*(H-T-B)/SHOWN;
 svg.appendChild(el("title",{},TX.chart));
 r.shown.forEach((times,i)=>{
  svg.appendChild(el("line",{x1:L,x2:W-Rr,y1:Y(i).toFixed(1),y2:Y(i).toFixed(1),stroke:"currentColor","stroke-opacity":".15"}));
  for(const n of times)svg.appendChild(el("circle",{cx:X(n).toFixed(1),cy:Y(i).toFixed(1),r:"2.8",fill:n>=m?"#b45309":"#2563eb","data-n":n}));
 });
 svg.appendChild(el("line",{x1:X(m).toFixed(1),x2:X(m).toFixed(1),y1:T,y2:H-B,stroke:"currentColor","stroke-width":"1.5","stroke-dasharray":"5 4","data-start":m}));
 for(let n=1;n<=N;n*=10)svg.appendChild(el("text",{x:X(n).toFixed(1),y:H-B+15,"text-anchor":X(n)>W-40?"end":n===1?"start":"middle","font-size":"11",fill:"currentColor"},n>=1e6?"10⁶":n>=1e5?"10⁵":String(n)));
 svg.appendChild(el("text",{x:(L+W-Rr)/2,y:H-5,"text-anchor":"middle","font-size":"11",fill:"currentColor"},"n"));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const rule=Number(F.rule.value),m=num(F.m),N=num(F.end),r=analyze(rule,m,N,num(F.seed));
 if(!r){status.textContent=TX.invalid;return;}
 for(const [name,a,b] of [[TX.at,r.at,r.simAt],[TX.later,r.later,r.simLater]]){
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const v of [a,b]){const td=document.createElement("td");td.dir="ltr";td.textContent=fmt(v);tr.appendChild(td);}
  body.appendChild(tr);
 }
 draw(r,m,N);
 status.textContent=TX.msg(m,fmt(r.at),N.toLocaleString("en-US"),fmt(r.later))+(rule===1?TX.one:TX.two(fmt(r.limit)));
}
for(const k in F)F[k].addEventListener("change",render);
$("esa-modes-new").addEventListener("click",()=>{const s=Number(F.seed.value);F.seed.value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-modes-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
