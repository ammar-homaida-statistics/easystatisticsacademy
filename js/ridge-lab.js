/* Batch #119: ridge regression versus ordinary least squares with two correlated predictors.
   Setting: y and both predictors are centered, and each predictor is scaled to unit length, so
   X'X = R = [[1, rho], [rho, 1]] with eigenvalues l1 = 1 + rho and l2 = 1 - rho. Errors have
   variance sigma^2. The ridge estimator is b(k) = (R + kI)^{-1} X'y; k = 0 is least squares.
   With a1 = (beta1 + beta2)/sqrt(2) and a2 = (beta1 - beta2)/sqrt(2) (coordinates of beta along
   the eigenvectors), summed over the two coefficients (Hoerl & Kennard, 1970):
     variance     sigma^2 * sum l_j / (l_j + k)^2
     squared bias k^2     * sum a_j^2 / (l_j + k)^2
     MSE          their sum
   The simulation draws the OLS estimate from its exact sampling distribution, coordinate j being
   N(a_j, sigma^2 / l_j), and shrinks it by l_j / (l_j + k). It uses one seeded Box-Muller stream.
   Pure math is exposed on window.esaRidge before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-ridge-lab and reuse the same element IDs. */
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
const REPS=2000,KMAX=1,H=Math.SQRT1_2;
function valid(rho,b1,b2,sigma,k){
 return [rho,b1,b2,sigma,k].every(Number.isFinite)&&Math.abs(rho)<=0.99&&Math.abs(b1)<=10&&Math.abs(b2)<=10&&sigma>=0.1&&sigma<=5&&k>=0&&k<=KMAX;
}
function parts(rho,b1,b2){return {l:[1+rho,1-rho],a:[(b1+b2)*H,(b1-b2)*H]};}
// Exact mean, SD of each coefficient, total variance, squared bias and MSE.
function theory(rho,b1,b2,sigma,k){
 const {l,a}=parts(rho,b1,b2);let variance=0,bias2=0;const m=[],v=[];
 for(let j=0;j<2;j++){
  const d=l[j]+k;v.push(sigma*sigma*l[j]/(d*d));m.push(a[j]*l[j]/d);
  variance+=v[j];bias2+=k*k*a[j]*a[j]/(d*d);
 }
 return {mean:[(m[0]+m[1])*H,(m[0]-m[1])*H],sd:Math.sqrt((v[0]+v[1])/2),variance,bias2,mse:variance+bias2};
}
// k that minimizes the total MSE; null if both true coefficients are 0 (MSE then falls for ever).
// The derivative is negative below sigma^2 / max a_j^2, so the search starts there.
function bestK(rho,b1,b2,sigma){
 const {a}=parts(rho,b1,b2),big=Math.max(a[0]*a[0],a[1]*a[1]);if(!(big>0))return null;
 const start=sigma*sigma/big,f=t=>theory(rho,b1,b2,sigma,start*Math.exp(t)).mse,N=4000,T=20;
 let at=0,best=Infinity;for(let i=0;i<=N;i++){const v=f(T*i/N);if(v<best){best=v;at=i;}}
 let lo=T*Math.max(0,at-1)/N,hi=T*Math.min(N,at+1)/N;const g=(Math.sqrt(5)-1)/2;
 for(let i=0;i<80;i++){const p=hi-g*(hi-lo),q=lo+g*(hi-lo);if(f(p)<f(q))hi=q;else lo=p;}
 return start*Math.exp((lo+hi)/2);
}
function simulate(rho,b1,b2,sigma,k,seed,reps){
 if(!valid(rho,b1,b2,sigma,k)||!Number.isInteger(seed)||seed<1||seed>999999)return null;
 const R=reps||REPS,{l,a}=parts(rho,b1,b2),z=normalStream(seed);let ols=0,ridge=0,closer=0;
 for(let r=0;r<R;r++){
  let so=0,sr=0;
  for(let j=0;j<2;j++){const h=a[j]+sigma*z()/Math.sqrt(l[j]),s=h*l[j]/(l[j]+k);so+=(h-a[j])**2;sr+=(s-a[j])**2;}
  ols+=so;ridge+=sr;if(sr<so)closer++;
 }
 return {reps:R,ols:ols/R,ridge:ridge/R,closer:closer/R};
}
const DEFAULTS={rho:0.95,b1:3,b2:2,sigma:1,k:0.1,seed:119};
window.esaRidge={mulberry32,normalStream,valid,theory,bestK,simulate,DEFAULTS,REPS,KMAX};

const root=document.getElementById("esa-ridge-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل ρ بين −0.99 و0.99، وكل معامل بين −10 و10، وσ بين 0.1 و5، وبذرة صحيحة من 1 إلى 999999.",
 rows:["متوسط b₁","متوسط b₂","الانحراف المعياري لكل معامل","مجموع التباين","مربع التحيز","متوسط مربع الخطأ (MSE)","MSE بالمحاكاة"],
 chart:"مربع التحيز ومجموع التباين ومتوسط مربع الخطأ مقابل k",mse:"MSE",variance:"التباين",bias:"مربع التحيز",
 none:"المعاملان الحقيقيان صفر، فيستمر MSE في الانخفاض كلما زاد k.",
 best:(k,m)=>"أصغر MSE ممكن هنا "+m+" عند k = "+k+".",
 better:"أصغر من",worse:"أكبر من",same:"مساوٍ لـ",
 updated:(w,c,b)=>"تم التحديث: MSE لانحدار ريدج "+w+" MSE للمربعات الصغرى. كان ريدج أقرب إلى المعاملات الحقيقية في "+c+" من العيّنات المحاكاة. "+b,
 zero:b=>"تم التحديث: عند k = 0 يتطابق ريدج مع المربعات الصغرى. "+b
}:{
 invalid:"Enter ρ from −0.99 to 0.99, each coefficient from −10 to 10, σ from 0.1 to 5 and a whole-number seed from 1 to 999999.",
 rows:["Mean of b₁","Mean of b₂","SD of each coefficient","Total variance","Squared bias","Mean squared error (MSE)","Simulated MSE"],
 chart:"Squared bias, total variance and mean squared error against k",mse:"MSE",variance:"variance",bias:"squared bias",
 none:"Both true coefficients are 0, so the MSE keeps falling as k grows.",
 best:(k,m)=>"The smallest possible MSE here is "+m+", at k = "+k+".",
 better:"smaller than",worse:"larger than",same:"equal to",
 updated:(w,c,b)=>"Updated: the ridge MSE is "+w+" the least-squares MSE. Ridge was closer to the true coefficients in "+c+" of the simulated samples. "+b,
 zero:b=>"Updated: at k = 0 ridge and least squares are identical. "+b
};
const $=id=>document.getElementById(id);
const rIn=$("esa-ridge-rho"),aIn=$("esa-ridge-b1"),bIn=$("esa-ridge-b2"),sIn=$("esa-ridge-sigma"),kIn=$("esa-ridge-k"),kOut=$("esa-ridge-kvalue"),seedIn=$("esa-ridge-seed"),status=$("esa-ridge-status"),body=$("esa-ridge-table"),svg=$("esa-ridge-chart");
const NS="http://www.w3.org/2000/svg";
const fmt=(v,d)=>v.toFixed(d).replace("-","−").replace(/^−(0(\.0+)?)$/,"$1");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(p,best){
 const W=360,Hh=230,L=42,Rm=10,Tp=12,B=36,N=200,at=k=>theory(p[0],p[1],p[2],p[3],k),ols=at(0).mse;
 let low=Infinity;for(let i=0;i<=N;i++)low=Math.min(low,at(KMAX*i/N).mse);
 const top=Math.min(ols,Math.max(4*low,1.1*at(KMAX).mse)),X=k=>L+k*(W-L-Rm)/KMAX,Y=v=>Tp+(top-Math.min(v,top))*(Hh-Tp-B)/top;
 svg.replaceChildren();svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:Hh-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:Hh-B,x2:W-Rm,y2:Hh-B,stroke:"currentColor","stroke-opacity":".4"}));
 [0,top].forEach(v=>svg.appendChild(el("text",{x:L-4,y:Y(v)+4,"text-anchor":"end","font-size":"11",fill:"currentColor"},v.toFixed(1))));
 [0,0.5,1].forEach(k=>svg.appendChild(el("text",{x:X(k),y:Hh-B+14,"text-anchor":k===1?"end":"middle","font-size":"11",fill:"currentColor"},String(k))));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:Hh-5,"text-anchor":"middle","font-size":"11",fill:"currentColor"},"k"));
 for(const [key,color,dash] of [["variance","#2563eb","7 4"],["bias2","#b45309","2 3"],["mse","currentColor",""]]){
  let d="";for(let i=0;i<=N;i++){const k=KMAX*i/N;d+=(i?" L":"M")+X(k).toFixed(1)+" "+Y(at(k)[key]).toFixed(1);}
  const a={d,fill:"none",stroke:color,"stroke-width":"2.4","data-series":key};if(dash)a["stroke-dasharray"]=dash;svg.appendChild(el("path",a));
 }
 if(best!==null&&best<=KMAX)svg.appendChild(el("path",{d:"M"+(X(best)-5).toFixed(1)+" "+(Hh-B+1)+" l5 -8 l5 8 z",fill:"#0f766e","data-series":"best"}));
 svg.appendChild(el("line",{x1:X(p[4]),x2:X(p[4]),y1:Tp,y2:Hh-B,stroke:"currentColor","stroke-opacity":".45"}));
 svg.appendChild(el("circle",{cx:X(p[4]).toFixed(1),cy:Y(at(p[4]).mse).toFixed(1),r:"4.5",fill:"#b91c1c"}));
}
function render(){
 const inputs=[rIn,aIn,bIn,sIn,kIn],p=inputs.map(e=>Number(e.value)),seed=Number(seedIn.value);
 kOut.textContent=p[4].toFixed(2);body.replaceChildren();svg.replaceChildren();
 const sim=[...inputs,seedIn].every(e=>e.value.trim())?simulate(...p,seed):null;
 if(!sim){status.textContent=TX.invalid;return;}
 const o=theory(p[0],p[1],p[2],p[3],0),r=theory(...p),best=bestK(p[0],p[1],p[2],p[3]);
 const cells=[[o.mean[0],r.mean[0]],[o.mean[1],r.mean[1]],[o.sd,r.sd],[o.variance,r.variance],[o.bias2,r.bias2],[o.mse,r.mse],[sim.ols,sim.ridge]];
 cells.forEach((c,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const v of c){const td=document.createElement("td");td.textContent=fmt(v,3);tr.appendChild(td);}body.appendChild(tr);});
 draw(p,best);
 const b=best===null?TX.none:TX.best(best.toFixed(3),theory(p[0],p[1],p[2],p[3],best).mse.toFixed(3));
 status.textContent=p[4]===0?TX.zero(b):TX.updated(r.mse<o.mse?TX.better:r.mse>o.mse?TX.worse:TX.same,(100*sim.closer).toFixed(1)+"%",b);
}
[rIn,aIn,bIn,sIn,seedIn].forEach(e=>e.addEventListener("change",render));
kIn.addEventListener("input",render);
$("esa-ridge-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-ridge-reset").addEventListener("click",()=>{rIn.value=String(DEFAULTS.rho);aIn.value=String(DEFAULTS.b1);bIn.value=String(DEFAULTS.b2);sIn.value=String(DEFAULTS.sigma);kIn.value=String(DEFAULTS.k);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
