/* Batch #146: which model size do adjusted R-squared, AIC and BIC choose, and how good are the fitted values?
   Six orthogonal, centred predictors with variance 1 (divisor n) enter in a fixed order. True slopes: 0.5, 0.3, b, 0, 0, 0; error variance 1.
   With z[j] ~ N(sqrt(n) beta[j], 1) independent and SSE(6) ~ chi-square(n - 7), the model with the first m predictors has
   SSE(m) = SSE(6) + sum of z[j]^2 for j > m. This is the exact joint distribution, so no data set has to be generated.
   Error of a model: sum of squared differences between fitted values and true means, in units of the error variance:
   z0^2 + sum_{j<=m} (z[j] - sqrt(n) beta[j])^2 + sum_{j>m} n beta[j]^2; its mean for a fixed m is m + 1 + n sum_{j>m} beta[j]^2.
   Pure math is exposed on window.esaSelect before any DOM work. English page only. */
(function(){
"use strict";
const DEFAULTS={n:100,b:0.2,seed:146},REPS=2000,P=6,NAMES=["adj","aic","bic"];
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const valid=(n,b,seed)=>[n,b,seed].every(v=>typeof v==="number"&&Number.isFinite(v))&&Number.isInteger(n)&&n>=20&&n<=5000&&b>=0&&b<=1&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
const slopes=b=>[.5,.3,b,0,0,0];
/* Mean error of the model that always uses the first m predictors, m = 0..6. */
const fixed=(n,b)=>Array.from({length:P+1},(_,m)=>m+1+n*slopes(b).slice(m).reduce((a,v)=>a+v*v,0));
/* Index of the smallest value of each criterion; sse[m] belongs to m predictors and m + 1 coefficients. */
function choose(sse,n){
 const low=f=>{let best=0;for(let m=1;m<sse.length;m++)if(f(m)<f(best))best=m;return best;};
 return {adj:low(m=>sse[m]/(n-m-1)),aic:low(m=>n*Math.log(sse[m])+2*m),bic:low(m=>n*Math.log(sse[m])+Math.log(n)*m)};
}
function analyze(n,b,seed){
 if(!valid(n,b,seed))return null;
 const u=rng(seed),normal=()=>Math.sqrt(-2*Math.log(1-u()))*Math.cos(2*Math.PI*u());
 const d=(n-7)/2-1/3,c=1/Math.sqrt(9*d);
 /* Chi-square with n - 7 degrees of freedom: twice a gamma variable, method of Marsaglia and Tsang. */
 const chi=()=>{for(;;){const x=normal(),v=(1+c*x)**3;if(v>0&&Math.log(1-u())<x*x/2+d-d*v+d*Math.log(v))return 2*d*v;}};
 const mu=slopes(b).map(v=>v*Math.sqrt(n)),share={},error={};
 for(const k of NAMES){share[k]=Array(P+1).fill(0);error[k]=0;}
 for(let r=0;r<REPS;r++){
  const z=mu.map(m=>m+normal()),z0=normal(),sse=Array(P+1),loss=Array(P+1);
  sse[P]=chi();for(let m=P-1;m>=0;m--)sse[m]=sse[m+1]+z[m]*z[m];
  for(let m=0;m<=P;m++){let e=z0*z0;for(let j=0;j<P;j++)e+=j<m?(z[j]-mu[j])**2:mu[j]**2;loss[m]=e;}
  const pick=choose(sse,n);for(const k of NAMES){share[k][pick[k]]+=1/REPS;error[k]+=loss[pick[k]]/REPS;}
 }
 return {truth:b>0?3:2,share,error,fixed:fixed(n,b)};
}
window.esaSelect={DEFAULTS,REPS,valid,fixed,choose,analyze};

const root=document.getElementById("esa-sel4-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={n:$("esa-sel4-n"),b:$("esa-sel4-b"),seed:$("esa-sel4-seed")};
const status=$("esa-sel4-status"),body=$("esa-sel4-table"),svg=$("esa-sel4-chart"),LABEL={adj:"adjusted R\u00b2",aic:"AIC",bic:"BIC"},COLOR={adj:"#64748b",aic:"#1d4ed8",bic:"#b45309"};
const read=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
function row(head,cells){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=head;tr.appendChild(th);for(const c of cells){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
function draw(q){
 const X=m=>44+m*42,Y=v=>200-v*170;
 svg.setAttribute("aria-label","Share of 2000 studies in which each criterion chooses 0 to 6 predictors. The true model has "+q.truth+". AIC chooses it in "+pct(q.share.aic[q.truth])+", BIC in "+pct(q.share.bic[q.truth])+".");
 for(const v of [0,.5,1]){el("line",{x1:40,x2:336,y1:Y(v),y2:Y(v),stroke:"#cbd5e1"});el("text",{x:35,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},100*v+"%");}
 el("rect",{x:X(q.truth)-2,y:24,width:40,height:178,fill:"none",stroke:"currentColor","stroke-dasharray":"4 3"});
 for(let m=0;m<=P;m++){NAMES.forEach((k,i)=>{const v=q.share[k][m];el("rect",{x:X(m)+2+i*11,y:Y(v).toFixed(1),width:10,height:(200-Y(v)).toFixed(1),fill:COLOR[k]});});el("text",{x:X(m)+18,y:216,"text-anchor":"middle","font-size":12,fill:"currentColor"},String(m));}
 el("text",{x:188,y:234,"text-anchor":"middle","font-size":12,fill:"currentColor"},"number of predictors chosen");
 NAMES.forEach((k,i)=>{const x=[44,152,214][i];el("rect",{x,y:6,width:10,height:10,fill:COLOR[k]});el("text",{x:x+14,y:15,"font-size":12,fill:"currentColor"},LABEL[k]);});
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const q=analyze(read(E.n),read(E.b),read(E.seed));
 if(!q){status.textContent="Enter a whole number of cases from 20 to 5000, a third slope from 0 to 1 and a whole-number seed from 1 to 2147483646.";return;}
 for(let m=0;m<=P;m++)row(m===q.truth?m+" (true)":String(m),NAMES.map(k=>pct(q.share[k][m])));
 row("Average error",NAMES.map(k=>q.error[k].toFixed(2)));
 draw(q);
 const a=q.share.aic[q.truth],b=q.share.bic[q.truth],e=q.error.bic-q.error.aic;
 status.textContent="The true model has "+q.truth+" predictors. AIC chooses it in "+pct(a)+" of the studies, BIC in "+pct(b)+". Average error: AIC "+q.error.aic.toFixed(2)+", BIC "+q.error.bic.toFixed(2)+", always all six predictors "+q.fixed[P].toFixed(2)+". "+(Math.abs(e)<.1?"The two criteria give about equally good fitted values.":(e>0?"AIC":"BIC")+" gives the better fitted values here.");
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-sel4-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-sel4-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
