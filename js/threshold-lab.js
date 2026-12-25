/* Batch #145: moving the threshold of a classifier.
   Scores are normal with SD 1: mean 0 without the event and mean d with the event. A case is flagged when its score exceeds t.
   Everything is a closed form, so the lab needs no random numbers:
     sensitivity = P(Z > t - d), specificity = P(Z < t), AUC = P(Z < d / sqrt 2), precision by Bayes' theorem.
   cost: expected cost per case, with a false alarm as the unit and a missed event costing r units;
   best: threshold with the lowest expected cost, d/2 + ln((1 - p) / (p r)) / d.
   Pure math is exposed on window.esaThresh before any DOM work. A page may set data-locale="ar" on #esa-thr-lab. */
(function(){
"use strict";
const DEFAULTS={d:2.12,prev:5,t:1.28,cost:10},TOTAL=10000;
// Complementary error function, Chebyshev fit from Numerical Recipes (erfcc): relative error below 1.2e-7 everywhere.
function erfc(x){
 const z=Math.abs(x),t=1/(1+z/2);
 const r=t*Math.exp(-z*z-1.26551223+t*(1.00002368+t*(0.37409196+t*(0.09678418+t*(-0.18628806+t*(0.27886807+t*(-1.13520398+t*(1.48851587+t*(-0.82215223+t*0.17087277)))))))));
 return x>=0?r:2-r;
}
const upper=x=>erfc(x/Math.SQRT2)/2;   // P(Z > x)
function valid(d,prev,t,cost){
 return [d,prev,t,cost].every(Number.isFinite)&&d>=0.1&&d<=5&&prev>=0.1&&prev<=99&&t>=-4&&t<=9&&cost>=1&&cost<=1000;
}
const best=(d,prev,cost)=>d/2+Math.log((100-prev)/(prev*cost))/d;
function analyze(d,prev,t,cost){
 if(!valid(d,prev,t,cost))return null;
 const p=prev/100,sens=upper(t-d),fpr=upper(t),spec=upper(-t),tp=p*sens,fp=(1-p)*fpr;
 const events=Math.round(TOTAL*p),TP=Math.round(events*sens),FP=Math.round((TOTAL-events)*fpr);
 return {sens,spec,precision:tp/(tp+fp),accuracy:tp+(1-p)*spec,common:Math.max(p,1-p),auc:upper(-d/Math.SQRT2),
  cost:p*cost*upper(d-t)+fp,best:best(d,prev,cost),counts:{TP,FN:events-TP,FP,TN:TOTAL-events-FP}};
}
window.esaThresh={DEFAULTS,TOTAL,upper,valid,best,analyze};

const root=document.getElementById("esa-thr-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",ltr=s=>AR?"\u2066"+s+"\u2069":s;
const TX=AR?{
 invalid:"أدخل فرقًا من 0.1 إلى 5، وانتشارًا من 0.1 إلى 99، وعتبة من "+ltr("−4")+" إلى 9، وكلفة من 1 إلى 1000.",
 rows:["الحساسية","النوعية","القيمة التنبؤية الموجبة","الدقة","الدقة من دون نموذج","الكلفة لكل 1,000 حالة"],
 chart:"منحنى ROC مع العتبة المختارة",x:"معدل الإيجابية الكاذبة",y:"الحساسية",
 msg:(a,p,b,u)=>"المساحة AUC تساوي "+a+". ونسبة الحالات التي وقع فيها الحدث فعلًا بين الحالات المصنَّفة إيجابية "+p+". "+(u?"الكلفة في أدنى مستوى لها تقريبًا.":"العتبة الأقل كلفة هي "+ltr(b)+".")
}:{
 invalid:"Enter a separation from 0.1 to 5, a prevalence from 0.1 to 99, a threshold from −4 to 9 and a cost from 1 to 1000.",
 rows:["Sensitivity","Specificity","Precision","Accuracy","Accuracy without a model","Cost per 1,000 cases"],
 chart:"ROC curve with the chosen threshold",x:"False positive rate",y:"Sensitivity",
 msg:(a,p,b,u)=>"The AUC is "+a+". Of the flagged cases, "+p+" really have the event. "+(u?"The cost is about as low as it can be.":"The cheapest threshold is "+b+".")
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={d:$("esa-thr-d"),prev:$("esa-thr-prev"),t:$("esa-thr-t"),cost:$("esa-thr-cost")};
const status=$("esa-thr-status"),body=$("esa-thr-table"),svg=$("esa-thr-chart"),C=["TP","FN","FP","TN"].map(k=>[k,$("esa-thr-"+k.toLowerCase())]);
const pct=v=>(100*v).toFixed(1)+"%",minus=s=>s.replace("-","−");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(d,a){
 const L=44,T=10,W=220,X=v=>L+v*W,Y=v=>T+(1-v)*W,pts=[];
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("rect",{x:L,y:T,width:W,height:W,fill:"none",stroke:"currentColor"}));
 svg.appendChild(el("line",{x1:X(0),y1:Y(0),x2:X(1),y2:Y(1),stroke:"currentColor","stroke-dasharray":"5 4"}));
 for(let i=0;i<=200;i++){const s=-4+i*(d+8)/200;pts.push(X(upper(s)).toFixed(1)+","+Y(upper(s-d)).toFixed(1));}
 svg.appendChild(el("polyline",{points:X(1)+","+Y(1)+" "+pts.join(" ")+" "+X(0)+","+Y(0),fill:"none",stroke:"#2563eb","stroke-width":"3"}));
 svg.appendChild(el("circle",{cx:X(1-a.spec).toFixed(1),cy:Y(a.sens).toFixed(1),r:"7",fill:"#b45309","data-point":"1"}));
 for(const v of [0,.5,1]){
  svg.appendChild(el("text",{x:X(v),y:T+W+17,"text-anchor":"middle","font-size":"12",fill:"currentColor"},String(v)));
  svg.appendChild(el("text",{x:L-6,y:Y(v)+4,"text-anchor":"end","font-size":"12",fill:"currentColor"},String(v)));}
 svg.appendChild(el("text",{x:X(.5),y:T+W+35,"text-anchor":"middle","font-size":"13",fill:"currentColor"},TX.x));
 svg.appendChild(el("text",{x:12,y:Y(.5),"text-anchor":"middle","font-size":"13",fill:"currentColor",transform:"rotate(-90 12 "+Y(.5)+")"},TX.y));
}
const num=e=>e.value.trim()===""?NaN:Number(e.value);
function render(){
 body.replaceChildren();svg.replaceChildren();C.forEach(([,e])=>{e.textContent="—";});
 const d=num(F.d),prev=num(F.prev),t=num(F.t),cost=num(F.cost),a=analyze(d,prev,t,cost);
 if(!a){status.textContent=TX.invalid;return;}
 C.forEach(([k,e])=>{e.textContent=a.counts[k].toLocaleString("en-US");});
 [pct(a.sens),pct(a.spec),pct(a.precision),pct(a.accuracy),pct(a.common),(1000*a.cost).toFixed(1)].forEach((v,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");
  th.scope="row";th.textContent=TX.rows[i];td.dir="ltr";td.textContent=v;tr.append(th,td);body.appendChild(tr);});
 draw(d,a);status.textContent=TX.msg(a.auc.toFixed(3),pct(a.precision),minus(a.best.toFixed(2)),Math.abs(t-a.best)<.006);
}
for(const k in F)F[k].addEventListener("change",render);
$("esa-thr-best").addEventListener("click",()=>{
 const d=num(F.d),prev=num(F.prev),cost=num(F.cost);
 if(valid(d,prev,0,cost))F.t.value=Math.min(9,Math.max(-4,best(d,prev,cost))).toFixed(2);
 render();
});
$("esa-thr-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
