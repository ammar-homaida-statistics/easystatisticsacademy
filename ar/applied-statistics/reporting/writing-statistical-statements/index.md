---
layout: default
title: "كتابة العبارات الإحصائية"
description: "كيف تكتب نتيجة يستطيع القارئ التحقق منها: المجموعات والأعداد والتقدير بوحدته والفترة والاختبار والقيمة الاحتمالية، مع تقريب معقول وكلمات دقيقة."
permalink: /ar/applied-statistics/reporting/writing-statistical-statements/
lang: ar
sidebar: false
learning_resource: true
translation_pair: writing-statistical-statements
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 6</span>
      <span class="badge">إعداد التقارير</span>
      <span class="badge">الكتابة</span>
    </div>

    <h1>كتابة العبارات الإحصائية</h1>
    <p><a href="/applied-statistics/reporting/writing-statistical-statements/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">ينبغي للعبارة الإحصائية أن تُظهر للقارئ ما الذي قورن، وما مقدار الفرق، وما مدى عدم اليقين فيه.</p>
    <p class="lead">يبني هذا الدرس جملة واحدة خطوة بخطوة، ويسرد مشكلات الصياغة التي ينبغي تجنبها.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/reporting/">→ العودة إلى إعداد تقارير النتائج</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/reporting/presenting-results-in-tables/">التالي: عرض النتائج في الجداول ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>الدراسة المستخدمة في هذه الوحدة</h2>
<p>تعتمد أمثلة هذه الوحدة على دراسة مفترضة واحدة. وُزّع مئة طالب عشوائيًا على طريقة تدريس جديدة أو على الطريقة المعتادة، 50 في كل مجموعة. وتغيّب طالبان من مجموعة الطريقة المعتادة عن الامتحان، فحُلّلت 50 درجة و48 درجة.</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المجموعة</th><th scope="col"><span dir="ltr" style="white-space:nowrap">n</span></th><th scope="col">متوسط الدرجة</th><th scope="col">الانحراف المعياري</th></tr></thead>
<tbody>
<tr><td>الطريقة الجديدة</td><td>50</td><td>74.2</td><td>9.8</td></tr>
<tr><td>الطريقة المعتادة</td><td>48</td><td>69.1</td><td>10.6</td></tr>
</tbody>
</table>
</div>
<h2>من عبارة ضعيفة إلى عبارة كاملة</h2>
<div class="example-box">
<p><strong>ضعيفة:</strong> «كانت الطريقة الجديدة أفضل بدلالة إحصائية (<span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span>).»</p>
</div>
<p>لا يستطيع القارئ أن يعرف مقدار الأفضلية، ولا المقياس المستخدم، ولا عدد الطلاب، ولا مدى اليقين في النتيجة.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «بلغ متوسط درجة الامتحان 74.2 (الانحراف المعياري 9.8، <span dir="ltr" style="white-space:nowrap">n = 50</span>) مع الطريقة الجديدة، و69.1 (الانحراف المعياري 10.6، <span dir="ltr" style="white-space:nowrap">n = 48</span>) مع الطريقة المعتادة. وكان الفرق 5.1 نقطة (فترة ثقة 95%: من 1.0 إلى 9.2؛ اختبار t لويلش، <span dir="ltr" style="white-space:nowrap">t = 2.47</span>، <span dir="ltr" style="white-space:nowrap">df = 94.7</span>، <span dir="ltr" style="white-space:nowrap">p = 0.015</span>).»</p>
</div>
<h2>ما الذي تتضمنه العبارة الكاملة؟</h2>
<ul class="bullets">
<li>ما الذي قيس، وما وحدته</li>
<li>المجموعات وعدد الأشخاص الذين حُلّلت بياناتهم في كل منها</li>
<li>ملخص لكل مجموعة</li>
<li>الأثر المقدَّر، مع اتجاهه ووحدته</li>
<li>فترة ثقة لهذا الأثر</li>
<li>اسم الاختبار، وإحصاءة الاختبار، ودرجات الحرية، والقيمة الاحتمالية، إذا كان الاختبار مخططًا له</li>
</ul>
<p>ضع التقدير وفترته أولًا. فالقيمة الاحتمالية تضيف إليهما معلومات، لكنها لا تحل محلهما.</p>
<h2>كيف تقرّب الأعداد؟</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الكمية</th><th scope="col">الممارسة الشائعة</th><th scope="col">مثال</th></tr></thead>
<tbody>
<tr><td>المتوسط والانحراف المعياري</td><td>منزلة عشرية واحدة أكثر من البيانات</td><td>74.2، لا 74.1837</td></tr>
<tr><td>النسبة المئوية</td><td>عدد صحيح في العيّنات الصغيرة</td><td>82%، مع 41/50</td></tr>
<tr><td>القيمة الاحتمالية</td><td>منزلتان أو ثلاث منازل عشرية، بالقيمة الدقيقة</td><td><span dir="ltr" style="white-space:nowrap">p = 0.015</span></td></tr>
<tr><td>قيمة احتمالية صغيرة جدًا</td><td>حد أعلى</td><td><span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span></td></tr>
</tbody>
</table>
</div>
<p>لا تكتب أبدًا <span dir="ltr" style="white-space:nowrap">p = 0.000</span>. تطبع البرامج ذلك عندما تكون القيمة أصغر من 0.0005، لكن القيمة الاحتمالية ليست صفرًا. اكتب <span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span>.</p>
<p>اذكر القيمة الاحتمالية الدقيقة أيضًا عندما تتجاوز 0.05. فكتابة «غير دالّ» أو «<span dir="ltr" style="white-space:nowrap">p &gt; 0.05</span>» تخفي الفرق بين 0.06 و0.90.</p>
<p>قرّب في النهاية فقط. فالحساب بقيم مقرّبة قد يغيّر المنزلة الأخيرة.</p>
<h2>انحراف معياري أم خطأ معياري؟ حدّد أيهما</h2>
<p>العبارة «<span dir="ltr" style="white-space:nowrap">74.2 ± 9.8</span>» غير واضحة، لأن الرمز ± قد يدل على انحراف معياري أو خطأ معياري أو نصف عرض فترة. في هذه المجموعة يبلغ الانحراف المعياري 9.8، والخطأ المعياري <span dir="ltr" style="white-space:nowrap">9.8/√50 = 1.4</span>.</p>
<p>اكتب «المتوسط 74.2 (الانحراف المعياري 9.8)». يصف الانحراف المعياري مقدار اختلاف الطلاب فيما بينهم، ويصف الخطأ المعياري دقة تقدير المتوسط.</p>
<h2>كلمات تحتاج إلى عناية</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">تجنّب</th><th scope="col">السبب</th><th scope="col">اكتب بدلًا منها</th></tr></thead>
<tbody>
<tr><td>«يثبت أن»</td><td>تدعم البيانات الادعاء ولا تبرهن عليه</td><td>«تدعم البيانات أن»</td></tr>
<tr><td>«لا يوجد فرق (<span dir="ltr" style="white-space:nowrap">p = 0.21</span>)»</td><td>عدم الدلالة لا يعني التساوي</td><td>«لم تتمكن الدراسة من إظهار فرق»، مع ذكر الفترة</td></tr>
<tr><td>«دالّ بدرجة عالية»</td><td>القيمة الاحتمالية الصغيرة لا تعني أثرًا كبيرًا</td><td>التقدير وفترته</td></tr>
<tr><td>«يخفّض» في دراسة رصدية</td><td>هناك أسباب أخرى ممكنة</td><td>«ارتبط بقيم أدنى»</td></tr>
<tr><td>كلمة «دالّ» وحدها</td><td>قد تُفهم بمعنى «مهم»</td><td>«دالّ إحصائيًا»</td></tr>
</tbody>
</table>
</div>
<p>في هذا المثال وُزّع الطلاب عشوائيًا، ولذلك فإن جملة «رفعت الطريقة الجديدة متوسط الدرجات» وصف منصف للتقدير. ولا يصح ذلك في دراسة رصدية.</p>
<h2>صف الطريقة في جملة أو جملتين</h2>
<div class="example-box">
<p>«قورن متوسطا الدرجات باختبار t لويلش ثنائي الطرف عند مستوى 5%. وخُطّط للمقارنة قبل جمع البيانات. وأُجريت التحليلات ببرنامج R، الإصدار <span dir="ltr" style="white-space:nowrap">4.x</span>.»</p>
</div>
<p>اذكر رقم إصدار البرنامج الذي استخدمته بدقة. وإذا كانت البيانات مزدوجة أو محوّلة أو معدَّلة وفق متغيرات أخرى، فاذكر ذلك هنا.</p>
<p>تسرد إرشادات SAMPL ما ينبغي ذكره عند استخدام الطرق الشائعة، من المتوسطات إلى نماذج الانحدار.</p>
<p>المرجع:</p>
<ul class="bullets">
<li><span dir="ltr">Lang, T. A., &amp; Altman, D. G. (2015). Basic statistical reporting for articles published in biomedical journals: the “Statistical Analyses and Methods in the Published Literature” or the SAMPL Guidelines. <em>International Journal of Nursing Studies</em>, 52(1), 5–9.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/inference/interpretation-reporting/reporting-results-clear-language/">كتابة النتائج بلغة واضحة</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>اذكر التقدير مع وحدته واتجاهه وفترته</li>
<li>اذكر العدد الذي حُلّلت بياناته في كل مجموعة</li>
<li>اكتب القيم الاحتمالية الدقيقة، واكتب <span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span> للقيم الصغيرة جدًا</li>
<li>حدّد هل القيمة التي تلي الرمز ± انحراف معياري أم خطأ معياري أم فترة</li>
<li>اجعل الكلمات السببية متوافقة مع تصميم الدراسة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/reporting/">→ الوحدة 6: إعداد تقارير النتائج</a>
<a class="btn" href="/ar/applied-statistics/reporting/presenting-results-in-tables/">التالي: عرض النتائج في الجداول ←</a>
</div>

</div>

</section>
