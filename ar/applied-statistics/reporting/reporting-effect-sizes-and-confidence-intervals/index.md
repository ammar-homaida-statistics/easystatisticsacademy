---
layout: default
title: "عرض أحجام الأثر وفترات الثقة"
description: "اعرض الأثر بوحداته الأصلية، واذكر المقياسين المطلق والنسبي معًا، ولا تقرأ نسبة الأرجحية على أنها نسبة خطر، وحدّد الاتجاه والوحدة والفترة."
permalink: /ar/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/
lang: ar
sidebar: false
learning_resource: true
translation_pair: reporting-effect-sizes-and-intervals
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 6</span>
      <span class="badge">إعداد التقارير</span>
      <span class="badge">أحجام الأثر</span>
    </div>

    <h1>عرض أحجام الأثر وفترات الثقة</h1>
    <p><a href="/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">يجيب حجم الأثر عن السؤال «كم؟». وتجيب فترته عن السؤال «بأي دقة نعرفه؟».</p>
    <p class="lead">يحتاج القارئ إلى الاثنين معًا، بوحدات يفهمها.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/reporting/presenting-results-in-figures/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/reporting/transparency-and-reproducibility/">التالي: الشفافية وقابلية إعادة الإنتاج ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>الوحدات الأصلية أولًا</h2>
<p>في دراسة التدريس كان الفرق 5.1 نقطة (فترة ثقة 95%: من 1.0 إلى 9.2) على مقياس من 0 إلى 100. والمعلمون يفهمون معنى النقاط، فاذكر هذا الفرق أولًا.</p>
<p>يساعد الأثر المعياري على مقارنة دراسات تستخدم مقاييس مختلفة. هنا d لكوهين هو <span dir="ltr" style="white-space:nowrap">5.1/10.2 = 0.50</span> (فترة ثقة 95%: من 0.10 إلى 0.90). حدّد الصيغة التي استخدمتها: الانحراف المعياري المشترك 10.2، وقيمة g لهيدجز، التي تصحح للعيّنات الصغيرة، هي أيضًا 0.50.</p>
<h2>اعرض فترة الأثر نفسه</h2>
<p>لا تجيب الفترتان الخاصتان بالمتوسطين، من 71.4 إلى 77.0 ومن 66.0 إلى 72.2، عن السؤال الرئيس. يريد القارئ أن يعرف مقدار الفرق، فاعرض فترة الفرق.</p>
<h2>اذكر الأثر المطلق والأثر النسبي معًا</h2>
<p>نجح 41 من 50 طالبًا مع الطريقة الجديدة (82%)، و30 من 48 مع الطريقة المعتادة (62.5%).</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المقياس</th><th scope="col">التقدير</th><th scope="col">فترة ثقة 95%</th></tr></thead>
<tbody>
<tr><td>الفرق بين معدلي النجاح</td><td>19.5 نقطة مئوية</td><td>من 1.8 إلى 35.9</td></tr>
<tr><td>النسبة بين معدلي النجاح (نسبة الخطر)</td><td>1.31</td><td>من 1.02 إلى 1.69</td></tr>
<tr><td>نسبة الأرجحية</td><td>2.73</td><td>من 1.08 إلى 6.92</td></tr>
</tbody>
</table>
</div>
<p><small>الطرق: فترة نيوكومب للفرق، وفترتان لوغاريتميتان للنسبتين.</small></p>
<p>قد يضلل الأثر النسبي وحده. فعبارة «ضعف العدد» قد تعني 40% بدلًا من 20%، أو 0.02% بدلًا من 0.01%. ويطلب دليل <span dir="ltr" style="white-space:nowrap">CONSORT 2025</span> ذكر الأثر المطلق والأثر النسبي معًا عندما تكون للنتيجة فئتان.</p>
<h2>نسبة الأرجحية ليست نسبة خطر</h2>
<div class="example-box">
<p><strong>خطأ:</strong> «احتمال نجاح الطلاب يعادل 2.7 مرة احتمال نجاح الآخرين.»</p>
<p><strong>صواب:</strong> «أرجحية النجاح تعادل 2.7 مرة أرجحيته في المجموعة الأخرى.» أو: «معدل النجاح يعادل 1.3 مرة المعدل الآخر (82% مقابل 62.5%).»</p>
</div>
<p>تتقارب النسبتان عندما تكون النتيجة نادرة في المجموعتين. وهنا نجح معظم الطلاب، ولذلك تختلف النسبتان كثيرًا.</p>
<h2>حدّد الاتجاه والوحدة</h2>
<ul class="bullets">
<li>اكتب «الجديدة ناقص المعتادة»، ليكون للإشارة معنى</li>
<li>في النسب، حدّد المجموعة التي في المقام</li>
<li>في معامل الانحدار، اذكر الوحدة: «0.39 نقطة لكل نقطة من الدرجة السابقة» هي نفسها «3.9 نقطة لكل 10 نقاط»</li>
</ul>
<p>اختر وحدة تقابل تغيرًا واقعيًا. فالمعامل لكل يورو واحد من الدخل السنوي قريب من الصفر حتى لو كان الدخل مهمًا.</p>
<h2>فترات النسب ليست متماثلة</h2>
<p>نسبة الأرجحية 2.73، وتمتد فترتها من 1.08 إلى 6.92. والحد الأعلى أبعد لأن الحساب يستخدم اللوغاريتم. وفي النسب يعني «انعدام الأثر» القيمة 1 لا 0.</p>
<h2>فسّر الفترة كلها</h2>
<p>حدّد الآثار المهمة عمليًا، وقارنها بالحدين معًا. إذا كانت 3 نقاط أصغر فرق مهم، فإن الفترة من 1.0 إلى 9.2 تتضمن آثارًا أصغر من أن تهم وآثارًا مهمة بوضوح.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «رفعت الطريقة الجديدة متوسط الدرجات بمقدار 5.1 نقطة (فترة ثقة 95%: من 1.0 إلى 9.2). وتتوافق البيانات مع مكسب أصغر من أن يهم، كما تتوافق مع مكسب يبلغ نحو 9 نقاط.»</p>
</div>
<p>المرجع:</p>
<ul class="bullets">
<li><span dir="ltr">Hopewell, S., Chan, A.-W., Collins, G. S., et al. (2025). CONSORT 2025 statement: updated guideline for reporting randomised trials. <em>BMJ</em>, 389, e081123.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">فترات الثقة في التفسير</a> و<a href="/ar/modeling/extensions/odds/">الأرجحية</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>اذكر الأثر بوحداته الأصلية قبل أي أثر معياري</li>
<li>اعرض فترة الفرق، لا فترة كل مجموعة فقط</li>
<li>اذكر الأثر المطلق والأثر النسبي معًا</li>
<li>لا تقرأ نسبة الأرجحية على أنها نسبة بين احتمالين</li>
<li>قارن الحدين معًا بأصغر أثر مهم</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/reporting/presenting-results-in-figures/">→ السابق: عرض النتائج في الأشكال</a>
<a class="btn" href="/ar/applied-statistics/reporting/transparency-and-reproducibility/">التالي: الشفافية وقابلية إعادة الإنتاج ←</a>
</div>

</div>

</section>
