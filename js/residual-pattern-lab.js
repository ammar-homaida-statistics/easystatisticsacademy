/* Batch #112: residual-plot pattern lab for simple linear regression.
   Data: x_i = 10*u_i with u_i from mulberry32(seed); standard normal draws z from a Box-Muller
   stream seeded with seed + 500000 (the same generators as the #111 train/test lab).
   Scenarios (true line 2 + 0.5x in every case):
     linear  y = 2 + 0.5x + z                         (all assumptions hold)
     curved  y = 2 + 0.5x + 0.15(x - 5)^2 + z          (straight line misses a curve)
     funnel  y = 2 + 0.5x + (0.2 + 0.25x) z            (error SD grows with x)
     heavy   y = 2 + 0.5x + t3/sqrt(3)                 (unit-variance Student t, 3 df:
                                                        t3 = z0 / sqrt((z1^2 + z2^2 + z3^2)/3))
   Fit: ordinary least squares with centred sums. Residual SD s = sqrt(SSE/(n - 2)).
   Koenker's studentized Breusch-Pagan test: regress e_i^2 on x_i with an intercept,
   LM = n * R^2 of that auxiliary regression, p = P(chi-square_1 > LM) = Q(1/2, LM/2),
   the regularized upper incomplete gamma function (series / continued fraction).
   Bins: observations sorted by fitted value and cut into 5 equal-count groups
   (group g holds sorted positions floor(g*n/5) .. floor((g+1)*n/5) - 1); mean and SD (n - 1).
   Pure math is exposed on window.esaResidualPattern before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-rp-lab and reuse the same element IDs. */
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
const SCENARIOS=["linear","curved","funnel","heavy"],MINN=20,MAXN=500,BINS=5;
function simulate(scen,n,seed){
 const u=mulberry32(seed),z=normalStream(seed+500000),x=[],y=[];
 for(let i=0;i<n;i++){
  const xi=10*u();let e;
  if(scen==="heavy"){const z0=z(),a=z(),b=z(),c=z();e=z0/Math.sqrt((a*a+b*b+c*c)/3)/Math.sqrt(3);}
  else if(scen==="funnel")e=(0.2+0.25*xi)*z();
  else e=z();
  x.push(xi);y.push(2+0.5*xi+(scen==="curved"?0.15*(xi-5)*(xi-5):0)+e);
 }
 return {x,y};
}
const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
// Simple least squares with centred sums; returns null when x has no spread.
function ols(x,y){
 const n=x.length,mx=mean(x),my=mean(y);let sxx=0,sxy=0,syy=0;
 for(let i=0;i<n;i++){const dx=x[i]-mx,dy=y[i]-my;sxx+=dx*dx;sxy+=dx*dy;syy+=dy*dy;}
 if(!(sxx>0))return null;
 const b1=sxy/sxx,b0=my-b1*mx,fitted=x.map(v=>b0+b1*v),resid=y.map((v,i)=>v-fitted[i]);
 let sse=0;for(const r of resid)sse+=r*r;
 return {b0,b1,fitted,resid,sse,sst:syy,r2:syy>0?1-sse/syy:0,s:n>2?Math.sqrt(sse/(n-2)):NaN};
}
const LNSQRTPI=0.5723649429247001;
// Regularized upper incomplete gamma Q(1/2, x) (Numerical Recipes gser / gcf, to ~1e-15).
function gammaQHalf(x){
 const a=0.5;
 if(!(x>0))return 1;
 const lead=Math.exp(-x+a*Math.log(x)-LNSQRTPI);
 if(x<a+1){let ap=a,del=1/a,sum=del;for(let k=0;k<500;k++){ap+=1;del*=x/ap;sum+=del;if(Math.abs(del)<Math.abs(sum)*1e-16)break;}return Math.max(0,1-sum*lead);}
 let b=x+1-a,c=1/1e-300,d=1/b,h=d;
 for(let i=1;i<500;i++){const an=-i*(i-a);b+=2;d=an*d+b;if(Math.abs(d)<1e-300)d=1e-300;c=b+an/c;if(Math.abs(c)<1e-300)c=1e-300;d=1/d;const del=d*c;h*=del;if(Math.abs(del-1)<1e-16)break;}
 return h*lead;
}
const chi2sf1=q=>gammaQHalf(q/2);
// Koenker (studentized) Breusch-Pagan: n * R^2 from regressing squared residuals on x.
function breuschPagan(x,resid){
 const w=resid.map(r=>r*r),aux=ols(x,w);
 const lm=aux&&aux.sst>0?x.length*aux.r2:0;
 return {lm,p:chi2sf1(lm)};
}
function bins(fitted,resid){
 const n=fitted.length,idx=fitted.map((_,i)=>i).sort((a,b)=>fitted[a]-fitted[b]||a-b),out=[];
 for(let g=0;g<BINS;g++){
  const part=idx.slice(Math.floor(g*n/BINS),Math.floor((g+1)*n/BINS)),r=part.map(i=>resid[i]),f=part.map(i=>fitted[i]);
  const m=mean(r);let ss=0;for(const v of r)ss+=(v-m)*(v-m);
  out.push({lo:Math.min(...f),hi:Math.max(...f),center:mean(f),mean:m,sd:Math.sqrt(ss/(r.length-1)),count:r.length});
 }
 return out;
}
function valid(scen,n,seed){
 return SCENARIOS.includes(scen)&&Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function analyze(scen,n,seed){
 if(!valid(scen,n,seed))return null;
 const d=simulate(scen,n,seed),f=ols(d.x,d.y);if(!f)return null;
 return {scen,n,seed,x:d.x,y:d.y,fit:f,bp:breuschPagan(d.x,f.resid),bins:bins(f.fitted,f.resid)};
}
const DEFAULTS={scen:"linear",n:60,seed:114};
window.esaResidualPattern={mulberry32,normalStream,simulate,ols,gammaQHalf,chi2sf1,breuschPagan,bins,valid,analyze,DEFAULTS,SCENARIOS,MINN,MAXN,BINS};

const root=document.getElementById("esa-rp-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 20 و500، والبذرة عددًا صحيحًا من 1 إلى 999999.",
 scen:{linear:"خطي (الافتراضات متحققة)",curved:"منحنٍ (علاقة غير خطية)",funnel:"قِمعي (تباين غير ثابت)",heavy:"ذيول ثقيلة (t بثلاث درجات حرية)"},
 chart:"البواقي مقابل القيم الملائَمة",fittedAxis:"القيمة الملائَمة",residAxis:"البقية",
 rows:["الحد الثابت b₀","الميل b₁","R²","الانحراف المعياري للبواقي s","إحصاءة بروش–باغان LM","القيمة الاحتمالية لبروش–باغان"],
 updated:(r,p)=>"تم التحديث: "+TX.scen[r.scen]+"، n = "+r.n+". الخط الملائَم ŷ = "+r.fit.b0.toFixed(3)+" + "+r.fit.b1.toFixed(3)+"x، وR² = "+r.fit.r2.toFixed(3)+"، واختبار بروش–باغان: LM = "+r.bp.lm.toFixed(3)+"، p "+p+"."
}:{
 invalid:"Enter a whole-number n from 20 to 500 and a whole-number seed from 1 to 999999.",
 scen:{linear:"Linear (assumptions hold)",curved:"Curved (nonlinear relationship)",funnel:"Funnel (non-constant variance)",heavy:"Heavy tails (t with 3 df)"},
 chart:"Residuals versus fitted values",fittedAxis:"fitted value",residAxis:"residual",
 rows:["Intercept b₀","Slope b₁","R²","Residual SD s","Breusch–Pagan LM","Breusch–Pagan p-value"],
 updated:(r,p)=>"Updated: "+TX.scen[r.scen]+", n = "+r.n+". Fitted line ŷ = "+r.fit.b0.toFixed(3)+" + "+r.fit.b1.toFixed(3)+"x, R² = "+r.fit.r2.toFixed(3)+", Breusch–Pagan LM = "+r.bp.lm.toFixed(3)+", p "+p+"."
};
const $=id=>document.getElementById(id);
const scIn=$("esa-rp-scenario"),nIn=$("esa-rp-n"),sIn=$("esa-rp-seed"),status=$("esa-rp-status"),svg=$("esa-rp-chart"),stats=$("esa-rp-stats"),body=$("esa-rp-bins");
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function cell(tr,v,tag){const c=document.createElement(tag||"td");c.textContent=v;tr.appendChild(c);return c;}
const fmtP=p=>p<0.001?"< 0.001":"= "+p.toFixed(3);
function draw(r){
 svg.replaceChildren();
 const W=360,H=220,L=40,Rm=10,Tp=10,B=34,f=r.fit.fitted,e=r.fit.resid;
 const fmin=Math.min(...f),fmax=Math.max(...f),emax=Math.max(...e.map(Math.abs))*1.05||1;
 const X=v=>L+(v-fmin)*(W-L-Rm)/((fmax-fmin)||1),Y=v=>Tp+(emax-v)*(H-Tp-B)/(2*emax);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:Y(0),x2:W-Rm,y2:Y(0),stroke:"currentColor","stroke-dasharray":"5 4","stroke-opacity":".7"}));
 [emax,0,-emax].forEach(v=>svg.appendChild(el("text",{x:L-4,y:Y(v)+4,"text-anchor":"end","font-size":"10",fill:"currentColor"},v.toFixed(1))));
 [fmin,fmax].forEach(v=>svg.appendChild(el("text",{x:X(v),y:H-B+14,"text-anchor":"middle","font-size":"10",fill:"currentColor"},v.toFixed(1))));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-3,"text-anchor":"middle","font-size":"10",fill:"currentColor"},TX.fittedAxis));
 svg.appendChild(el("text",{x:10,y:(Tp+H-B)/2,"text-anchor":"middle","font-size":"10",fill:"currentColor",transform:"rotate(-90 10 "+((Tp+H-B)/2)+")"},TX.residAxis));
 for(let i=0;i<f.length;i++)svg.appendChild(el("circle",{cx:X(f[i]).toFixed(1),cy:Y(e[i]).toFixed(1),r:"2.6",fill:"#2563eb","fill-opacity":".65"}));
 svg.appendChild(el("polyline",{points:r.bins.map(b=>X(b.center).toFixed(1)+","+Y(b.mean).toFixed(1)).join(" "),fill:"none",stroke:"currentColor","stroke-width":"2.5"}));
 r.bins.forEach(b=>svg.appendChild(el("rect",{x:(X(b.center)-3.5).toFixed(1),y:(Y(b.mean)-3.5).toFixed(1),width:"7",height:"7",fill:"currentColor"})));
}
function render(){
 const scen=scIn.value,n=Number(nIn.value),seed=Number(sIn.value);
 const r=[nIn,sIn].every(e=>e.value.trim())?analyze(scen,n,seed):null;
 if(!r){svg.replaceChildren();stats.replaceChildren();body.replaceChildren();status.textContent=TX.invalid;return;}
 stats.replaceChildren();
 [r.fit.b0.toFixed(3),r.fit.b1.toFixed(3),r.fit.r2.toFixed(3),r.fit.s.toFixed(3),r.bp.lm.toFixed(3),r.bp.p<0.001?"< 0.001":r.bp.p.toFixed(3)].forEach((v,i)=>{
  const tr=document.createElement("tr");const th=cell(tr,TX.rows[i],"th");th.setAttribute("scope","row");cell(tr,v);stats.appendChild(tr);
 });
 body.replaceChildren();
 r.bins.forEach((b,i)=>{const tr=document.createElement("tr");const th=cell(tr,String(i+1),"th");th.setAttribute("scope","row");
  cell(tr,b.lo.toFixed(2)+" – "+b.hi.toFixed(2));cell(tr,String(b.count));cell(tr,b.mean.toFixed(3));cell(tr,b.sd.toFixed(3));body.appendChild(tr);});
 draw(r);
 svg.setAttribute("aria-label",TX.chart+": "+TX.scen[r.scen]+", n = "+r.n);
 status.textContent=TX.updated(r,fmtP(r.bp.p));
}
[scIn,nIn,sIn].forEach(e=>e.addEventListener("change",render));
$("esa-rp-run").addEventListener("click",render);
$("esa-rp-new").addEventListener("click",()=>{sIn.value=String(1+((Number(sIn.value)||0)%999999));render();});
$("esa-rp-reset").addEventListener("click",()=>{scIn.value=DEFAULTS.scen;nIn.value=String(DEFAULTS.n);sIn.value=String(DEFAULTS.seed);render();});
render();
})();
