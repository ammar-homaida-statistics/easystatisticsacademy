---
layout: default
title: "عرض النتائج في الجداول"
description: "كيف تبني جدولًا يُفهم دون النص: عنوان واضح ووحدات ومقامات وقيم مفقودة ومنازل عشرية متسقة، مع جدول للخصائص الأساسية وجدول لنتائج الانحدار."
permalink: /ar/applied-statistics/reporting/presenting-results-in-tables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: presenting-results-in-tables
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 6</span>
      <span class="badge">إعداد التقارير</span>
      <span class="badge">الجداول</span>
    </div>

    <h1>عرض النتائج في الجداول</h1>
    <p><a href="/applied-statistics/reporting/presenting-results-in-tables/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">الجدول هو الاختيار المناسب عندما يحتاج القارئ إلى القيم الدقيقة.</p>
    <p class="lead">ويمكن فهم الجدول الجيد دون قراءة النص المحيط به.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/reporting/writing-statistical-statements/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/reporting/presenting-results-in-figures/">التالي: عرض النتائج في الأشكال ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>نص أم جدول أم شكل؟</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">اختر</th><th scope="col">متى؟</th></tr></thead>
<tbody>
<tr><td>النص</td><td>من عدد واحد إلى ثلاثة أعداد</td></tr>
<tr><td>الجدول</td><td>قيم دقيقة كثيرة، أو عدة مقاييس لكل مجموعة</td></tr>
<tr><td>الشكل</td><td>نمط أو اتجاه عام أو شكل توزيع البيانات</td></tr>
</tbody>
</table>
</div>
<p>لا تعرض الأعداد نفسها في جدول وفي شكل. واذكر في النص النتيجة الرئيسة بدلًا من تكرار كل خلية.</p>
<h2>جدول فيه مشكلات</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الجدول 1. النتائج</caption>
<thead><tr><th scope="col">المتغير</th><th scope="col">الجديدة</th><th scope="col">المعتادة</th><th scope="col"><span dir="ltr" style="white-space:nowrap">P</span></th></tr></thead>
<tbody>
<tr><td>العمر</td><td><span dir="ltr">20.4±1.9</span></td><td><span dir="ltr">20.13±2.2</span></td><td>غير دالّ</td></tr>
<tr><td>إناث</td><td>56</td><td>58.3</td><td>0.8</td></tr>
<tr><td>نجح</td><td>82</td><td>62.5</td><td>0.03</td></tr>
</tbody>
</table>
</div>
<ul class="bullets">
<li>لا يذكر العنوان من الذين دُرسوا</li>
<li>لم يُشرح الرمز ±</li>
<li>الوحدات غائبة: هل 56 و82 تكرارات أم نسب مئوية؟</li>
<li>عدد الطلاب في كل مجموعة غائب</li>
<li>تختلف المنازل العشرية داخل الصف نفسه</li>
<li>تخفي عبارة «غير دالّ» قيمة احتمالية</li>
</ul>
<h2>الجدول نفسه بعد تحسينه</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الجدول 1. الطلاب الذين أدوا الامتحان النهائي، حسب طريقة التدريس</caption>
<thead><tr><th scope="col">الخاصية</th><th scope="col">الطريقة الجديدة (<span dir="ltr" style="white-space:nowrap">n = 50</span>)</th><th scope="col">الطريقة المعتادة (<span dir="ltr" style="white-space:nowrap">n = 48</span>)</th></tr></thead>
<tbody>
<tr><td>العمر بالسنوات، المتوسط (الانحراف المعياري)</td><td>20.4 (1.9)</td><td>20.1 (2.2)</td></tr>
<tr><td>الإناث، العدد (%)</td><td>28 (56%)</td><td>28 (58%)</td></tr>
<tr><td>الناجحون في الامتحان، العدد (%)</td><td>41 (82%)</td><td>30 (63%)</td></tr>
</tbody>
</table>
</div>
<p><small>تغيّب طالبان من مجموعة الطريقة المعتادة عن الامتحان، ولم تشملهما الأعداد. وما بين القوسين في الصف الأول هو الانحراف المعياري.</small></p>
<p>يستطيع القارئ الآن التحقق من كل نسبة: <span dir="ltr" style="white-space:nowrap">28/50 = 56%</span> و<span dir="ltr" style="white-space:nowrap">28/48 = 58%</span> و<span dir="ltr" style="white-space:nowrap">41/50 = 82%</span> و<span dir="ltr" style="white-space:nowrap">30/48 = 62.5%</span>، وتُقرّب الأخيرة إلى 63%.</p>
<h2>قواعد لجداول سهلة القراءة</h2>
<ul class="bullets">
<li>اذكر في العنوان ما الذي يُعرض، ولمن، ومتى إذا كان الزمن مهمًا</li>
<li>ضع الوحدة في عنوان الصف أو العمود، لا في كل خلية</li>
<li>اذكر التكرارات مع النسب المئوية، واجعل المقام واضحًا</li>
<li>اجعل المقارنة بين الأعمدة: ضع القيم التي ينبغي أن تُقارَن جنبًا إلى جنب</li>
<li>استخدم العدد نفسه من المنازل العشرية داخل الصف</li>
<li>اذكر القيم المفقودة بدلًا من ترك الخلية فارغة</li>
<li>اشرح الاختصارات والرموز في ملاحظة</li>
</ul>
<h2>نسب مئوية لا يساوي مجموعها 100</h2>
<p>تعطي ثلاث مجموعات متساوية <span dir="ltr" style="white-space:nowrap">33.3% + 33.3% + 33.3% = 99.9%</span>. أضف الملاحظة: «قد لا يساوي مجموع النسب المئوية 100% بسبب التقريب». ولا تغيّر قيمة لتحصل على المجموع المطلوب.</p>
<p>وإذا كان بإمكان الأشخاص اختيار عدة إجابات، فقد يتجاوز المجموع 100% بكثير. اذكر ذلك في الملاحظة أيضًا.</p>
<h2>لا تختبر الفروق الأساسية في دراسة عشوائية</h2>
<p>تقارن جداول كثيرة بين المجموعات عند البداية بقيم احتمالية. وعندما يكون التوزيع عشوائيًا، ينشأ كل فرق أساسي عن المصادفة، فيسأل الاختبار سؤالًا جوابه معروف مسبقًا. ومع 20 خاصية مستقلة يُتوقع ظهور فرق «دالّ» واحد عند مستوى 5%، حتى لو أُجري كل شيء على وجه صحيح.</p>
<p>احكم على الفرق بحجمه وبقوة ارتباط الخاصية بالنتيجة. واختر متغيرات التعديل قبل التحليل.</p>
<h2>جدول لنتائج الانحدار</h2>
<p>نموذج مفترض لدرجة الامتحان، ببيانات 98 طالبًا:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الجدول 2. الانحدار الخطي لدرجة الامتحان (من 0 إلى 100)</caption>
<thead><tr><th scope="col">المتنبئ</th><th scope="col">الفرق في الدرجة (فترة ثقة 95%)</th><th scope="col"><span dir="ltr" style="white-space:nowrap">p</span></th></tr></thead>
<tbody>
<tr><td>الطريقة الجديدة (المرجع: المعتادة)</td><td>4.8 (من 0.9 إلى 8.7)</td><td>0.016</td></tr>
<tr><td>الدرجة السابقة، لكل 10 نقاط</td><td>3.9 (من 1.8 إلى 6.0)</td><td><span dir="ltr">&lt; 0.001</span></td></tr>
<tr><td>إناث (المرجع: ذكور)</td><td>0.7 (من <span dir="ltr" style="white-space:nowrap">−3.2</span> إلى 4.6)</td><td>0.72</td></tr>
</tbody>
</table>
</div>
<p><small>المتنبئات الثلاثة كلها في النموذج نفسه.</small></p>
<p>يذكر الجدول النتيجة، والفئات المرجعية، ووحدة كل متنبئ، والمتغيرات الموجودة في النموذج. ومن دون الفئة المرجعية لا يمكن تفسير معامل يخص مجموعة.</p>
<p>انظر أيضًا <a href="/ar/descriptive/reporting/reporting-tables-properly/">عرض الجداول على وجه صحيح</a> و<a href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/">مشكلة المقارنات المتعددة</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>استخدم الجدول عندما تكون القيم الدقيقة مهمة</li>
<li>يجعل العنوان والوحدات وحجم العيّنة الجدول مكتفيًا بذاته</li>
<li>اعرض التكرارات مع النسب المئوية</li>
<li>لا تختبر الفروق الأساسية بعد التوزيع العشوائي</li>
<li>اذكر الفئات المرجعية والوحدات في جداول الانحدار</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/reporting/writing-statistical-statements/">→ السابق: كتابة العبارات الإحصائية</a>
<a class="btn" href="/ar/applied-statistics/reporting/presenting-results-in-figures/">التالي: عرض النتائج في الأشكال ←</a>
</div>

</div>

</section>
