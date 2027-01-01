---
layout: default
title: "الدلالة الإحصائية مقابل الأهمية العملية"
description: "لماذا قد تكون النتيجة الدالّة غير مهمة، وقد يكون الأثر المهم غير دالّ، وكيف تختار أصغر أثر ذي أهمية قبل رؤية البيانات."
permalink: /ar/applied-statistics/effect-sizes/statistical-vs-practical-significance/
lang: ar
sidebar: false
learning_resource: true
translation_pair: applied-statistical-vs-practical
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 4</span>
      <span class="badge">أحجام الأثر</span>
      <span class="badge">القرارات</span>
    </div>

    <h1>الدلالة الإحصائية مقابل الأهمية العملية</h1>
    <p><a href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">لكلمة «دالّ» معنيان. ففي التقرير الإحصائي تعني أن من الصعب التوفيق بين البيانات وعدم وجود أثر.</p>
    <p class="lead">وفي اللغة اليومية قد تُفهم بمعنى «مهم». والخلط بين المعنيين يؤدي إلى قرارات سيئة.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/effect-sizes/what-is-effect-size/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/direction-and-strength/">التالي: اتجاه الأثر وقوته ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>سؤالان مختلفان</h2>
  <div class="table-wrap" tabindex="0" role="region" aria-label="الدلالة الإحصائية والأهمية العملية">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>السؤالان</caption>
      <thead><tr><th scope="col">السؤال</th><th scope="col">ما الذي يجيب عنه؟</th></tr></thead>
      <tbody>
      <tr><th scope="row">هل يصعب التوفيق بين البيانات وعدم وجود أثر؟</th><td>القيمة الاحتمالية أو فترة الثقة</td></tr>
      <tr><th scope="row">هل الأثر كبير بما يكفي ليكون مهمًا؟</th><td>حجم الأثر والتكاليف والفوائد والسياق</td></tr>
      </tbody>
    </table>
  </div>
<div class="concept-box">
<strong>الفكرة الرئيسة:</strong>
<p>تعتمد الدلالة الإحصائية على الأثر وعلى حجم العيّنة. وتعتمد الأهمية العملية على الأثر وعلى القرار.</p>
</div>
<h2>قد يكون الأثر الضئيل دالًّا</h2>
<p>ترفع طريقة تدريس جديدة الدرجات بمقدار نقطة واحدة. والانحراف المعياري 10، أي <span dir="ltr" style="white-space:nowrap">d = 0.10</span>. ولا يتغير إلا عدد الطلاب:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="الفرق نفسه بثلاثة أحجام عيّنة">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>فرق مقداره نقطة واحدة، والانحراف المعياري 10</caption>
      <thead><tr><th scope="col">العدد في كل مجموعة</th><th scope="col">القيمة الاحتمالية</th><th scope="col">فترة الثقة 95%</th></tr></thead>
      <tbody>
      <tr><th scope="row">50</th><td>0.62</td><td>من <span dir="ltr" style="white-space:nowrap">−3.0</span> إلى 5.0</td></tr>
      <tr><th scope="row">500</th><td>0.11</td><td>من <span dir="ltr" style="white-space:nowrap">−0.2</span> إلى 2.2</td></tr>
      <tr><th scope="row">5,000</th><td><span dir="ltr" style="white-space:nowrap">&lt; 0.001</span></td><td>من 0.6 إلى 1.4</td></tr>
      </tbody>
    </table>
  </div>
<p>مع 5,000 طالب في كل مجموعة نثق بأن الطريقة تفيد. ونثق بالقدر نفسه بأن فائدتها أقل من نقطتين. أما هل يستحق ذلك التكلفة فليس سؤالًا إحصائيًا.</p>
<h2>قد يكون الأثر المهم غير دالّ</h2>
<p>وجدت دراسة استطلاعية صغيرة زيادة قدرها 8 نقاط بانحراف معياري 20 مع 10 أشخاص في كل مجموعة. عندئذ <span dir="ltr" style="white-space:nowrap">d = 0.40</span> و<span dir="ltr" style="white-space:nowrap">p = 0.38</span>، وتمتد فترة الثقة 95% من <span dir="ltr" style="white-space:nowrap">−10.8</span> إلى 26.8.</p>
<p>لا تبيّن الدراسة أن العلاج فاشل. فهي أصغر من أن تميّز بين أثر ضار وأثر مفيد جدًا.</p>
<h2>حدد ما يهم قبل أن تنظر إلى النتيجة</h2>
<p>اختر <strong>أصغر حجم أثر ذي أهمية</strong> عند تخطيط الدراسة. فبعد رؤية النتيجة يصبح من السهل جدًا تحريك الحد. ومن نقاط البداية المفيدة:</p>
<ul class="bullets">
<li>أصغر تغير يلاحظه المرضى أو الطلاب أو العملاء أو يقدّرونه</li>
<li>الأثر الذي تغطي عنده الفائدة التكلفة</li>
<li>مقدار خطأ القياس المعتاد، بوصفه حدًا أدنى</li>
<li>نتائج دراسات سابقة مشابهة</li>
</ul>
<p>اقترح كوهين (1988) القيم <span dir="ltr" style="white-space:nowrap">d = 0.2</span> و0.5 و0.8 للأثر الصغير والمتوسط والكبير. وكان المقصود بهذه التسميات الحالات التي لا يتوفر فيها أساس أفضل. وهي ليست حدودًا للأهمية العملية.</p>
<h2>آثار صغيرة على نطاق واسع</h2>
<p>يبدو التغيير الذي يرفع معدل النجاح من 10% إلى 11% طفيفًا بالنسبة إلى شخص واحد. لكنه يعني لدى 1,000,000 مستخدم 10,000 حالة نجاح إضافية. فإذا كان التغيير لا يكلف شيئًا تقريبًا فقد يكون قرارًا ممتازًا. وإذا كانت له آثار جانبية فقد لا يكون كذلك.</p>
<h2>أربعة استنتاجات ممكنة</h2>
  <div class="table-wrap" tabindex="0" role="region" aria-label="استنتاجات من الدلالة والمقدار">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>الدلالة والمقدار معًا</caption>
      <thead><tr><th scope="col"></th><th scope="col">كبير بما يكفي ليكون مهمًا</th><th scope="col">أصغر من أن يهمّ</th></tr></thead>
      <tbody>
      <tr><th scope="row">دالّ</th><td>اتخذ إجراءً، بعد التحقق من التصميم والتكاليف</td><td>حقيقي، لكنه على الأرجح لا يستحق اتخاذ إجراء</td></tr>
      <tr><th scope="row">غير دالّ</th><td>واعد لكنه غير مؤكد: خطِّط لدراسة أكبر</td><td>لا دليل على أثر مفيد، تحقق من فترة الثقة</td></tr>
      </tbody>
    </table>
  </div>
<p>الجدول دليل أولي. وهو يستخدم التقدير وحده. أما فترة الثقة فتبيّن هل المقدار معروف حقًا، وهذا موضوع الدرس 4.</p>
<p>والدراسة الأكبر دراسة جديدة، أو توسيع خُطِّط له مسبقًا مع تصحيح. فإذا لم يعطِ 20 شخصًا في كل مجموعة نتيجة دالّة، فأضفت 20 آخرين إلى كل مجموعة وأعدت الاختبار عند 5%، فإن احتمال النتيجة الإيجابية الكاذبة لا يبقى 5%، بل يصبح نحو 8%. انظر <a href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">سوء تفسير القيم الاحتمالية</a>.</p>
<p>انظر أيضًا <a href="/ar/inference/interpretation-reporting/statistical-vs-practical-significance/">الدلالة الإحصائية والأهمية العملية</a> في قسم الاستدلال، وفيه مقارنة تفاعلية.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تتعلق الدلالة الإحصائية بالدليل، وتتعلق الأهمية العملية بالعواقب</li>
<li>مع بيانات كافية يصبح كل أثر غير صفري تقريبًا دالًّا</li>
<li>النتيجة غير الدالة في دراسة صغيرة غير مؤكدة، وليست سلبية</li>
<li>اختر أصغر أثر مهم قبل رؤية البيانات</li>
<li>التسميات العامة مثل صغير ومتوسط وكبير لا تغني عن السياق</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/what-is-effect-size/">→ السابق: ما حجم الأثر؟</a>
      <a class="btn" href="/ar/applied-statistics/effect-sizes/direction-and-strength/">التالي: اتجاه الأثر وقوته ←</a>
</div>

</div>

</section>
