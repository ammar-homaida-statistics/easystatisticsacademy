/* Batch #113: bias-variance decomposition of the expected prediction error for polynomial
   regression of degree 0..8, exact values next to a Monte Carlo check.
   Design: x_i ~ Uniform(-1, 1) from mulberry32(seed), drawn once and then held fixed (the
   decomposition is conditional on these x values). True curve f(x) = sin(pi*x); responses
   y = f(x_i) + sigma*e_i with e_i standard normal.
   Fits use Legendre polynomials P_0..P_d and least squares through modified Gram-Schmidt QR with
   re-orthogonalisation, X = QR. For a new X ~ Uniform(-1, 1) and Y = f(X) + sigma*e:
     E[(Y - fhat(X))^2] = sigma^2 + bias^2 + variance, where
     bias^2   = (1/2) * integral_{-1}^{1} (f(x) - E fhat(x))^2 dx, with E fhat the least-squares fit
                to the noise-free values f(x_i) (composite Simpson, 2000 subintervals);
     variance = (1/2) * integral Var fhat(x) dx = sigma^2 * sum_k [(X'X)^{-1}]_kk / (2k + 1),
                exact because (1/2) * integral P_j P_k dx = delta_jk / (2k + 1).
   Monte Carlo check: REPS new response vectors on the same x values (normal stream seeded with
   seed + 900000, n draws per replicate, replicates in order); estimated variance uses the sample
   covariance (divisor REPS - 1) of the fitted coefficients, estimated bias^2 uses their average.
   Pure math is exposed on window.esaBiasVariance before any DOM work. Bilingual: a page may set
   data-locale="ar" on #esa-bv-lab and reuse the same element IDs. */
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
const MAXDEG=8,REPS=500,MINN=20,MAXN=200,MINS=0.05,MAXS=2,SIMPSON=2000;
const truth=x=>Math.sin(Math.PI*x);
function design(n,seed){const u=mulberry32(seed);return Array.from({length:n},()=>2*u()-1);}
function legendre(x,d){
 const v=[1];if(d>=1)v.push(x);
 for(let k=1;k<d;k++)v.push(((2*k+1)*x*v[k]-k*v[k-1])/(k+1));
 return v;
}
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
// Thin QR of the n x (d+1) Legendre design matrix; null if (numerically) rank deficient.
function qr(xs,d){
 const m=xs.length,p=d+1;if(m<p)return null;
 const L=xs.map(x=>legendre(x,d));
 const Q=[],R=Array.from({length:p},()=>Array(p).fill(0));
 for(let j=0;j<p;j++){
  const col=L.map(r=>r[j]),v=col.slice();
  for(let pass=0;pass<2;pass++)for(let k=0;k<Q.length;k++){const h=dot(Q[k],v);R[k][j]+=h;for(let i=0;i<m;i++)v[i]-=h*Q[k][i];}
  const nv=Math.sqrt(dot(v,v));
  if(!(nv>1e-10*Math.sqrt(dot(col,col))))return null;
  R[j][j]=nv;Q.push(v.map(t=>t/nv));
 }
 return {Q,R};
}
function solveR(R,qy){
 const p=qy.length,b=Array(p).fill(0);
 for(let j=p-1;j>=0;j--){let s=qy[j];for(let k=j+1;k<p;k++)s-=R[j][k]*b[k];b[j]=s/R[j][j];}
 return b;
}
function coef(f,ys){return solveR(f.R,f.Q.map(q=>dot(q,ys)));}
function predict(b,x){const v=legendre(x,b.length-1);let s=0;for(let j=0;j<b.length;j++)s+=b[j]*v[j];return s;}
// (1/2) * integral_{-1}^{1} (f(x) - g(x))^2 dx for the Legendre-coefficient curve g.
function sqDist(b){
 const N=SIMPSON,h=2/N;let s=0;
 for(let i=0;i<=N;i++){const x=-1+i*h,r=truth(x)-predict(b,x),w=(i===0||i===N)?1:(i%2?4:2);s+=w*r*r;}
 return 0.5*s*h/3;
}
// Diagonal of (X'X)^{-1} = R^{-1} R^{-T}: row sums of squares of R^{-1}.
function invGramDiag(R){
 const p=R.length,out=[];
 const Ri=[];for(let c=0;c<p;c++){const e=Array(p).fill(0);e[c]=1;Ri.push(solveR(R,e));}// Ri[c] = column c of R^{-1}
 for(let k=0;k<p;k++){let s=0;for(let c=0;c<p;c++)s+=Ri[c][k]*Ri[c][k];out.push(s);}
 return out;
}
function valid(n,sigma,seed){
 return Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isFinite(sigma)&&sigma>=MINS&&sigma<=MAXS&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function analyze(n,sigma,seed,reps){
 reps=reps||REPS;
 if(!valid(n,sigma,seed))return null;
 const xs=design(n,seed),fx=xs.map(truth),s2=sigma*sigma;
 const z=normalStream(seed+900000),E=[];
 for(let r=0;r<reps;r++){const e=new Float64Array(n);for(let i=0;i<n;i++)e[i]=z();E.push(e);}
 const rows=[];
 for(let d=0;d<=MAXDEG;d++){
  const f=qr(xs,d);if(!f)return null;
  const bf=coef(f,fx),bias2=sqDist(bf);
  const g=invGramDiag(f.R);let variance=0;for(let k=0;k<=d;k++)variance+=s2*g[k]/(2*k+1);
  // Monte Carlo: fitted coefficients for each replicate y = f(x) + sigma*e.
  const C=E.map(e=>coef(f,fx.map((v,i)=>v+sigma*e[i])));
  const mean=Array(d+1).fill(0);C.forEach(c=>c.forEach((v,k)=>{mean[k]+=v/reps;}));
  let mcVar=0;
  for(let k=0;k<=d;k++){let ss=0;C.forEach(c=>{const t=c[k]-mean[k];ss+=t*t;});mcVar+=ss/(reps-1)/(2*k+1);}
  rows.push({deg:d,bias2,variance,noise:s2,total:s2+bias2+variance,mcBias2:sqDist(mean),mcVar});
 }
 const best=rows.reduce((bi,r,i)=>r.total<rows[bi].total?i:bi,0);
 return {n,sigma,seed,reps,rows,best};
}
const DEFAULTS={n:30,sigma:0.3,seed:111};
window.esaBiasVariance={mulberry32,normalStream,design,legendre,qr,coef,predict,sqDist,invGramDiag,analyze,valid,DEFAULTS,MAXDEG,REPS,MINN,MAXN,MINS,MAXS};

const root=document.getElementById("esa-bv-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 20 و200، وσ بين 0.05 و2، وبذرة عددًا صحيحًا من 1 إلى 999999.",
 best:"الأفضل",
 chart:"مربع التحيز والتباين والخطأ المتوقع بحسب درجة كثيرة الحدود",
 degree:"الدرجة",
 updated:(n,s,d,t)=>"تم التحديث: n = "+n+"، σ = "+s+". أصغر خطأ تنبؤ متوقع عند الدرجة "+d+" (القيمة "+t+")."
}:{
 invalid:"Enter a whole-number n from 20 to 200, σ from 0.05 to 2, and a whole-number seed from 1 to 999999.",
 best:"best",
 chart:"Squared bias, variance and expected prediction error by polynomial degree",
 degree:"degree",
 updated:(n,s,d,t)=>"Updated: n = "+n+", σ = "+s+". The expected prediction error is smallest at degree "+d+" ("+t+")."
};
const $=id=>document.getElementById(id);
const nIn=$("esa-bv-n"),sIn=$("esa-bv-sigma"),dIn=$("esa-bv-seed"),status=$("esa-bv-status"),body=$("esa-bv-table"),svg=$("esa-bv-chart");
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function cell(tr,v,tag){const c=document.createElement(tag||"td");c.textContent=v;tr.appendChild(c);return c;}
function draw(r){
 svg.replaceChildren();
 const W=360,H=210,L=44,Rm=10,Tp=10,B=32,P=r.rows.length;
 // Very flexible fits on an unlucky design can have huge variance; clip the axis so the U shape stays visible.
 const top=Math.min(Math.max(...r.rows.map(q=>q.total)),1.5*r.rows[0].total);
 const x=i=>L+i*(W-L-Rm)/(P-1),y=v=>Tp+(top-Math.min(v,top))*(H-Tp-B)/top;
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:y(0),x2:W-Rm,y2:y(0),stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:y(0),stroke:"currentColor","stroke-opacity":".4"}));
 [0,top/2,top].forEach(v=>svg.appendChild(el("text",{x:L-4,y:y(v)+4,"text-anchor":"end","font-size":"10",fill:"currentColor"},v.toFixed(2))));
 r.rows.forEach((q,i)=>svg.appendChild(el("text",{x:x(i),y:H-14,"text-anchor":"middle","font-size":"10",fill:"currentColor"},String(q.deg))));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-1,"text-anchor":"middle","font-size":"10",fill:"currentColor"},TX.degree));
 svg.appendChild(el("line",{x1:L,y1:y(r.sigma*r.sigma),x2:W-Rm,y2:y(r.sigma*r.sigma),stroke:"currentColor","stroke-dasharray":"2 3","stroke-width":"1.5"}));
 const line=(key,dash,width)=>svg.appendChild(el("polyline",{points:r.rows.map((q,i)=>x(i)+","+y(q[key])).join(" "),fill:"none",stroke:"currentColor","stroke-width":width,"stroke-dasharray":dash}));
 line("bias2","none","2.5");line("variance","6 4","2");line("total","none","1");
 r.rows.forEach((q,i)=>{svg.appendChild(el("circle",{cx:x(i),cy:y(q.bias2),r:"2.5",fill:"currentColor"}));if(q.total>top)svg.appendChild(el("text",{x:x(i),y:Tp+8,"text-anchor":"middle","font-size":"10",fill:"currentColor"},"↑"));});
 svg.appendChild(el("circle",{cx:x(r.best),cy:y(r.rows[r.best].total),r:"4",fill:"none",stroke:"currentColor","stroke-width":"1.5"}));
}
function render(){
 const n=Number(nIn.value),sigma=Number(sIn.value),seed=Number(dIn.value);
 const r=[nIn,sIn,dIn].every(e=>e.value.trim())?analyze(n,sigma,seed):null;
 if(!r){body.replaceChildren();svg.replaceChildren();status.textContent=TX.invalid;return;}
 body.replaceChildren();
 r.rows.forEach((q,i)=>{
  const tr=document.createElement("tr");
  const th=cell(tr,String(q.deg),"th");th.setAttribute("scope","row");
  cell(tr,q.bias2.toFixed(4));cell(tr,q.variance.toFixed(4));cell(tr,q.noise.toFixed(4));
  cell(tr,q.total.toFixed(4)+(r.best===i?" ★ "+TX.best:""));
  cell(tr,q.mcBias2.toFixed(4));cell(tr,q.mcVar.toFixed(4));
  body.appendChild(tr);
 });
 draw(r);
 status.textContent=TX.updated(n,sigma,r.rows[r.best].deg,r.rows[r.best].total.toFixed(4));
}
[nIn,sIn,dIn].forEach(e=>e.addEventListener("change",render));
$("esa-bv-run").addEventListener("click",render);
$("esa-bv-new").addEventListener("click",()=>{dIn.value=String(1+((Number(dIn.value)||0)%999999));render();});
$("esa-bv-reset").addEventListener("click",()=>{nIn.value=String(DEFAULTS.n);sIn.value=String(DEFAULTS.sigma);dIn.value=String(DEFAULTS.seed);render();});
render();
})();
