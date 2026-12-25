---
layout: default
title: "فترات الثقة في التفسير"
description: "اقرأ فترة الثقة للأثر: الموقع والعرض وأصغر فرق مهم، والتكافؤ، والنسب، والتداخل، مع مستكشف تفاعلي بالعربية."
permalink: /ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: applied-intervals-in-interpretation
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 4</span>
      <span class="badge">أحجام الأثر</span>
      <span class="badge">عدم اليقين</span>
    </div>

    <h1>فترات الثقة في التفسير</h1>
{% include lab-noscript.html %}
    <p><a href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">حجم الأثر من دون فترة ثقة يخفي مدى عدم اليقين فيه. وتبيّن الفترة أي الآثار تتوافق مع البيانات.</p>
    <p class="lead">يحوّل هذا الدرس الفترة إلى استنتاج.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/effect-sizes/direction-and-strength/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/">التالي: أخطاء التفسير الشائعة ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>ما معنى فترة الثقة 95%؟</h2>
<p>لو كررنا الدراسة مرات كثيرة وكانت الافتراضات متحققة، لاحتوت نحو 95% من الفترات المحسوبة بهذه الطريقة الأثر الحقيقي. فالعدد 95% يصف الطريقة. وليس احتمال أن تحتوي فترة منشورة بعينها القيمة الحقيقية.</p>
<p>ونقرأ الفترة عمليًا بوصفها مدى من الآثار التي تتوافق مع البيانات بدرجة معقولة. والقيم القريبة من الوسط أكثر توافقًا من القيم القريبة من الطرفين.</p>
<h2>ثلاثة أمور نقرؤها</h2>
<ul class="bullets">
<li><strong>الموقع:</strong> أي الآثار تقع في الداخل؟ وهل 0 (أو 1 في حالة النسبة) واحد منها؟</li>
<li><strong>العرض:</strong> ما مدى دقة التقدير؟</li>
<li><strong>الموضع بالنسبة إلى أصغر أثر مهم:</strong> هل تحتوي الفترة آثارًا مهمة فقط، أم غير مهمة فقط، أم النوعين معًا؟</li>
</ul>
<div class="example-box">
<p>مثال الدروس المساندة: الفرق 4 نقاط، والانحراف المعياري 10، و50 طالبًا في كل مجموعة.</p>
<p>فترة الثقة 95%: من 0.03 إلى 7.97 نقطة، و<span dir="ltr" style="white-space:nowrap">p = 0.048</span>.</p>
<p>النتيجة دالّة، لكن الزيادة الحقيقية قد تكون شبه معدومة وقد تقارب 8 نقاط.</p>
</div>
<h2>من الفترة إلى الاستنتاج</h2>
<p>لنفترض أن الفروق التي تقل عن نقطتين لا تهم. توجد أربع حالات ممكنة:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="استنتاجات من فترة الثقة وأصغر فرق مهم قدره نقطتان">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>أصغر فرق مهم: نقطتان</caption>
      <thead><tr><th scope="col">المثال (العدد في كل مجموعة)</th><th scope="col">فترة الثقة 95%</th><th scope="col">الاستنتاج</th></tr></thead>
      <tbody>
      <tr><th scope="row">4 نقاط، الانحراف المعياري 10 (200)</th><td>من 2.03 إلى 5.97</td><td>كبير بما يكفي ليكون مهمًا</td></tr>
      <tr><th scope="row">4 نقاط، الانحراف المعياري 10 (50)</th><td>من 0.03 إلى 7.97</td><td>يوجد فرق، لكن مقداره غير محسوم</td></tr>
      <tr><th scope="row">نقطة واحدة، الانحراف المعياري 10 (5,000)</th><td>من 0.61 إلى 1.39</td><td>يوجد فرق، لكنه أصغر من أن يهمّ</td></tr>
      <tr><th scope="row">8 نقاط، الانحراف المعياري 20 (10)</th><td>من <span dir="ltr" style="white-space:nowrap">−10.79</span> إلى 26.79</td><td>غير حاسم</td></tr>
      </tbody>
    </table>
  </div>
<div class="concept-box" id="esa-effect-lab" data-locale="ar" aria-labelledby="esa-effect-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-effect-title">مستكشف تفاعلي: ما الذي تسمح لك الفترة بقوله؟</h3>
<p>مجموعتان مستقلتان متساويتا الحجم بانحراف معياري مشترك. وأصغر فرق مهم قرار تتخذه أنت، وليس نتيجة للبيانات.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
<label>الفرق المشاهد بين المتوسطين
<input id="esa-effect-diff" type="number" dir="ltr" min="-1000" max="1000" step="any" value="4" style="display:block;width:100%"></label>
<label>الانحراف المعياري
<input id="esa-effect-sd" type="number" dir="ltr" min="0.01" max="1000" step="any" value="10" style="display:block;width:100%"></label>
<label>عدد الأشخاص في كل مجموعة
<input id="esa-effect-n" type="number" dir="ltr" min="2" max="100000" step="1" value="50" style="display:block;width:100%"></label>
<label>أصغر فرق مهم
<input id="esa-effect-margin" type="number" dir="ltr" min="0.001" max="1000" step="any" value="2" style="display:block;width:100%"></label>
</div>
<p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
<button type="button" class="btn btn-outline" id="esa-effect-large">200 في كل مجموعة</button>
<button type="button" class="btn btn-outline" id="esa-effect-small">أثر ضئيل، 5,000 في كل مجموعة</button>
<button type="button" class="btn btn-outline" id="esa-effect-wide">أثر كبير، 10 في كل مجموعة</button>
<button type="button" class="btn btn-outline" id="esa-effect-reset">إعادة الضبط</button>
</p>
<p id="esa-effect-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="فترتا الثقة والقيمة الاحتمالية وحجم الأثر">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>نتائج الفرق</caption>
<thead><tr><th scope="col">الكمية</th><th scope="col">القيمة</th></tr></thead>
<tbody id="esa-effect-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:520px">
<svg id="esa-effect-chart" direction="ltr" viewBox="0 0 360 150" role="img" aria-label="فترتا الثقة 95% و90% مع منطقة الفروق الصغيرة" style="width:100%;height:auto"></svg>
<figcaption>المنطقة الرمادية: الفروق الأصغر من أصغر فرق مهم. الخط المتقطع: لا فرق.</figcaption>
</figure>
<p>يستخدم الحساب توزيع t بدرجات حرية <span dir="ltr" style="white-space:nowrap">2n − 2</span>. وهو يفترض مشاهدات مستقلة وتشتتًا متقاربًا في المجموعتين ومتوسطات توزيعها طبيعي تقريبًا.</p>
</div>
<script src="/js/effect-interval-lab.js" defer></script>
<h2>إثبات أن الأثر أصغر من أن يهمّ</h2>
<p>الاختبار غير الدالّ لا يبيّن أن المجموعتين متكافئتان. فلذلك يجب أن نستبعد الفروق المهمة في الاتجاهين. والطريقة المعتادة هي <strong>اختباران أحاديا الطرف</strong> (Schuirmann, 1987). وعند مستوى 5% تعطي الجواب نفسه الذي تعطيه هذه القاعدة:</p>
<div class="concept-box">
<strong>قاعدة التكافؤ:</strong>
<p>استنتج أن الفرق أصغر من أن يهمّ إذا وقعت فترة الثقة <strong>90%</strong> كلها بين <span dir="ltr" style="white-space:nowrap">−M</span> و<span dir="ltr" style="white-space:nowrap">M</span>، حيث <span dir="ltr" style="white-space:nowrap">M</span> أصغر فرق مهم اختير مسبقًا.</p>
</div>
<p>المستوى 90% وليس 95% لأن كلًا من الاختبارين أحاديي الطرف يستخدم 5%. أدخل في المستكشف فرقًا قدره 0.5 وانحرافًا معياريًا 10 و2,000 شخص في كل مجموعة. فترة الثقة 90% من <span dir="ltr" style="white-space:nowrap">−0.02</span> إلى 1.02. الفرق غير دالّ، والفروق المهمة مستبعدة.</p>
<h2>فترات الثقة للنسب</h2>
<p>مع 30 حدثًا من 200 مقابل 20 حدثًا من 200 تكون نسبة الخطر 1.50 وفترة الثقة 95% من 0.88 إلى 2.55. وليست الفترة متماثلة حول 1.50، لأنها تُحسب على المقياس اللوغاريتمي. لكنها متماثلة من حيث النسب: فكل من <span dir="ltr" style="white-space:nowrap">1.50/0.88</span> و<span dir="ltr" style="white-space:nowrap">2.55/1.50</span> يساوي 1.70.</p>
<p>تتوافق البيانات مع خطر أقل بنسبة 12%، ومع خطر يزيد على الضعف. ولو كُتب «خطر أعلى بنسبة 50%» وحده لكان مضللًا.</p>
<h2>لا تحكم من التداخل</h2>
<p>لمجموعتين المتوسطان 10 و13، والخطأ المعياري لكل منهما 1. وفترتا الثقة 95% المنفصلتان من 8.04 إلى 11.96 ومن 11.04 إلى 14.96. وهما متداخلتان. والفرق 3 بخطأ معياري <span dir="ltr" style="white-space:nowrap">√2 = 1.41</span>، أي <span dir="ltr" style="white-space:nowrap">z = 2.12</span> و<span dir="ltr" style="white-space:nowrap">p = 0.034</span>.</p>
<div class="concept-box">
<strong>قاعدة:</strong>
<p>لمقارنة مجموعتين احسب فترة الثقة للفرق. فتداخل الفترتين المنفصلتين لا يبيّن أن المجموعتين متشابهتان.</p>
</div>
<h2>كيف تكتب النتيجة؟</h2>
<div class="example-box">
<p>«رفعت الدروس المساندة متوسط الدرجات 4 نقاط (فترة الثقة 95% من 0.03 إلى 7.97). والزيادة التي تقل عن نقطتين لا تبرر التكلفة، ولا تستطيع هذه الدراسة استبعادها.»</p>
</div>
<p>المرجع: <span dir="ltr">Schuirmann, D. J. (1987). A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability. <em>Journal of Pharmacokinetics and Biopharmaceutics</em>, 15(6), 657–680.</span></p>
<p>انظر أيضًا <a href="/ar/inference/interpretation-reporting/interpreting-confidence-intervals/">تفسير فترات الثقة</a> لمعرفة النظرية العامة.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>اقرأ الموقع والعرض والموضع بالنسبة إلى أصغر أثر مهم</li>
<li>قد تترك النتيجة الدالّة مقدار الأثر غير محسوم</li>
<li>يحتاج التكافؤ إلى فترة ثقة 90% داخل <span dir="ltr" style="white-space:nowrap">±M</span>، لا إلى قيمة احتمالية كبيرة</li>
<li>فترات الثقة للنسب متماثلة على المقياس اللوغاريتمي</li>
<li>قارن المجموعتين بفترة الثقة للفرق، لا بالتداخل</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/effect-sizes/direction-and-strength/">→ السابق: اتجاه الأثر وقوته</a>
      <a class="btn" href="/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/">التالي: أخطاء التفسير الشائعة ←</a>
</div>

</div>

</section>
