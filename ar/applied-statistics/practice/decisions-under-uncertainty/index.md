---
layout: default
title: "القرارات في ظل عدم اليقين"
description: "اتخاذ القرار عندما يكون الأثر غير مؤكد: صافي المنفعة المتوقع، وعتبة الاحتمال عند اختلاف التكاليف، وقيمة البيانات الإضافية، مع مختبر تفاعلي."
permalink: /ar/applied-statistics/practice/decisions-under-uncertainty/
lang: ar
sidebar: false
learning_resource: true
translation_pair: decisions-under-uncertainty
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 7</span>
      <span class="badge">الممارسة</span>
      <span class="badge">المخاطرة</span>
    </div>

    <h1>القرارات في ظل عدم اليقين</h1>
    <p><a href="/applied-statistics/practice/decisions-under-uncertainty/" lang="en" dir="ltr">English version</a></p>

    {% include lab-noscript.html %}

    <p class="lead">لا يزول عدم اليقين قبل موعد اتخاذ القرار. والانتظار قرار أيضًا، وله تكلفة.</p>
    <p class="lead">يقدّم هذا الدرس أداتين بسيطتين: صافي المنفعة المتوقع، وعتبة الاحتمال.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/practice/practical-vs-statistical-significance/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/practice/understanding-limitations/">التالي: فهم القيود ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>صافي المنفعة المتوقع</h2>
<p>تكلف طريقة التدريس 30 لكل طالب، وقيمة النقطة الواحدة 10. إذا كان الأثر الحقيقي d من النقاط، فصافي المنفعة لكل طالب هو <span dir="ltr" style="white-space:nowrap">10 × d − 30</span>.</p>
<p>لا نعرف d. لدينا تقدير مقداره 5.1 بخطأ معياري 2.06. وعندما تزداد المنفعة والتكلفة زيادة خطية، لا نحتاج إلا إلى الأثر المتوقع:</p>
<div class="example-box">
<p>صافي المنفعة المتوقع = <span dir="ltr" style="white-space:nowrap">10 × 5.1 − 30 = 21</span> لكل طالب</p>
</div>
<p>وهو موجب، فالاعتماد هو الاختيار الأفضل في المتوسط. أما البديل، وهو الإبقاء على الطريقة المعتادة، فصافي منفعته 0.</p>
<h2>كم مرة يكون هذا القرار خاطئًا؟</h2>
<p>لوصف عدم اليقين نعامل الأثر الحقيقي على أنه يتبع توزيعًا طبيعيًا متوسطه 5.1 وانحرافه المعياري 2.06. هذه صياغة بايزية، ولا تستخدم أي معلومات من خارج الدراسة.</p>
<ul class="bullets">
<li>احتمال أن يكون الأثر الحقيقي أدنى من قيمة التعادل، وهي 3 نقاط، هو 15%</li>
<li>إذا اعتمدنا الطريقة، فالخسارة المتوقعة بسبب عدم اليقين هي 1.65 لكل طالب</li>
</ul>
<p>العدد الثاني هو ما تساويه المعلومات الكاملة. وهو نحو 3,300 لعدد 2,000 طالب. والدراسة الإضافية التي تكلف أكثر من ذلك لا يمكن أن تغطي تكلفتها في هذا القرار، إذا كان هؤلاء الطلاب وحدهم هم المتأثرين.</p>
<div class="concept-box" id="esa-dec-lab" data-locale="ar" aria-labelledby="esa-dec-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-dec-title">مختبر تفاعلي: طريقتان لاتخاذ القرار</h3>
<p>قارن قرارًا مبنيًا على صافي المنفعة المتوقع بقاعدة «اعتمد إذا كان <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span>». القيم الابتدائية هي قيم المثال السابق.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
<label>الأثر المقدّر (بالنقاط)
<input dir="ltr" id="esa-dec-est" type="number" min="-1000" max="1000" step="any" value="5.1" style="display:block;width:100%"></label>
<label>الخطأ المعياري
<input dir="ltr" id="esa-dec-se" type="number" min="0.01" max="1000" step="any" value="2.06" style="display:block;width:100%"></label>
<label>التكلفة لكل طالب
<input dir="ltr" id="esa-dec-cost" type="number" min="0" max="1000000" step="any" value="30" style="display:block;width:100%"></label>
<label>قيمة النقطة الواحدة
<input dir="ltr" id="esa-dec-value" type="number" min="0.01" max="1000000" step="any" value="10" style="display:block;width:100%"></label>
<label>المعلومات المعروفة قبل الدراسة
<select id="esa-dec-prior" style="display:block;width:100%"><option value="none">لا شيء: هذه الدراسة فقط</option><option value="skeptical">موقف متشكك: الآثار قريبة من 0 عادةً (الانحراف المعياري 4)</option></select></label>
</div>
<p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
<button type="button" class="btn btn-outline" id="esa-dec-notsig">غير دالّ لكنه يستحق</button>
<button type="button" class="btn btn-outline" id="esa-dec-sig">دالّ لكنه لا يستحق</button>
<button type="button" class="btn btn-outline" id="esa-dec-reset">إعادة الضبط</button>
</p>
<p id="esa-dec-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نتائج القرار">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>نتائج القرار</caption>
<thead><tr><th scope="col">الكمية</th><th scope="col">القيمة</th></tr></thead>
<tbody id="esa-dec-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:520px">
<svg id="esa-dec-chart" dir="ltr" viewBox="0 0 360 186" role="img" aria-label="عدم اليقين حول الأثر الحقيقي، مع أثر التعادل" style="width:100%;height:auto"></svg>
<figcaption>المنحنى: عدم اليقين حول الأثر الحقيقي. الخط المتصل: أثر التعادل. المنطقة المظللة: آثار أصغر من أن تغطي تكلفة الطريقة. الخط المتقطع: لا أثر.</figcaption>
</figure>
<p>المنحنى توزيع طبيعي. ومن دون معلومات خارجية يكون مركزه عند التقدير، أما الخيار المتشكك فيسحبه نحو 0.</p>
</div>
<script src="/js/decision-value-lab.js" defer></script>
<h2>ما الذي يبيّنه المختبر؟</h2>
<ul class="bullets">
<li><strong>غير دالّ لكنه يستحق:</strong> التقدير 4 بخطأ معياري 2.5 يعطي <span dir="ltr" style="white-space:nowrap">p = 0.110</span>، لكن صافي المنفعة المتوقع 10. وعدم الاعتماد يعني التخلي عن مكسب متوقع.</li>
<li><strong>دالّ لكنه لا يستحق:</strong> التقدير 1 بخطأ معياري 0.3 يعطي <span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span>، وصافي المنفعة المتوقع <span dir="ltr" style="white-space:nowrap">−20</span>.</li>
<li><strong>بداية متشككة:</strong> مع القيم الأولى ينخفض الأثر المتوقع من 5.1 إلى 4.03، وينخفض صافي المنفعة من 21 إلى 10.31.</li>
</ul>
<p>ناقش اقتصاديو الصحة هذه المسألة منذ زمن طويل. فيرى <span dir="ltr" style="white-space:nowrap">Claxton (1999)</span> أن الاختيار بين علاجين ينبغي أن يتبع صافي المنفعة المتوقع، وأن عدم اليقين هو الذي يحدد هل نجمع بيانات إضافية.</p>
<h2>متى لا تكفي القاعدة البسيطة؟</h2>
<ul class="bullets">
<li><strong>لا يمكن التراجع عن القرار.</strong> عندئذ تكون لانتظار بيانات إضافية قيمة خاصة به.</li>
<li><strong>الخسارة الكبيرة كارثة.</strong> يُخفيها المتوسط، فانظر إلى الحالات السيئة أيضًا.</li>
<li><strong>التقدير متحيز.</strong> لا يُظهر المنحنى إلا الخطأ العشوائي. انظر الدرس التالي.</li>
<li><strong>النتيجة منتقاة.</strong> إذا كانت هذه أفضل فكرة من بين أفكار كثيرة اختُبرت، فالتقدير أعلى من الحقيقة على الأرجح.</li>
</ul>
<h2>عتبة احتمال من تكلفتين</h2>
<p>تتعلق قرارات كثيرة بحالة واحدة: هل عملية الدفع هذه احتيال؟ هل تحتاج هذه الآلة إلى إصلاح؟ ليكن p احتمال وجود المشكلة. التصرف من دون حاجة يكلف A، وتفويت مشكلة حقيقية يكلف M.</p>
<p>يكون التصرف أفضل عندما تكون التكلفة المتوقعة لعدم التصرف، <span dir="ltr" style="white-space:nowrap">p × M</span>، أكبر من التكلفة المتوقعة للتصرف من دون حاجة، <span dir="ltr" style="white-space:nowrap">(1 − p) × A</span>.</p>
<div class="concept-box">
<strong>العتبة:</strong>
<p>تصرّف إذا كان p أكبر من <span dir="ltr" style="white-space:nowrap">A ÷ (A + M)</span>.</p>
</div>
<div class="table-wrap" tabindex="0" role="region" aria-label="عتبات الاحتمال لتكاليف مختلفة للمشكلة الفائتة">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">تكلفة المشكلة الفائتة</th><th scope="col">تصرّف إذا زاد الاحتمال على</th></tr></thead>
<tbody>
<tr><td>مساوية لتكلفة التصرف من دون حاجة</td><td>50%</td></tr>
<tr><td>4 أمثالها</td><td>20%</td></tr>
<tr><td>9 أمثالها</td><td>10%</td></tr>
<tr><td>19 مثلًا لها</td><td>5%</td></tr>
</tbody>
</table>
</div>
<p>العتبة 50% صحيحة فقط إذا تساوت تكلفة الخطأين. وقد استخدم <span dir="ltr" style="white-space:nowrap">Pauker &amp; Kassirer (1980)</span> هذا النوع من التفكير في الفحوص الطبية والعلاج.</p>
<h2>قرار جيد ونتيجة سيئة</h2>
<p>قد ينتهي قرار جيد نهاية سيئة بالمصادفة، وقد ينتهي قرار ضعيف نهاية حسنة. فاحكم على القرار بما كان معروفًا عند اتخاذه، واحكم على الإجراء بنتائجه في قرارات كثيرة.</p>
<p>المراجع:</p>
<ul class="bullets">
<li><span dir="ltr">Claxton, K. (1999). The irrelevance of inference: a decision-making approach to the stochastic evaluation of health care technologies. <em>Journal of Health Economics</em>, 18(3), 341–364.</span></li>
<li><span dir="ltr">Pauker, S. G., &amp; Kassirer, J. P. (1980). The threshold approach to clinical decision making. <em>New England Journal of Medicine</em>, 302(20), 1109–1117.</span></li>
</ul>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>قارن البدائل بصافي المنفعة المتوقع لكل منها</li>
<li>تتجاهل القاعدة <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span> التكاليف والقيم</li>
<li>تحدّ الخسارة المتوقعة بسبب عدم اليقين مما يمكن أن تساويه البيانات الإضافية</li>
<li>تُبعد التكاليف غير المتساوية عتبة الاحتمال عن 50%</li>
<li>احكم على القرار بالمعلومات التي كانت متاحة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/practice/practical-vs-statistical-significance/">→ السابق: الأهمية العملية والدلالة الإحصائية</a>
      <a class="btn" href="/ar/applied-statistics/practice/understanding-limitations/">التالي: فهم القيود ←</a>
</div>

</div>

</section>
