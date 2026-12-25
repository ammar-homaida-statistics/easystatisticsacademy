---
layout: default
title: "اتجاه الأثر وقوته"
description: "كيف تقرأ إشارة الأثر ومقداره: ترتيب المجموعتين، والنسب حول 1، والارتباط والميل، ونسبة الأرجحية مقابل نسبة الخطر، والتسميات الشائعة."
permalink: /ar/applied-statistics/effect-sizes/direction-and-strength/
lang: ar
sidebar: false
learning_resource: true
math: true
translation_pair: applied-direction-and-strength
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 4</span>
      <span class="badge">أحجام الأثر</span>
      <span class="badge">العلاقات</span>
    </div>

    <h1>اتجاه الأثر وقوته</h1>
    <p><a href="/applied-statistics/effect-sizes/direction-and-strength/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">قد ينظر قارئان إلى العدد نفسه ويرويان قصتين متعاكستين. وكثيرًا ما يكون السبب الإشارة أو المجموعة المرجعية أو المقياس.</p>
    <p class="lead">يبيّن هذا الدرس كيف تقرأ الاتجاه والقوة من دون أخطاء.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/effect-sizes/statistical-vs-practical-significance/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">التالي: فترات الثقة في التفسير ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>الاتجاه يعتمد على الترتيب</h2>
<p>تتغير إشارة الفرق عند تبديل المجموعتين. فطرح متوسط المجموعة بلا دروس من متوسط مجموعة الدروس المساندة يعطي <span dir="ltr" style="white-space:nowrap">+4</span> نقاط. والطرح بالعكس يعطي <span dir="ltr" style="white-space:nowrap">−4</span> نقاط.</p>
<div class="concept-box">
<strong>قاعدة:</strong>
<p>اذكر دائمًا أي مجموعة تُقارن بأي مجموعة، وما معنى القيمة المرتفعة. فالعبارة «<span dir="ltr" style="white-space:nowrap">d = −0.40</span>» وحدها لا يمكن تفسيرها.</p>
</div>
<p>في بعض المقاييس تكون القيمة الأقل أفضل، مثل الألم أو مدة الانتظار. وهناك قد يكون الفرق السالب خبرًا جيدًا.</p>
<h2>النسب تدور حول 1 لا حول 0</h2>
<p>في نسبة الخطر ونسبة الأرجحية تعني القيمة 1 عدم وجود فرق. وتصبح النسبة 1.5 عند تبديل المجموعتين <span dir="ltr" style="white-space:nowrap">1/1.5 = 0.67</span>. والقيمتان تصفان القوة نفسها.</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="قراءة النسب">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>اتجاه النسبة</caption>
      <thead><tr><th scope="col">نسبة الخطر</th><th scope="col">المعنى</th></tr></thead>
      <tbody>
      <tr><th scope="row">1.50</th><td>الخطر أعلى بنسبة 50%</td></tr>
      <tr><th scope="row">1.00</th><td>الخطر نفسه</td></tr>
      <tr><th scope="row">0.67</th><td>الخطر أقل بنسبة 33%</td></tr>
      </tbody>
    </table>
  </div>
<p>تختلف النسبتان المئويتان 50% و33% لأنهما تنطلقان من أساسين مختلفين.</p>
<h2>قوة العلاقة الخطية</h2>
<p>تعطي إشارة الارتباط الاتجاه، وتعطي قيمته المطلقة قوة العلاقة <em>الخطية</em>. فالارتباط <span dir="ltr" style="white-space:nowrap">−0.7</span> أقوى من الارتباط 0.4.</p>
<ul class="bullets">
<li><strong>r ليس نسبة مئوية.</strong> فمع <span dir="ltr" style="white-space:nowrap">r = 0.3</span> يفسر الخط المستقيم <span dir="ltr" style="white-space:nowrap">r² = 9%</span> من التباين.</li>
<li><strong><span dir="ltr" style="white-space:nowrap">r = 0</span> لا يعني عدم وجود علاقة.</strong> فمع <span dir="ltr" style="white-space:nowrap">x = −2, −1, 0, 1, 2</span> و<span dir="ltr" style="white-space:nowrap">y = x²</span> يكون الارتباط 0 تمامًا، مع أن x تحدد y بالكامل.</li>
<li><strong>r غير مؤكد في العيّنات الصغيرة.</strong> فمع <span dir="ltr" style="white-space:nowrap">r = 0.30</span> و<span dir="ltr" style="white-space:nowrap">n = 50</span> تمتد فترة الثقة 95% من 0.02 إلى 0.53.</li>
</ul>
<p>لذلك انظر إلى مخطط الانتشار قبل أن تصف القوة.</p>
<h2>القوي ليس هو شديد الانحدار</h2>
<p>يجيب الميل والارتباط عن سؤالين مختلفين. ويربط بينهما في الانحدار البسيط:</p>
<div class="esa-math-ltr">
\[
b_1 = r\,\frac{s_y}{s_x}
\]
</div>
<p>مع <span dir="ltr" style="white-space:nowrap">r = 0.8</span> و<span dir="ltr" style="white-space:nowrap">s<sub>x</sub> = 1</span> يكون الميل 0.8 إذا كان <span dir="ltr" style="white-space:nowrap">s<sub>y</sub> = 1</span>، ويكون 8 إذا كان <span dir="ltr" style="white-space:nowrap">s<sub>y</sub> = 10</span>. والنقاط قريبة من الخط بالقدر نفسه في الحالتين. يبيّن الميل مقدار تغير y، ويبيّن r مدى التزام النقاط بالخط.</p>
<h2>نسبة الأرجحية ونسبة الخطر</h2>
<p>تشير النسبتان دائمًا إلى الاتجاه نفسه، لكن نسبة الأرجحية أبعد عن 1. وتتسع الفجوة كلما كانت النتيجة أكثر شيوعًا:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="نسبة الخطر ونسبة الأرجحية لنتيجة نادرة ونتيجة شائعة">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>نسبة الخطر نفسها ونسب أرجحية مختلفة</caption>
      <thead><tr><th scope="col">الخطران المقارَنان</th><th scope="col">نسبة الخطر</th><th scope="col">نسبة الأرجحية</th></tr></thead>
      <tbody>
      <tr><th scope="row">1.5% مقابل 1%</th><td>1.50</td><td>1.51</td></tr>
      <tr><th scope="row">15% مقابل 10%</th><td>1.50</td><td>1.59</td></tr>
      <tr><th scope="row">60% مقابل 40%</th><td>1.50</td><td>2.25</td></tr>
      </tbody>
    </table>
  </div>
<p>عبارة «الأرجحية تعادل 2.25 مرة الأرجحية الأخرى» صحيحة في الصف الأخير. وعبارة «الخطر يعادل 2.25 مرة الخطر الآخر» خاطئة. ويعطي الانحدار اللوجستي نسب أرجحية، ولذلك يتكرر هذا الخطأ كثيرًا. ويناقشه Zhang وYu (1998) في دراسات الأتراب.</p>
<h2>كلمات لوصف القوة</h2>
<p>ليس للكلمات ضعيف ومتوسط وقوي حدود ثابتة. فقد اقترح كوهين (1988) القيم <span dir="ltr" style="white-space:nowrap">r = 0.1</span> و0.3 و0.5 للأثر الصغير والمتوسط والكبير. وقد يكون الارتباط 0.3 لافتًا في التنبؤ بالسلوك البشري، وضعيفًا جدًا عند مقارنة جهازي قياس.</p>
<ul class="bullets">
<li>اذكر العدد أولًا ثم الكلمة.</li>
<li>قارن بالقيم المعتادة في المجال نفسه.</li>
<li>لا تصف الأثر بأنه قوي لمجرد أن قيمته الاحتمالية صغيرة.</li>
</ul>
<h2>قد تتغير الإشارة بعد التعديل</h2>
<p>قد يتغير اتجاه الأثر عندما يؤخذ متغير آخر في الحسبان. ففي درس <a href="/ar/descriptive/reporting/comparing-groups-responsibly/">مقارنة المجموعات بمسؤولية</a> يكون معدل المرض الكلي في إحدى المنطقتين أعلى، مع أن معدلها أقل في كل فئة عمرية. اذكر هل الأثر خام أم معدَّل، ولأي متغيرات عُدِّل.</p>
<p>المرجع: <span dir="ltr">Zhang, J., &amp; Yu, K. F. (1998). What’s the relative risk? A method of correcting the odds ratio in cohort studies of common outcomes. <em>JAMA</em>, 280(19), 1690–1691.</span></p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>اذكر ترتيب المقارنة قبل تفسير الإشارة</li>
<li>تُقرأ النسب حول 1، وتبديل المجموعتين يعطي المقلوب</li>
<li>يقيس الارتباط القوة الخطية، ويقيس الميل مقدار التغير</li>
<li>نسبة الأرجحية أبعد عن 1 من نسبة الخطر، ولا سيما مع النتائج الشائعة</li>
<li>تسميات مثل ضعيف وقوي تحتاج إلى سياق</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/statistical-vs-practical-significance/">→ السابق: الدلالة الإحصائية مقابل الأهمية العملية</a>
      <a class="btn" href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">التالي: فترات الثقة في التفسير ←</a>
</div>

</div>

</section>
