/* Batch #126: random and systematic error of an average of n measurements.
   One measurement = true value + bias + noise, noise normal with mean 0 and SD sigma, independent.
   Average of n: expected error = bias, SD = sigma / sqrt(n), RMSE = sqrt(bias^2 + sigma^2 / n).
   Pure math is exposed on window.esaError before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-error-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
const TRUTH=70,STUDIES=40,DEFAULTS={bias:1,sigma:2,n:4,seed:126};
function valid(b,s,n,seed){return Number.isFinite(b)&&Math.abs(b)<=5&&Number.isFinite(s)&&s>=0&&s<=5&&Number.isInteger(n)&&n>=1&&n<=1000&&Number.isInteger(seed)&&seed>=1&&seed<=999999;}
function theory(b,s,n){return {bias:b,sd:s/Math.sqrt(n),rmse:Math.sqrt(b*b+s*s/n)};}
function analyze(b,s,n,seed,studies){
 if(!valid(b,s,n,seed))return null;
 const u=mulberry32(seed),K=studies||STUDIES,z=()=>{let a;do{a=u();}while(a<=0);return Math.sqrt(-2*Math.log(a))*Math.cos(2*Math.PI*u());};
 const errors=Array.from({length:K},()=>{let m=0;for(let i=0;i<n;i++)m+=z();return b+s*m/n;});
 const mean=errors.reduce((a,e)=>a+e,0)/K,sd=Math.sqrt(errors.reduce((a,e)=>a+(e-mean)**2,0)/(K-1)),rmse=Math.sqrt(errors.reduce((a,e)=>a+e*e,0)/K);
 return {theory:theory(b,s,n),errors,mean,sd,rmse};
}
window.esaError={TRUTH,STUDIES,DEFAULTS,theory,analyze};

const root=document.getElementById("esa-error-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل تحيزًا بين \u2066−5\u2069 و5، وانحرافًا معياريًا للضجيج بين 0 و5، وعدد قياسات صحيحًا من 1 إلى 1000، وبذرة صحيحة من 1 إلى 999999.",
 rows:["الخطأ المنهجي (التحيز)","الخطأ العشوائي (الانحراف المعياري)","الخطأ الكلي (RMSE)"],chart:"متوسطات 40 دراسة متكررة حول القيمة الحقيقية 70",axis:"متوسط القياسات (كغ)",
 none:"تم التحديث: لا يوجد خطأ.",bias:"تم التحديث: معظم الخطأ منهجي، ولن تفيد قياسات إضافية كثيرًا.",noise:"تم التحديث: معظم الخطأ عشوائي، والمزيد من القياسات يقلّله.",same:"تم التحديث: الخطآن المنهجي والعشوائي متساويان، والمزيد من القياسات لا يقلّل إلا العشوائي منهما.",
 floor:v=>" مهما كبر العدد n لا ينخفض الخطأ الكلي عن "+iso(v)+" كغ."
}:{
 invalid:"Enter a bias from −5 to 5, a noise SD from 0 to 5, a whole number of measurements from 1 to 1000 and a whole-number seed from 1 to 999999.",
 rows:["Systematic error (bias)","Random error (SD)","Total error (RMSE)"],chart:"Averages of 40 repeated studies around the true value 70",axis:"average of the measurements (kg)",
 none:"Updated: there is no error.",bias:"Updated: most of the error is systematic, so more measurements will not help much.",noise:"Updated: most of the error is random, so more measurements reduce it.",same:"Updated: the systematic and the random error are equal, and more measurements reduce only the random one.",
 floor:v=>" However large n is, the total error stays above "+v+" kg."
};
const $=id=>document.getElementById(id),ids=["bias","sigma","n","seed"],inputs=ids.map(k=>$("esa-error-"+k)),NS="http://www.w3.org/2000/svg";
const status=$("esa-error-status"),body=$("esa-error-table"),svg=$("esa-error-chart");
const fmt=v=>{const s=Math.abs(v).toFixed(2);return (v<0&&Number(s)!==0?"−":"")+s;};
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(d){
 const W=360,H=150,L=14,R=14,base=104,span=Math.max(6,1.1*Math.max(...d.errors.map(Math.abs))),X=v=>W/2+v*(W-L-R)/(2*span),bins={};
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,x2:W-R,y1:base,y2:base,stroke:"currentColor","stroke-opacity":".4"}));
 const step=span>12?5:2;for(let v=-Math.floor(span/step)*step;v<=span;v+=step)svg.appendChild(el("text",{x:X(v).toFixed(1),y:base+15,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(TRUTH+v)));
 svg.appendChild(el("text",{x:W/2,y:H-8,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.axis));
 svg.appendChild(el("line",{x1:X(0),x2:X(0),y1:6,y2:base,stroke:"#15803d","stroke-width":"2.4","data-line":"truth"}));
 svg.appendChild(el("line",{x1:X(d.mean).toFixed(1),x2:X(d.mean).toFixed(1),y1:6,y2:base,stroke:"#b45309","stroke-width":"2","stroke-dasharray":"5 4","data-line":"mean"}));
 const gap=Math.min(7,92/Math.max(1,...d.errors.map(e=>{const k=Math.round(X(e)/6);return bins[k]=(bins[k]||0)+1;}))),used={};
 for(const e of d.errors){const k=Math.round(X(e)/6),i=used[k]=(used[k]||0)+1;svg.appendChild(el("circle",{cx:X(e).toFixed(1),cy:(base+2-gap*i).toFixed(1),r:"3",fill:"#2563eb","fill-opacity":".75"}));}
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const v=inputs.map(e=>Number(e.value)),d=inputs.every(e=>e.value.trim())?analyze(...v):null;
 if(!d){status.textContent=TX.invalid;return;}
 [[d.theory.bias,d.mean],[d.theory.sd,d.sd],[d.theory.rmse,d.rmse]].forEach((r,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const x of r){const td=document.createElement("td");td.dir="ltr";td.textContent=fmt(x);tr.appendChild(td);}
  body.appendChild(tr);
 });
 draw(d);
 const b=Math.abs(d.theory.bias);
 status.textContent=(d.theory.rmse===0?TX.none:Math.abs(b-d.theory.sd)<1e-9?TX.same:b>d.theory.sd?TX.bias:TX.noise)+(b>0&&d.theory.sd>0?TX.floor(b.toFixed(2)):"");
}
inputs.forEach(e=>e.addEventListener("change",render));
$("esa-error-more").addEventListener("click",()=>{const n=Number(inputs[2].value);inputs[2].value=String(Number.isInteger(n)&&n>=1?Math.min(1000,4*n):DEFAULTS.n);render();});
$("esa-error-new").addEventListener("click",()=>{const s=Number(inputs[3].value);inputs[3].value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-error-reset").addEventListener("click",()=>{ids.forEach((k,i)=>{inputs[i].value=String(DEFAULTS[k]);});render();});
render();
})();
