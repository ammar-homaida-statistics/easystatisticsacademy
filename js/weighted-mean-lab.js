/* Batch #115: weighted-mean explorer. The weighted mean sum(w x)/sum(w) does not depend on what the
   weights mean, but its standard error does:
   - frequency weights (each row stands for w identical observations, w a whole number):
       N = sum(w), s^2 = sum(w (x - m)^2) / (N - 1), SE = s / sqrt(N)   (equals the expanded data);
   - precision weights w = 1/sigma^2 (known variances, as in a fixed-effect meta-analysis):
       SE = 1 / sqrt(sum(w));
   - survey (sampling) weights, one sampled unit per row, n rows with w > 0 (with-replacement
     linearization for the ratio mean, a large-sample approximation):
       SE = sqrt( n/(n-1) * sum(w^2 (x - m)^2) ) / sum(w).
   Kish's effective sample size (sum w)^2 / sum(w^2) is shown for survey weights.
   Pure math is exposed on window.esaWeightedMean before any DOM work. */
(function(){
"use strict";
const MAXROWS=200,MAXABS=1e9,MAXW=1e6,Z=1.959963984540054;
function parse(text){
 const parts=String(text).trim().split(/[\s,;]+/).filter(Boolean);
 const vals=parts.map(Number);
 return {vals,ok:parts.length>0&&vals.every(Number.isFinite)};
}
function analyze(x,w,type){
 if(!Array.isArray(x)||!Array.isArray(w))return {error:"count"};
 if(x.length!==w.length)return {error:"length"};
 if(x.length<2||x.length>MAXROWS)return {error:"count"};
 if(!x.every(Number.isFinite)||!w.every(Number.isFinite))return {error:"number"};
 if(x.some(v=>Math.abs(v)>MAXABS))return {error:"range"};
 if(w.some(v=>v<0||v>MAXW))return {error:"weight"};
 if(!["freq","prec","survey"].includes(type))return {error:"type"};
 const rows=[];for(let i=0;i<x.length;i++)if(w[i]>0)rows.push([x[i],w[i]]);
 const n=rows.length;if(n<2)return {error:"positive"};
 if(type==="freq"&&rows.some(r=>!Number.isInteger(r[1])))return {error:"integer"};
 let sw=0,swx=0,sw2=0;for(const [v,q] of rows){sw+=q;swx+=q*v;sw2+=q*q;}
 const mean=swx/sw;let ux=0;for(const v of x)ux+=v;const unweighted=ux/x.length;
 let ssf=0,sss=0;for(const [v,q] of rows){const d=v-mean;ssf+=q*d*d;sss+=q*q*d*d;}
 const seFreq=sw>1?Math.sqrt(ssf/(sw-1)/sw):NaN;
 const sePrec=1/Math.sqrt(sw);
 const seSurvey=Math.sqrt(n/(n-1)*sss)/sw;
 const se=type==="freq"?seFreq:type==="prec"?sePrec:seSurvey;
 if(type==="freq"&&!(sw>=2))return {error:"freqsum"};
 return {n,sumW:sw,mean,unweighted,kish:sw*sw/sw2,seFreq,sePrec,seSurvey,se,lo:mean-Z*se,hi:mean+Z*se,type};
}
window.esaWeightedMean={parse,analyze,Z};

const root=document.getElementById("esa-wm-lab");if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 count:"أدخل من 2 إلى 200 قيمة، والعدد نفسه من الأوزان.",length:"يجب أن يساوي عدد الأوزان عدد القيم.",
 number:"كل قيمة وكل وزن يجب أن يكون عددًا منتهيًا؛ استخدم النقطة فاصلًا عشريًا.",range:"استخدم قيمًا لا تتجاوز قيمتها المطلقة مليارًا.",
 weight:"يجب أن تكون الأوزان بين 0 ومليون.",positive:"يلزم وزنان موجبان على الأقل.",
 integer:"أوزان التكرار أعداد صحيحة (عدد المرات التي يمثّلها كل صف).",freqsum:"يجب أن يكون مجموع أوزان التكرار 2 على الأقل.",type:"اختر نوعًا صالحًا للأوزان.",
 done:"اكتمل الحساب.",
 rows:{mean:"المتوسط المرجّح",unweighted:"المتوسط غير المرجّح",sumW:"مجموع الأوزان Σw",n:"عدد الصفوف ذات الوزن الموجب",kish:"حجم العيّنة الفعّال (كيش)",se:"الخطأ المعياري",ci:"فترة تقريبية 95%",seFreq:"الخطأ المعياري لو عوملت الأوزان كتكرارات",ratio:"نسبة الخطأين (تكرارات ÷ مسح)"},
 note:{freq:"أوزان التكرار: يمثّل كل صف w مشاهدة متطابقة، فحجم العيّنة الحقيقي هو Σw. وهذا ما يفترضه الأمر Weight Cases في SPSS.",
  prec:"أوزان الدقة w = 1/σ²: لكل صف قياس تباينه σ² معلوم، كما في التحليل البعدي ذي الأثر الثابت. ولا يصح هذا الخطأ المعياري إلا إذا كانت الأوزان تباينات معكوسة فعلًا بوحداتها الصحيحة.",
  survey:"أوزان المسح: كل صف وحدة واحدة مسحوبة، ووزنها عدد وحدات المجتمع التي تمثّلها. الخطأ المعياري تقريب لعيّنات كبيرة (السحب مع الإرجاع)، وقد يقلّل قليلًا من التباين في العيّنات الصغيرة."},
 chart:"القيم بحجم يتناسب مع الوزن، مع المتوسطين المرجّح وغير المرجّح",wlabel:"مرجّح",ulabel:"غير مرجّح"
}:{
 count:"Enter 2 to 200 values and the same number of weights.",length:"The number of weights must equal the number of values.",
 number:"Every value and weight must be a finite number; use a period as the decimal separator.",range:"Use values with absolute value at most one billion.",
 weight:"Weights must be between 0 and one million.",positive:"At least two weights must be positive.",
 integer:"Frequency weights are whole numbers (how many observations each row stands for).",freqsum:"Frequency weights must add up to at least 2.",type:"Choose a valid weight type.",
 done:"Calculation complete.",
 rows:{mean:"Weighted mean",unweighted:"Unweighted mean",sumW:"Sum of weights Σw",n:"Rows with positive weight",kish:"Kish effective sample size",se:"Standard error",ci:"Approximate 95% interval",seFreq:"SE if the weights were treated as frequencies",ratio:"Ratio of the two SEs (frequency ÷ survey)"},
 note:{freq:"Frequency weights: each row stands for w identical observations, so the real sample size is Σw. This is what SPSS Data → Weight Cases assumes.",
  prec:"Precision weights w = 1/σ²: each row is a measurement with known variance σ², as in a fixed-effect meta-analysis. This standard error is valid only if the weights really are inverse variances in the right units.",
  survey:"Survey weights: each row is one sampled unit, weighted by the number of population units it represents. The standard error is a large-sample (with-replacement) approximation and can be slightly too small in small samples."},
 chart:"Values sized by weight, with the weighted and unweighted means",wlabel:"weighted",ulabel:"unweighted"
};
const $=id=>document.getElementById(id);
const xs=$("esa-wm-x"),ws=$("esa-wm-w"),type=$("esa-wm-type"),status=$("esa-wm-status"),table=$("esa-wm-table"),note=$("esa-wm-note"),svg=$("esa-wm-chart");
const DEF={x:"12, 15, 9, 20, 14, 11, 17, 10",w:"3, 1, 4, 1, 2, 5, 1, 3",type:"freq"};
const f3=v=>Number.isFinite(v)?(Math.abs(v)<5e-13?0:v).toFixed(3):"—";
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e;}
function row(label,value){const tr=document.createElement("tr");const th=document.createElement("th");th.scope="row";th.textContent=label;th.setAttribute("dir",AR?"rtl":"ltr");const td=document.createElement("td");td.textContent=value;tr.append(th,td);return tr;}
function draw(x,w,r){
 while(svg.firstChild)svg.removeChild(svg.firstChild);
 const L=16,R=344,lo=Math.min(...x,r.mean,r.unweighted),hi=Math.max(...x,r.mean,r.unweighted),span=hi-lo||1;
 const X=v=>L+(v-lo)/span*(R-L),maxw=Math.max(...w);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,x2:R,y1:110,y2:110,stroke:"#667085"}));
 const order=x.map((v,i)=>i).sort((a,b)=>w[b]-w[a]);
 for(const i of order){if(!(w[i]>0))continue;const rad=2+12*Math.sqrt(w[i]/maxw);
  svg.appendChild(el("circle",{cx:X(x[i]).toFixed(1),cy:110,r:rad.toFixed(1),fill:"#175cd3","fill-opacity":"0.35",stroke:"#175cd3"}));}
 svg.appendChild(el("line",{x1:X(r.mean).toFixed(1),x2:X(r.mean).toFixed(1),y1:40,y2:140,stroke:"#b42318","stroke-width":2.5}));
 svg.appendChild(el("text",{x:X(r.mean).toFixed(1),y:34,"text-anchor":"middle","font-size":12,fill:"#b42318"},TX.wlabel+" "+f3(r.mean)));
 svg.appendChild(el("line",{x1:X(r.unweighted).toFixed(1),x2:X(r.unweighted).toFixed(1),y1:80,y2:170,stroke:"#344054","stroke-width":2,"stroke-dasharray":"6 4"}));
 svg.appendChild(el("text",{x:X(r.unweighted).toFixed(1),y:186,"text-anchor":"middle","font-size":12,fill:"#344054"},TX.ulabel+" "+f3(r.unweighted)));
 svg.setAttribute("aria-label",TX.chart+": "+TX.wlabel+" "+f3(r.mean)+", "+TX.ulabel+" "+f3(r.unweighted));
}
function run(){
 const px=parse(xs.value),pw=parse(ws.value);
 const r=(!px.ok||!pw.ok)?{error:"number"}:analyze(px.vals,pw.vals,type.value);
 const bad=!!r.error;xs.setAttribute("aria-invalid",String(bad));ws.setAttribute("aria-invalid",String(bad));
 while(table.firstChild)table.removeChild(table.firstChild);
 if(bad){status.textContent=TX[r.error]||TX.number;note.textContent="";svg.style.display="none";return;}
 const T=TX.rows;
 table.append(row(T.mean,f3(r.mean)),row(T.unweighted,f3(r.unweighted)),row(T.sumW,f3(r.sumW)),row(T.n,String(r.n)));
 if(r.type==="survey")table.append(row(T.kish,r.kish.toFixed(2)));
 table.append(row(T.se,f3(r.se)),row(T.ci,"["+f3(r.lo)+", "+f3(r.hi)+"]"));
 if(r.type==="survey"&&Number.isFinite(r.seFreq))table.append(row(T.seFreq,f3(r.seFreq)),row(T.ratio,(r.seFreq/r.seSurvey).toFixed(2)));
 note.textContent=TX.note[r.type];status.textContent=TX.done;svg.style.display="";
 draw(px.vals,pw.vals,r);
}
$("esa-wm-run").addEventListener("click",run);
type.addEventListener("change",run);
$("esa-wm-reset").addEventListener("click",()=>{xs.value=DEF.x;ws.value=DEF.w;type.value=DEF.type;run();});
[xs,ws].forEach(e=>e.addEventListener("keydown",ev=>{if(ev.key==="Enter"&&(ev.ctrlKey||ev.metaKey))run();}));
run();
})();
