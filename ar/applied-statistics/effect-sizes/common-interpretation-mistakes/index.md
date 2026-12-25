---
layout: default
title: "أخطاء التفسير الشائعة"
description: "ثمانية أخطاء متكررة في تفسير القيم الاحتمالية وفترات الثقة وأحجام الأثر، مع مثال محسوب وجملة أفضل لتقريرك في كل حالة."
permalink: /ar/applied-statistics/effect-sizes/common-interpretation-mistakes/
lang: ar
sidebar: false
learning_resource: true
translation_pair: applied-interpretation-mistakes
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 4</span>
      <span class="badge">أحجام الأثر</span>
      <span class="badge">الأخطاء</span>
    </div>

    <h1>أخطاء التفسير الشائعة</h1>
    <p><a href="/applied-statistics/effect-sizes/common-interpretation-mistakes/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">يسهل تجنب معظم أخطاء التفسير بعد أن تراها بالأعداد.</p>
    <p class="lead">يجمع هذا الدرس ثمانية منها، ومع كل خطأ جملة يمكنك استخدامها بدلًا منه.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/applied-statistics/common-mistakes/" hreflang="en" lang="en" dir="ltr">Next Block: Common Mistakes &amp; Pitfalls (English)</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>1. «القيمة الاحتمالية هي احتمال عدم وجود أثر»</h2>
<p>تُحسب القيمة الاحتمالية <em>بافتراض</em> عدم وجود أثر. وهي احتمال الحصول على بيانات متطرفة بقدر البيانات المشاهدة على الأقل، بشرط هذا الافتراض والنموذج. ولا يمكن أن تكون احتمال الافتراض نفسه.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «لو لم يكن هناك فرق لظهرت نتيجة متطرفة بهذا القدر على الأقل في نحو 5% من الدراسات (<span dir="ltr" style="white-space:nowrap">p = 0.048</span>).»</p>
</div>
<h2>2. «النتيجة غير دالّة، إذن لا يوجد أثر»</h2>
<p>وضع Altman وBland (1995) الجواب في عنوان مقالهما: غياب الدليل ليس دليلًا على الغياب. فتجربة فيها 10 أشخاص في كل مجموعة وفترة ثقة 95% من <span dir="ltr" style="white-space:nowrap">−10.8</span> إلى 26.8 تتوافق مع فائدة كبيرة ومع ضرر.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «كانت الدراسة أصغر من أن تبيّن هل يفيد العلاج (الفرق 8 نقاط، فترة الثقة 95% من <span dir="ltr" style="white-space:nowrap">−10.8</span> إلى 26.8).»</p>
</div>
<h2>3. «A دالّ وB غير دالّ، إذن A أفضل»</h2>
<p>تقدّر الدراسة A أثرًا قدره 25 بخطأ معياري 10، وتقدّر الدراسة B أثرًا قدره 10 بخطأ معياري 10. الأثر A دالّ (<span dir="ltr" style="white-space:nowrap">p = 0.012</span>) والأثر B غير دالّ (<span dir="ltr" style="white-space:nowrap">p = 0.32</span>). والفرق بينهما 15 بخطأ معياري 14.1، وهذا يعطي <span dir="ltr" style="white-space:nowrap">p = 0.29</span>.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> اختبر الفرق نفسه. والبيانات هنا لا تبيّن أن A وB مختلفان.</p>
</div>
<p>يستخدم Gelman وStern (2006) هذا المثال.</p>
<h2>4. «القيمة الاحتمالية الأصغر تعني أثرًا أكبر»</h2>
<p>فرق قدره نقطة واحدة مع 5,000 شخص في كل مجموعة يعطي <span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span>. وفرق قدره 8 نقاط مع 10 أشخاص في كل مجموعة يعطي <span dir="ltr" style="white-space:nowrap">p = 0.38</span>. فالقيمة الاحتمالية تجمع بين الأثر والتشتت وحجم العيّنة.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> اذكر الأثر مع فترة ثقته، والقيمة الاحتمالية إلى جانبه.</p>
</div>
<h2>5. «احتمال وقوع الأثر الحقيقي في هذه الفترة 95%»</h2>
<p>في النظرية المعتادة (التكرارية) الأثر الحقيقي ثابت، والفترة هي التي تتغير من عيّنة إلى أخرى. والعدد 95% هو معدل نجاح الطريقة على المدى الطويل. أما العبارة الاحتمالية عن الأثر فتحتاج إلى تحليل بايزي بتوزيع قبلي.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «تتوافق البيانات مع آثار من 0.03 إلى 7.97 نقطة (فترة الثقة 95%).»</p>
</div>
<h2>6. الثقة بمقدار نتيجة دالّة من دراسة صغيرة</h2>
<p>لنفترض أن الأثر الحقيقي <span dir="ltr" style="white-space:nowrap">d = 0.20</span> وأن في كل مجموعة 25 شخصًا. عندئذ لا تتجاوز قوة الاختبار نحو 11%. وفي الدراسات التي تبلغ الدلالة يكون متوسط القيمة المطلقة لـ d المشاهد نحو 0.71، أي أكثر من ثلاثة أمثال القيمة الحقيقية. بل إن إشارة الأثر خاطئة في نحو 4% منها.</p>
<p>لذلك فإن اختيار النتائج الدالّة من الدراسات الصغيرة يعطي آثارًا تنكمش عند تكرار الدراسة.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «التقدير غير دقيق وأكبر من الحقيقة على الأرجح. وتلزم دراسة أكبر.»</p>
</div>
<h2>7. «<span dir="ltr" style="white-space:nowrap">d = 0.2</span> أثر صغير، إذن لا يهم»</h2>
<p>لا تقول التسميات صغير ومتوسط وكبير شيئًا عن التكاليف والفوائد. فقد يكون الأثر الصغير الرخيص الذي يصل إلى أشخاص كثيرين أهم من أثر كبير مكلف.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> قارن الأثر بأصغر أثر ذي أهمية اختير مسبقًا.</p>
</div>
<h2>8. «المجموعتان مختلفتان، إذن البرنامج هو سبب الفرق»</h2>
<p>يصف حجم الأثر فرقًا. والتصميم وحده يمكن أن يبرر ادعاءً سببيًا. فمن دون توزيع عشوائي ربما كانت المجموعتان مختلفتين قبل بدء البرنامج. والقيمة الاحتمالية الصغيرة لا تزيل الإرباك.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «كانت الدرجات أعلى بمقدار 4 نقاط في مجموعة البرنامج. وقد اختار المشاركون البرنامج بأنفسهم، ولذلك توجد تفسيرات أخرى ممكنة.»</p>
</div>
<h2>قائمة تحقق لتقريرك</h2>
<ul class="bullets">
<li>الأثر بالوحدات الأصلية مع ذكر الاتجاه</li>
<li>فترة الثقة</li>
<li>القيمة الاحتمالية الدقيقة، إذا خُطط لاختبار</li>
<li>مقارنة مع أصغر أثر ذي أهمية</li>
<li>حجم العيّنة وعدد المقارنات التي أُجريت</li>
<li>كلمات سببية فقط إذا كان التصميم يدعمها</li>
</ul>
<p>المراجع:</p>
<ul class="bullets">
<li><span dir="ltr">Altman, D. G., &amp; Bland, J. M. (1995). Absence of evidence is not evidence of absence. <em>BMJ</em>, 311(7003), 485.</span></li>
<li><span dir="ltr">Gelman, A., &amp; Stern, H. (2006). The difference between “significant” and “not significant” is not itself statistically significant. <em>The American Statistician</em>, 60(4), 328–331.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/inference/interpretation-reporting/p-values-what-they-mean/">القيم الاحتمالية وما تعنيه</a> و<a href="/ar/inference/interpretation-reporting/multiple-testing-and-false-positives/">الاختبارات المتعددة والنتائج الإيجابية الكاذبة</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>القيمة الاحتمالية ليست احتمال عدم وجود أثر</li>
<li>النتيجة غير الدالّة ليست دليلًا على عدم وجود أثر</li>
<li>قارن نتيجتين باختبار الفرق بينهما</li>
<li>الآثار الدالّة من الدراسات الصغيرة مبالغ فيها في العادة</li>
<li>حجم الأثر لا يبيّن سببه</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">→ السابق: فترات الثقة في التفسير</a>
      <a class="btn" href="/applied-statistics/common-mistakes/" hreflang="en" lang="en" dir="ltr">Next Block: Common Mistakes &amp; Pitfalls (English)</a>
</div>

</div>

</section>
