/* Batch #137: self-check questions with an explanation for every option.
   Each fieldset has data-answer, data-lesson and data-title; each radio button has data-why. Nothing is saved or sent. */
(function(){
"use strict";
const AR=document.documentElement.lang==="ar";
const TX=AR?{yes:"صحيح. ",no:"ليس تمامًا. ",review:"راجع الدرس: ",score:(r,a,n)=>"أجبت عن "+a+" من "+n+"، والصحيح منها "+r+"."}
 :{yes:"Correct. ",no:"Not quite. ",review:"Review the lesson: ",score:(r,a,n)=>"Answered "+a+" of "+n+", "+r+" correct."};
document.querySelectorAll(".esa-self-check[data-self-check]").forEach(quiz=>{
 const fields=[...quiz.querySelectorAll("fieldset")],score=quiz.querySelector(".esa-check-score"),reset=quiz.querySelector(".esa-check-reset");
 const chosen=f=>f.querySelector('input[type="radio"]:checked');
 function count(){
  const done=fields.filter(chosen),right=done.filter(f=>chosen(f).value===f.dataset.answer).length;
  if(score)score.textContent=done.length?TX.score(right,done.length,fields.length):"";
 }
 fields.forEach(f=>f.addEventListener("change",()=>{
  const pick=chosen(f),out=f.querySelector(".esa-check-feedback");if(!pick||!out)return;
  const ok=pick.value===f.dataset.answer;out.dataset.state=ok?"correct":"incorrect";
  out.textContent=(ok?TX.yes:TX.no)+pick.dataset.why+" ";
  if(f.dataset.lesson){const a=document.createElement("a");a.href=f.dataset.lesson;a.textContent=TX.review+f.dataset.title;out.appendChild(a);}
  count();
 }));
 if(reset)reset.addEventListener("click",()=>{
  fields.forEach(f=>{f.querySelectorAll("input").forEach(i=>{i.checked=false;});const o=f.querySelector(".esa-check-feedback");o.textContent="";delete o.dataset.state;});
  count();const first=quiz.querySelector("input");if(first)first.focus();
 });
});
})();
