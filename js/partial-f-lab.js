/* Batch #128: partial F-test for q added predictors, from the sums of squares of two nested models with an intercept.
     F = ((SSE_R - SSE_F) / q) / (SSE_F / m),  m = n - r - q - 1,
   where the reduced model has r predictors and the full model has r + q.
   The adjusted R-squared of the full model is higher exactly when F > 1.
   Pure math is exposed on window.esaPartialF before any DOM work. */
(function(){
"use strict";
const PRESETS={auto:{n:392,r:2,q:3,sst:23818.99,ssr:4568.95,ssf:4554.99},cars73:{n:40,r:0,q:2,sst:861.6,ssr:861.6,ssf:170.87},border:{n:40,r:2,q:1,sst:1000,ssr:400,ssf:380}};
function lgamma(x){
 const c=[676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
 if(x<0.5)return Math.log(Math.PI/Math.sin(Math.PI*x))-lgamma(1-x);
 x-=1;let a=0.99999999999980993;const t=x+7.5;
 for(let i=0;i<8;i++)a+=c[i]/(x+i+1);
 return 0.5*Math.log(2*Math.PI)+(x+0.5)*Math.log(t)-t+Math.log(a);
}
// Regularized incomplete beta function (continued fraction, modified Lentz method).
function ibeta(x,a,b){
 if(x<=0)return 0;
 if(x>=1)return 1;
 if(x>(a+1)/(a+b+2))return 1-ibeta(1-x,b,a);
 const tiny=1e-300,front=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log1p(-x))/a;
 let c=1,d=1-(a+b)*x/(a+1);d=1/(Math.abs(d)<tiny?tiny:d);let h=d;
 for(let k=1;k<=1000;k++){
  let v=k*(b-k)*x/((a+2*k-1)*(a+2*k));
  d=1+v*d;d=1/(Math.abs(d)<tiny?tiny:d);c=1+v/c;if(Math.abs(c)<tiny)c=tiny;h*=d*c;
  v=-(a+k)*(a+b+k)*x/((a+2*k)*(a+2*k+1));
  d=1+v*d;d=1/(Math.abs(d)<tiny?tiny:d);c=1+v/c;if(Math.abs(c)<tiny)c=tiny;
  const s=d*c;h*=s;if(Math.abs(s-1)<1e-15)break;
 }
 return front*h;
}
// Upper tail P(F > f), computed directly so that small p-values keep their precision.
function fTail(f,q,m){return f<=0?1:ibeta(m/(m+q*f),m/2,q/2);}
function fDensity(f,q,m){
 if(f<=0)return 0;
 return Math.exp(lgamma((q+m)/2)-lgamma(q/2)-lgamma(m/2)+q/2*Math.log(q/m)+(q/2-1)*Math.log(f)-(q+m)/2*Math.log1p(q*f/m));
}
function fCritical(alpha,q,m){
 let lo=0,hi=1;while(fTail(hi,q,m)>alpha&&hi<1e9)hi*=2;
 for(let i=0;i<200;i++){const mid=(lo+hi)/2;if(fTail(mid,q,m)>alpha)lo=mid;else hi=mid;}
 return (lo+hi)/2;
}
function check(p){
 const whole=[p.n,p.r,p.q].every(Number.isInteger);
 if(!whole||p.n<4||p.n>100000||p.r<0||p.r>50||p.q<1||p.q>50||p.n-p.r-p.q-1<2)return "counts";
 if(![p.sst,p.ssr,p.ssf].every(Number.isFinite)||p.ssf<=0||p.sst>1e12||p.ssr<p.ssf||p.sst<p.ssr)return "sums";
 if(p.r===0&&Math.abs(p.ssr-p.sst)>1e-6*p.sst)return "empty";
 return "";
}
function analyze(p){
 if(check(p))return null;
 const m=p.n-p.r-p.q-1,F=((p.ssr-p.ssf)/p.q)/(p.ssf/m),adj=(s,df)=>1-(s/df)/(p.sst/(p.n-1));
 return {m,F,p:fTail(F,p.q,m),critical:fCritical(0.05,p.q,m),r2:[1-p.ssr/p.sst,1-p.ssf/p.sst],adj:[adj(p.ssr,m+p.q),adj(p.ssf,m)],s:[Math.sqrt(p.ssr/(m+p.q)),Math.sqrt(p.ssf/m)]};
}
window.esaPartialF={PRESETS,ibeta,fTail,fDensity,fCritical,check,analyze};

const root=document.getElementById("esa-pf-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>"\u2066"+v+"\u2069";
const TX=AR?{
 counts:"أدخل أعدادًا صحيحة: n من 4 إلى 100000، وr من 0 إلى 50، وq من 1 إلى 50، على أن تبقى درجتا حرية للبواقي على الأقل.",
 sums:"يجب أن تحقق مجاميع المربعات: "+iso("SST ≥ SSE")+" للنموذج المختزل، وهو لا يقل عن SSE للنموذج الكامل، وأن يكون الأخير موجبًا.",
 empty:"إذا لم يكن في النموذج المختزل متنبئات "+iso("(r = 0)")+" فإن SSE له يساوي SST.",
 chart:"توزيع F عندما تكون جميع المعاملات المضافة أصفارًا",critical:"القيمة الحرجة ",adj:"R² المعدَّل"
}:{
 counts:"Enter whole numbers: n from 4 to 100000, r from 0 to 50, q from 1 to 50, with at least 2 residual degrees of freedom left.",
 sums:"The sums of squares must satisfy SST ≥ SSE of the reduced model ≥ SSE of the full model > 0.",
 empty:"A reduced model without predictors (r = 0) has SSE equal to SST.",
 chart:"F distribution when the added coefficients are all zero",critical:"critical ",adj:"Adjusted R²"
};
const $=id=>document.getElementById(id),KEYS=["n","r","q","sst","ssr","ssf"],NS="http://www.w3.org/2000/svg";
const input={};KEYS.forEach(k=>{input[k]=$("esa-pf-"+k);});
const status=$("esa-pf-status"),body=$("esa-pf-table"),svg=$("esa-pf-chart");
const pText=v=>v<0.0001?"< 0.0001":"= "+v.toFixed(4);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r,q){
 const W=360,H=200,L=14,R=14,T=14,B=34,max=Math.max(1.6*r.critical,Math.min(1.15*r.F,3*r.critical));
 const xs=Array.from({length:241},(_,i)=>max*(i+0.5)/241),ys=xs.map(x=>fDensity(x,q,r.m));
 const top=1.05*Math.min(Math.max(...ys),q<3?1.2:Infinity),X=v=>L+v*(W-L-R)/max,Y=v=>H-B-Math.min(v,top)*(H-T-B)/top;
 const path=(a,b)=>a.map((x,i)=>(i?"L":"M")+X(x).toFixed(1)+" "+Y(b[i]).toFixed(1)).join("");
 svg.appendChild(el("title",{},TX.chart));
 const k=xs.findIndex(x=>x>=r.critical),tx=xs.slice(k);
 svg.appendChild(el("path",{d:path(tx,ys.slice(k))+"L"+X(tx[tx.length-1]).toFixed(1)+" "+(H-B)+"L"+X(tx[0]).toFixed(1)+" "+(H-B)+"Z",fill:"#c2410c","fill-opacity":".35"}));
 svg.appendChild(el("path",{d:path(xs,ys),fill:"none",stroke:"currentColor","stroke-width":"2"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".5"}));
 const off=r.F>max,f=off?max:r.F;
 svg.appendChild(el("line",{x1:X(f).toFixed(1),y1:T,x2:X(f).toFixed(1),y2:H-B,stroke:"#1d4ed8","stroke-width":"2","stroke-dasharray":off?"4 3":"none"}));
 for(const v of [0,1])svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-B+15,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v)));
 svg.appendChild(el("text",{x:X(r.critical).toFixed(1),y:H-B+28,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.critical+r.critical.toFixed(2)));
}
function render(){
 const p={};KEYS.forEach(k=>{p[k]=input[k].value.trim()===""?NaN:Number(input[k].value);});
 body.replaceChildren();svg.replaceChildren();
 const problem=check(p);
 if(problem){status.textContent=TX[problem];return;}
 const r=analyze(p),reject=r.F>r.critical,rises=r.adj[1]>r.adj[0];
 for(const row of [["R²",r.r2[0].toFixed(4),r.r2[1].toFixed(4)],[TX.adj,r.adj[0].toFixed(4),r.adj[1].toFixed(4)],["σ̂",r.s[0].toFixed(3),r.s[1].toFixed(3)]]){
  const tr=document.createElement("tr");for(const v of row){const td=document.createElement("td");td.textContent=v;tr.appendChild(td);}body.appendChild(tr);
 }
 if(AR)status.textContent=iso("F = "+r.F.toFixed(3))+" بدرجتي حرية "+p.q+" و"+r.m+"، و"+iso("p "+pText(r.p))+". عند المستوى 5% "+(reject?"يرفض الاختبار":"لا يرفض الاختبار")+" النموذج المختزل. "+(rises?"ويرتفع R² المعدَّل لأن F أكبر من 1.":"ولا يرتفع R² المعدَّل لأن F ليست أكبر من 1.");
 else status.textContent="F = "+r.F.toFixed(3)+" on "+p.q+" and "+r.m+" degrees of freedom, p "+pText(r.p)+". At the 5% level the test "+(reject?"rejects":"does not reject")+" the reduced model. Adjusted R² "+(rises?"rises, because F is above 1.":"does not rise, because F is not above 1.");
 draw(r,p.q);
}
function set(name){KEYS.forEach(k=>{input[k].value=String(PRESETS[name][k]);});render();}
KEYS.forEach(k=>input[k].addEventListener("input",render));
[["auto","auto"],["cars","cars73"],["border","border"]].forEach(([id,name])=>$("esa-pf-"+id).addEventListener("click",()=>set(name)));
render();
})();
