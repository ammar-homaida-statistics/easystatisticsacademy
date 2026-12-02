/* Batch #108: Type S (sign) and Type M (magnitude) errors of a two-sided z test, after
   Gelman & Carlin (2014), "Beyond power calculations", Perspectives on Psychological Science 9(6).
   Model: the estimate is normal with mean D (the assumed true effect, D > 0) and known standard
   error s; the study is "significant" when |estimate| / s >= z = z_{1-alpha/2}.
   With lambda = D/s and X = estimate/s ~ N(lambda, 1):
     p_hi = P(X >= z) = Phi(lambda - z),  p_lo = P(X <= -z) = Phi(-z - lambda),  power = p_hi + p_lo,
     Type S rate = p_lo / power,
     E[|X|; significant] = lambda (p_hi - p_lo) + phi(z - lambda) + phi(z + lambda),
     exaggeration ratio = E[|X| | significant] / lambda.
   A seeded simulation (mulberry32 + Box-Muller) gives an independent check in the page.
   Pure math is exposed on window.esaTypeSM before any DOM work, for independent benchmarks. */
(function(){
"use strict";
// Cephes-style rational approximation for erfc (as in two-proportion-power.js).
const T=[9.60497373987051638749,90.0260197203842689217,2232.00534594684319226,7003.32514112805075473,55592.3013010394962768];
const U=[33.5617141647503099647,521.357949780152679795,4594.32382970980127987,22629.0000613890934246,49267.3942608635921086];
const P=[2.46196981473530512524e-10,.564189564831068821977,7.46321056442269912687,48.6371970985681366614,196.520832956077098242,526.445194995477358631,934.52852717195760754,1027.55188689515710272,557.535335369399327526];
const Q=[13.2281951154744992508,86.7072140885989742329,354.937778887819891062,975.708501743205489753,1823.90916687909736289,2246.33760818710981792,1656.66309194161350182,557.535340817727675546];
const R=[.564189583547755073984,1.27536670759978104416,5.01905042251180477414,6.16021097993053585195,7.40974269950448939160,2.97886665372100240670];
const S=[2.26052863220117276590,9.39603524938001434673,12.0489539808096656605,17.0814450747565897222,9.60896809063285878198,3.36907645100081516050];
function polevl(x,a){let y=a[0];for(let i=1;i<a.length;i++)y=y*x+a[i];return y;}
function p1evl(x,a){let y=x+a[0];for(let i=1;i<a.length;i++)y=y*x+a[i];return y;}
function erfc(x){
 if(x<0)return 2-erfc(-x);
 if(x<1)return 1-x*polevl(x*x,T)/p1evl(x*x,U);
 if(x>27)return 0;
 return Math.exp(-x*x)*(x<8?polevl(x,P)/p1evl(x,Q):polevl(x,R)/p1evl(x,S));
}
function normalCDF(z){return z<0?0.5*erfc(-z/Math.SQRT2):1-0.5*erfc(z/Math.SQRT2);}
function normalPDF(z){return Math.exp(-0.5*z*z)/Math.sqrt(2*Math.PI);}
function normalQuantile(p){
 if(!(p>0&&p<1))return NaN;
 let lo=-12,hi=12;for(let i=0;i<90;i++){const m=(lo+hi)/2;if(normalCDF(m)<p)lo=m;else hi=m;}
 return (lo+hi)/2;
}
const ALPHAS=[0.01,0.05,0.1],MIN_RATIO=0.05,MAX_RATIO=20,MIN_V=0.001,MAX_V=1000;
function valid(D,s,alpha){
 return Number.isFinite(D)&&Number.isFinite(s)&&D>=MIN_V&&D<=MAX_V&&s>=MIN_V&&s<=MAX_V&&
  ALPHAS.includes(alpha)&&D/s>=MIN_RATIO-1e-12&&D/s<=MAX_RATIO+1e-12;
}
function analytic(D,s,alpha){
 if(!valid(D,s,alpha))return null;
 const z=normalQuantile(1-alpha/2),l=D/s;
 const pHi=normalCDF(l-z),pLo=normalCDF(-z-l),power=pHi+pLo;
 const absMean=l*(pHi-pLo)+normalPDF(z-l)+normalPDF(z+l);
 return {D,s,alpha,z,lambda:l,power,pHi,pLo,typeS:pLo/power,exaggeration:absMean/(power*l),
  minSig:z*s,minSigRatio:z/l};
}
// Deterministic uniform generator (mulberry32) and standard normals by Box-Muller.
function mulberry32(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function normals(seed,n){
 const u=mulberry32(seed),out=new Float64Array(n);
 for(let i=0;i<n;i+=2){
  const u1=1-u(),u2=u(),r=Math.sqrt(-2*Math.log(u1));
  out[i]=r*Math.cos(2*Math.PI*u2);if(i+1<n)out[i+1]=r*Math.sin(2*Math.PI*u2);
 }
 return out;
}
const SIMS=20000;
function simulate(D,s,alpha,seed,n){
 if(!valid(D,s,alpha)||!Number.isInteger(seed)||seed<1||seed>999999)return null;
 n=n||SIMS;
 const z=normalQuantile(1-alpha/2),e=normals(seed,n),est=new Float64Array(n);
 let sig=0,wrong=0,absSum=0;
 for(let i=0;i<n;i++){
  const x=D+s*e[i];est[i]=x;
  if(Math.abs(x)>=z*s){sig++;absSum+=Math.abs(x);if(x<0)wrong++;}
 }
 return {n,estimates:est,sig,power:sig/n,typeS:sig?wrong/sig:null,exaggeration:sig?absSum/sig/D:null,cut:z*s};
}
window.esaTypeSM={normalCDF,normalPDF,normalQuantile,analytic,simulate,mulberry32,normals,SIMS,MIN_RATIO,MAX_RATIO};

const root=document.getElementById("esa-tsm-lab");if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 error:"أدخل أثرًا حقيقيًا D وخطأً معياريًا s بين 0.001 و1000، بحيث تقع النسبة D/s بين 0.05 و20، وبذرة عددًا صحيحًا بين 1 و999999.",
 note:(r)=>"عند هذه القيم تبلغ القوة "+f3(r.power)+". وكل تقدير دالّ إحصائيًا يجب أن تبلغ قيمته المطلقة "+f3(r.minSig)+" على الأقل، أي "+f2(r.minSigRatio)+" ضعف الأثر الحقيقي.",
 noSig:"لم تظهر أي دراسة دالّة في هذه المحاكاة.",
 chartTitle:"تقديرات 200 دراسة محاكاة",
 chartDesc:(r)=>"كل دائرة تقدير من دراسة محاكاة. الدوائر المملوءة دالّة إحصائيًا. الخط المتصل عند الأثر الحقيقي "+f3(r.D)+"، والخطان المتقطعان عند حدّي الدلالة ±"+f3(r.minSig)+"."
}:{
 error:"Enter a true effect D and a standard error s between 0.001 and 1000 with D/s between 0.05 and 20, and an integer seed between 1 and 999999.",
 note:(r)=>"At these values the power is "+f3(r.power)+". Every significant estimate must be at least "+f3(r.minSig)+" in absolute value, that is "+f2(r.minSigRatio)+" times the true effect.",
 noSig:"No simulated study was significant.",
 chartTitle:"Estimates from 200 simulated studies",
 chartDesc:(r)=>"Each circle is the estimate from one simulated study. Filled circles are statistically significant. The solid line marks the true effect "+f3(r.D)+"; the dashed lines mark the significance cut-offs ±"+f3(r.minSig)+"."
};
function f3(x){return x===null?"—":x.toFixed(3);}
function f2(x){return x.toFixed(2);}
function f4(x){return x===null?"—":x.toFixed(4);}
const get=k=>root.querySelector("#esa-tsm-"+k);
function read(k){const v=get(k).value.trim();return v===""?NaN:Number(v);}
const ns="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(ns,tag);for(const k in attrs)e.setAttribute(k,String(attrs[k]));if(text!==undefined)e.textContent=text;return e;}
function draw(r,sim){
 const svg=get("chart"),W=480,H=170,pad=20,shown=Math.min(200,sim.n),est=sim.estimates;
 let lo=Math.min(-r.minSig,0),hi=Math.max(r.minSig,r.D);
 for(let i=0;i<shown;i++){lo=Math.min(lo,est[i]);hi=Math.max(hi,est[i]);}
 const span=(hi-lo)||1;lo-=0.05*span;hi+=0.05*span;
 const X=x=>pad+(W-2*pad)*(x-lo)/(hi-lo);
 const kids=[el("title",{},TX.chartTitle),el("desc",{},TX.chartDesc(r))];
 kids.push(el("line",{x1:pad,x2:W-pad,y1:H-22,y2:H-22,stroke:"currentColor","stroke-width":1}));
 [[-r.minSig,"5 4"],[r.minSig,"5 4"]].forEach(([x,d])=>kids.push(el("line",{x1:X(x),x2:X(x),y1:10,y2:H-22,stroke:"currentColor","stroke-dasharray":d})));
 kids.push(el("line",{x1:X(r.D),x2:X(r.D),y1:10,y2:H-22,stroke:"#0f766e","stroke-width":2.5}));
 kids.push(el("line",{x1:X(0),x2:X(0),y1:H-27,y2:H-17,stroke:"currentColor","stroke-width":2}));
 kids.push(el("text",{x:X(0),y:H-4,"font-size":12,"text-anchor":"middle",fill:"currentColor"},"0"));
 kids.push(el("text",{x:Math.min(W-pad-4,Math.max(pad+4,X(r.D))),y:H-4,"font-size":12,"text-anchor":"middle",fill:"#0f766e"},"D"));
 const rng=mulberry32(97);
 for(let i=0;i<shown;i++){
  const sig=Math.abs(est[i])>=r.minSig,y=18+rng()*(H-48);
  kids.push(el("circle",{cx:X(est[i]),cy:y,r:3.5,fill:sig?"#b45309":"none",stroke:sig?"#b45309":"currentColor","stroke-width":1,opacity:sig?1:0.55}));
 }
 svg.replaceChildren(...kids);
 svg.setAttribute("aria-label",TX.chartTitle+". "+TX.chartDesc(r));
}
function render(){
 const D=read("d"),s=read("se"),alpha=Number(get("alpha").value),seed=read("seed");
 const r=analytic(D,s,alpha),sim=r?simulate(D,s,alpha,seed):null,ok=!!(r&&sim);
 get("error").hidden=ok;get("results").hidden=!ok;get("chart").style.display=ok?"block":"none";
 ["d","se","seed"].forEach(k=>get(k).setAttribute("aria-invalid",ok?"false":"true"));
 if(!ok){get("error").textContent=TX.error;return;}
 get("power").textContent=f4(r.power);get("types").textContent=f4(r.typeS);get("exag").textContent=f2(r.exaggeration);
 get("simpower").textContent=f4(sim.power);get("simtypes").textContent=f4(sim.typeS);
 get("simexag").textContent=sim.exaggeration===null?"—":f2(sim.exaggeration);get("nsim").textContent=sim.n.toLocaleString("en-US");
 get("note").textContent=TX.note(r)+(sim.sig?"":" "+TX.noSig);
 draw(r,sim);
}
["d","se","seed"].forEach(k=>get(k).addEventListener("input",render));
get("alpha").addEventListener("change",render);
get("reset").addEventListener("click",()=>{get("d").value="1";get("se").value="1";get("alpha").value="0.05";get("seed").value="2026";render();});
render();
})();
