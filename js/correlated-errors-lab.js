/* Batch #141: slope of a simple regression with first-order autoregressive errors, for three designs.
   Mean 1 + 2x, normal errors with variance 1 and correlation r^|i-j|, n even; x is a trend, a step at half time, or 0/1 by turns.
   Exact: SD of the least squares slope, usual SE = sqrt(E(s^2)/Sxx), SD of the generalized least squares (GLS) slope with known r.
   Coverage of the 95% intervals: 4000 simulated samples. Usual; Newey-West with lag floor(4(n/100)^(2/9)), Bartlett weights and factor n/(n-2);
   GLS with the true r; GLS with r estimated from the least squares residuals, sum e_i e_(i-1) / sum e_i^2. All use t quantiles with n - 2 df.
   Pure math is exposed on window.esaCorr before any DOM work. Bilingual through data-locale="ar" on #esa-corr-lab. */
(function(){
"use strict";
const DEFAULTS={design:"step",r:0.6,n:40,seed:141},DESIGNS=["trend","step","turns"],REPS=4000;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const valid=(d,r,n,seed)=>DESIGNS.includes(d)&&typeof r==="number"&&Number.isFinite(r)&&Math.abs(r)<=.9&&Number.isInteger(n)&&n>=10&&n<=200&&n%2===0&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
function lgamma(z){const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,.001208650973866179,-.000005395239384953];let y=z,t=z+5.5;t-=(z+.5)*Math.log(t);let s=1.000000000190015;for(const v of c)s+=v/++y;return -t+Math.log(2.5066282746310005*s/z);}
/* 97.5% point of the t distribution: Simpson's rule for the density and bisection. */
function tcrit(df){const k=Math.exp(lgamma((df+1)/2)-lgamma(df/2))/Math.sqrt(df*Math.PI),f=x=>k*Math.pow(1+x*x/df,-(df+1)/2);let a=1.9,b=2.6;
 for(let i=0;i<40;i++){const m=(a+b)/2,N=200,h=m/N;let s=f(0)+f(m);for(let j=1;j<N;j++)s+=f(j*h)*(j%2?4:2);if(s*h/3<.475)a=m;else b=m;}return (a+b)/2;}
const design=(d,n)=>Array.from({length:n},(_,i)=>d==="trend"?i/(n-1):d==="step"?(i<n/2?0:1):i%2);
/* Slope and its variance factor after the transformation that removes a first-order correlation r. */
function gls(x,y,r){
 const n=x.length,c=Math.sqrt(1-r*r);let aa=0,ab=0,bb=0,ay=0,by=0;const A=new Array(n),B=new Array(n),Y=new Array(n);
 for(let i=0;i<n;i++){A[i]=i?1-r:c;B[i]=i?x[i]-r*x[i-1]:c*x[0];Y[i]=i?y[i]-r*y[i-1]:c*y[0];aa+=A[i]*A[i];ab+=A[i]*B[i];bb+=B[i]*B[i];ay+=A[i]*Y[i];by+=B[i]*Y[i];}
 const D=aa*bb-ab*ab,b1=(aa*by-ab*ay)/D,b0=(bb*ay-ab*by)/D;let rss=0;for(let i=0;i<n;i++)rss+=(Y[i]-b0*A[i]-b1*B[i])**2;
 return {b:b1,v:aa/D,s2:rss/(n-2)};      /* v s2 estimates the variance; transformed errors have variance 1 - r^2 */
}
function exact(d,r,n){
 const x=design(d,n),mx=x.reduce((s,v)=>s+v,0)/n,u=x.map(v=>v-mx),S=u.reduce((s,v)=>s+v*v,0);let q=0,j=0;   /* u'Ru and 1'R1 */
 for(let k=0;k<n;k++){let p=0;for(let i=0;i+k<n;i++)p+=u[i]*u[i+k];const w=(k?2:1)*Math.pow(r,k);q+=w*p;j+=w*(n-k);}
 const s2=(n-j/n-q/S)/(n-2);
 return {sd:Math.sqrt(q)/S,se:Math.sqrt(s2/S),gls:Math.sqrt((1-r*r)*gls(x,x,r).v)};
}
function simulate(d,r,n,seed){
 const x=design(d,n),mx=x.reduce((s,v)=>s+v,0)/n,u=x.map(v=>v-mx),S=u.reduce((s,v)=>s+v*v,0),t=tcrit(n-2),L=Math.floor(4*Math.pow(n/100,2/9)),z=rng(seed);
 const hit={usual:0,nw:0,known:0,est:0},y=new Array(n),e=new Array(n),c=Math.sqrt(1-r*r);let sum=0,sq=0;
 const normal=()=>Math.sqrt(-2*Math.log(1-z()))*Math.cos(2*Math.PI*z());
 for(let k=0;k<REPS;k++){
  let err=0,my=0,b=0;for(let i=0;i<n;i++){err=i?r*err+c*normal():normal();y[i]=1+2*x[i]+err;my+=y[i]/n;b+=u[i]*y[i]/S;}
  let rss=0,cross=0;for(let i=0;i<n;i++){e[i]=y[i]-my-b*u[i];rss+=e[i]*e[i];if(i)cross+=e[i]*e[i-1];}
  let m=0;for(let l=0;l<=L;l++){let p=0;for(let i=l;i<n;i++)p+=u[i]*e[i]*u[i-l]*e[i-l];m+=(l?2:1)*(1-l/(L+1))*p;}
  if(Math.abs(b-2)<=t*Math.sqrt(rss/(n-2)/S))hit.usual++;
  if(Math.abs(b-2)<=t*Math.sqrt(m*n/(n-2))/S)hit.nw++;
  const a=gls(x,y,r),f=gls(x,y,cross/rss);
  if(Math.abs(a.b-2)<=t*Math.sqrt(a.v*a.s2))hit.known++;
  if(Math.abs(f.b-2)<=t*Math.sqrt(f.v*f.s2))hit.est++;
  sum+=f.b;sq+=f.b*f.b;
 }
 for(const k in hit)hit[k]/=REPS;
 return {cover:hit,estSD:Math.sqrt(sq/REPS-(sum/REPS)**2)};
}
function analyze(d,r,n,seed){return valid(d,r,n,seed)?Object.assign(exact(d,r,n),simulate(d,r,n,seed)):null;}
window.esaCorr={DEFAULTS,DESIGNS,REPS,valid,tcrit,design,gls,exact,analyze};

const root=document.getElementById("esa-corr-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={design:$("esa-corr-design"),r:$("esa-corr-r"),n:$("esa-corr-n"),seed:$("esa-corr-seed")};
const status=$("esa-corr-status"),body=$("esa-corr-table"),svg=$("esa-corr-chart"),AR=root.dataset.locale==="ar",iso=v=>"\u2066"+v+"\u2069";
const read=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
/* Ratio true SD / usual SE for every correlation from -0.9 to 0.9. */
function draw(d,r,n){
 const f=v=>{const q=exact(d,v,n);return q.sd/q.se;},pts=Array.from({length:37},(_,i)=>[-.9+i/20,f(-.9+i/20)]),hi=Math.max(2,...pts.map(p=>p[1]))*1.08,X=v=>190+v*155,Y=v=>168-v/hi*152,now=f(r);
 svg.setAttribute("aria-label",AR?"الانحراف المعياري الحقيقي للميل مقسومًا على الخطأ المعياري المعتاد، لمعاملات ارتباط من "+iso("\u22120.9")+" إلى 0.9. عند "+iso(String(r).replace("-","\u2212"))+" تكون النسبة "+now.toFixed(2)+".":"True standard deviation of the slope divided by the usual standard error, for correlations from -0.9 to 0.9. At "+r+" the ratio is "+now.toFixed(2)+".");
 el("line",{x1:46,x2:334,y1:168,y2:168,stroke:"currentColor"});el("line",{x1:46,x2:46,y1:10,y2:168,stroke:"currentColor"});
 el("line",{x1:46,x2:334,y1:Y(1),y2:Y(1),stroke:"currentColor","stroke-dasharray":"4 4"});
 for(const p of [-.9,-.5,0,.5,.9])el("text",{x:X(p),y:184,"text-anchor":"middle","font-size":11,fill:"currentColor"},String(p).replace("-","\u2212"));
 el("text",{x:40,y:172,"text-anchor":"end","font-size":11,fill:"currentColor"},"0");el("text",{x:40,y:Y(1)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},"1");el("text",{x:40,y:Y(hi/1.08)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},(hi/1.08).toFixed(1));
 el("text",{x:190,y:202,"text-anchor":"middle","font-size":12,fill:"currentColor"},AR?"ارتباط الأخطاء المتجاورة":"correlation of neighbouring errors");
 el("polyline",{points:pts.map(p=>X(p[0]).toFixed(1)+","+Y(p[1]).toFixed(1)).join(" "),fill:"none",stroke:"#0f766e","stroke-width":2.5});
 el("circle",{cx:X(r),cy:Y(now),r:7,fill:"none",stroke:"#c2410c","stroke-width":3});
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const d=E.design.value,r=read(E.r),n=read(E.n),q=analyze(d,r,n,read(E.seed));
 if(!q){status.textContent=AR?"أدخل ارتباطًا من "+iso("\u22120.9")+" إلى 0.9، وعددًا زوجيًا من المشاهدات من 10 إلى 200، وبذرة صحيحة من 1 إلى 2147483646.":"Enter a correlation from \u22120.9 to 0.9, an even number of observations from 10 to 200 and a whole-number seed from 1 to 2147483646.";return;}
 for(const [name,sd,cover] of [[AR?"المعتادة":"Usual",q.sd,q.cover.usual],[AR?"نيوي\u2013وست":"Newey\u2013West",q.sd,q.cover.nw],[AR?"GLS، r الحقيقي":"GLS, true r",q.gls,q.cover.known],[AR?"GLS، r مقدَّر":"GLS, estimated r",q.estSD,q.cover.est]]){
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const c of [sd.toFixed(3),pct(cover)]){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
 draw(d,r,n);
 const ratio=q.sd/q.se;
 status.textContent=AR?"الخطأ المعياري المعتاد هو "+q.se.toFixed(3)+". والانحراف المعياري الحقيقي هو "+q.sd.toFixed(3)+"، "+(Math.abs(ratio-1)<.02?"وهما متساويان تقريبًا.":"أي "+ratio.toFixed(2)+" من الخطأ المعياري المعتاد، فهذا الخطأ "+(ratio>1?"أصغر مما ينبغي.":"أكبر مما ينبغي.")):"The usual standard error is "+q.se.toFixed(3)+". The true standard deviation is "+q.sd.toFixed(3)+", "+(Math.abs(ratio-1)<.02?"almost the same.":ratio.toFixed(2)+" times the usual standard error, which is too "+(ratio>1?"small.":"large."));
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-corr-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-corr-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
