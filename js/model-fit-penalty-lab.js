/* Batch #110: R-squared, adjusted R-squared, AIC and BIC as pure-noise predictors are added.
   Data are simulated from y = 2 + 1.5*x1 + e with x1, e and the noise predictors z1..zK all
   independent standard normal (seeded mulberry32 + Box-Muller, so results are reproducible).
   Nested least-squares fits (intercept, x1, z1, ..., zj) are obtained in one pass of modified
   Gram-Schmidt: each new orthonormal column removes its projection from the running residual,
   so RSS_j is available for every model in the path.
   Gaussian log-likelihood at the MLE: lnL = -n/2*(ln(2*pi) + ln(RSS/n) + 1).
   Parameters counted: k = (number of predictors p) + 1 intercept + 1 error variance.
   AIC = 2k - 2lnL, BIC = k*ln(n) - 2lnL. Adjusted R2 = 1 - (1-R2)(n-1)/(n-p-1).
   Pure math is exposed on window.esaModelFitPenalty before any DOM work. Bilingual:
   a page may set data-locale="ar" on #esa-mfp-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function normalStream(seed){
 const u=mulberry32(seed);let spare=null;
 return function(){
  if(spare!==null){const s=spare;spare=null;return s;}
  let a;do{a=u();}while(a<=0);const b=u(),r=Math.sqrt(-2*Math.log(a));
  spare=r*Math.sin(2*Math.PI*b);return r*Math.cos(2*Math.PI*b);
 };
}
// Columns: x1 then z1..zK (each length n), and y. Generated column by column in a fixed order.
function simulate(n,K,seed){
 const z=normalStream(seed),col=()=>Array.from({length:n},()=>z());
 const x1=col(),e=col(),noise=[];for(let j=0;j<K;j++)noise.push(col());
 const y=x1.map((v,i)=>2+1.5*v+e[i]);
 return {y,cols:[x1].concat(noise)};
}
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
// RSS of the nested fits: intercept only, then adding cols[0], cols[1], ... in order.
function rssPath(y,cols){
 const n=y.length,ybar=y.reduce((s,v)=>s+v,0)/n;
 let r=y.map(v=>v-ybar);const Q=[Array(n).fill(1/Math.sqrt(n))],out=[dot(r,r)];
 for(const c of cols){
  let v=c.slice();
  for(let pass=0;pass<2;pass++)for(const q of Q){const h=dot(q,v);for(let i=0;i<n;i++)v[i]-=h*q[i];}
  const nv=Math.sqrt(dot(v,v));
  if(!(nv>1e-10*Math.sqrt(dot(c,c))))return null; // collinear column
  v=v.map(x=>x/nv);Q.push(v);
  const h=dot(v,r);for(let i=0;i<n;i++)r[i]-=h*v[i];
  out.push(Math.max(0,dot(r,r)));
 }
 return out;
}
function criteria(rss,tss,n,p){
 const r2=1-rss/tss,adj=1-(1-r2)*(n-1)/(n-p-1);
 const lnL=-n/2*(Math.log(2*Math.PI)+Math.log(rss/n)+1),k=p+2;
 return {p,rss,r2,adj,lnL,k,aic:2*k-2*lnL,bic:k*Math.log(n)-2*lnL};
}
const MINN=10,MAXN=500,MAXK=20;
function valid(n,K,seed){
 return Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isInteger(K)&&K>=1&&K<=MAXK&&n-(K+1)-1>=2&&
  Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function analyze(n,K,seed){
 if(!valid(n,K,seed))return null;
 const d=simulate(n,K,seed),path=rssPath(d.y,d.cols);if(!path)return null;
 const tss=path[0],rows=[];
 for(let p=1;p<path.length;p++)rows.push(criteria(path[p],tss,n,p));
 const best=key=>rows.reduce((b,r,i)=>(key==="adj"?r[key]>rows[b][key]:r[key]<rows[b][key])?i:b,0);
 return {n,K,seed,rows,best:{adj:best("adj"),aic:best("aic"),bic:best("bic")}};
}
const DEFAULTS={n:30,K:10,seed:110};
window.esaModelFitPenalty={mulberry32,normalStream,simulate,rssPath,criteria,analyze,valid,DEFAULTS,MINN,MAXN,MAXK};

const root=document.getElementById("esa-mfp-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n بين 10 و500، وعددًا من متنبئات الضجيج بين 1 و20، على أن تبقى درجتا حرية على الأقل للبواقي، وبذرة عددًا صحيحًا من 1 إلى 999999.",
 model:p=>p===1?"x₁ فقط":"x₁ + "+(p-1)+" ضجيج",
 best:"الأفضل",
 chart:"R² و R² المعدَّل بحسب عدد المتنبئات",
 legendR2:"R²",legendAdj:"R² المعدَّل",
 updated:(n,K,a,b,c)=>"تم التحديث: n = "+n+" و"+K+" متنبئات ضجيج. يختار R² المعدَّل النموذج ذا p = "+a+"، ويختار AIC النموذج ذا p = "+b+"، ويختار BIC النموذج ذا p = "+c+"."
}:{
 invalid:"Enter n from 10 to 500, 1 to 20 noise predictors with at least 2 residual degrees of freedom left, and a whole-number seed from 1 to 999999.",
 model:p=>p===1?"x₁ only":"x₁ + "+(p-1)+" noise",
 best:"best",
 chart:"R² and adjusted R² by number of predictors",
 legendR2:"R²",legendAdj:"Adjusted R²",
 updated:(n,K,a,b,c)=>"Updated: n = "+n+", "+K+" noise predictors. Adjusted R² picks p = "+a+", AIC picks p = "+b+", BIC picks p = "+c+"."
};
const $=id=>document.getElementById(id);
const nIn=$("esa-mfp-n"),kIn=$("esa-mfp-k"),sIn=$("esa-mfp-seed"),status=$("esa-mfp-status"),body=$("esa-mfp-table"),svg=$("esa-mfp-chart");
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function cell(tr,v,tag){const c=document.createElement(tag||"td");c.textContent=v;tr.appendChild(c);return c;}
function draw(rows){
 svg.replaceChildren();
 const W=360,H=200,L=40,R=10,Tp=10,B=30,P=rows.length;
 const lo=Math.min(0,...rows.map(r=>r.adj)),hi=1;
 const x=i=>L+(P===1?0:i*(W-L-R)/(P-1)),y=v=>Tp+(hi-v)*(H-Tp-B)/(hi-lo);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:y(lo),x2:W-R,y2:y(lo),stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:y(lo),stroke:"currentColor","stroke-opacity":".4"}));
 [lo,0,0.5,1].filter((v,i,a)=>a.indexOf(v)===i&&v>=lo).forEach(v=>{
  svg.appendChild(el("text",{x:L-4,y:y(v)+4,"text-anchor":"end","font-size":"10",fill:"currentColor"},v.toFixed(v%1?1:0)));
 });
 rows.forEach((r,i)=>{if(i===0||i===P-1||(i+1)%5===0)svg.appendChild(el("text",{x:x(i),y:H-12,"text-anchor":"middle","font-size":"10",fill:"currentColor"},String(r.p)));});
 svg.appendChild(el("text",{x:(L+W-R)/2,y:H-1,"text-anchor":"middle","font-size":"10",fill:"currentColor"},"p"));
 const line=(key,dash)=>el("polyline",{points:rows.map((r,i)=>x(i)+","+y(r[key])).join(" "),fill:"none",stroke:"currentColor","stroke-width":"2","stroke-dasharray":dash});
 svg.appendChild(line("r2","none"));svg.appendChild(line("adj","5 4"));
 rows.forEach((r,i)=>{svg.appendChild(el("circle",{cx:x(i),cy:y(r.r2),r:"2.5",fill:"currentColor"}));});
}
function render(){
 const n=Number(nIn.value),K=Number(kIn.value),seed=Number(sIn.value);
 const r=[nIn,kIn,sIn].every(e=>e.value.trim())?analyze(n,K,seed):null;
 if(!r){body.replaceChildren();svg.replaceChildren();status.textContent=TX.invalid;return;}
 body.replaceChildren();
 r.rows.forEach((q,i)=>{
  const tr=document.createElement("tr");
  const th=cell(tr,String(q.p),"th");th.setAttribute("scope","row");
  cell(tr,TX.model(q.p));cell(tr,q.r2.toFixed(4));
  const mark=(v,key)=>v+(r.best[key]===i?" ★ "+TX.best:"");
  cell(tr,mark(q.adj.toFixed(4),"adj"));cell(tr,mark(q.aic.toFixed(2),"aic"));cell(tr,mark(q.bic.toFixed(2),"bic"));
  body.appendChild(tr);
 });
 draw(r.rows);
 status.textContent=TX.updated(n,K,r.rows[r.best.adj].p,r.rows[r.best.aic].p,r.rows[r.best.bic].p);
}
[nIn,kIn,sIn].forEach(e=>e.addEventListener("change",render));
$("esa-mfp-run").addEventListener("click",render);
$("esa-mfp-new").addEventListener("click",()=>{sIn.value=String(1+((Number(sIn.value)||0)%999999));render();});
$("esa-mfp-reset").addEventListener("click",()=>{nIn.value=String(DEFAULTS.n);kIn.value=String(DEFAULTS.K);sIn.value=String(DEFAULTS.seed);render();});
render();
})();
