/* Batch #160: ridge regression with a fixed and with an estimated ridge constant.
   p predictors (centred, length 1) have the same correlation rho, so X'X has the eigenvalues 1 + (p - 1) rho (once) and 1 - rho (p - 1 times).
   Errors are normal with SD 1; the true scaled coefficient vector has length g and lies along the strong direction, along one weak
   direction, or equally along all p directions. In each direction least squares gives N(a, 1/l), and ridge multiplies it by l/(l + k).
   Exact total MSE: sum of (l + k^2 a^2)/(l + k)^2 = variance + squared bias. The formula k = p s^2 / |g_hat|^2 of Hoerl, Kennard and
   Baldwin (1975) is random; its MSE comes from REPS simulated samples with n - p - 1 degrees of freedom for s^2.
   Pure math is exposed on window.esaRidgeChoice before any DOM work. English page only. */
(function(){
"use strict";
const DEFAULTS={p:5,rho:.9,g:4,where:"mixed",n:30,k:.1,seed:160},REPS=4000;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const num=v=>typeof v==="number"&&Number.isFinite(v),between=(v,lo,hi)=>v>=lo&&v<=hi;
const valid=(p,rho,g,where,n,k,seed)=>[p,rho,g,n,k,seed].every(num)&&Number.isInteger(p)&&between(p,2,10)&&between(rho,0,.99)&&between(g,.5,50)&&["strong","weak","mixed"].includes(where)&&Number.isInteger(n)&&between(n,15,200)&&between(k,0,10)&&Number.isInteger(seed)&&between(seed,1,2147483646);
function setting(p,rho,g,where){
 const l=Array.from({length:p},(_,j)=>j?1-rho:1+(p-1)*rho),a=l.map((_,j)=>where==="mixed"?g/Math.sqrt(p):where==="strong"?(j===0?g:0):(j===1?g:0));
 return {l,a};
}
function exact(s,k){let variance=0,bias=0;s.l.forEach((l,j)=>{variance+=l/(l+k)**2;bias+=(k*s.a[j]/(l+k))**2;});return {variance,bias,total:variance+bias};}
function best(s){                                                   // the MSE falls until k = 1 / max a^2, so the search starts there
 const start=1/Math.max(...s.a.map(v=>v*v)),f=t=>exact(s,start*Math.exp(t)).total,T=12,N=2400;let at=0,low=Infinity;
 for(let i=0;i<=N;i++){const v=f(T*i/N);if(v<low){low=v;at=i;}}
 let x=T*Math.max(0,at-1)/N,y=T*Math.min(N,at+1)/N;const q=(Math.sqrt(5)-1)/2;
 for(let i=0;i<70;i++){const c=y-q*(y-x),d=x+q*(y-x);if(f(c)<f(d))y=d;else x=c;}
 return start*Math.exp((x+y)/2);
}
function analyze(p,rho,g,where,n,k,seed){
 if(!valid(p,rho,g,where,n,k,seed))return null;
 const s=setting(p,rho,g,where),u=rng(seed),z=()=>Math.sqrt(-2*Math.log(1-u()))*Math.cos(2*Math.PI*u()),df=n-p-1,ks=[];let ls=0,est=0,closer=0;
 for(let r=0;r<REPS;r++){
  const h=s.l.map((l,j)=>s.a[j]+z()/Math.sqrt(l));let c=0;for(let i=0;i<df;i++)c+=z()**2;
  const kr=p*(c/df)/h.reduce((t,v)=>t+v*v,0);let e0=0,e1=0;
  h.forEach((v,j)=>{e0+=(v-s.a[j])**2;e1+=(v*s.l[j]/(s.l[j]+kr)-s.a[j])**2;});
  ls+=e0;est+=e1;if(e1<e0)closer++;ks.push(kr);
 }
 ks.sort((x,y)=>x-y);const b=best(s);
 return {s,ls:exact(s,0).total,yours:exact(s,k),bestK:b,best:exact(s,b).total,limit:2/Math.max(...s.a.map(v=>v*v)),estimated:est/REPS,simLS:ls/REPS,closer:closer/REPS,median:(ks[REPS/2-1]+ks[REPS/2])/2};
}
window.esaRidgeChoice={DEFAULTS,REPS,valid,setting,exact,best,analyze};

const box=document.getElementById("esa-rchoice-lab");
if(!box)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={};
for(const k in DEFAULTS)E[k]=$("esa-rchoice-"+k);
const status=$("esa-rchoice-status"),body=$("esa-rchoice-table"),svg=$("esa-rchoice-chart");
const read=e=>e.value.trim()===""?NaN:Number(e.value),short=v=>v>=100?v.toFixed(0):v>=1?v.toFixed(2):v.toFixed(3);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
function row(cells){const tr=document.createElement("tr");cells.forEach((v,i)=>{const c=document.createElement(i?"td":"th");if(!i)c.scope="row";c.textContent=v;tr.appendChild(c);});body.appendChild(tr);}
function draw(q,k){
 const top=1.25*q.ls,X=v=>44+(Math.log10(v)+3)/4*286,Y=v=>192-Math.min(v,top)/top*174,grid=Array.from({length:121},(_,i)=>10**(-3+i/30));
 const raw=top/4,unit=10**Math.floor(Math.log10(raw)),step=unit*[1,2,5,10].find(m=>m*unit>=raw);
 for(let i=0;i*step<=top;i++){const v=i*step;el("line",{x1:44,x2:330,y1:Y(v),y2:Y(v),stroke:"#cbd5e1"});el("text",{x:39,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},step>=1?String(Math.round(v)):v.toFixed(1));}
 for(const v of [.001,.01,.1,1,10])el("text",{x:X(v),y:208,"text-anchor":v===10?"end":"middle","font-size":11,fill:"currentColor"},String(v));
 const line=(f,o)=>el("polyline",{points:grid.filter(v=>f(v)<=top).map(v=>X(v).toFixed(1)+","+Y(f(v)).toFixed(1)).join(" "),fill:"none",...o});
 line(v=>exact(q.s,v).variance,{stroke:"#0f766e","stroke-width":2,"stroke-dasharray":"7 4","data-line":"variance"});
 line(v=>exact(q.s,v).bias,{stroke:"#b45309","stroke-width":2,"stroke-dasharray":"2 4","data-line":"bias"});
 line(v=>exact(q.s,v).total,{stroke:"#1d4ed8","stroke-width":3,"data-line":"total"});
 el("line",{x1:44,x2:330,y1:Y(q.ls),y2:Y(q.ls),stroke:"currentColor","stroke-width":1.4});
 if(k>=.001)el("line",{x1:X(k).toFixed(1),x2:X(k).toFixed(1),y1:18,y2:192,stroke:"#64748b","stroke-width":1.6,"data-line":"k"});
 el("text",{x:187,y:226,"text-anchor":"middle","font-size":12,fill:"currentColor"},"ridge constant k (logarithmic axis)");
 svg.setAttribute("aria-label","Total mean squared error against k. Least squares "+short(q.ls)+", smallest value "+short(q.best)+" at k = "+short(q.bestK)+".");
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const k=read(E.k),q=analyze(read(E.p),read(E.rho),read(E.g),E.where.value,read(E.n),k,read(E.seed));
 if(!q){status.textContent="Enter 2 to 10 predictors, a correlation from 0 to 0.99, a length from 0.5 to 50, 15 to 200 cases, k from 0 to 10 and a whole-number seed from 1 to 2147483646.";return;}
 row(["Least squares","0",short(q.ls)]);row(["Your k",short(k),short(q.yours.total)]);row(["Best fixed k",short(q.bestK),short(q.best)]);row(["Formula, k from the data",short(q.median)+" (median)",short(q.estimated)]);
 draw(q,k);
 status.textContent="Every k up to "+short(q.limit)+" is better than least squares in this setting. With k from the formula, the ridge estimate is closer to the truth than least squares in "+(100*q.closer).toFixed(1)+"% of "+REPS+" samples.";
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-rchoice-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-rchoice-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
