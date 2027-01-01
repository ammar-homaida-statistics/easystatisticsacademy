---
layout: default
title: "فهم القيود"
description: "ما الذي يستطيع التحليل إثباته وما الذي لا يستطيع: المعاينة والقياس والبيانات المفقودة والإرباك واختيار النموذج، وكيف تصوغ قيدًا يفيد القارئ."
permalink: /ar/applied-statistics/practice/understanding-limitations/
lang: ar
sidebar: false
learning_resource: true
translation_pair: understanding-limitations
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 7</span>
      <span class="badge">الممارسة</span>
      <span class="badge">الصلاحية</span>
    </div>

    <h1>فهم القيود</h1>
    <p><a href="/applied-statistics/practice/understanding-limitations/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">لكل تحليل حدود. والقيد المفيد يذكر ما الذي قد يكون خاطئًا، وفي أي اتجاه، وبأي مقدار.</p>
    <p class="lead">ولا تفعل ذلك قائمة من العبارات الجاهزة في نهاية التقرير.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/practice/decisions-under-uncertainty/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/practice/context-and-domain-knowledge/">التالي: السياق والمعرفة بالمجال ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>ما الذي لا تشمله الفترة؟</h2>
<p>تشمل فترة الثقة الخطأ العشوائي في ظل افتراضات النموذج. ولا تشمل الطرق الأخرى للوقوع في الخطأ:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="مصادر الخطأ وأثر العيّنة الأكبر">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المصدر</th><th scope="col">السؤال الذي ينبغي طرحه</th><th scope="col">هل تفيد عيّنة أكبر؟</th></tr></thead>
<tbody>
<tr><td>الخطأ العشوائي</td><td>هل تعطي عيّنة أخرى النتيجة نفسها؟</td><td>نعم</td></tr>
<tr><td>الاختيار</td><td>من الذي لم يكن ممكنًا أن يدخل العيّنة؟</td><td>لا</td></tr>
<tr><td>القياس</td><td>هل تقيس الأداة ما نقصده؟</td><td>جزئيًا: الجزء العشوائي فقط</td></tr>
<tr><td>البيانات المفقودة</td><td>هل الحالات المفقودة مختلفة؟</td><td>لا</td></tr>
<tr><td>الإرباك</td><td>هل يوجد سبب مشترك؟</td><td>لا</td></tr>
<tr><td>اختيار النموذج</td><td>هل يغيّر نموذج معقول آخر الجواب؟</td><td>جزئيًا: قد تُظهر ملاءمة ضعيفة</td></tr>
<tr><td>كثرة التحليلات</td><td>كم نتيجة نُظر فيها؟</td><td>لا</td></tr>
</tbody>
</table>
</div>
<p>مع مجموعة بيانات كبيرة جدًا تصبح الفترة ضيقة، وتبقى المصادر الأخرى. وتشكّل عندئذ معظم عدم اليقين الفعلي.</p>
<h2>اذكر المقدار، لا وجود القيد فقط</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="صياغات ضعيفة ومفيدة للقيد">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">قيد ضعيف الصياغة</th><th scope="col">قيد مفيد الصياغة</th></tr></thead>
<tbody>
<tr><td>«كانت العيّنة صغيرة.»</td><td>«تمتد الفترة من 1.0 إلى 9.2 نقاط، فقد يكون المكسب أصغر من أن يهم.»</td></tr>
<tr><td>«كانت بعض البيانات مفقودة.»</td><td>«تغيّب عن الامتحان اثنان من 50 طالبًا في المجموعة المعتادة. وفي ظل افتراضات قصوى يقع الفرق بين 3.9 و7.9 نقاط.»</td></tr>
<tr><td>«كانت الدراسة رصدية.»</td><td>«كان دخل المشاركين أعلى. وقد عدّلنا وفق الدخل، لكننا لم نعدّل وفق الدافعية التي قد تفسر جزءًا من الفرق.»</td></tr>
</tbody>
</table>
</div>
<h2>مثال: حدود للدرجات المفقودة</h2>
<p>في دراسة التدريس ليس لاثنين من 50 طالبًا في المجموعة المعتادة درجة. ومتوسط الآخرين، وعددهم 48، هو 69.1. لا يمكننا معرفة الدرجتين المفقودتين، لكن يمكننا حساب ما تفعله القيم القصوى:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="أثر الدرجتين المفقودتين">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الدرجتان المفقودتان</th><th scope="col">متوسط 50 طالبًا</th><th scope="col">الفرق</th></tr></thead>
<tbody>
<tr><td>100 نقطة لكل منهما</td><td>70.3</td><td>3.9</td></tr>
<tr><td>مساويتان لمتوسط المجموعة</td><td>69.1</td><td>5.1</td></tr>
<tr><td>0 نقطة لكل منهما</td><td>66.3</td><td>7.9</td></tr>
</tbody>
</table>
</div>
<p>حتى أسوأ الحالات تُبقي الفرق أعلى من قيمة التعادل وهي 3 نقاط. فالاستنتاج المتعلق بأفضل تقدير لا يعتمد على الدرجتين المفقودتين. ويستغرق هذا الفحص دقيقة واحدة، ويفيد أكثر من عبارة «كانت بعض البيانات مفقودة».</p>
<h2>مثال: ما القوة اللازمة لسبب خفي؟</h2>
<p>تجد دراسة رصدية نسبة خطر مقدارها 2.0 (فترة الثقة 95% من 1.2 إلى 3.3) بعد التعديل. هل يمكن أن يفسرها سبب مشترك لم يُقَس؟</p>
<p>تجيب <strong>القيمة E</strong> <span dir="ltr" style="white-space:nowrap">(VanderWeele &amp; Ding, 2017)</span> عن هذا السؤال. وصيغتها لنسبة خطر RR أكبر من 1 هي <span dir="ltr" style="white-space:nowrap">RR + √(RR × (RR − 1))</span>.</p>
<ul class="bullets">
<li>للتقدير: <span dir="ltr" style="white-space:nowrap">2.0 + √(2.0 × 1.0) = 3.41</span></li>
<li>للحد الأدنى للفترة: <span dir="ltr" style="white-space:nowrap">1.2 + √(1.2 × 0.2) = 1.69</span></li>
</ul>
<p>السبب الخفي الذي له نسبة خطر 3.41 مع التعرض ومع النتيجة أيضًا، زيادةً على المتغيرات المقيسة، يمكن أن يفسّر التقدير كله. وإذا كانت النسبتان كلتاهما أصغر من 3.41، فلا يمكنه ذلك. ولتحريك الفترة حتى تصل إلى 1 تكفي نسبة تقارب 1.69 معهما.</p>
<p>ولا يلزم أن تتساوى النسبتان. فإذا كانتا a وb، فأقصى ما يمكن أن يضرب به الإرباك نسبةَ الخطر هو <span dir="ltr" style="white-space:nowrap">a × b ÷ (a + b − 1)</span>. ومع 2.5 و6 يكون الناتج <span dir="ltr" style="white-space:nowrap">15 ÷ 7.5 = 2.0</span>، فهاتان القيمتان كافيتان أيضًا. ويمكن لارتباط أضعف في جهة أن يعوَّض بارتباط أقوى في الجهة الأخرى. لكن لا يمكن أن تقل أي منهما عن 2.0، أي عن التقدير نفسه.</p>
<p>أما معقولية وجود مثل هذا السبب فسؤال للمعرفة بالموضوع. ولا تُثبت القيمة E أنه غير موجود.</p>
<h2>حدود السؤال</h2>
<ul class="bullets">
<li><strong>المجتمع:</strong> تشمل الدراسة الأشخاص الذين استطاعت ضمّهم. وقد يستجيب غيرهم بطريقة مختلفة.</li>
<li><strong>الزمن:</strong> الأثر بعد ستة أسابيع ليس الأثر بعد سنتين.</li>
<li><strong>النتيجة:</strong> نقاط الامتحان ليست هي الفهم.</li>
<li><strong>المقارنة:</strong> «أفضل من لا شيء» لا تعني «أفضل من البديل المعتاد».</li>
</ul>
<h2>القيود جزء من الاستنتاج</h2>
<p>إذا كان القيد قد يغيّر القرار، فلا يكفي ذكره في الفقرة الأخيرة. ضعه إلى جانب النتيجة.</p>
<div class="example-box">
<p>«رفعت الطريقة الدرجات بمقدار 5.1 نقاط (فترة الثقة 95% من 1.0 إلى 9.2) في مدرسة واحدة معلموها ذوو خبرة. ولا نعرف هل تنجح بالقدر نفسه مع معلمين جدد.»</p>
</div>
<p>المرجع:</p>
<ul class="bullets">
<li><span dir="ltr">VanderWeele, T. J., &amp; Ding, P. (2017). Sensitivity analysis in observational research: introducing the E-value. <em>Annals of Internal Medicine</em>, 167(4), 268–274.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/inference/foundations/sampling-bias-vs-statistical-bias/">تحيز المعاينة والتحيز الإحصائي</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>لا تشمل الفترة إلا الخطأ العشوائي</li>
<li>لا تزيل البيانات الإضافية تحيز الاختيار ولا الإرباك ولا التحيز الناتج عن البيانات المفقودة</li>
<li>اذكر اتجاه القيد ومقداره كلما أمكن</li>
<li>تحوّل الحدود والقيم E الشك إلى عدد</li>
<li>ضع القيد الذي قد يغيّر القرار إلى جانب النتيجة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/practice/decisions-under-uncertainty/">→ السابق: القرارات في ظل عدم اليقين</a>
      <a class="btn" href="/ar/applied-statistics/practice/context-and-domain-knowledge/">التالي: السياق والمعرفة بالمجال ←</a>
</div>

</div>

</section>
