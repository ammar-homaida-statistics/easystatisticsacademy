/* Batch #116: skewness explorer (three sample skewness coefficients and their sampling behaviour).
   Part A, your data (n >= 3, not all equal). With m_r = sum (x - mean)^r / n and s the sample SD
   (denominator n - 1):
     g1 = m3 / m2^(3/2)                    (moment coefficient; SciPy skew(bias=True), R e1071 type 1)
     G1 = g1 * sqrt(n (n - 1)) / (n - 2)   (adjusted coefficient; SciPy skew(bias=False), pandas .skew(), e1071 type 2)
     b1 = m3 / s^3 = g1 ((n - 1)/n)^(3/2)  (R e1071 default, type 3)
   Also: normal-theory standard error of G1, sqrt(6n(n-1)/((n-2)(n+1)(n+3))), and Pearson's
   median coefficient 3 (mean - median) / s.
   Part B, sampling variability: R = 2000 samples of size n from a normal (population skewness 0),
   a lognormal with log-SD 0.5 (skewness (e^0.25 + 2) sqrt(e^0.25 - 1) = 1.7502) or an exponential
   (skewness 2). Reported for g1, G1 and b1: average, SD, 2.5% and 97.5% percentiles (type 7) and the
   share of samples whose coefficient has the wrong sign (for the normal: the share above 0).
   Uniforms: mulberry32(seed); normals: Box-Muller stream seeded with seed + 500000 (the same
   generators as the #111-#115 labs). Pure math is exposed on window.esaSkewness before any DOM
   work. Bilingual: a page may set data-locale="ar" on #esa-sk-lab and reuse the IDs. */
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
const REPS=2000,DISTS=["normal","lognormal","exponential"];
const TRUE_SKEW={normal:0,lognormal:(Math.exp(0.25)+2)*Math.sqrt(Math.exp(0.25)-1),exponential:2};
function median(a){const s=a.slice().sort((p,q)=>p-q),n=s.length,h=Math.floor(n/2);return n%2?s[h]:(s[h-1]+s[h])/2;}
// Two-pass central moments; returns null when the data are (numerically) constant.
function coefficients(a){
 const n=a.length;let t=0;for(const v of a)t+=v;const m=t/n;
 let m2=0,m3=0;for(const v of a){const d=v-m;m2+=d*d;m3+=d*d*d;}
 m2/=n;m3/=n;
 const scale=Math.max(1,Math.abs(m));
 if(!(m2>0)||Math.sqrt(m2)<=1e-12*scale)return null;
 const g1=m3/Math.pow(m2,1.5);
 return {n,mean:m,m2,m3,g1,G1:g1*Math.sqrt(n*(n-1))/(n-2),b1:g1*Math.pow((n-1)/n,1.5),sd:Math.sqrt(m2*n/(n-1))};
}
function seG1(n){return Math.sqrt(6*n*(n-1)/((n-2)*(n+1)*(n+3)));}
function analyze(a){
 if(!Array.isArray(a)||a.length<3)return {error:"count"};
 const c=coefficients(a);
 if(!c)return {error:"constant"};
 const med=median(a);
 c.median=med;c.se=seG1(c.n);c.pearson=3*(c.mean-med)/c.sd;
 return c;
}
function quantile(sortedArr,p){const h=(sortedArr.length-1)*p,lo=Math.floor(h),hi=Math.ceil(h);return sortedArr[lo]+(h-lo)*(sortedArr[hi]-sortedArr[lo]);}
function simulate(n,dist,seed,reps){
 reps=reps||REPS;
 const u=mulberry32(seed),z=normalStream(seed+500000),keys=["g1","G1","b1"],est={};
 for(const k of keys)est[k]=new Float64Array(reps);
 const x=new Array(n);let skipped=0,r=0,guard=0;
 while(r<reps&&guard<reps*10){
  guard++;
  for(let i=0;i<n;i++){
   if(dist==="normal")x[i]=z();
   else if(dist==="lognormal")x[i]=Math.exp(0.5*z());
   else{let v;do{v=u();}while(v<=0);x[i]=-Math.log(v);}
  }
  const c=coefficients(x);
  if(!c){skipped++;continue;}
  est.g1[r]=c.g1;est.G1[r]=c.G1;est.b1[r]=c.b1;r++;
 }
 const truth=TRUE_SKEW[dist],out={n,dist,reps:r,skipped,truth};
 for(const k of keys){
  const e=Array.from(est[k].subarray(0,r)).sort((p,q)=>p-q);
  let t=0;for(const v of e)t+=v;const m=t/r;let ss=0,wrong=0;
  for(const v of e){ss+=(v-m)*(v-m);if(truth===0?v>0:v<=0)wrong++;}
  out[k]={avg:m,sd:Math.sqrt(ss/(r-1)),lo:quantile(e,0.025),hi:quantile(e,0.975),wrong:wrong/r};
 }
 return out;
}
function parseData(text){
 const raw=String(text).trim().split(/[\s,;]+/).filter(Boolean);
 if(raw.length<3||raw.length>500)return {error:"count"};
 const a=raw.map(Number);
 if(a.some(v=>!Number.isFinite(v)))return {error:"number"};
 if(a.some(v=>Math.abs(v)>1e9))return {error:"range"};
 return {values:a};
}
window.esaSkewness={mulberry32,normalStream,median,coefficients,seG1,analyze,simulate,parseData,quantile,REPS,DISTS,TRUE_SKEW};

const root=document.getElementById("esa-sk-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 count:"أدخل من 3 إلى 500 قيمة.",number:"كل قيمة يجب أن تكون عددًا منتهيًا؛ استخدم النقطة فاصلًا عشريًا.",range:"استخدم قيمًا لا تتجاوز قيمتها المطلقة مليارًا.",
 constant:"جميع القيم متساوية تقريبًا، فالانحراف المعياري صفر ولا يمكن حساب الالتواء.",
 nbad:"يجب أن يكون حجم العيّنة n عددًا صحيحًا من 5 إلى 200.",seedbad:"يجب أن تكون البذرة عددًا صحيحًا من 1 إلى 999999.",bad:"اختر توزيعًا من القائمة.",
 done:"اكتمل الحساب.",simdone:(r)=>"اكتملت المحاكاة: "+r+" عيّنة، والنتائج قابلة لإعادة الإنتاج بالبذرة نفسها.",
 rows:{n:"حجم العيّنة n",mean:"المتوسط الحسابي",median:"الوسيط",sd:"الانحراف المعياري s",g1:"معامل العزوم g₁",G1:"المعامل المعدَّل G₁",b1:"المعامل b₁",se:"الخطأ المعياري لـ G₁ (بافتراض الطبيعية)",pearson:"معامل بيرسون للوسيط 3(x̄ − الوسيط)/s"},
 dir:(G,se)=>Math.abs(G)<2*se?"‏|G₁| أقل من ضعف خطئه المعياري: البيانات لا تقدّم دليلًا واضحًا على الالتواء بهذا الحجم.":(G>0?"‏G₁ موجب ويتجاوز ضعف خطئه المعياري: مؤشر على التواء موجب (ذيل أيمن أطول).":"‏G₁ سالب ويتجاوز ضعف خطئه المعياري: مؤشر على التواء سالب (ذيل أيسر أطول)."),
 wrongN:"نسبة العيّنات التي يكون فيها المعامل موجبًا",wrongS:"نسبة العيّنات ذات الإشارة الخاطئة (≤ 0)",
 truth:(t)=>"قيمة الالتواء في المجتمع: "+t
}:{
 count:"Enter 3 to 500 values.",number:"Every value must be a finite number; use a period as the decimal separator.",range:"Use values with absolute value at most one billion.",
 constant:"All values are (almost) equal, so the standard deviation is zero and skewness is undefined.",
 nbad:"Sample size n must be a whole number from 5 to 200.",seedbad:"Seed must be a whole number from 1 to 999999.",bad:"Choose a distribution from the list.",
 done:"Calculation complete.",simdone:(r)=>"Simulation complete: "+r+" samples, reproducible with the same seed.",
 rows:{n:"Sample size n",mean:"Mean",median:"Median",sd:"Standard deviation s",g1:"Moment coefficient g₁",G1:"Adjusted coefficient G₁",b1:"Coefficient b₁",se:"Standard error of G₁ (normal theory)",pearson:"Pearson median coefficient 3(x̄ − median)/s"},
 dir:(G,se)=>Math.abs(G)<2*se?"|G₁| is less than twice its standard error: at this sample size the data give no clear evidence of skewness.":(G>0?"G₁ is positive and more than twice its standard error: evidence of positive skew (a longer right tail).":"G₁ is negative and more than twice its standard error: evidence of negative skew (a longer left tail)."),
 wrongN:"Share of samples with a positive coefficient",wrongS:"Share of samples with the wrong sign (≤ 0)",
 truth:(t)=>"Population skewness: "+t
};
const $=id=>document.getElementById(id);
const data=$("esa-sk-data"),status=$("esa-sk-status"),table=$("esa-sk-table"),dirP=$("esa-sk-dir");
const simN=$("esa-sk-n"),simDist=$("esa-sk-dist"),simSeed=$("esa-sk-seed"),simStatus=$("esa-sk-simstatus"),simTable=$("esa-sk-simtable"),simHead=$("esa-sk-wronghead"),simTruth=$("esa-sk-truth");
const DEF={data:"2, 3, 3, 4, 4, 5, 6, 7, 9, 15",n:"20",dist:"exponential",seed:"116"};
const fmt=(v,d)=>Number.isFinite(v)?(Math.abs(v)<5e-13?0:v).toFixed(d):"—";
function row(tb,label,cells){
 const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=label;tr.appendChild(th);
 for(const c of cells){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}
 tb.appendChild(tr);
}
function calc(){
 table.textContent="";dirP.textContent="";
 const p=parseData(data.value);
 if(p.error){status.textContent=TX[p.error];return;}
 const r=analyze(p.values);
 if(r.error){status.textContent=TX[r.error];return;}
 row(table,TX.rows.n,[String(r.n)]);
 for(const k of ["mean","median","sd"])row(table,TX.rows[k],[fmt(r[k],4)]);
 for(const k of ["g1","G1","b1","se","pearson"])row(table,TX.rows[k],[fmt(r[k],4)]);
 dirP.textContent=TX.dir(r.G1,r.se);
 status.textContent=TX.done;
}
function sim(){
 const n=Number(simN.value),dist=simDist.value,seed=Number(simSeed.value);
 simTable.textContent="";simTruth.textContent="";
 if(!Number.isInteger(n)||n<5||n>200){simStatus.textContent=TX.nbad;return;}
 if(!Number.isInteger(seed)||seed<1||seed>999999){simStatus.textContent=TX.seedbad;return;}
 if(!DISTS.includes(dist)){simStatus.textContent=TX.bad;return;}
 const r=simulate(n,dist,seed);
 simHead.textContent=r.truth===0?TX.wrongN:TX.wrongS;
 simTruth.textContent=TX.truth(fmt(r.truth,3));
 for(const k of ["g1","G1","b1"]){
  const e=r[k];
  row(simTable,TX.rows[k],[fmt(e.avg,3),fmt(e.sd,3),fmt(e.lo,2)+" … "+fmt(e.hi,2),fmt(100*e.wrong,1)+"%"]);
 }
 simStatus.textContent=TX.simdone(r.reps);
}
function reset(){data.value=DEF.data;simN.value=DEF.n;simDist.value=DEF.dist;simSeed.value=DEF.seed;calc();sim();}
$("esa-sk-run").addEventListener("click",calc);
$("esa-sk-simrun").addEventListener("click",sim);
$("esa-sk-reset").addEventListener("click",reset);
simDist.addEventListener("change",sim);
reset();
})();
