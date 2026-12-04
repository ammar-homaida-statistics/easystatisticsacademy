/* Batch #109: effect size versus sample size for two independent groups of equal size n.
   For a fixed observed Cohen's d, the t statistic is t = d*sqrt(n/2) with df = 2n - 2.
   Shows the two-sided p-value, Hedges' g = J*d (exact J), the exact confidence interval for the
   standardized difference delta (inverting the noncentral t distribution) and the large-sample
   Hedges-Olkin interval d +/- z*SE. The noncentral t CDF is computed as E[Phi(t*S - ncp)] with
   S = sqrt(chi2_df/df), by composite Simpson integration, which stays accurate for large ncp.
   Pure math is exposed on window.esaEffectSize before any DOM work, for independent benchmarks.
   Batch #110: bilingual; an Arabic page sets data-locale="ar" on #esa-es-lab (same element IDs). */
(function(){
"use strict";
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
function normalQuantile(p){
 if(!(p>0&&p<1))return NaN;
 let lo=-12,hi=12;for(let i=0;i<90;i++){const m=(lo+hi)/2;if(normalCDF(m)<p)lo=m;else hi=m;}
 return (lo+hi)/2;
}
const G=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];
function logGamma(z){
 if(z<.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-logGamma(1-z);
 z-=1;let a=G[0];for(let i=1;i<G.length;i++)a+=G[i]/(z+i);
 const t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(a);
}
function betaFraction(a,b,x){
 const TINY=1e-300,EPS=4e-15;let qab=a+b,qap=a+1,qam=a-1,c=1,d=1-qab*x/qap;
 if(Math.abs(d)<TINY)d=TINY;d=1/d;let h=d;
 for(let m=1;m<=2000;m++){
  const m2=2*m;let aa=m*(b-m)*x/((qam+m2)*(a+m2));
  d=1+aa*d;if(Math.abs(d)<TINY)d=TINY;c=1+aa/c;if(Math.abs(c)<TINY)c=TINY;d=1/d;h*=d*c;
  aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));
  d=1+aa*d;if(Math.abs(d)<TINY)d=TINY;c=1+aa/c;if(Math.abs(c)<TINY)c=TINY;d=1/d;
  const del=d*c;h*=del;if(Math.abs(del-1)<EPS)break;
 }
 return h;
}
function betaInc(x,a,b){
 if(x<=0)return 0;if(x>=1)return 1;
 const bt=Math.exp(logGamma(a+b)-logGamma(a)-logGamma(b)+a*Math.log(x)+b*Math.log1p(-x));
 return x<(a+1)/(a+b+2)?bt*betaFraction(a,b,x)/a:1-bt*betaFraction(b,a,1-x)/b;
}
// Two-sided p-value of the pooled two-sample t test: 2*P(T_df >= |t|) = I_{df/(df+t^2)}(df/2, 1/2).
function twoSidedP(t,df){return t===0?1:Math.min(1,betaInc(df/(df+t*t),df/2,.5));}
// P(T <= t) for T ~ noncentral t(df, ncp), as E[Phi(t*S - ncp)], S = sqrt(chi2_df/df).
const STEPS=2000;
function nctCDF(t,df,ncp){
 const h=df/2,logC=Math.log(2)+h*Math.log(h)-logGamma(h);
 const lo=Math.max(0,1-12/Math.sqrt(2*df)),hi=1+12/Math.sqrt(2*df);
 const w=(hi-lo)/STEPS;let sum=0;
 for(let i=0;i<=STEPS;i++){
  const s=lo+i*w;if(s<=0)continue;
  const dens=Math.exp(logC+(df-1)*Math.log(s)-h*s*s);
  sum+=(i===0||i===STEPS?1:(i%2?4:2))*dens*normalCDF(t*s-ncp);
 }
 return Math.min(1,Math.max(0,sum*w/3));
}
// Find ncp with g(ncp)=target for a function that decreases in ncp, by bracketing then bisection.
function solve(g,target,start){
 let lo=start-5,hi=start+5,k=0;
 while(g(lo)<target&&k<60){lo-=(hi-lo);k++;}
 while(g(hi)>target&&k<120){hi+=(hi-lo);k++;}
 for(let i=0;i<80;i++){const m=(lo+hi)/2;if(g(m)>target)lo=m;else hi=m;}
 return (lo+hi)/2;
}
function hedgesJ(df){return Math.exp(logGamma(df/2)-logGamma((df-1)/2))/Math.sqrt(df/2);}
const LEVELS=[0.9,0.95,0.99],MAXN=5000,MAXD=3;
function valid(d,n,level){
 return Number.isFinite(d)&&Math.abs(d)<=MAXD&&Number.isInteger(n)&&n>=2&&n<=MAXN&&LEVELS.includes(level);
}
function analyze(d,n,level){
 if(!valid(d,n,level))return null;
 const df=2*n-2,k=Math.sqrt(n/2),t=d*k,a=1-level;
 const cdf=ncp=>nctCDF(t,df,ncp);
 // Lower limit: P(T >= t_obs | ncp) = a/2; upper limit: P(T <= t_obs | ncp) = a/2.
 const lower=solve(cdf,1-a/2,t)/k,upper=solve(cdf,a/2,t)/k;
 const J=hedgesJ(df),se=Math.sqrt(2/n+d*d/(4*n)),z=normalQuantile(1-a/2);
 return {d,n,df,t,p:twoSidedP(t,df),J,g:J*d,lower,upper,se,approxLower:d-z*se,approxUpper:d+z*se};
}
const LADDER=[10,20,40,100,400,1000];
window.esaEffectSize={normalCDF,normalQuantile,logGamma,betaInc,twoSidedP,nctCDF,hedgesJ,analyze,valid,LADDER,LEVELS,MAXN,MAXD};

const root=document.getElementById("esa-es-lab");
if(!root)return;
const $=id=>document.getElementById(id);
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل قيمة d بين −3 و3 وعددًا صحيحًا n من 2 إلى 5000 في كل مجموعة.",
 updated:(d,n,pct,lo,hi)=>"تم التحديث: مع d = "+d+" وn = "+n+" في كل مجموعة، تمتد فترة "+pct+"% الدقيقة لـ δ من "+lo+" إلى "+hi+"."
}:{
 invalid:"Enter d between −3 and 3 and a whole number n from 2 to 5000 per group.",
 updated:(d,n,pct,lo,hi)=>"Updated: with d = "+d+" and n = "+n+" per group, the exact "+pct+"% interval for δ runs from "+lo+" to "+hi+"."
};
const dIn=$("esa-es-d"),nIn=$("esa-es-n"),lvIn=$("esa-es-level"),status=$("esa-es-status");
function f(x,dp){return Number.isFinite(x)?x.toFixed(dp):"—";}
function fp(p){return p<1e-4?"< 0.0001":p.toFixed(4);}
function cell(tr,v,tag){const c=document.createElement(tag||"td");c.textContent=String(v);tr.appendChild(c);}
function clearOut(){["t","p","g","ci","approx","width"].forEach(id=>{$("esa-es-"+id).textContent="—";});$("esa-es-ladder").replaceChildren();}
function render(){
 const d=Number(dIn.value),n=Number(nIn.value),level=Number(lvIn.value);
 if(!dIn.value.trim()||!nIn.value.trim()||!valid(d,n,level)){
  clearOut();
  status.textContent=TX.invalid;
  return;
 }
 const r=analyze(d,n,level),pct=Math.round(level*100);
 $("esa-es-t").textContent=f(r.t,3)+" (df = "+r.df+")";
 $("esa-es-p").textContent=fp(r.p);
 $("esa-es-g").textContent=f(r.g,3)+" (J = "+f(r.J,4)+")";
 $("esa-es-ci").textContent="("+f(r.lower,3)+", "+f(r.upper,3)+")";
 $("esa-es-approx").textContent="("+f(r.approxLower,3)+", "+f(r.approxUpper,3)+")";
 $("esa-es-width").textContent=f(r.upper-r.lower,3);
 const body=$("esa-es-ladder");body.replaceChildren();
 LADDER.forEach(m=>{
  const q=analyze(d,m,level),tr=document.createElement("tr");
  cell(tr,m,"th");cell(tr,f(q.t,2));cell(tr,fp(q.p));cell(tr,"("+f(q.lower,2)+", "+f(q.upper,2)+")");
  tr.firstChild.setAttribute("scope","row");body.appendChild(tr);
 });
 status.textContent=TX.updated(f(d,2),n,pct,f(r.lower,3),f(r.upper,3));
}
[dIn,nIn,lvIn].forEach(el=>el.addEventListener("change",render));
$("esa-es-run").addEventListener("click",render);
$("esa-es-reset").addEventListener("click",()=>{dIn.value="0.6";nIn.value="40";lvIn.value="0.95";render();});
render();
})();
