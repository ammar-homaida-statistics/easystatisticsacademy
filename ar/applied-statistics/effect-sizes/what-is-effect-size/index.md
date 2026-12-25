---
layout: default
title: "ما حجم الأثر؟"
description: "ما الذي يقيسه حجم الأثر: القيم الخام والمعيارية، وd لكوهين وg لهيدجز، وفرق الخطر ونسبة الخطر ونسبة الأرجحية والعدد اللازم للعلاج، بأمثلة محسوبة."
permalink: /ar/applied-statistics/effect-sizes/what-is-effect-size/
lang: ar
sidebar: false
learning_resource: true
math: true
translation_pair: applied-what-is-effect-size
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 4</span>
      <span class="badge">أحجام الأثر</span>
      <span class="badge">المقدار</span>
    </div>

    <h1>ما حجم الأثر؟</h1>
    <p><a href="/applied-statistics/effect-sizes/what-is-effect-size/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تخبرك القيمة الاحتمالية بمدى غرابة البيانات لو لم يكن هناك أثر. وهي لا تخبرك بمقدار الأثر.</p>
    <p class="lead">حجم الأثر يجيب عن هذا السؤال الثاني.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/effect-sizes/">→ صفحة الوحدة</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/statistical-vs-practical-significance/">التالي: الدلالة الإحصائية مقابل الأهمية العملية ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>السؤال عن المقدار، لا عن الوجود</h2>
<p><strong>حجم الأثر</strong> عدد يصف مقدار فرق أو علاقة. والقيمة في عيّنتك تقدير للقيمة في المجتمع، ولذلك ينبغي أن يرافقها دائمًا مقياس لعدم اليقين.</p>
<div class="concept-box">
<strong>الفكرة الرئيسة:</strong>
<p>يسأل الاختبار هل تتوافق البيانات مع عدم وجود أثر. ويبيّن حجم الأثر كم يبدو مقدار هذا الأثر.</p>
</div>
<h2>أحجام الأثر الخام</h2>
<p>يحتفظ حجم الأثر <strong>الخام</strong> بالوحدات الأصلية. وهو في العادة الأسهل فهمًا.</p>
<div class="example-box">
<p>بلغ متوسط الطلاب الذين تلقوا دروسًا مساندة 74 نقطة، ومتوسط الطلاب الذين لم يتلقوها 70 نقطة. في كل مجموعة 50 طالبًا، والانحراف المعياري 10 نقاط في المجموعتين.</p>
<p>الأثر الخام: <span dir="ltr" style="white-space:nowrap">74 − 70</span> = <strong>4 نقاط</strong>.</p>
</div>
<p>إذا كان قراؤك يعرفون وحدة القياس فاذكر الأثر الخام أولًا.</p>
<h2>أحجام الأثر المعيارية</h2>
<p>يقسم حجم الأثر <strong>المعياري</strong> على انحراف معياري، فلا تكون له وحدة. وفي حالة متوسطين يستخدم d لكوهين الانحراف المعياري المشترك:</p>
<div class="esa-math-ltr">
\[
d = \frac{\bar x_1 - \bar x_2}{s_p}
\]
</div>
<p>هنا <span dir="ltr" style="white-space:nowrap">d = 4/10 = 0.40</span>: أي إن المتوسطين يبعد أحدهما عن الآخر 0.40 انحراف معياري. وإذا كان توزيع المجموعتين طبيعيًا بالتشتت نفسه، فإن طالبًا عشوائيًا تلقى الدروس يتفوق على طالب عشوائي لم يتلقها في نحو 61% من الأزواج.</p>
<p>في العيّنات الصغيرة يكون d أكبر قليلًا مما ينبغي في المتوسط. ويصحح g لهيدجز ذلك بالمعامل <span dir="ltr" style="white-space:nowrap">1 − 3/(4 df − 1)</span>. ومع <span dir="ltr" style="white-space:nowrap">df = 98</span> يكون <span dir="ltr" style="white-space:nowrap">g = 0.397</span>.</p>
<h2>حجم الأثر لا يكبر مع العيّنة</h2>
<p>أبقِ المتوسطين والانحراف المعياري كما هما، وغيّر عدد الطلاب في كل مجموعة فقط:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="حجم الأثر وإحصاءة t والقيمة الاحتمالية لحجمي عيّنة">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>الأثر نفسه بأحجام عيّنة مختلفة</caption>
      <thead><tr><th scope="col">العدد في كل مجموعة</th><th scope="col">d</th><th scope="col">t</th><th scope="col">القيمة الاحتمالية</th></tr></thead>
      <tbody>
      <tr><th scope="row">50</th><td>0.40</td><td>2.00</td><td>0.048</td></tr>
      <tr><th scope="row">200</th><td>0.40</td><td>4.00</td><td>0.00008</td></tr>
      </tbody>
    </table>
  </div>
<p>تصغر القيمة الاحتمالية لأن الدليل يقوى. أما الأثر فهو نفسه. فزيادة البيانات تجعل التقدير أدق، لا أكبر.</p>
<h2>القيم المعيارية تعتمد على التشتت</h2>
<p>لنفترض أن الزيادة نفسها، 4 نقاط، قيست في مدرسة مستويات طلابها متقاربة والانحراف المعياري فيها 5. عندئذ <span dir="ltr" style="white-space:nowrap">d = 4/5 = 0.80</span>، أي الضعف، مع أن الزيادة بالنقاط هي نفسها.</p>
<p>لذلك لا تقارن قيم d بين الدراسات إلا عندما تكون المجتمعات والقياسات متشابهة.</p>
<h2>أحجام الأثر لنتائج نعم أو لا</h2>
<p>في تجربة ظهرت مضاعفات لدى 20 من 200 مريض (10%) مع العلاج A، ولدى 30 من 200 (15%) مع العلاج B. مقارنة B مع A:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="أحجام الأثر لنسبتين">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>15% مقارنة مع 10%</caption>
      <thead><tr><th scope="col">حجم الأثر</th><th scope="col">الحساب</th><th scope="col">القيمة</th></tr></thead>
      <tbody>
      <tr><th scope="row">فرق الخطر</th><td><span dir="ltr" style="white-space:nowrap">0.15 − 0.10</span></td><td>5 نقاط مئوية</td></tr>
      <tr><th scope="row">نسبة الخطر</th><td><span dir="ltr" style="white-space:nowrap">0.15 / 0.10</span></td><td>1.50</td></tr>
      <tr><th scope="row">نسبة الأرجحية</th><td><span dir="ltr" style="white-space:nowrap">(0.15/0.85) / (0.10/0.90)</span></td><td>1.59</td></tr>
      <tr><th scope="row">العدد اللازم للعلاج</th><td><span dir="ltr" style="white-space:nowrap">1 / 0.05</span></td><td>20</td></tr>
      </tbody>
    </table>
  </div>
<p>معنى الصف الأخير: علاج 20 مريضًا بالعلاج A بدلًا من B يمنع في المتوسط حدوث مضاعفات لدى مريض واحد.</p>
<p>نسبة الأرجحية ليست نسبة الخطر. ولا تتقارب النسبتان إلا عندما تكون النتيجة نادرة. وتعود الدروس التالية إلى هذه النقطة.</p>
<h2>أحجام الأثر للعلاقات</h2>
<ul class="bullets">
<li><strong>الميل:</strong> الأثر الخام. مثلًا: 2.5 نقطة إضافية لكل ساعة دراسة إضافية.</li>
<li><strong>الارتباط r:</strong> مقياس معياري للعلاقة الخطية، من <span dir="ltr" style="white-space:nowrap">−1</span> إلى 1.</li>
<li><strong><span dir="ltr" style="white-space:nowrap">R²</span>:</strong> حصة التباين في متغير النتيجة التي يفسرها النموذج في العيّنة.</li>
</ul>
<h2>أي حجم أثر تذكر في التقرير؟</h2>
<ul class="bullets">
<li>اذكر الأثر الخام كلما كان لوحدة القياس معنى عند القارئ.</li>
<li>أضف أثرًا معياريًا عندما تختلف المقاييس بين الدراسات، أو من أجل تحليل تلوي لاحق.</li>
<li>في حالة النسب اذكر الخطرين كليهما، لا نسبتهما فقط.</li>
<li>سمِّ الصيغة التي استخدمتها بدقة (d أو g، وأي انحراف معياري).</li>
<li>أضف دائمًا فترة ثقة.</li>
</ul>
<p>المرجع: <span dir="ltr">Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science: a practical primer for t-tests and ANOVAs. <em>Frontiers in Psychology</em>, 4, 863.</span></p>
<p>انظر أيضًا <a href="/ar/inference/interpretation-reporting/interpreting-effect-sizes/">تفسير أحجام الأثر</a>، وفيه مختبر عن حجم الأثر وحجم العيّنة.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يقيس حجم الأثر المقدار، لا قوة الدليل</li>
<li>تحتفظ الآثار الخام بالوحدات، وتقسم الآثار المعيارية على انحراف معياري</li>
<li>لا يكبر حجم الأثر مع العيّنة، أما t فيكبر</li>
<li>يمكن أن يعطي الأثر الخام نفسه قيمًا مختلفة لـ d</li>
<li>في حالة النسب اذكر الخطرين كليهما، ولا تقرأ نسبة الأرجحية كأنها نسبة خطر</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/">→ صفحة الوحدة</a>
      <a class="btn" href="/ar/applied-statistics/effect-sizes/statistical-vs-practical-significance/">التالي: الدلالة الإحصائية مقابل الأهمية العملية ←</a>
</div>

</div>

</section>
