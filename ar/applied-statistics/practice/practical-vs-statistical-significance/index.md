---
layout: default
title: "الأهمية العملية والدلالة الإحصائية في القرارات"
description: "لماذا لا تعني القيمة الاحتمالية الصغيرة أثرًا مفيدًا: حجم العيّنة، وأصغر فرق مهم، والخطر المطلق والنسبي، والتداخل بين المجموعات."
permalink: /ar/applied-statistics/practice/practical-vs-statistical-significance/
lang: ar
sidebar: false
learning_resource: true
translation_pair: practice-practical-significance
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 7</span>
      <span class="badge">الممارسة</span>
      <span class="badge">التأثير</span>
    </div>

    <h1>الأهمية العملية والدلالة الإحصائية في القرارات</h1>
    <p><a href="/applied-statistics/practice/practical-vs-statistical-significance/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تسأل الدلالة الإحصائية: هل يمكن أن يكون الأثر صفرًا؟ وتسأل الأهمية العملية: هل الأثر كبير بما يكفي ليكون مهمًا؟</p>
    <p class="lead">وقد يختلف الجوابان في الاتجاهين.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/practice/from-results-to-decisions/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/practice/decisions-under-uncertainty/">التالي: القرارات في ظل عدم اليقين ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>الأثر نفسه بثلاثة أحجام للعيّنة</h2>
<p>تختلف مجموعتان بمقدار 1 نقطة في امتحان انحرافه المعياري 10. ولا يتغير إلا عدد الأشخاص:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="أثر واحد بثلاثة أحجام للعيّنة">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">في كل مجموعة</th><th scope="col">الفترة 95%</th><th scope="col">القيمة الاحتمالية</th></tr></thead>
<tbody>
<tr><td>100</td><td>من <span dir="ltr" style="white-space:nowrap">−1.8</span> إلى 3.8</td><td>0.48</td></tr>
<tr><td>1,000</td><td>من 0.1 إلى 1.9</td><td>0.025</td></tr>
<tr><td>10,000</td><td>من 0.7 إلى 1.3</td><td><span dir="ltr" style="white-space:nowrap">&lt; 0.001</span></td></tr>
</tbody>
</table>
</div>
<p>الأثر 1 نقطة في كل صف. وتقيس القيمة الاحتمالية مدى وضوح البيانات في إظهار أنه ليس صفرًا. ومع بيانات كافية يصبح أي فرق تقريبًا دالًّا.</p>
<p>وتؤكد الجمعية الإحصائية الأمريكية الفكرة نفسها: لا تقيس القيمة الاحتمالية حجم الأثر ولا أهمية النتيجة <span dir="ltr">(Wasserstein &amp; Lazar, 2016)</span>.</p>
<h2>أربع نتائج ممكنة</h2>
<p>لنفترض أن الفروق التي تقل عن 3 نقاط لا تهم:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الدلالة الإحصائية والأهمية العملية معًا">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">الفترة أعلى من 3 أو قريبة منها</th><th scope="col">الفترة أدنى من 3 بوضوح</th></tr></thead>
<tbody>
<tr><td><strong>دالّة</strong></td><td>أثر قد يكون مهمًا</td><td>أثر حقيقي لكنه صغير</td></tr>
<tr><td><strong>غير دالّة</strong></td><td>السؤال مفتوح: لا تستطيع الدراسة الحسم</td><td>لا يوجد أثر مهم، إذا كانت الفترة أيضًا فوق <span dir="ltr" style="white-space:nowrap">−3</span></td></tr>
</tbody>
</table>
</div>
<p>مع 100 شخص في كل مجموعة تحتوي الفترة من <span dir="ltr" style="white-space:nowrap">−1.8</span> إلى 3.8 على 0 وعلى قيم أكبر من 3 أيضًا. فالدراسة لا تُظهر أثرًا، ولا تستبعد أثرًا مهمًا. ومع 10,000 في كل مجموعة يكون الفرق موجودًا بوضوح، وأصغر من أن يهم بوضوح.</p>
<p>افحص طرفي الفترة معًا. فالفترة من <span dir="ltr" style="white-space:nowrap">−8</span> إلى 2 تقع تحت 3، لكنها ما زالت تسمح بضرر مهم.</p>
<p>وإذا بقي السؤال مفتوحًا، فخطِّط لدراسة جديدة أكبر. أما إضافة أشخاص إلى الدراسة نفسها ثم إعادة الاختبار كأن شيئًا لم يحدث، فترفع معدل النتائج الإيجابية الكاذبة. انظر <a href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">سوء تفسير القيم الاحتمالية</a>.</p>
<h2>قد تُخفي الآثار النسبية المقدار الفعلي</h2>
<p>يخفّض برنامجان خطر حدث غير مرغوب فيه:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الانخفاض النسبي والمطلق في الخطر">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">البرنامج أ</th><th scope="col">البرنامج ب</th></tr></thead>
<tbody>
<tr><td>الخطر من دونه</td><td>20%</td><td>0.2%</td></tr>
<tr><td>الخطر معه</td><td>15%</td><td>0.1%</td></tr>
<tr><td>الانخفاض النسبي</td><td>25%</td><td>50%</td></tr>
<tr><td>الانخفاض المطلق</td><td>5 نقاط مئوية</td><td>0.1 نقطة مئوية</td></tr>
<tr><td>عدد الأشخاص اللازم لتجنب حدث واحد</td><td>20</td><td>1,000</td></tr>
</tbody>
</table>
</div>
<p>يبدو البرنامج ب أفضل بمرتين. لكنه يحتاج إلى الوصول إلى عدد من الأشخاص يعادل 50 مرة العدد الذي يحتاج إليه البرنامج أ لتجنب حدث واحد. لذلك اذكر العددين معًا، واذكر دائمًا الخطر الابتدائي.</p>
<h2>متى يكون الأثر الصغير مهمًا؟</h2>
<p>الصغير ليس بالضرورة غير مهم. فقد يكون الأثر الصغير مهمًا إذا:</p>
<ul class="bullets">
<li>وصل إلى عدد كبير جدًا من الناس</li>
<li>تراكم مع الزمن</li>
<li>لم يكلف شيئًا تقريبًا</li>
<li>كانت النتيجة خطيرة</li>
</ul>
<div class="example-box">
<p>يزور موقعًا إلكترونيًا 10 ملايين زائر في السنة. وترفع صفحة جديدة نسبة المشترين من 2.0% إلى 2.1%.</p>
<p>هذا يعادل 0.1 نقطة مئوية، أي 10,000 عملية بيع إضافية.</p>
</div>
<h2>المتوسطات ليست أشخاصًا</h2>
<p>لا يبيّن فرق المتوسطين هل يستفيد الجميع، ولا يبيّن ذلك تداخل المجموعتين. لنأخذ توزيعين طبيعيين لهما التشتت نفسه، ونختر عشوائيًا شخصًا واحدًا من كل مجموعة. كم مرة تكون درجة الشخص المختار من المجموعة الأفضل هي الأعلى؟</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="احتمال أن تكون درجة شخص عشوائي من المجموعة الأفضل هي الأعلى">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الفرق المعياري d</th><th scope="col">الأعلى من المجموعة الأفضل</th></tr></thead>
<tbody>
<tr><td>0.1</td><td>53%</td></tr>
<tr><td>0.5</td><td>64%</td></tr>
<tr><td>0.8</td><td>71%</td></tr>
</tbody>
</table>
</div>
<p>من دون أي أثر تكون النسبة 50%. وتقابل القيمة 64% الفرق <span dir="ltr" style="white-space:nowrap">d = 0.5</span>، وهو المقدار الذي وُجد في دراسة التدريس. فالمجموعتان متداخلتان إلى حد كبير.</p>
<p>وليست 64% نسبة الأشخاص المستفيدين. فلو استفاد كل شخص بنصف انحراف معياري تمامًا، لكانت النسبة هي نفسها. والمجموعتان المنفصلتان تُظهران الأثر المتوسط، ولا تُظهران من يستفيد ومن يتضرر.</p>
<h2>كيف تحكم على الأهمية العملية؟</h2>
<ul class="bullets">
<li>حدّد أصغر فرق مهم قبل التحليل، واذكر مصدره</li>
<li>اذكر الأثر بوحدته الأصلية</li>
<li>اذكر الفترة وقارنها بذلك الفرق</li>
<li>في حالة المخاطر اذكر الأعداد المطلقة</li>
<li>اسأل المتأثرين أي التغييرات يلاحظونها</li>
</ul>
<div class="example-box">
<p>«رفعت الدورة متوسط الدرجات بمقدار 1.0 نقطة (فترة الثقة 95% من 0.7 إلى 1.3). وكنا قد حددنا 3 نقاط كأصغر مكسب مفيد، فالأثر حقيقي لكنه أصغر مما يخدم غرضنا.»</p>
</div>
<p>المرجع:</p>
<ul class="bullets">
<li><span dir="ltr">Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA’s statement on p-values: context, process, and purpose. <em>The American Statistician</em>, 70(2), 129–133.</span></li>
</ul>
<p>تجد النظرية في درس <a href="/ar/inference/interpretation-reporting/statistical-vs-practical-significance/">الدلالة الإحصائية مقابل الأهمية العملية</a> في قسم الاستدلال.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تمزج القيمة الاحتمالية بين حجم الأثر وحجم العيّنة</li>
<li>حدّد أصغر فرق مهم قبل التحليل</li>
<li>قد تترك نتيجة غير دالّة احتمال وجود أثر مهم مفتوحًا</li>
<li>اذكر التغيرات المطلقة في الخطر إلى جانب التغيرات النسبية</li>
<li>تكون الآثار الصغيرة مهمة عندما تصل إلى كثير من الناس أو تكلف القليل</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/practice/from-results-to-decisions/">→ السابق: من النتائج إلى القرارات</a>
      <a class="btn" href="/ar/applied-statistics/practice/decisions-under-uncertainty/">التالي: القرارات في ظل عدم اليقين ←</a>
</div>

</div>

</section>
