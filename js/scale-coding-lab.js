/* Batch #128: ordinal answers of two clinics (11 patients each) under any increasing set of codes.
   The mean code depends on the codes; the median answer depends only on the order of the answers.
   Pure math is exposed on window.esaScale before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-scale-lab and reuse the same element IDs. */
(function(){
"use strict";
const COUNTS={A:[2,1,1,3,4],B:[0,2,6,3,0]},EQUAL=[1,2,3,4,5],STRETCHED=[1,6,7,8,9];
function valid(codes){
 return Array.isArray(codes)&&codes.length===5&&codes.every(c=>Number.isInteger(c)&&c>=0&&c<=100)&&codes.every((c,i)=>i===0||c>codes[i-1]);
}
function total(counts){return counts.reduce((s,c)=>s+c,0);}
function mean(counts,codes){return counts.reduce((s,c,i)=>s+c*codes[i],0)/total(counts);}
// Index of the middle answer; the number of patients is odd.
function median(counts){
 const middle=(total(counts)+1)/2;let run=0;
 for(let i=0;i<counts.length;i++){run+=counts[i];if(run>=middle)return i;}
 return -1;
}
function analyze(codes){
 if(!valid(codes))return null;
 const a=mean(COUNTS.A,codes),b=mean(COUNTS.B,codes),d=a-b;
 return {meanA:a,meanB:b,medianA:median(COUNTS.A),medianB:median(COUNTS.B),higher:Math.abs(d)<1e-9?"none":d>0?"A":"B"};
}
window.esaScale={COUNTS,EQUAL,STRETCHED,valid,mean,median,analyze};

const root=document.getElementById("esa-scale-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 answers:["سيئة جدًا","سيئة","مقبولة","جيدة","جيدة جدًا"],clinic:{A:"العيادة أ",B:"العيادة ب"},
 invalid:"أدخل خمسة أعداد صحيحة متزايدة من 0 إلى 100.",
 msg:h=>(h==="none"?"تم التحديث: متوسطا العيادتين متساويان.":"تم التحديث: متوسط "+TX.clinic[h]+" أعلى.")+" الإجابة الوسيطة لم تتغير."
}:{
 answers:["Very poor","Poor","Fair","Good","Very good"],clinic:{A:"Clinic A",B:"Clinic B"},
 invalid:"Enter five increasing whole numbers from 0 to 100.",
 msg:h=>(h==="none"?"Updated: the two means are equal.":"Updated: "+TX.clinic[h]+" has the higher mean.")+" The median answers have not changed."
};
const $=id=>document.getElementById(id),inputs=[1,2,3,4,5].map(i=>$("esa-scale-c"+i));
const status=$("esa-scale-status"),body=$("esa-scale-table");
function render(){
 const r=analyze(inputs.map(e=>e.value.trim()===""?NaN:Number(e.value)));
 body.replaceChildren();
 if(!r){status.textContent=TX.invalid;return;}
 for(const k of ["A","B"]){
  const tr=document.createElement("tr");
  for(const v of [TX.clinic[k],r["mean"+k].toFixed(2),TX.answers[r["median"+k]]]){const td=document.createElement("td");td.textContent=v;tr.appendChild(td);}
  body.appendChild(tr);
 }
 status.textContent=TX.msg(r.higher);
}
function set(codes){inputs.forEach((e,i)=>{e.value=String(codes[i]);});render();}
inputs.forEach(e=>e.addEventListener("input",render));
$("esa-scale-stretch").addEventListener("click",()=>set(STRETCHED));
$("esa-scale-reset").addEventListener("click",()=>set(EQUAL));
render();
})();
