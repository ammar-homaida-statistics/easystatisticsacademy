---
layout: default
title: "عرض النتائج في الأشكال"
description: "اختر الشكل من رسالته، واعرض البيانات في العيّنات الصغيرة، وحدّد معنى أشرطة الخطأ، واقرأ فترات الثقة المتداخلة قراءة صحيحة، مع مراعاة سهولة الوصول."
permalink: /ar/applied-statistics/reporting/presenting-results-in-figures/
lang: ar
sidebar: false
learning_resource: true
translation_pair: presenting-results-in-figures
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 6</span>
      <span class="badge">إعداد التقارير</span>
      <span class="badge">الأشكال</span>
    </div>

    <h1>عرض النتائج في الأشكال</h1>
    <p><a href="/applied-statistics/reporting/presenting-results-in-figures/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">ينبغي للشكل أن يعرض رسالة واحدة بسرعة وأمانة.</p>
    <p class="lead">يتناول هذا الدرس اختيار الشكل، وأشرطة الخطأ، والفترات المتداخلة، والتعليقات على الأشكال.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/reporting/presenting-results-in-tables/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/">التالي: عرض أحجام الأثر وفترات الثقة ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>ابدأ من الرسالة</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الرسالة</th><th scope="col">الشكل المناسب</th></tr></thead>
<tbody>
<tr><td>كيف تتوزع القيم</td><td>مدرّج تكراري، أو مخطط صندوقي، أو مخطط نقطي</td></tr>
<tr><td>الفرق بين المجموعات</td><td>نقاط مع المتوسطات والفترات</td></tr>
<tr><td>العلاقة بين قياسين</td><td>مخطط الانتشار</td></tr>
<tr><td>التغير عبر الزمن</td><td>المخطط الخطي</td></tr>
<tr><td>التكرارات أو النسب</td><td>مخطط أعمدة يبدأ من 0</td></tr>
</tbody>
</table>
</div>
<p>يقارن الناس المواقع على مقياس مشترك بدقة أكبر من مقارنة الزوايا أو المساحات <span dir="ltr">(Cleveland &amp; McGill, 1984)</span>. ولهذا تكون مقارنة النقاط والأعمدة أسهل عادة من مقارنة قطاعات الدائرة.</p>
<h2>اعرض البيانات عندما تكون العيّنة صغيرة</h2>
<p>لثلاث مجموعات، في كل منها ثمانية قياسات، المتوسط نفسه والانحراف المعياري نفسه:</p>
<figure style="margin:0;max-width:520px">
<svg dir="ltr" viewBox="0 0 360 220" role="img" aria-label="ثماني قيم في كل مجموعة من ثلاث مجموعات. تنتشر قيم المجموعة A بانتظام، وتتجمع قيم المجموعة B في تجمعين، وفي المجموعة C سبع قيم منخفضة وقيمة مرتفعة واحدة هي 74. متوسط كل مجموعة 50." style="width:100%;height:auto"><line x1="34" x2="350" y1="190.0" y2="190.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="194.0" text-anchor="end" font-size="12" fill="currentColor">30</text><line x1="34" x2="350" y1="156.0" y2="156.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="160.0" text-anchor="end" font-size="12" fill="currentColor">40</text><line x1="34" x2="350" y1="122.0" y2="122.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="126.0" text-anchor="end" font-size="12" fill="currentColor">50</text><line x1="34" x2="350" y1="88.0" y2="88.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="92.0" text-anchor="end" font-size="12" fill="currentColor">60</text><line x1="34" x2="350" y1="54.0" y2="54.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="58.0" text-anchor="end" font-size="12" fill="currentColor">70</text><line x1="34" x2="350" y1="20.0" y2="20.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="24.0" text-anchor="end" font-size="12" fill="currentColor">80</text><line x1="64" x2="116" y1="122.0" y2="122.0" stroke="#b45309" stroke-width="2.5"/><circle cx="90" cy="169.6" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="152.6" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="149.2" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="132.2" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="111.8" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="94.8" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="91.4" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="74.4" r="4.5" fill="#1d4ed8"/><text x="90" y="212" text-anchor="middle" font-size="13" fill="currentColor">المجموعة A</text><line x1="164" x2="216" y1="122.0" y2="122.0" stroke="#b45309" stroke-width="2.5"/><circle cx="190" cy="162.8" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="159.4" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="145.8" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="142.4" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="101.6" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="98.2" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="84.6" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="81.2" r="4.5" fill="#1d4ed8"/><text x="190" y="212" text-anchor="middle" font-size="13" fill="currentColor">المجموعة B</text><line x1="264" x2="316" y1="122.0" y2="122.0" stroke="#b45309" stroke-width="2.5"/><circle cx="290" cy="149.2" r="4.5" fill="#1d4ed8"/><circle cx="290" cy="142.4" r="4.5" fill="#1d4ed8"/><circle cx="284" cy="132.2" r="4.5" fill="#1d4ed8"/><circle cx="296" cy="132.2" r="4.5" fill="#1d4ed8"/><circle cx="290" cy="128.8" r="4.5" fill="#1d4ed8"/><circle cx="284" cy="125.4" r="4.5" fill="#1d4ed8"/><circle cx="296" cy="125.4" r="4.5" fill="#1d4ed8"/><circle cx="290" cy="40.4" r="4.5" fill="#1d4ed8"/><text x="290" y="212" text-anchor="middle" font-size="13" fill="currentColor">المجموعة C</text></svg>
<figcaption>كل نقطة قياس واحد (<span dir="ltr" style="white-space:nowrap">n = 8</span> لكل مجموعة). الخط: المتوسط. متوسط كل مجموعة من المجموعات الثلاث 50.0 وانحرافها المعياري 10.0.</figcaption>
</figure>
<p>لو رسمنا مخطط أعمدة مع أشرطة خطأ لحصلنا على ثلاثة أعمدة متطابقة. أما النقاط فتُظهر انتشارًا منتظمًا في A، وتجمعين في B، وقيمة غير معتادة في C.</p>
<p>وجدت مراجعة لمجلات علم وظائف الأعضاء أن معظم الأبحاث استخدمت الأعمدة أو الخطوط لعرض بيانات متصلة، وأن مثل هذه الأشكال قد تخفي توزيعات شديدة الاختلاف <span dir="ltr" style="white-space:nowrap">(Weissgerber et al., 2015)</span>.</p>
<h2>حدّد ما الذي تمثله أشرطة الخطأ</h2>
<p>لطريقة التدريس الجديدة، حيث الانحراف المعياري 9.8 و<span dir="ltr" style="white-space:nowrap">n = 50</span>، تختلف أطوال ثلاثة أشرطة خطأ شائعة اختلافًا كبيرًا:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">شريط الخطأ</th><th scope="col">نصف الطول</th><th scope="col">ما الذي يصفه</th></tr></thead>
<tbody>
<tr><td>الانحراف المعياري</td><td>9.8</td><td>مقدار اختلاف الطلاب فيما بينهم</td></tr>
<tr><td>الخطأ المعياري</td><td>1.4</td><td>دقة المتوسط</td></tr>
<tr><td>فترة ثقة 95%</td><td>2.8</td><td>مدى القيم المعقولة للمتوسط</td></tr>
</tbody>
</table>
</div>
<p>لا يمكن تفسير شكل يخلو من هذه المعلومة. اكتب في التعليق: «أشرطة الخطأ: فترات ثقة 95%» <span dir="ltr">(Cumming, Fidler &amp; Vaux, 2007)</span>.</p>
<h2>الفترات المتداخلة قد تضلل</h2>
<p>متوسطان مستقلان هما 10 و13، والخطأ المعياري لكل منهما 1. فترتا الثقة 95% هما من 8.0 إلى 12.0 ومن 11.0 إلى 15.0. وهما متداخلتان، فيستنتج قرّاء كثيرون أنه لا يوجد فرق دالّ.</p>
<p>الخطأ المعياري للفرق هو <span dir="ltr" style="white-space:nowrap">√(1 + 1) = 1.41</span>. إذن <span dir="ltr" style="white-space:nowrap">z = 3/1.41 = 2.12</span> و<span dir="ltr" style="white-space:nowrap">p = 0.034</span>.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> إذا كان الفرق هو الرسالة، فارسم الفرق مع فترته الخاصة: 3.0 (فترة ثقة 95%: من 0.2 إلى 5.8).</p>
</div>
<p>أما القراءة المعاكسة فآمنة: إذا لم تتداخل فترتان من هذا النوع بمستوى 95%، فالفرق دالّ عند مستوى 5%. وفي البيانات المزدوجة تتجاهل الفترتان الازدواج، فارسم الفروق داخل الأزواج.</p>
<h2>المحاور</h2>
<ul class="bullets">
<li>تُظهر الأعمدة القيم بأطوالها، ولذلك يجب أن يبدأ محورها من 0</li>
<li>يمكن أن يبدأ محور النقاط والخطوط من قيمة أخرى، لكن يجب وسمه بوضوح</li>
<li>استخدم المقياس نفسه في اللوحات التي سيقارن القارئ بينها</li>
<li>سمِّ المتغير ووحدته على كل محور</li>
<li>اذكر ذلك عندما يكون المحور لوغاريتميًا</li>
</ul>
<h2>شكل يستطيع الجميع قراءته</h2>
<ul class="bullets">
<li>لا تجعل اللون الفرق الوحيد: أضف أشكالًا أو أنماط خطوط أو تسميات مباشرة</li>
<li>تحقق من التباين اللوني ومن حجم النص بالحجم النهائي</li>
<li>أضف نصًا بديلًا يذكر رسالة الشكل</li>
<li>تجنب التأثيرات ثلاثية الأبعاد (<span dir="ltr" style="white-space:nowrap">3-D</span>) لأنها تشوّه الأطوال</li>
</ul>
<h2>تعليق كامل</h2>
<div class="example-box">
<p>«الشكل 1. درجات الامتحان حسب طريقة التدريس. النقاط: الطلاب كلٌّ على حدة (<span dir="ltr" style="white-space:nowrap">n = 50</span> و<span dir="ltr" style="white-space:nowrap">n = 48</span>). الخطوط: المتوسطات. أشرطة الخطأ: فترات ثقة 95%.»</p>
</div>
<p>المراجع:</p>
<ul class="bullets">
<li><span dir="ltr">Cleveland, W. S., &amp; McGill, R. (1984). Graphical perception: theory, experimentation, and application to the development of graphical methods. <em>Journal of the American Statistical Association</em>, 79(387), 531–554.</span></li>
<li><span dir="ltr">Cumming, G., Fidler, F., &amp; Vaux, D. L. (2007). Error bars in experimental biology. <em>The Journal of Cell Biology</em>, 177(1), 7–11.</span></li>
<li><span dir="ltr">Weissgerber, T. L., Milic, N. M., Winham, S. J., &amp; Garovic, V. D. (2015). Beyond bar and line graphs: time for a new data presentation paradigm. <em>PLOS Biology</em>, 13(4), e1002128.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/descriptive/reporting/reporting-graphs-properly/">عرض الرسوم البيانية على وجه صحيح</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>اختر الشكل من رسالته</li>
<li>اعرض القيم الفردية في العيّنات الصغيرة</li>
<li>اذكر دائمًا ما الذي تمثله أشرطة الخطأ</li>
<li>تداخل فترتي ثقة 95% لا يعني «لا يوجد فرق دالّ»</li>
<li>يجب ألا يكون اللون الوسيلة الوحيدة للتمييز بين المجموعات</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/reporting/presenting-results-in-tables/">→ السابق: عرض النتائج في الجداول</a>
<a class="btn" href="/ar/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/">التالي: عرض أحجام الأثر وفترات الثقة ←</a>
</div>

</div>

</section>
