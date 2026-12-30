---
layout: default
title: بوتستراب أداة حصينة
description: "شرح عربي لطريقة بوتستراب: إعادة المعاينة مع الإرجاع، وتوزيع المعاينة التقريبي، والخطأ المعياري وفترات المئينات، وحدود الطريقة، مع مختبر تفاعلي قابل لإعادة الإنتاج."
permalink: /ar/inference/assumptions-robustness/bootstrap-as-robust-tool/
lang: ar
learning_resource: true
translation_pair: bootstrap
sidebar: false
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">الافتراضات والحصانة</span><span class="badge">بوتستراب</span></div>
<h1>بوتستراب أداة حصينة</h1>
{% include lab-noscript.html %}
<p class="lead">يعتمد الاستدلال الكلاسيكي في الغالب على صيغ رياضية وافتراضات توزيعية لتقدير عدم اليقين.</p>
<p class="lead">أما طرق بوتستراب <span lang="en" dir="ltr">(bootstrap)</span> فتسلك طريقًا مختلفًا: تعيد المعاينة من البيانات المرصودة نفسها مرارًا لتقريب تباين المعاينة.</p>
<p><a href="/inference/assumptions-robustness/bootstrap-as-robust-tool/" lang="en" dir="ltr">English version</a> · <a href="/ar/inference/assumptions-robustness/robust-alternatives-nonparametric/">الدرس السابق: البدائل الحصينة والطرق اللامعلمية</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا وُجدت طرق بوتستراب؟</h2>
<p>تعتمد إجراءات استدلالية كثيرة على صيغ نظرية للأخطاء المعيارية وفترات الثقة.</p>
<p>وتتطلب هذه الصيغ في الغالب افتراضات حول:</p>
<ul class="bullets">
<li>شكل التوزيع؛</li>
<li>بنية التباين؛</li>
<li>توصيف النموذج؛</li>
<li>إمكانية الاشتقاق التحليلي.</li>
</ul>
<p>وتقدّم طرق بوتستراب بديلًا حين يصعب اشتقاق الصيغ أو تكون الافتراضات موضع شك.</p>
<div class="concept-box"><strong>الفكرة الرئيسية:</strong><p>تقدّر طريقة بوتستراب عدم اليقين بإعادة المعاينة من مجموعة البيانات المرصودة مرارًا وإعادة حساب الإحصاءة المطلوبة في كل مرة.</p></div>

<h2>2. الفكرة الجوهرية</h2>
<p>نحن لا نرصد في العادة إلا عيّنة واحدة من المجتمع.</p>
<p>لكن الاستدلال يتوقف على فهم كيف تتغير التقديرات عبر عيّنات ممكنة كثيرة.</p>
<p>وتقرّب طريقة بوتستراب هذه العملية بمعاملة العيّنة المرصودة نسخةً مصغّرة من المجتمع.</p>

<h2>3. كيف تعمل إعادة المعاينة بطريقة بوتستراب؟</h2>
<p>لنفترض أن العيّنة تحتوي على:</p>
<div class="example-box"><p>n مشاهدة</p></div>
<p>تكرّر طريقة بوتستراب ما يأتي:</p>
<ol>
<li>تسحب n مشاهدة مع الإرجاع من مجموعة البيانات؛</li>
<li>تحسب الإحصاءة المطلوبة؛</li>
<li>تحفظ النتيجة؛</li>
<li>تكرّر ذلك آلاف المرات.</li>
</ol>
<p>وتقرّب مجموعة التقديرات الناتجة توزيعَ المعاينة.</p>

<h2>4. المعاينة مع الإرجاع</h2>
<p>تُسحب عيّنات بوتستراب مع الإرجاع، وهذا يعني أن:</p>
<ul class="bullets">
<li>المشاهدة قد تظهر أكثر من مرة؛</li>
<li>والمشاهدة قد لا تظهر إطلاقًا؛</li>
<li>وكل عيّنة معادة لها حجم العيّنة الأصلية نفسه.</li>
</ul>
<p>والإرجاع ضروري لأنه هو ما يُحدث التباين بين العيّنات المعادة.</p>

<h2>5. مثال بسيط</h2>
<p>لنفترض أن العيّنة الأصلية هي:</p>
<div class="example-box"><p dir="ltr">5, 7, 8, 10</p></div>
<p>من عيّنات بوتستراب الممكنة:</p>
<div class="example-box"><p dir="ltr">5, 5, 8, 10</p><p dir="ltr">7, 7, 10, 10</p><p dir="ltr">5, 7, 7, 8</p></div>
<p>وكل عيّنة معادة قد تعطي تقديرًا مختلفًا.</p>

<h2>6. توزيع المعاينة بطريقة بوتستراب</h2>
<p>بعد تكرارات كثيرة تولّد طريقة بوتستراب تقريبًا تجريبيًا لتوزيع المعاينة للإحصاءة.</p>
<p>ويمكن استعمال هذا التوزيع لتقدير:</p>
<ul class="bullets">
<li>الأخطاء المعيارية؛</li>
<li>فترات الثقة؛</li>
<li>التحيز؛</li>
<li>تباين المعاينة.</li>
</ul>

<h2>7. الخطأ المعياري بطريقة بوتستراب</h2>
<p>بعد توليد تقديرات بوتستراب كثيرة، يصبح:</p>
<div class="example-box"><p>الانحراف المعياري لتقديرات بوتستراب</p></div>
<p>تقديرًا للخطأ المعياري.</p>
<p>وهذا يغني عن اشتقاق صيغ معقدة تحليليًا.</p>

<h2>8. فترات الثقة بطريقة بوتستراب</h2>
<p>يمكن بناء فترات الثقة من توزيع بوتستراب.</p>
<p>ومن الطرق الشائعة استعمال المئينات من التقديرات المعادة.</p>
<p>ولفترة بمستوى <span dir="ltr">95%</span>:</p>
<ul class="bullets">
<li>الحد الأدنى ≈ المئين <span dir="ltr">2.5</span>؛</li>
<li>الحد الأعلى ≈ المئين <span dir="ltr">97.5</span>.</li>
</ul>
<p>وهذا الإجراء بسيط مفهوميًا وواسع الاستعمال.</p>
<div class="warning-box">
<strong>العيّنات الصغيرة:</strong>
<p>قد تغطي فترة المئينات القيمة الحقيقية بنسبة أقل من مستواها الاسمي، ولا سيما في العيّنات الصغيرة أو الملتوية. ففي محاكاة ببيانات أُسّية (<span dir="ltr">1,000</span> عيّنة، و<span dir="ltr">1,999</span> عيّنة معادة لكل منها)، غطّت فترات المئينات الاسمية <span dir="ltr">95%</span> المتوسط الحقيقي في نحو <span dir="ltr">87%</span> من الحالات عندما <span dir="ltr">n = 10</span>، وفي نحو <span dir="ltr">92%</span> عندما <span dir="ltr">n = 20</span>. أما فترات التصحيح للتحيز والتسارع (BCa) فتعدّل للتحيز والالتواء وقد تكون أفضل قليلًا (نحو <span dir="ltr">89%</span> و<span dir="ltr">92%</span> في المحاكاة نفسها)، لكن لا توجد فترة بوتستراب تضمن تغطيتها الاسمية في العيّنات الصغيرة.</p>
</div>

<h2>9. لماذا تُعدّ طريقة بوتستراب قوية؟</h2>
<p>كثيرًا ما تعمل طرق بوتستراب جيدًا لأنها أقل اعتمادًا على افتراضات توزيعية صارمة.</p>
<p>ويمكن تطبيقها على:</p>
<ul class="bullets">
<li>المتوسطات؛</li>
<li>الوسيطات؛</li>
<li>معاملات الارتباط؛</li>
<li>معاملات الانحدار؛</li>
<li>الإحصاءات المعقدة.</li>
</ul>
<p>بل يمكن في الغالب تطبيقها حتى على إحصاءات يصعب إيجاد صيغ تحليلية لها.</p>

<h2>10. لماذا تُعدّ طريقة بوتستراب حصينة؟</h2>
<p>لا تتطلب طرق بوتستراب في تطبيقات كثيرة صيغًا صريحة مبنية على التوزيع الطبيعي.</p>
<p>ولذلك قد تؤدي أداءً جيدًا حين:</p>
<ul class="bullets">
<li>تكون التوزيعات ملتوية؛</li>
<li>لا تتوافر صيغ تحليلية؛</li>
<li>يصعب تسويغ الافتراضات التقليدية.</li>
</ul>
<p>وهذه المرونة تجعل طرق بوتستراب أدوات قيّمة في الإحصاء التطبيقي.</p>

<h2>11. ما الذي لا تعالجه طريقة بوتستراب؟</h2>
<p>طرق بوتستراب قوية لكنها ليست سحرية.</p>
<p>فهي لا تستطيع أن تصلح تلقائيًا:</p>
<ul class="bullets">
<li>المعاينة المتحيزة؛</li>
<li>ضعف تصميم الدراسة؛</li>
<li>خطأ القياس؛</li>
<li>انتهاك الاستقلال.</li>
</ul>
<p>فجودة الاستدلال بطريقة بوتستراب تعتمد على جودة البيانات الأصلية.</p>
<div class="concept-box"><strong>تحذير مهم:</strong><p>تعيد طريقة بوتستراب المعاينة من البيانات التي لديك، لا من البيانات التي تتمنى لو كانت لديك.</p></div>

<h2>12. حجم العيّنة مهم</h2>
<p>تؤدي طرق بوتستراب عمومًا أداءً أفضل حين تحتوي العيّنة الأصلية على معلومات كافية.</p>
<p>فالعيّنات الصغيرة جدًا قد لا تمثّل المجتمع تمثيلًا كافيًا.</p>
<p>وفي هذه الحالات قد تكون تقديرات بوتستراب غير مستقرة.</p>

<h2>13. التفكير الحسابي</h2>
<p>كانت طرق بوتستراب صعبة تاريخيًا لأن الحواسيب كانت بطيئة.</p>
<p>أما الحوسبة الحديثة فتتيح للمحللين توليد:</p>
<ul class="bullets">
<li><span dir="ltr">1,000</span> عيّنة معادة؛</li>
<li><span dir="ltr">10,000</span> عيّنة معادة؛</li>
<li><span dir="ltr">100,000</span> عيّنة معادة؛</li>
</ul>
<p>في ثوانٍ في مسائل كثيرة.</p>

<h2>14. بوتستراب مقابل الصيغ الكلاسيكية</h2>
<div class="table-wrap"><table>
<caption>مقارنة الطرق الكلاسيكية بطرق بوتستراب</caption>
<thead><tr><th scope="col">الخاصية</th><th scope="col">الطرق الكلاسيكية</th><th scope="col">طرق بوتستراب</th></tr></thead>
<tbody>
<tr><td>تعتمد على الصيغ</td><td>نعم</td><td>لا</td></tr>
<tr><td>تعتمد على إعادة المعاينة</td><td>لا</td><td>نعم</td></tr>
<tr><td>كثيفة الحساب</td><td>أقل عادةً</td><td>أكثر عادةً</td></tr>
<tr><td>المرونة</td><td>أقل في الغالب</td><td>أعلى في الغالب</td></tr>
</tbody></table></div>

<h2>15. تطبيقات حديثة</h2>
<p>تُستعمل طرق بوتستراب على نطاق واسع في:</p>
<ul class="bullets">
<li>الإحصاء الحيوي؛</li>
<li>الاقتصاد؛</li>
<li>تعلّم الآلة؛</li>
<li>تحليل المسوح؛</li>
<li>علم البيانات.</li>
</ul>
<p>ومرونتها تجعلها مفيدة في تخصصات كثيرة.</p>

<h2>16. بوتستراب والحصانة</h2>
<p>تعكس طريقة بوتستراب عقلية الحصانة التي ناقشناها في هذه الوحدة.</p>
<p>فبدلًا من الاعتماد على الافتراضات النظرية وحدها، تستعمل البيانات المرصودة لتقدير عدم اليقين مباشرةً.</p>
<p>وهذا يقدّم في الغالب فحصًا قيّمًا للطرق التقليدية.</p>

<h2>17. متى ينبغي التفكير في استعمال بوتستراب؟</h2>
<p>تكون طرق بوتستراب جذابة خصوصًا حين:</p>
<ul class="bullets">
<li>تكون الصيغ التحليلية معقدة؛</li>
<li>تبدو الافتراضات التوزيعية موضع شك؛</li>
<li>تكون الإحصاءة غير مألوفة أو معقدة؛</li>
<li>يُراد فحص الحصانة.</li>
</ul>

<h2>18. الصورة الكبرى</h2>
<p>تجسّد طرق بوتستراب تحولًا كبيرًا في الإحصاء الحديث.</p>
<p>فبدلًا من الاعتماد على الاشتقاقات الرياضية وحدها، يستطيع المحللون استعمال الحساب لتقريب سلوك المعاينة مباشرةً.</p>
<p>وهذا يجعل الاستدلال أكثر مرونة، وفي الغالب أكثر حصانة في المواقف المعقدة.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>تقدّر طرق بوتستراب عدم اليقين بإعادة المعاينة من البيانات المرصودة مرارًا. وهي تقدّم بديلًا مرنًا وحصينًا في الغالب للاستدلال المعتمد على الصيغ التقليدية، ولا سيما حين يصعب تسويغ الافتراضات.</p></div>

<h2>19. ما التالي؟</h2>
<p>تعتمد الاستنتاجات الإحصائية في الغالب على خيارات النمذجة.</p>
<p>فاختيارات المتغيرات أو الافتراضات أو القرارات التحليلية المختلفة قد تؤدي أحيانًا إلى نتائج مختلفة.</p>
<p>ويتناول الدرس التالي تحليل الحساسية وخيارات التوصيف، مع التركيز على كيفية تقييم المحللين لثبات الاستنتاجات تحت افتراضات بديلة.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>تقدّر طريقة بوتستراب عدم اليقين بإعادة المعاينة المتكررة؛</li>
<li>تُسحب عيّنات بوتستراب مع الإرجاع؛</li>
<li>تقرّب توزيعات بوتستراب توزيعات المعاينة؛</li>
<li>يمكن لطرق بوتستراب تقدير الأخطاء المعيارية وفترات الثقة؛</li>
<li>تتطلب في الغالب افتراضات توزيعية أقل من الطرق الكلاسيكية؛</li>
<li>لا تصحّح طرق بوتستراب رداءة جودة البيانات أو المعاينة المتحيزة؛</li>
<li>جعلت الحوسبة الحديثة إجراءات بوتستراب عملية على نطاق واسع؛</li>
<li>بوتستراب أداة قوية للحصانة وتقدير عدم اليقين.</li>
</ul>
</div>

<div class="card" id="esa-bootstrap-lab" aria-labelledby="esa-bootstrap-title" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-bootstrap-title">مختبر بوتستراب التفاعلي</h2>
<p>أدخل مشاهدات مستقلة، واختر بذرة عشوائية وعدد العيّنات المعادة، ثم قدّر تباين المعاينة لمتوسط العيّنة. تتكوّن كل عيّنة بوتستراب من n سحبة <strong>مع الإرجاع</strong> من القيم المرصودة الـ n. وفترة المئينات توضيحية، وليست ضمانًا لتغطية مقدارها <span dir="ltr">95%</span>.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:2 1 220px">القيم المرصودة (افصل بفاصلة أو مسافة)<textarea id="esa-boot-data" rows="2" dir="ltr" style="width:100%">3, 5, 6, 8, 10, 12</textarea></label>
<label>البذرة العشوائية <input id="esa-boot-seed" type="number" value="42" min="0" max="4294967295" step="1" dir="ltr" style="max-width:130px"></label>
<label>عدد العيّنات المعادة <select id="esa-boot-reps"><option>200</option><option selected>1000</option><option>3000</option></select></label>
<button type="button" class="btn" id="esa-boot-run">إعادة المعاينة</button>
</div>
<p id="esa-boot-status" role="status" aria-live="polite"></p>
<div id="esa-boot-stats" aria-live="polite"></div>
<svg id="esa-boot-plot" role="img" aria-label="مدرج تكراري لمتوسطات عيّنات بوتستراب" viewBox="0 0 640 240" dir="ltr" style="width:100%;max-width:640px;display:block;overflow:visible"></svg>
<p><small>الخطأ المعياري لبوتستراب هو الانحراف المعياري لمتوسطات العيّنات المعادة (بالمقام <span dir="ltr">B−1</span>). وتُحسب نهايتا الفترة عند المئينين <span dir="ltr">2.5</span> و<span dir="ltr">97.5</span> باستيفاء خطي. تفترض طريقة بوتستراب العادية هذه أن المشاهدات مستقلة وممثِّلة للمجتمع، ولا تستطيع إصلاح تحيز الاختيار أو الاعتماد بين المشاهدات. وإذا تساوت القيم جميعها كان التباين المقدَّر صفرًا.</small></p>
</div>
<script>
(function(){
"use strict";
const root=document.getElementById("esa-bootstrap-lab");if(!root)return;
const get=id=>document.getElementById(id),data=get("esa-boot-data"),seed=get("esa-boot-seed"),reps=get("esa-boot-reps"),status=get("esa-boot-status"),stats=get("esa-boot-stats"),svg=get("esa-boot-plot");
const ns="http://www.w3.org/2000/svg";
function node(tag,attrs,text){const e=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,String(v)));if(text!==undefined)e.textContent=text;svg.appendChild(e);return e;}
function rng(s){let x=s>>>0;return ()=>{x=(x+0x6D2B79F5)>>>0;let t=Math.imul(x^(x>>>15),1|x);t^=t+Math.imul(t^(t>>>7),61|t);return ((t^(t>>>14))>>>0)/4294967296;};}
function percentile(a,p){const i=(a.length-1)*p,l=Math.floor(i),h=Math.ceil(i);return a[l]+(a[h]-a[l])*(i-l);}
function draw(a){while(svg.firstChild)svg.removeChild(svg.firstChild);const lo=a[0],hi=a[a.length-1],width=hi-lo||1,counts=Array(20).fill(0);a.forEach(v=>counts[Math.min(19,Math.floor((v-lo)/width*20))]++);const top=Math.max(...counts,1);node("line",{x1:42,y1:202,x2:622,y2:202,stroke:"currentColor"});counts.forEach((n,i)=>node("rect",{x:45+i*28.5,y:200-175*n/top,width:26,height:175*n/top,fill:"#2563eb"}));node("text",{x:45,y:225,fill:"currentColor","font-size":12},lo.toFixed(2));node("text",{x:570,y:225,fill:"currentColor","font-size":12},hi.toFixed(2));}
function run(){try{const raw=data.value.trim().split(/[\s,;]+/).filter(Boolean);if(raw.length<2||raw.length>200||raw.some(x=>!Number.isFinite(Number(x))))throw Error("أدخل من 2 إلى 200 قيمة عددية منتهية.");const a=raw.map(Number);if(a.some(x=>Math.abs(x)>1e9))throw Error("استخدم قيمًا لا تتجاوز قيمتها المطلقة مليارًا.");const sd=Number(seed.value);if(!Number.isInteger(sd)||sd<0||sd>4294967295)throw Error("يجب أن تكون البذرة عددًا صحيحًا بين 0 و4294967295.");const B=Number(reps.value);if(![200,1000,3000].includes(B))throw Error("اختر عددًا صالحًا من عينات إعادة المعاينة.");const next=rng(sd),n=a.length,mean=a.reduce((s,x)=>s+x,0)/n,out=[];for(let b=0;b<B;b++){let total=0;for(let i=0;i<n;i++)total+=a[Math.floor(next()*n)];out.push(total/n);}const avg=out.reduce((s,x)=>s+x,0)/B;const se=Math.sqrt(out.reduce((s,x)=>s+(x-avg)**2,0)/(B-1));out.sort((x,y)=>x-y);const ci=[percentile(out,.025),percentile(out,.975)];stats.textContent="متوسط العينة: "+mean.toFixed(4)+" · الخطأ المعياري لبوتستراب: "+se.toFixed(4)+" · فترة المئينات 95%: ["+ci[0].toFixed(4)+", "+ci[1].toFixed(4)+"] · B="+B;status.textContent="اكتملت إعادة المعاينة بنتائج قابلة لإعادة الإنتاج.";draw(out);}catch(e){status.textContent=e.message;stats.textContent="";while(svg.firstChild)svg.removeChild(svg.firstChild);}}
get("esa-boot-run").addEventListener("click",run);run();
})();
</script>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/inference/assumptions-robustness/robust-alternatives-nonparametric/">→ السابق: البدائل الحصينة والطرق اللامعلمية</a>
<a class="btn" href="/ar/inference/assumptions-robustness/sensitivity-analysis-and-specification/">التالي: تحليل الحساسية والتوصيف ←</a>
</div>
</div></section>
