/* Batch #114: robust center explorer (mean, median, trimmed mean, winsorized mean).
   Part A, your data: with trimming proportion g, k = floor(n*g) observations are handled in each
   tail (the convention of R's mean(trim=) and SciPy's trim_mean / mstats.winsorize).
     trimmed mean    = mean of the sorted values x(k+1) .. x(n-k)
     winsorized mean = mean after x(1..k) are set to x(k+1) and x(n-k+1..n) are set to x(n-k)
   Part B, sampling variability: R = 2000 samples of size n from the symmetric contaminated
   normal (1 - eps) N(0, 1) + eps N(0, s^2). All four estimators target 0 (the centre of
   symmetry), so their spread can be compared directly. Reported: mean of the estimates, the
   empirical SD (denominator R - 1) and the efficiency relative to the mean, Var(mean)/Var(est).
   Uniforms: mulberry32(seed); normals: Box-Muller stream seeded with seed + 500000 (the same
   generators as the #111-#113 labs). Pure math is exposed on window.esaRobustCenter before any
   DOM work. Bilingual-ready: a page may set data-locale="ar" on #esa-rc-lab and reuse the IDs. */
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
const TRIMS=[0,0.05,0.1,0.15,0.2,0.25,0.3,0.4],EPS=[0,0.05,0.1,0.2],OUTSD=[3,10],REPS=2000;
const sum=a=>{let s=0;for(const v of a)s+=v;return s;};
const mean=a=>sum(a)/a.length;
const sorted=a=>a.slice().sort((p,q)=>p-q);
// Number handled in each tail; the small tolerance keeps 10*0.3 = 3 (not 2.9999...).
function tailCount(n,g){return Math.floor(n*g+1e-9);}
function median(a){const s=sorted(a),n=s.length,h=Math.floor(n/2);return n%2?s[h]:(s[h-1]+s[h])/2;}
function trimmedMean(a,g){const s=sorted(a),k=tailCount(s.length,g);return mean(s.slice(k,s.length-k));}
function winsorizedMean(a,g){
 const s=sorted(a),n=s.length,k=tailCount(n,g);
 if(k===0)return mean(s);
 const lo=s[k],hi=s[n-k-1];let t=0;
 for(let i=0;i<n;i++)t+=i<k?lo:(i>=n-k?hi:s[i]);
 return t/n;
}
function summarize(a,g){
 return {n:a.length,k:tailCount(a.length,g),mean:mean(a),median:median(a),trimmed:trimmedMean(a,g),winsorized:winsorizedMean(a,g)};
}
function simulate(n,g,eps,outSD,seed,reps){
 reps=reps||REPS;
 const u=mulberry32(seed),z=normalStream(seed+500000),names=["mean","median","trimmed","winsorized"],est={};
 for(const k of names)est[k]=new Float64Array(reps);
 const x=new Array(n);
 for(let r=0;r<reps;r++){
  for(let i=0;i<n;i++){const c=u()<eps;x[i]=(c?outSD:1)*z();}
  est.mean[r]=mean(x);est.median[r]=median(x);est.trimmed[r]=trimmedMean(x,g);est.winsorized[r]=winsorizedMean(x,g);
 }
 const out={};
 for(const k of names){
  const e=est[k],m=mean(e);let ss=0;for(const v of e)ss+=(v-m)*(v-m);
  out[k]={avg:m,sd:Math.sqrt(ss/(reps-1))};
 }
 for(const k of names)out[k].eff=(out.mean.sd*out.mean.sd)/(out[k].sd*out[k].sd);
 return out;
}
function parseData(text){
 const raw=String(text).trim().split(/[\s,;]+/).filter(Boolean);
 if(raw.length<3||raw.length>200)return {error:"count"};
 const a=raw.map(Number);
 if(a.some(v=>!Number.isFinite(v)))return {error:"number"};
 if(a.some(v=>Math.abs(v)>1e9))return {error:"range"};
 return {values:a};
}
window.esaRobustCenter={mulberry32,normalStream,tailCount,median,trimmedMean,winsorizedMean,summarize,simulate,parseData,TRIMS,EPS,OUTSD,REPS};

const root=document.getElementById("esa-rc-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 count:"أدخل من 3 إلى 200 قيمة.",number:"كل قيمة يجب أن تكون عددًا منتهيًا؛ استخدم النقطة فاصلًا عشريًا.",range:"استخدم قيمًا لا تتجاوز قيمتها المطلقة مليارًا.",
 nbad:"يجب أن يكون حجم العيّنة n عددًا صحيحًا من 5 إلى 100.",seedbad:"يجب أن تكون البذرة عددًا صحيحًا من 1 إلى 999999.",bad:"اختر قيمة صالحة من القائمة.",
 done:"اكتمل الحساب.",simdone:"اكتملت المحاكاة: 2000 عيّنة، والنتائج قابلة لإعادة الإنتاج.",
 kmsg:(n,k,g)=>"n = "+n+" ونسبة التشذيب "+Math.round(g*100)+"%: يُعالَج ⌊"+n+" × "+g+"⌋ = "+k+" من القيم في كل طرف.",
 k0:" لم تُحذف أي قيمة، لذا يساوي المتوسطان المشذَّب والمُونْسَر المتوسطَ الحسابي.",
 names:{mean:"المتوسط الحسابي",median:"الوسيط",trimmed:"المتوسط المشذَّب",winsorized:"المتوسط المُونْسَر"},
 chart:"القيم المرتبة مع مواضع المقاييس الأربعة",kept:"قيمة مستخدمة",cut:"قيمة محذوفة أو مستبدلة"
}:{
 count:"Enter 3 to 200 values.",number:"Every value must be a finite number; use a period as the decimal separator.",range:"Use values with absolute value at most one billion.",
 nbad:"Sample size n must be a whole number from 5 to 100.",seedbad:"Seed must be a whole number from 1 to 999999.",bad:"Choose a valid option from the list.",
 done:"Calculation complete.",simdone:"Simulation complete: 2000 samples, reproducible with the same seed.",
 kmsg:(n,k,g)=>"n = "+n+" and trimming proportion "+Math.round(g*100)+"%: ⌊"+n+" × "+g+"⌋ = "+k+" value(s) handled in each tail.",
 k0:" Nothing is removed, so the trimmed and winsorized means equal the mean.",
 names:{mean:"Mean",median:"Median",trimmed:"Trimmed mean",winsorized:"Winsorized mean"},
 chart:"Sorted values with the positions of the four measures",kept:"value used",cut:"value removed or replaced"
};
const $=id=>document.getElementById(id);
const data=$("esa-rc-data"),trim=$("esa-rc-trim"),status=$("esa-rc-status"),table=$("esa-rc-table"),svg=$("esa-rc-chart"),kinfo=$("esa-rc-k");
const simN=$("esa-rc-n"),simEps=$("esa-rc-eps"),simSD=$("esa-rc-outsd"),simSeed=$("esa-rc-seed"),simStatus=$("esa-rc-simstatus"),simTable=$("esa-rc-simtable");
const DEF={data:"10, 11, 12, 13, 14, 15, 100",trim:"0.2",n:"20",eps:"0.1",outsd:"10",seed:"114"};
const fmt=(v,d)=>Number.isFinite(v)?(Math.abs(v)<5e-13?0:v).toFixed(d):"—";
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e;}
const COLORS={mean:"#b42318",median:"#175cd3",trimmed:"#067647",winsorized:"#6941c6"};
const DASH={mean:"",median:"6 3",trimmed:"2 3",winsorized:"8 3 2 3"};
function draw(vals,res){
 while(svg.firstChild)svg.removeChild(svg.firstChild);
 const s=sorted(vals),n=s.length,k=res.k,lo=s[0],hi=s[n-1],span=hi-lo||1,W=360,L=14,R=346;
 const X=v=>L+(v-lo)/span*(R-L);
 svg.appendChild(el("line",{x1:L,x2:R,y1:120,y2:120,stroke:"#667085"}));
 svg.appendChild(el("text",{x:L,y:138,"font-size":"10",fill:"#344054"},fmt(lo,2)));
 svg.appendChild(el("text",{x:R,y:138,"font-size":"10","text-anchor":"end",fill:"#344054"},fmt(hi,2)));
 const seen={};
 s.forEach((v,i)=>{
  const key=Math.round(X(v));seen[key]=(seen[key]||0)+1;
  const cut=i<k||i>=n-k,cy=108-(seen[key]-1)*7;
  const c=el("circle",{cx:X(v),cy:cy<20?20:cy,r:3.5,fill:cut?"#ffffff":"#344054",stroke:"#344054","stroke-width":1.3});
  c.appendChild(el("title",{},fmt(v,4)+" — "+(cut?TX.cut:TX.kept)));svg.appendChild(c);
 });
 ["mean","median","trimmed","winsorized"].forEach((m,j)=>{
  const x=X(res[m]);
  svg.appendChild(el("line",{x1:x,x2:x,y1:16,y2:120,stroke:COLORS[m],"stroke-width":2,"stroke-dasharray":DASH[m]}));
  svg.appendChild(el("text",{x:Math.min(Math.max(x,30),330),y:154+j*12,"font-size":"10","text-anchor":"middle",fill:COLORS[m]},TX.names[m]));
 });
}
function calc(){
 const p=parseData(data.value),g=Number(trim.value);
 table.textContent="";kinfo.textContent="";
 if(p.error){status.textContent=TX[p.error];while(svg.firstChild)svg.removeChild(svg.firstChild);return;}
 if(!TRIMS.includes(g)){status.textContent=TX.bad;return;}
 const r=summarize(p.values,g);
 for(const m of ["mean","median","trimmed","winsorized"]){
  const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");
  th.scope="row";th.textContent=TX.names[m];td.textContent=fmt(r[m],4);tr.append(th,td);table.appendChild(tr);
 }
 kinfo.textContent=TX.kmsg(r.n,r.k,g)+(r.k===0&&g>0?TX.k0:"");
 draw(p.values,r);status.textContent=TX.done;
}
function sim(){
 const n=Number(simN.value),eps=Number(simEps.value),sd=Number(simSD.value),seed=Number(simSeed.value),g=Number(trim.value);
 simTable.textContent="";
 if(!Number.isInteger(n)||n<5||n>100){simStatus.textContent=TX.nbad;return;}
 if(!Number.isInteger(seed)||seed<1||seed>999999){simStatus.textContent=TX.seedbad;return;}
 if(!EPS.includes(eps)||!OUTSD.includes(sd)||!TRIMS.includes(g)){simStatus.textContent=TX.bad;return;}
 const r=simulate(n,g,eps,sd,seed);
 for(const m of ["mean","median","trimmed","winsorized"]){
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.names[m];tr.appendChild(th);
  for(const v of [fmt(r[m].avg,3),fmt(r[m].sd,3),fmt(r[m].eff,2)]){const td=document.createElement("td");td.textContent=v;tr.appendChild(td);}
  simTable.appendChild(tr);
 }
 simStatus.textContent=TX.simdone;
}
function reset(){data.value=DEF.data;trim.value=DEF.trim;simN.value=DEF.n;simEps.value=DEF.eps;simSD.value=DEF.outsd;simSeed.value=DEF.seed;calc();sim();}
$("esa-rc-run").addEventListener("click",calc);
$("esa-rc-simrun").addEventListener("click",sim);
$("esa-rc-reset").addEventListener("click",reset);
trim.addEventListener("change",()=>{calc();sim();});
svg.setAttribute("aria-label",TX.chart);
reset();
})();
