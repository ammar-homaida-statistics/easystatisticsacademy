/* Batch #153: two classifiers on the same test cases, compared as pairs or as if the test sets were separate.
   Model A is right in a share `acc` of all cases, model B in acc + diff. In a share `disagree` of the cases exactly one of them is right:
   only B with probability (disagree + diff) / 2, only A with probability (disagree - diff) / 2.
   Each simulated test set has n cases. With d = accuracy of B - accuracy of A in the test set:
     paired:   d +/- 1.96 sqrt((share of disagreements - d^2) / n);
     separate: d +/- 1.96 sqrt(a (1 - a) / n + b (1 - b) / n), the formula for two independent test sets.
   A method "finds" a difference if its interval does not contain 0. A test set without any disagreement counts as "not found".
   Pure math is exposed on window.esaModelDiff before any DOM work. A page may set data-locale="ar" on #esa-mdiff-lab. */
(function(){
"use strict";
const REPS=4000,DEFAULTS={n:200,acc:80,diff:5,disagree:11,seed:153};
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
/* All shares in percent. Both models must keep a probability between 0 and 1 in every cell. */
function cells(acc,diff,disagree){
 const onlyA=(disagree-diff)/200,onlyB=(disagree+diff)/200,both=acc/100-onlyA;
 return {both,onlyA,onlyB,none:1-both-onlyA-onlyB};
}
function valid(n,acc,diff,disagree,seed){
 if(!(Number.isInteger(n)&&n>=50&&n<=2000&&[acc,diff,disagree].every(Number.isFinite)&&acc>=50&&acc<=99&&diff>=0&&diff<=20&&disagree>=1&&disagree<=50&&
  Number.isInteger(seed)&&seed>=1&&seed<=999999&&disagree>=diff))return false;
 const c=cells(acc,diff,disagree);return c.both>=-1e-12&&c.none>=-1e-12;
}
/* Interval half-widths for one table of counts. */
function widths(both,onlyA,onlyB,n){
 const a=(both+onlyA)/n,b=(both+onlyB)/n,d=(onlyB-onlyA)/n;
 return {a,b,d,paired:1.96*Math.sqrt(Math.max(0,(onlyA+onlyB)/n-d*d)/n),separate:1.96*Math.sqrt((a*(1-a)+b*(1-b))/n)};
}
function analyze(n,acc,diff,disagree,seed,reps){
 if(!valid(n,acc,diff,disagree,seed))return null;
 const R=reps||REPS,u=mulberry32(seed),c=cells(acc,diff,disagree),out={reps:R,paired:0,separate:0,notBetter:0,wPaired:0,wSeparate:0,expected:n*disagree/100};
 for(let r=0;r<R;r++){
  let both=0,onlyA=0,onlyB=0;
  for(let i=0;i<n;i++){const v=u();if(v<c.onlyA)onlyA++;else if(v<c.onlyA+c.onlyB)onlyB++;else if(v<c.onlyA+c.onlyB+c.both)both++;}
  const w=widths(both,onlyA,onlyB,n);
  if(Math.abs(w.d)>w.paired+1e-12)out.paired++;
  if(Math.abs(w.d)>w.separate+1e-12)out.separate++;
  if(w.d<=0)out.notBetter++;
  out.wPaired+=w.paired;out.wSeparate+=w.separate;
 }
 for(const k of ["paired","separate","notBetter","wPaired","wSeparate"])out[k]/=R;
 return out;
}
window.esaModelDiff={DEFAULTS,REPS,valid,cells,widths,analyze};

const root=document.getElementById("esa-mdiff-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",L=v=>"\u2066"+v+"\u2069";
const TX=AR?{
 invalid:"أدخل عدد حالات صحيحًا من 50 إلى 2000، ودقة للنموذج A من 50 إلى 99، وفرقًا من 0 إلى 20، ونسبة اختلاف من 1 إلى 50 لا تقل عن الفرق، وبذرة صحيحة من 1 إلى 999999. ويجب أن تكون القيم ممكنة معًا.",
 rows:["مزدوجة","كأنهما منفصلتان"],chart:"نسبة مجموعات الاختبار التي وُجد فيها فرق",
 msg:(p,s,b,r)=>"في "+L(r)+" مجموعة اختبار وجدت المقارنة المزدوجة فرقًا في "+L(p)+"، ووجدته الصيغة الخاصة بمجموعتين منفصلتين في "+L(s)+". ولم يظهر النموذج B أفضل من A في "+L(b)+" من المجموعات.",
 few:e=>" لا يُتوقع هنا إلا نحو "+L(e)+" من حالات الاختلاف في كل مجموعة، فالفترتان تقريبيتان. استعمل اختبار ماكنمار الدقيق."
}:{
 invalid:"Enter a whole number of cases from 50 to 2000, an accuracy of A from 50 to 99, a difference from 0 to 20, a disagreement from 1 to 50 that is not smaller than the difference, and a whole-number seed from 1 to 999999. The values must also be possible together.",
 rows:["Paired","As if separate"],chart:"Share of test sets in which a difference is found",
 msg:(p,s,b,r)=>"Over "+r+" test sets, the paired comparison finds a difference in "+p+" and the formula for separate test sets in "+s+". Model B does not look better than A in "+b+" of the test sets.",
 few:e=>" Only about "+e+" disagreements are expected per test set, so both intervals are rough. Use the exact McNemar test."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={n:$("esa-mdiff-n"),acc:$("esa-mdiff-acc"),diff:$("esa-mdiff-diff"),disagree:$("esa-mdiff-dis"),seed:$("esa-mdiff-seed")};
const status=$("esa-mdiff-status"),body=$("esa-mdiff-table"),svg=$("esa-mdiff-chart"),COLORS=["#0f766e","#b45309"];
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
const pct=v=>(100*v).toFixed(1)+"%";
const num=e=>e.value.trim()===""?NaN:Number(e.value);
function render(){
 body.replaceChildren();svg.replaceChildren();
 const a=analyze(num(F.n),num(F.acc),num(F.diff),num(F.disagree),num(F.seed));
 if(!a){status.textContent=TX.invalid;return;}
 svg.appendChild(el("title",{},TX.chart));
 [[a.paired,a.wPaired],[a.separate,a.wSeparate]].forEach(([found,w],i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th"),k=document.createElement("span");
  k.setAttribute("aria-hidden","true");k.style.cssText="display:inline-block;width:.8em;height:.8em;margin-inline-end:.4em;background:"+COLORS[i];
  th.scope="row";th.append(k,TX.rows[i]);tr.append(th);
  for(const v of [pct(found),"± "+(100*w).toFixed(1)]){const td=document.createElement("td");td.dir="ltr";td.textContent=v;tr.append(td);}
  body.appendChild(tr);
  const y=8+i*32;
  svg.appendChild(el("rect",{x:14,y,width:270,height:22,fill:"none",stroke:"currentColor","stroke-opacity":".35"}));
  svg.appendChild(el("rect",{x:14,y,width:(270*found).toFixed(1),height:22,fill:COLORS[i],"data-bar":i}));
  svg.appendChild(el("text",{x:292,y:y+16,"font-size":"13",fill:"currentColor"},pct(found)));
 });
 status.textContent=TX.msg(pct(a.paired),pct(a.separate),pct(a.notBetter),a.reps)+(a.expected<20?TX.few(a.expected.toFixed(0)):"");
}
for(const k in F)F[k].addEventListener("change",render);
$("esa-mdiff-new").addEventListener("click",()=>{const s=Number(F.seed.value);F.seed.value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-mdiff-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
