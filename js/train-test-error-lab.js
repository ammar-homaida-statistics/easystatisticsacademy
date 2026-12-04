/* Batch #111: training error, holdout test error and 5-fold cross-validation for polynomial
   regression of degree 0..8, with the exact expected prediction error as a reference.
   Data: x_i ~ Uniform(-1, 1) from mulberry32(seed); y_i = sin(pi*x_i) + sigma*e_i, with e_i
   standard normal from a Box-Muller stream seeded with seed + 500000. Split: a Fisher-Yates
   permutation from mulberry32(splitSeed + 700000); the first round(n/4) permuted points form the
   holdout test set, and permuted position i goes to cross-validation fold (i mod 5).
   Fits use Legendre polynomials P_0..P_d (well conditioned on [-1, 1]) and least squares through
   modified Gram-Schmidt QR with re-orthogonalisation.
   Exact expected prediction error of a fitted curve g for a new (X, Y):
   E[(Y - g(X))^2] = sigma^2 + (1/2) * integral_{-1}^{1} (sin(pi x) - g(x))^2 dx,
   evaluated with composite Simpson's rule on 2000 subintervals (the integrand is a smooth
   polynomial-plus-sine, so the quadrature error is far below the displayed precision).
   Pure math is exposed on window.esaTrainTest before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-tt-lab and reuse the same element IDs. */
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
const MAXDEG=8,FOLDS=5,REPS=100,MINN=20,MAXN=200,MINS=0.05,MAXS=2;
const truth=x=>Math.sin(Math.PI*x);
function simulate(n,sigma,seed){
 const u=mulberry32(seed),z=normalStream(seed+500000);
 const x=Array.from({length:n},()=>2*u()-1),e=Array.from({length:n},()=>z());
 return {x,y:x.map((v,i)=>truth(v)+sigma*e[i])};
}
function permutation(n,splitSeed){
 const u=mulberry32(splitSeed+700000),p=Array.from({length:n},(_,i)=>i);
 for(let i=n-1;i>0;i--){const j=Math.floor(u()*(i+1));const t=p[i];p[i]=p[j];p[j]=t;}
 return p;
}
// Legendre values P_0..P_d at x (three-term recurrence).
function legendre(x,d){
 const v=[1];if(d>=1)v.push(x);
 for(let k=1;k<d;k++)v.push(((2*k+1)*x*v[k]-k*v[k-1])/(k+1));
 return v;
}
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
// Least-squares coefficients (Legendre basis) of a degree-d fit to the points xs, ys.
function fit(xs,ys,d){
 const m=xs.length,p=d+1;if(m<p)return null;
 const cols=[];for(let j=0;j<p;j++)cols.push(xs.map(x=>legendre(x,d)[j]));
 const Q=[],R=Array.from({length:p},()=>Array(p).fill(0));
 for(let j=0;j<p;j++){
  const v=cols[j].slice();
  for(let pass=0;pass<2;pass++)for(let k=0;k<Q.length;k++){const h=dot(Q[k],v);R[k][j]+=h;for(let i=0;i<m;i++)v[i]-=h*Q[k][i];}
  const nv=Math.sqrt(dot(v,v));
  if(!(nv>1e-10*Math.sqrt(dot(cols[j],cols[j]))))return null;
  R[j][j]=nv;Q.push(v.map(t=>t/nv));
 }
 const qy=Q.map(q=>dot(q,ys)),b=Array(p).fill(0);
 for(let j=p-1;j>=0;j--){let s=qy[j];for(let k=j+1;k<p;k++)s-=R[j][k]*b[k];b[j]=s/R[j][j];}
 return b;
}
function predict(b,x){const v=legendre(x,b.length-1);let s=0;for(let j=0;j<b.length;j++)s+=b[j]*v[j];return s;}
function mse(b,xs,ys){let s=0;for(let i=0;i<xs.length;i++){const r=ys[i]-predict(b,xs[i]);s+=r*r;}return s/xs.length;}
function trueError(b,sigma){
 const N=2000,h=2/N;let s=0;
 for(let i=0;i<=N;i++){const x=-1+i*h,r=truth(x)-predict(b,x),w=(i===0||i===N)?1:(i%2?4:2);s+=w*r*r;}
 return sigma*sigma+0.5*s*h/3;
}
function pick(arr,idx){return idx.map(i=>arr[i]);}
// Holdout and 5-fold CV error curves for one split of one dataset.
function curves(d,sigma,splitSeed,skipTruth){
 const n=d.x.length,perm=permutation(n,splitSeed),nt=Math.round(n/4);
 const te=perm.slice(0,nt),tr=perm.slice(nt);
 const xtr=pick(d.x,tr),ytr=pick(d.y,tr),xte=pick(d.x,te),yte=pick(d.y,te);
 const rows=[];
 for(let deg=0;deg<=MAXDEG;deg++){
  const b=fit(xtr,ytr,deg);if(!b)return null;
  let cv=0;
  for(let f=0;f<FOLDS;f++){
   const inF=perm.filter((_,i)=>i%FOLDS===f),outF=perm.filter((_,i)=>i%FOLDS!==f);
   const bf=fit(pick(d.x,outF),pick(d.y,outF),deg);if(!bf)return null;
   cv+=mse(bf,pick(d.x,inF),pick(d.y,inF))*inF.length;
  }
  rows.push({deg,train:mse(b,xtr,ytr),test:mse(b,xte,yte),cv:cv/n,truth:skipTruth?NaN:trueError(b,sigma)});
 }
 const arg=key=>rows.reduce((bi,r,i)=>r[key]<rows[bi][key]?i:bi,0);
 return {rows,nTrain:tr.length,nTest:nt,best:{train:arg("train"),test:arg("test"),cv:arg("cv"),truth:arg("truth")}};
}
function valid(n,sigma,seed,splitSeed){
 const okSeed=s=>Number.isInteger(s)&&s>=1&&s<=999999;
 return Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isFinite(sigma)&&sigma>=MINS&&sigma<=MAXS&&okSeed(seed)&&okSeed(splitSeed);
}
function analyze(n,sigma,seed,splitSeed){
 if(!valid(n,sigma,seed,splitSeed))return null;
 const d=simulate(n,sigma,seed),c=curves(d,sigma,splitSeed);if(!c)return null;
 // Split variability: the same data under REPS different splits (split seeds 1..REPS).
 const hold=Array(MAXDEG+1).fill(0),cvc=Array(MAXDEG+1).fill(0);
 for(let r=1;r<=REPS;r++){const s=curves(d,sigma,r,true);if(!s)return null;hold[s.best.test]++;cvc[s.best.cv]++;}
 return Object.assign({n,sigma,seed,splitSeed,hold,cvc},c);
}
const DEFAULTS={n:30,sigma:0.3,seed:111,split:1};
window.esaTrainTest={mulberry32,normalStream,simulate,permutation,legendre,fit,predict,mse,trueError,curves,analyze,valid,DEFAULTS,MAXDEG,FOLDS,REPS,MINN,MAXN,MINS,MAXS};

const root=document.getElementById("esa-tt-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 20 و200، وσ بين 0.05 و2، وبذرتين عددين صحيحين من 1 إلى 999999.",
 best:"الأفضل",
 chart:"متوسط مربعات الخطأ بحسب درجة كثيرة الحدود",
 updated:(n,a,b,c,t)=>"تم التحديث: n = "+n+" (تدريب "+a+"، اختبار "+b+"). يختار الاختبار المحجوز الدرجة "+c.test+"، ويختار التحقق المتقاطع الدرجة "+c.cv+"، وأقل خطأ متوقع فعلي عند الدرجة "+t+"."
}:{
 invalid:"Enter a whole-number n from 20 to 200, σ from 0.05 to 2, and whole-number seeds from 1 to 999999.",
 best:"best",
 chart:"Mean squared error by polynomial degree",
 updated:(n,a,b,c,t)=>"Updated: n = "+n+" ("+a+" training, "+b+" test). The holdout test set picks degree "+c.test+", 5-fold cross-validation picks degree "+c.cv+", and the true expected error is smallest at degree "+t+"."
};
const $=id=>document.getElementById(id);
const nIn=$("esa-tt-n"),sIn=$("esa-tt-sigma"),dIn=$("esa-tt-seed"),pIn=$("esa-tt-split"),status=$("esa-tt-status"),body=$("esa-tt-table"),vbody=$("esa-tt-var"),svg=$("esa-tt-chart");
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function cell(tr,v,tag){const c=document.createElement(tag||"td");c.textContent=v;tr.appendChild(c);return c;}
function draw(r){
 svg.replaceChildren();
 const W=360,H=210,L=44,Rm=10,Tp=10,B=32,P=r.rows.length;
 const top=Math.max(2*r.rows[0].truth,...r.rows.map(q=>q.truth));
 const x=i=>L+i*(W-L-Rm)/(P-1),y=v=>Tp+(top-Math.min(v,top))*(H-Tp-B)/top;
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:y(0),x2:W-Rm,y2:y(0),stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:y(0),stroke:"currentColor","stroke-opacity":".4"}));
 [0,top/2,top].forEach(v=>svg.appendChild(el("text",{x:L-4,y:y(v)+4,"text-anchor":"end","font-size":"10",fill:"currentColor"},v.toFixed(2))));
 r.rows.forEach((q,i)=>svg.appendChild(el("text",{x:x(i),y:H-14,"text-anchor":"middle","font-size":"10",fill:"currentColor"},String(q.deg))));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-1,"text-anchor":"middle","font-size":"10",fill:"currentColor"},AR?"الدرجة":"degree"));
 const line=(key,dash,width)=>svg.appendChild(el("polyline",{points:r.rows.map((q,i)=>x(i)+","+y(q[key])).join(" "),fill:"none",stroke:"currentColor","stroke-width":width,"stroke-dasharray":dash}));
 line("truth","none","1");line("train","none","2.5");line("test","6 4","2");line("cv","2 3","2");
 r.rows.forEach((q,i)=>{svg.appendChild(el("circle",{cx:x(i),cy:y(q.train),r:"2.5",fill:"currentColor"}));if(q.test>top)svg.appendChild(el("text",{x:x(i),y:Tp+8,"text-anchor":"middle","font-size":"10",fill:"currentColor"},"↑"));});
}
function render(){
 const n=Number(nIn.value),sigma=Number(sIn.value),seed=Number(dIn.value),split=Number(pIn.value);
 const r=[nIn,sIn,dIn,pIn].every(e=>e.value.trim())?analyze(n,sigma,seed,split):null;
 if(!r){body.replaceChildren();vbody.replaceChildren();svg.replaceChildren();status.textContent=TX.invalid;return;}
 body.replaceChildren();
 const mark=(v,key,i)=>v+(r.best[key]===i?" ★ "+TX.best:"");
 r.rows.forEach((q,i)=>{
  const tr=document.createElement("tr");
  const th=cell(tr,String(q.deg),"th");th.setAttribute("scope","row");
  cell(tr,q.train.toFixed(4));cell(tr,mark(q.test.toFixed(4),"test",i));cell(tr,mark(q.cv.toFixed(4),"cv",i));cell(tr,mark(q.truth.toFixed(4),"truth",i));
  body.appendChild(tr);
 });
 vbody.replaceChildren();
 r.hold.forEach((h,i)=>{const tr=document.createElement("tr");const th=cell(tr,String(i),"th");th.setAttribute("scope","row");cell(tr,h+"%");cell(tr,r.cvc[i]+"%");vbody.appendChild(tr);});
 draw(r);
 status.textContent=TX.updated(n,r.nTrain,r.nTest,{test:r.rows[r.best.test].deg,cv:r.rows[r.best.cv].deg},r.rows[r.best.truth].deg);
}
[nIn,sIn,dIn,pIn].forEach(e=>e.addEventListener("change",render));
$("esa-tt-run").addEventListener("click",render);
$("esa-tt-new").addEventListener("click",()=>{pIn.value=String(1+((Number(pIn.value)||0)%999999));render();});
$("esa-tt-reset").addEventListener("click",()=>{nIn.value=String(DEFAULTS.n);sIn.value=String(DEFAULTS.sigma);dIn.value=String(DEFAULTS.seed);pIn.value=String(DEFAULTS.split);render();});
render();
})();
