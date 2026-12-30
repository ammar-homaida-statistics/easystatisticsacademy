---
layout: default
title: حجم العيّنة لتقدير المتوسط واختباره
description: "شرح عربي لتحديد حجم العيّنة اللازم لتقدير متوسط المجتمع بهامش خطأ محدد ولاختباره بقوة إحصائية مستهدفة، مع حاسبة تفاعلية لهامش الخطأ ومختبر يحسب حجم العيّنة الدقيق لاختبار t من توزيع t غير المركزي."
permalink: /ar/inference/power-sample-size/sample-size-for-mean/
lang: ar
sidebar: false
math: true
learning_resource: true
translation_pair: sample-size-for-mean
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">القوة وحجم العيّنة</span><span class="badge">تخطيط الدراسات</span></div>
<h1>حجم العيّنة لتقدير المتوسط واختباره</h1>
{% include lab-noscript.html %}
<p class="lead">من أهم أسئلة تصميم الدراسة: كم مشاهدة نحتاج قبل أن نبدأ جمع البيانات؟</p>
<p class="lead">تساعد حسابات حجم العيّنة الباحثين على بلوغ الدقة والقوة الإحصائية المطلوبتين مع استخدام الموارد بكفاءة.</p>
<p><a href="/inference/power-sample-size/sample-size-for-mean/" lang="en" dir="ltr">English version</a> · <a href="/ar/inference/power-sample-size/power-curve-and-tradeoffs/">الدرس السابق: منحنيات القوة والمفاضلات</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا يهم حجم العيّنة؟</h2>
<p>يؤثر حجم العيّنة في كل جوانب الاستدلال الإحصائي تقريبًا:</p>
<ul class="bullets">
<li>دقة التقديرات؛</li>
<li>عرض فترات الثقة؛</li>
<li>القوة الإحصائية؛</li>
<li>موثوقية الاستنتاجات.</li>
</ul>
<p>قد تفوّت الدراسات الصغيرة جدًا آثارًا مهمة، بينما تهدر الدراسات الكبيرة بلا داعٍ الوقت والموارد.</p>
<div class="concept-box"><strong>الهدف:</strong><p>اختيار حجم عيّنة كبير بما يكفي للإجابة عن سؤال البحث، لكن ليس أكبر من اللازم.</p></div>

<h2>2. هدفان شائعان</h2>
<p>تنشأ حسابات حجم العيّنة للمتوسطات عادةً في حالتين:</p>
<ul class="bullets">
<li>تقدير متوسط المجتمع بدقة مطلوبة؛</li>
<li>اختبار الفرضيات بقوة إحصائية مطلوبة.</li>
</ul>
<p>ورغم ارتباط الهدفين، فإن لكلٍّ منهما طريقة حساب مختلفة قليلًا.</p>

<h2>3. التخطيط على أساس الدقة</h2>
<p>لنفترض أننا نريد تقدير متوسط المجتمع وبناء فترة ثقة له. السؤال هو:</p>
<div class="example-box"><p>ما حجم العيّنة اللازم حتى لا يزيد هامش الخطأ على قيمة نختارها؟</p></div>

<h2>4. تذكير بصيغة فترة الثقة</h2>
<p>لمتوسط مع انحراف معياري للمجتمع σ معلوم:</p>
<div dir="ltr">\[\bar x\pm z_{1-\alpha/2}\frac{\sigma}{\sqrt n}\]</div>
<p>وهامش الخطأ هو:</p>
<div dir="ltr">\[E=z_{1-\alpha/2}\frac{\sigma}{\sqrt n}\]</div>

<h2>5. حل المعادلة بالنسبة إلى حجم العيّنة</h2>
<p>بإعادة ترتيب صيغة هامش الخطأ نحصل على:</p>
<div dir="ltr">\[n=\left(\frac{z_{1-\alpha/2}\sigma}{E}\right)^2\]</div>
<p>وهذه هي الصيغة التقليدية لحجم العيّنة عند تقدير متوسط المجتمع.</p>

<h2>6. تفسير الصيغة</h2>
<p>يزداد حجم العيّنة المطلوب عندما:</p>
<ul class="bullets">
<li>نطلب مستوى ثقة أعلى؛</li>
<li>يكون تباين المجتمع أكبر؛</li>
<li>نطلب دقة أكبر (هامش خطأ أصغر).</li>
</ul>
<p>فهوامش الخطأ الأصغر تتطلب عيّنات أكبر بكثير.</p>

<h2>7. مثال حسابي</h2>
<p>لنفترض:</p>
<div class="example-box"><p>مستوى ثقة 95%</p><p><span dir="ltr">σ = 20</span></p><p>هامش الخطأ المطلوب = 4</p></div>
<p>باستخدام:</p>
<div dir="ltr">\[n=\left(\frac{1.96\times20}{4}\right)^2\]</div>
<p>نحصل على:</p>
<div dir="ltr">\[n=96.04\quad\Longrightarrow\quad n_{\min}=\lceil96.04\rceil=97\]</div>
<p>ولأن حجم العيّنة عدد صحيح، ولأن التقريب إلى الأسفل قد يُضعف الدقة:</p>
<div class="example-box"><p>حجم العيّنة المطلوب = 97</p></div>
<p>يفترض هذا الهامش أن σ معلوم. وعندما يُقدَّر σ من العيّنة تستخدم الفترة توزيع t، ويتغير عرضها من عيّنة إلى أخرى. إذا كانت البيانات طبيعية وكان σ يساوي 20 فعلًا، فإن متوسط الهامش عند <span dir="ltr">n = 97</span> هو 4.02، ولا يكون الهامش 4 أو أقل إلا في نحو 48% من العيّنات. ولتحقيق ذلك في 80% من العيّنات نحتاج إلى 110 مشاهدات.</p>

<section id="esa-mean-sample-calculator" class="concept-box esa-mean-calc" role="group" aria-labelledby="esa-mean-calc-heading">
<h2 id="esa-mean-calc-heading">حاسبة تفاعلية لحجم العيّنة للمتوسط</h2>
<p>خطّط لعدد <strong>المشاهدات المستقلة</strong> اللازم لفترة ثقة ثنائية الطرف لمتوسط المجتمع مع <strong>انحراف معياري σ معلوم أو مفترض للتخطيط</strong>. اختر مستوى الثقة وهامش الخطأ المطلق المطلوب (بوحدات المتوسط).</p>
<div class="esa-mean-fields">
<div><label for="esa-mean-confidence">مستوى الثقة</label>
<select id="esa-mean-confidence"><option value="90">90% (z = 1.645)</option><option value="95" selected>95% (z = 1.96)</option><option value="99">99% (z = 2.576)</option></select></div>
<div><label for="esa-mean-sigma">الانحراف المعياري للمجتمع σ (&gt; 0)</label>
<input id="esa-mean-sigma" type="number" inputmode="decimal" min="0.000001" step="any" value="20" required dir="ltr"></div>
<div><label for="esa-mean-margin">هامش الخطأ المستهدف E (&gt; 0)</label>
<input id="esa-mean-margin" type="number" inputmode="decimal" min="0.000001" step="any" value="4" required dir="ltr"></div>
</div>
<div class="esa-mean-output" role="status" aria-live="polite" aria-atomic="true">
<p id="esa-mean-error" class="esa-mean-error" hidden></p>
<p><strong>حجم العيّنة قبل التقريب:</strong> <output id="esa-mean-unrounded" dir="ltr">96.0400</output></p>
<p><strong>أقل عدد صحيح من المشاهدات:</strong> <output id="esa-mean-required" dir="ltr">97</output></p>
<p><strong>هامش الخطأ المخطط بعد التقريب:</strong> <output id="esa-mean-achieved" dir="ltr">3.9802</output></p>
<p class="muted-mini" id="esa-mean-formula-detail">الحساب: <span dir="ltr">(1.96 × 20 / 4)² = 96.0400</span>؛ نقرّب إلى الأعلى فنحصل على 97.</p>
</div>
<button type="button" class="btn btn-outline" id="esa-mean-reset">إعادة المثال المحلول</button>
<p class="muted-mini">الافتراضات: مشاهدات عشوائية مستقلة؛ وانحراف معياري للمجتمع محدد أو تقدير تخطيطي موثوق؛ ومتوسط عيّنة يتبع التوزيع الطبيعي (بدقة لمجتمع طبيعي مع σ معلوم، وتقريبيًا للعيّنات الكبيرة بما يكفي في غير ذلك). تستخدم القيم الحرجة التقريب المذكور في الدرس. يتعلق هذا الحساب <strong>بدقة فترة الثقة، لا بقوة اختبار الفرضيات</strong>. ولا يضمن أن يقع التقدير ضمن E من المتوسط الحقيقي في كل عيّنة، ولا يأخذ في الحسبان عدم الاستجابة أو أثر التصميم العنقودي أو تصحيح المجتمع المحدود.</p>
</section>
<style>
#esa-mean-sample-calculator{box-sizing:border-box;max-width:100%;min-width:0}
#esa-mean-sample-calculator *{box-sizing:border-box}
#esa-mean-sample-calculator .esa-mean-fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:.9rem;margin:1rem 0}
#esa-mean-sample-calculator .esa-mean-fields>div{min-width:0}
#esa-mean-sample-calculator label{display:block;font-weight:650;margin-bottom:.4rem}
#esa-mean-sample-calculator input,#esa-mean-sample-calculator select{display:block;width:100%;max-width:100%;padding:.65rem;border:1px solid #888;border-radius:.4rem;background:var(--surface,#fff);color:inherit;font:inherit}
#esa-mean-sample-calculator .esa-mean-output{padding:.65rem 1rem;border:1px solid #888;border-radius:.5rem;margin:1rem 0;overflow-wrap:anywhere}
#esa-mean-sample-calculator .esa-mean-output p{margin:.45rem 0}
#esa-mean-sample-calculator .esa-mean-error{color:#a12d20;font-weight:650}
#esa-mean-sample-calculator output{font-variant-numeric:tabular-nums;font-weight:700}
#esa-mean-sample-calculator button{max-width:100%;white-space:normal}
@media print{#esa-mean-sample-calculator button{display:none}}
</style>
<script>
(function(){
"use strict";
const section=document.getElementById("esa-mean-sample-calculator");if(!section)return;
const byId=id=>document.getElementById(id);
const confidence=byId("esa-mean-confidence"),sigmaInput=byId("esa-mean-sigma"),marginInput=byId("esa-mean-margin");
const critical={90:1.645,95:1.96,99:2.576};
const error=byId("esa-mean-error"),unrounded=byId("esa-mean-unrounded"),rounded=byId("esa-mean-required"),achieved=byId("esa-mean-achieved"),details=byId("esa-mean-formula-detail");
function invalidate(message){error.textContent=message;error.hidden=false;unrounded.textContent="—";rounded.textContent="—";achieved.textContent="—";details.textContent="أدخل قيمًا تخطيطية موجبة صالحة لإجراء الحساب.";}
function calculate(){
 const z=critical[Number(confidence.value)];
 const sigma=Number(sigmaInput.value),E=Number(marginInput.value);
 if(!Number.isFinite(sigma)||sigma<=0||!Number.isFinite(E)||E<=0||sigmaInput.value.trim()===""||marginInput.value.trim()===""){
  invalidate("يجب أن يكون كلٌّ من الانحراف المعياري وهامش الخطأ المستهدف عددًا منتهيًا أكبر من الصفر.");return;}
 // n0=(z*sigma/E)^2; the ceiling is the smallest whole n meeting the planned precision.
 const ratio=z*sigma/E,raw=ratio*ratio;
 if(!Number.isFinite(raw)||raw<=0||raw>Number.MAX_SAFE_INTEGER){invalidate("تعطي هذه القيم حجم عيّنة خارج النطاق العددي الموثوق؛ عدّل المدخلات.");return;}
 const minimum=Math.max(1,Math.ceil(raw)),plannedE=z*sigma/Math.sqrt(minimum);
 if(!Number.isFinite(plannedE)){invalidate("تعطي هذه القيم نتيجة غير موثوقة؛ عدّل المدخلات.");return;}
 error.hidden=true;error.textContent="";
 unrounded.textContent=raw.toFixed(4);rounded.textContent=minimum.toLocaleString("en-US");achieved.textContent=plannedE.toFixed(4);
 details.replaceChildren(document.createTextNode("الحساب: "));
 const f=document.createElement("span");f.dir="ltr";f.textContent="("+z+" × "+sigma+" / "+E+")² = "+raw.toFixed(4);
 details.append(f,document.createTextNode("؛ نقرّب إلى الأعلى فنحصل على "+minimum.toLocaleString("en-US")+"."));
}
function reset(){confidence.value="95";sigmaInput.value="20";marginInput.value="4";calculate();}
confidence.addEventListener("change",calculate);sigmaInput.addEventListener("input",calculate);marginInput.addEventListener("input",calculate);
byId("esa-mean-reset").addEventListener("click",reset);calculate();
})();
</script>

<h2>8. التقريب دائمًا إلى الأعلى</h2>
<p>تُقرَّب حسابات حجم العيّنة دائمًا إلى الأعلى، لأن التقريب إلى الأسفل يجعل هامش الخطأ أكبر من المطلوب: ففي المثال يعطي <span dir="ltr">n = 96</span> هامشًا قدره 4.0008. أما مستوى الثقة فلا يتغير.</p>

<h2>9. أثر هامش الخطأ</h2>
<p>لاحظ أن:</p>
<div dir="ltr">\[n\propto\frac{1}{E^2}\quad(\sigma\text{ and confidence fixed})\]</div>
<p>أي إن حجم العيّنة يتناسب عكسيًا مع مربع هامش الخطأ عند ثبات σ ومستوى الثقة؛ فتنصيف هامش الخطأ يتطلب نحو أربعة أضعاف حجم العيّنة.</p>

<h2>10. توضيح عملي</h2>
<div class="table-wrap"><table>
<caption>هامش الخطأ وحجم العيّنة النسبي</caption>
<thead><tr><th scope="col">هامش الخطأ</th><th scope="col">حجم العيّنة النسبي</th></tr></thead>
<tbody>
<tr><td dir="ltr">8</td><td dir="ltr">1×</td></tr>
<tr><td dir="ltr">4</td><td dir="ltr">4×</td></tr>
<tr><td dir="ltr">2</td><td dir="ltr">16×</td></tr>
</tbody></table></div>
<p>الدقة قد تكون مكلفة.</p>

<h2>11. التخطيط لاختبار الفرضيات</h2>
<p>يتضمن تخطيط حجم العيّنة لاختبار الفرضيات اعتبارات إضافية؛ إذ يجب على الباحث تحديد:</p>
<ul class="bullets">
<li>القوة المطلوبة؛</li>
<li>مستوى الدلالة؛</li>
<li>حجم الأثر المستهدف؛</li>
<li>تباين المجتمع.</li>
</ul>

<section class="concept-box" id="esa-tss-lab" data-locale="ar" aria-labelledby="esa-tss-heading" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-tss-heading">مخطِّط تفاعلي لحجم العيّنة في اختبار t</h2>
<p><strong>لعيّنة واحدة أو للأزواج فقط.</strong> تحتاج المجموعتان المستقلتان إلى حساب آخر نعرضه أسفل المخطِّط.</p>
<p>عندما يكون σ مجهولًا يستخدم الاختبار إحصاءة t لستيودنت، وتتبع قوته <strong>توزيع t غير المركزي</strong> بدرجات حرية <span dir="ltr">n − 1</span> ومعلمة لامركزية <span dir="ltr">d√n</span>، حيث <span dir="ltr">d = (μ − μ₀)/σ</span> حجم الأثر المعياري المفترض للتخطيط. يبحث المختبر عن أصغر n تبلغ قوته الدقيقة الهدف، ويقارنه بصيغة التوزيع الطبيعي المعروفة.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr));gap:12px">
<label for="esa-tss-d">حجم الأثر المعياري d (من 0.05 إلى 3)<input id="esa-tss-d" type="number" min="0.05" max="3" step="0.05" value="0.5" dir="ltr" style="width:100%"></label>
<label for="esa-tss-alpha">مستوى الدلالة α<select id="esa-tss-alpha" style="width:100%"><option value="0.01">0.01</option><option value="0.05" selected>0.05</option><option value="0.1">0.10</option></select></label>
<label for="esa-tss-power">القوة المستهدفة<select id="esa-tss-power" style="width:100%"><option value="0.8" selected>0.80</option><option value="0.9">0.90</option><option value="0.95">0.95</option></select></label>
<label for="esa-tss-sides">الفرضية البديلة<select id="esa-tss-sides" style="width:100%"><option value="2" selected>ثنائية الطرف</option><option value="1">أحادية الطرف (باتجاه d)</option></select></label>
</div>
<p id="esa-tss-error" role="alert" hidden></p>
<div id="esa-tss-results" aria-live="polite">
<p><strong>حجم العيّنة الدقيق لاختبار t:</strong> <span dir="ltr">n =</span> <output id="esa-tss-nt" dir="ltr">—</output> (قيمة t الحرجة: <output id="esa-tss-critical" dir="ltr">—</output>؛ القوة الدقيقة: <output id="esa-tss-powert" dir="ltr">—</output>؛ القوة عند <span dir="ltr">n − 1</span>: <output id="esa-tss-below" dir="ltr">—</output>)</p>
<p>صيغة التوزيع الطبيعي <span dir="ltr">((z₁₋α/k + z_power)/d)²</span> = <output id="esa-tss-raw" dir="ltr">—</output>، وبالتقريب إلى الأعلى <span dir="ltr">n =</span> <output id="esa-tss-nz" dir="ltr">—</output> (القوة الدقيقة لاختبار t عند هذا الحجم: <output id="esa-tss-powerz" dir="ltr">—</output>). ومع تصحيح غونتر <span dir="ltr">+ (z₁₋α/k)²/2</span>: <span dir="ltr">n =</span> <output id="esa-tss-ng" dir="ltr">—</output>.</p>
<p id="esa-tss-note"></p>
</div>
<svg id="esa-tss-chart" role="img" viewBox="0 0 630 235" style="display:block;width:100%;height:auto;direction:ltr" aria-label="القوة الدقيقة لاختبار t مقابل حجم العيّنة"></svg>
<button class="btn btn-outline" type="button" id="esa-tss-reset">إعادة المثال</button>
<p class="muted-mini">هنا <span dir="ltr">k = 2</span> للاختبار ثنائي الطرف و<span dir="ltr">k = 1</span> للاختبار أحادي الطرف. الافتراضات: مشاهدات مستقلة من مجتمع طبيعي (أو فروق زوجية طبيعية تقريبًا؛ فالحساب نفسه ينطبق على اختبار t الزوجي مع <span dir="ltr">d = μ_d/σ_d</span>). يجب اختيار الأثر التخطيطي d على أسس موضوعية؛ فاستخدام أثر مقدَّر من دراسة تجريبية صغيرة يجعل الخطة متفائلة عادةً. القيم الدقيقة تطابق <code>scipy.stats.nct</code> ومعدلات الرفض المحاكاة. وتشمل القوة ثنائية الطرف الاحتمال الصغير للرفض في الاتجاه الخاطئ.</p>
</section>
<script defer src="/js/t-sample-size-planner.js"></script>

<h2 id="two-independent-groups">مقارنة مجموعتين مستقلتين</h2>
<p>عند مقارنة مجموعتين مستقلتين يتغير المتوسطان كلاهما، فيلزم عدد أكبر من المشاهدات. وعندما تتساوى المجموعتان في الحجم تكون الصيغة الطبيعية لحجم <strong>كل مجموعة</strong> هي <span dir="ltr" style="white-space:nowrap">2(z₁₋α/₂ + z₁₋β)²/d²</span>، حيث d هو الفرق بين متوسطي المجتمعين مقسومًا على الانحراف المعياري المشترك.</p>
<p>مثال: <span dir="ltr" style="white-space:nowrap">d = 0.5</span>، و<span dir="ltr" style="white-space:nowrap">α = 0.05</span> للاختبار ثنائي الطرف، والقوة 0.80. تعطي الصيغة 62.8، أي 63 لكل مجموعة. ويعطي الحساب الدقيق لاختبار t العدد 64 لكل مجموعة، أي 128 مشاهدة في المجموع.</p>
<p>يعطي المخطِّط أعلاه للقيمة d نفسها العدد 34. وهذا صحيح لعيّنة واحدة أو لـ 34 زوجًا. أما مع 34 مشاهدة في كل من مجموعتين مستقلتين فالقوة 53% فقط.</p>
<p>في <a href="/ar/inference/power-sample-size/summary/">ملخص القوة وحجم العيّنة</a> جدول لقيم أخرى من d.</p>

<h2>12. دور حجم الأثر</h2>
<p>تذكّر أن الآثار الأكبر أسهل اكتشافًا؛ لذلك:</p>
<div class="concept-box"><strong>قاعدة عامة:</strong><p>الآثار المستهدفة الأصغر تتطلب أحجام عيّنات أكبر.</p></div>

<h2>13. دور التباين</h2>
<p>التباين الأكبر يعني ضوضاء أكثر، فنحتاج إلى مشاهدات أكثر لفصل الإشارة عن الضوضاء.</p>
<div class="concept-box"><strong>قاعدة عامة:</strong><p>الانحرافات المعيارية الأكبر تتطلب عيّنات أكبر.</p></div>

<h2>14. دور مستوى الثقة</h2>
<p>مستويات الثقة الأعلى تتطلب قيمًا حرجة أكبر:</p>
<div class="table-wrap"><table>
<caption>قيم z الحرجة حسب مستوى الثقة</caption>
<thead><tr><th scope="col">مستوى الثقة</th><th scope="col">القيمة الحرجة</th></tr></thead>
<tbody>
<tr><td dir="ltr">90%</td><td dir="ltr">1.645</td></tr>
<tr><td dir="ltr">95%</td><td dir="ltr">1.96</td></tr>
<tr><td dir="ltr">99%</td><td dir="ltr">2.576</td></tr>
</tbody></table></div>
<p>ومع ارتفاع مستوى الثقة يرتفع حجم العيّنة المطلوب أيضًا.</p>

<h2>15. تقدير σ عمليًا</h2>
<p>غالبًا ما يكون الانحراف المعياري للمجتمع مجهولًا قبل بدء الدراسة، فيلجأ الباحثون إلى:</p>
<ul class="bullets">
<li>الدراسات التجريبية (الاستطلاعية)؛</li>
<li>الدراسات السابقة؛</li>
<li>خبرة أهل الاختصاص؛</li>
</ul>
<p>للحصول على تقدير معقول.</p>
<p>الانحراف المعياري المأخوذ من دراسة استطلاعية صغيرة غير مؤكد هو نفسه، ويكون أصغر من اللازم أكثر مما يكون أكبر منه. فمع 10 مشاهدات طبيعية يقع دون σ في نحو 56% من العيّنات. ولذلك يحسن أن نعيد الحساب بقيمة أكبر للانحراف σ.</p>

<h2>16. الموازنة بين الموارد والدقة</h2>
<p>تحسّن العيّنات الأكبر الأداء الإحصائي، لكنها تزيد أيضًا:</p>
<ul class="bullets">
<li>التكلفة؛</li>
<li>الوقت اللازم؛</li>
<li>عبء جمع البيانات؛</li>
<li>التعقيد التشغيلي.</li>
</ul>
<p>لذلك يتضمن تخطيط الدراسة موازنة بين الأهداف الإحصائية والقيود العملية.</p>

<h2>17. متى لا تلزم العيّنات الكبيرة جدًا؟</h2>
<p>يفترض بعض الباحثين أن العيّنة الأكبر أفضل دائمًا. لكن في الواقع، بعد أن تبلغ الدراسة دقة وقوة كافيتين، قد لا تضيف المشاهدات الإضافية إلا فائدة محدودة.</p>

<h2>18. البرمجيات الحديثة</h2>
<p>تُجرى معظم حسابات حجم العيّنة بالبرمجيات الإحصائية، لكن فهم العلاقات الأساسية يبقى مهمًا، لأن البرمجيات تؤتمت الحساب فقط ولا تختار أهداف التصميم ذات المعنى.</p>

<h2>19. الصورة الأكبر</h2>
<p>تحديد حجم العيّنة من أهم مراحل تخطيط الدراسة؛ إذ يربط فترات الثقة والقوة الإحصائية والتباين وحجم الأثر في قرار تصميمي واحد.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>تساعد حسابات حجم العيّنة للمتوسطات الباحثين على بلوغ الدقة والقوة المطلوبتين. ويزداد حجم العيّنة المطلوب مع ارتفاع مستوى الثقة والتباين والدقة المطلوبة، ويقل عندما يُقبل اكتشاف آثار أكبر فقط.</p></div>

<h2>20. ماذا بعد؟</h2>
<p>تركز كثير من الدراسات الواقعية على النسب بدلًا من المتوسطات؛ فاستطلاعات الرأي والمسوح والتجارب السريرية ودراسات ضبط الجودة كثيرًا ما تقدّر نسبًا واحتمالات. يقدّم الدرس التالي حسابات حجم العيّنة لنسب المجتمع.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يمكن أن يركّز تخطيط حجم العيّنة على الدقة أو على القوة.</li>
<li>تقوم الصيغة التقليدية للدقة في حالة المتوسط على هامش الخطأ.</li>
<li>يزداد حجم العيّنة المطلوب مع زيادة الدقة المطلوبة.</li>
<li>مستويات الثقة الأعلى تتطلب عيّنات أكبر.</li>
<li>التباين الأكبر يتطلب عيّنات أكبر.</li>
<li>الآثار الأصغر تتطلب عيّنات أكبر لاكتشافها.</li>
<li>يُقرَّب حجم العيّنة دائمًا إلى الأعلى.</li>
<li>يوازن تخطيط حجم العيّنة بين الأهداف الإحصائية والقيود العملية.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/inference/power-sample-size/power-curve-and-tradeoffs/">→ السابق: منحنيات القوة والمفاضلات</a>
<a class="btn" href="/ar/inference/power-sample-size/sample-size-for-proportion/">التالي: حجم العيّنة للنسبة ←</a>
</div>
</div></section>
