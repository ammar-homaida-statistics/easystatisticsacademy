/* Batch #107: sample size per group for comparing two independent proportions (equal groups,
   two-sided test), with the exact power of the resulting design.
   Planning formulas: the normal-approximation formula for the pooled two-proportion z test
   (equivalently the Pearson chi-square test without continuity correction) and the
   Fleiss–Tytun–Ury (1980) continuity-corrected size for the Yates-corrected test.
   Exact power: double sum over both binomial distributions of P(reject), with no approximation
   other than ignoring binomial mass beyond 10 standard deviations (+10 counts) from the mean.
   Pure math is exposed on window.esaTwoPropPower before any DOM work, for independent benchmarks. */
(function(){
"use strict";
// Cephes-style rational approximation for erfc (as in z-test-power-curve.js and t-sample-size-planner.js).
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
const MAX_EXACT=1000000; // per-group n above which the exact power is skipped (browser cost)
const MIN_P=0.001,MAX_P=0.999;

// Unrounded per-group n for the pooled z test: [z_a*sqrt(2 pbar qbar) + z_b*sqrt(p1q1+p2q2)]^2 / (p1-p2)^2.
function nNormal(p1,p2,alpha,power){
 const za=normalQuantile(1-alpha/2),zb=normalQuantile(power),pb=(p1+p2)/2,d=Math.abs(p1-p2);
 const a=za*Math.sqrt(2*pb*(1-pb))+zb*Math.sqrt(p1*(1-p1)+p2*(1-p2));
 return a*a/(d*d);
}
// Fleiss, Tytun & Ury (1980): n' = (n/4)(1 + sqrt(1 + 4/(n|p1-p2|)))^2.
function nFleiss(n,p1,p2){const s=1+Math.sqrt(1+4/(n*Math.abs(p1-p2)));return n/4*s*s;}

// Binomial(n,p) probabilities on a window [lo,hi] around the mean, by the ratio recurrence from
// the mode, then normalized over the window (mass outside it is below about 1e-20).
function pmfWindow(n,p){
 const sd=Math.sqrt(n*p*(1-p)),mean=n*p;
 const lo=Math.max(0,Math.floor(mean-10*sd-10)),hi=Math.min(n,Math.ceil(mean+10*sd+10));
 const mode=Math.min(hi,Math.max(lo,Math.floor((n+1)*p))),w=new Float64Array(hi-lo+1),r=p/(1-p);
 w[mode-lo]=1;
 for(let k=mode;k<hi;k++)w[k+1-lo]=w[k-lo]*(n-k)/(k+1)*r;
 for(let k=mode;k>lo;k--)w[k-1-lo]=w[k-lo]*k/(n-k+1)/r;
 let s=0;for(let i=0;i<w.length;i++)s+=w[i];
 for(let i=0;i<w.length;i++)w[i]/=s;
 return {lo,hi,w};
}
// Exact P(reject H0: p1 = p2) for the two-sided pooled z test at level alpha, n per group.
// yates=true uses Z = (|x1-x2|/n - 1/n) / SE (the Yates-corrected chi-square test, df = 1).
// Tables with pooled estimate 0 or 1 never reject.
function exactPower(p1,p2,n,alpha,yates){
 const c=normalQuantile(1-alpha/2),A=pmfWindow(n,p1),B=pmfWindow(n,p2),cc=yates?1:0,k=c*c/(2*n);
 // Reject when (|x1-x2| - cc)^2 >= c^2 * m(2n-m)/(2n), m = x1 + x2, |x1-x2| > cc.
 // (Z^2 with the pooled standard error; tables with m = 0 or m = 2n have |x1-x2| = 0 and never reject.)
 const rej=(x1,x2)=>{const num=Math.abs(x1-x2)-cc;if(num<=0)return false;const m=x1+x2;return num*num>=k*m*(2*n-m);};
 // For fixed x1 the condition is convex in x2 on each side, so the rejection region is
 // {x2 <= L} union {x2 >= R}; locate L and R from the quadratic roots, then confirm on integers.
 const cum=new Float64Array(B.w.length+1);for(let j=0;j<B.w.length;j++)cum[j+1]=cum[j]+B.w[j];
 const tail=new Float64Array(B.w.length+1);for(let j=B.w.length-1;j>=0;j--)tail[j]=tail[j+1]+B.w[j];
 const root=(a,b,s)=>(k*s+Math.sqrt(k*k*s*s+4*(1+k)*k*Math.max(0,a*b)))/(2*(1+k));
 let total=0;
 for(let i=0;i<A.w.length;i++){
  const x1=A.lo+i,f=A.w[i];
  let R=Math.ceil(x1+cc+root(2*x1+cc,2*n-2*x1-cc,2*n-4*x1-2*cc));
  while(R>x1+cc+1&&rej(x1,R-1))R--;
  while(R<=n&&!rej(x1,R))R++;
  let L=Math.floor(x1-cc-root(2*x1-cc,2*n-2*x1+cc,4*x1-2*cc-2*n));
  while(L<x1-cc-1&&rej(x1,L+1))L++;
  while(L>=0&&!rej(x1,L))L--;
  let s=0;
  if(R<=B.hi)s+=tail[Math.max(R,B.lo)-B.lo];
  if(L>=B.lo)s+=cum[Math.min(L,B.hi)-B.lo+1];
  total+=f*s;
 }
 return Math.min(1,total);
}
function valid(p1,p2,alpha,power){
 return Number.isFinite(p1)&&Number.isFinite(p2)&&p1>=MIN_P&&p1<=MAX_P&&p2>=MIN_P&&p2<=MAX_P&&
  Math.abs(p1-p2)>=0.001&&[0.01,0.05,0.1].includes(alpha)&&[0.8,0.9,0.95].includes(power);
}
function plan(p1,p2,alpha,power){
 if(!valid(p1,p2,alpha,power))return null;
 const raw=nNormal(p1,p2,alpha,power),n=Math.max(2,Math.ceil(raw-1e-9));
 const rawCC=nFleiss(raw,p1,p2),nCC=Math.max(2,Math.ceil(rawCC-1e-9));
 const exact=nCC<=MAX_EXACT;
 return {p1,p2,alpha,power,raw,n,rawCC,nCC,exact,
  powerN:exact?exactPower(p1,p2,n,alpha,false):null,
  powerCC:exact?exactPower(p1,p2,nCC,alpha,true):null,
  sizeN:exact?exactPower(p1,p1,n,alpha,false):null};
}
window.esaTwoPropPower={normalCDF,normalQuantile,nNormal,nFleiss,pmfWindow,exactPower,plan,MAX_EXACT};

const root=document.getElementById("esa-tpp-lab");if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 error:"أدخل نسبتين بين 0.001 و0.999 يختلفان بمقدار 0.001 على الأقل، واختر α والقوة المستهدفة من القائمتين.",
 big:n=>"حجم العيّنة كبير جدًا (n = "+n+" لكل مجموعة)، لذا لم تُحسب القوة الدقيقة في المتصفح.",
 short:(p,t)=>"تحذير: القوة الدقيقة عند هذا الحجم ("+p+") أقل من الهدف "+t+"؛ فصيغة التقريب الطبيعي متفائلة قليلًا هنا.",
 ok:(p,t)=>"القوة الدقيقة عند هذا الحجم ("+p+") تبلغ الهدف "+t+" أو تتجاوزه."
}:{
 error:"Enter two proportions between 0.001 and 0.999 that differ by at least 0.001, and choose α and the target power from the lists.",
 big:n=>"The sample size is very large (n = "+n+" per group), so the exact power was not computed in the browser.",
 short:(p,t)=>"Warning: the exact power at this size ("+p+") is below the target "+t+"; the normal-approximation formula is slightly optimistic here.",
 ok:(p,t)=>"The exact power at this size ("+p+") meets or exceeds the target "+t+"."
};
const get=k=>root.querySelector("#esa-tpp-"+k);
const fmt=x=>x===null?"—":x.toFixed(4),int=x=>x.toLocaleString("en-US");
function read(k){const v=get(k).value.trim();return v===""?NaN:Number(v);}
function render(){
 const r=plan(read("p1"),read("p2"),Number(get("alpha").value),Number(get("power").value));
 const error=get("error"),results=get("results");
 error.hidden=!!r;results.hidden=!r;
 ["p1","p2"].forEach(k=>get(k).setAttribute("aria-invalid",r?"false":"true"));
 if(!r){error.textContent=TX.error;return;}
 get("raw").textContent=r.raw.toFixed(2);get("n").textContent=int(r.n);get("total").textContent=int(2*r.n);
 get("rawcc").textContent=r.rawCC.toFixed(2);get("ncc").textContent=int(r.nCC);
 get("powern").textContent=fmt(r.powerN);get("powercc").textContent=fmt(r.powerCC);get("size").textContent=fmt(r.sizeN);
 get("note").textContent=!r.exact?TX.big(int(r.nCC)):(r.powerN<r.power?TX.short(fmt(r.powerN),r.power.toFixed(2)):TX.ok(fmt(r.powerN),r.power.toFixed(2)));
}
["p1","p2"].forEach(k=>get(k).addEventListener("input",render));
["alpha","power"].forEach(k=>get(k).addEventListener("change",render));
get("reset").addEventListener("click",()=>{get("p1").value="0.1";get("p2").value="0.2";get("alpha").value="0.05";get("power").value="0.8";render();});
render();
})();
