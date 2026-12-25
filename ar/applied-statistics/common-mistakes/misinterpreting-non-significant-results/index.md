---
layout: default
title: "سوء تفسير النتائج غير الدالّة"
description: "قد تعني النتيجة غير الدالّة «لا أثر مهم» أو «بيانات قليلة جدًا». وتميّز بينهما فترة الثقة والقوة المخطط لها وحالات عدم وقوع أي حدث."
permalink: /ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mistakes-non-significant
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 5</span>
      <span class="badge">الأخطاء</span>
      <span class="badge">عدم الدلالة</span>
    </div>

    <h1>سوء تفسير النتائج غير الدالّة</h1>
    <p><a href="/applied-statistics/common-mistakes/misinterpreting-non-significant-results/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">كثيرًا ما تُكتب «غير دالّ» كأنها «لا أثر». وهاتان عبارتان مختلفتان.</p>
    <p class="lead">تُظهر فترة الثقة أي العبارتين تدعمها البيانات.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/overinterpretation-of-results/">التالي: المبالغة في تفسير النتائج ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>دراستان، وكلتاهما غير دالّة</h2>
<p>تقارن دراستان بين العلاجين نفسيهما. الانحراف المعياري 10، وقد اتفق الخبراء مسبقًا على أن الفرق الأقل من 3 نقاط لا يهم.</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">الدراسة A</th><th scope="col">الدراسة B</th></tr></thead>
<tbody>
<tr><td>عدد الأشخاص في كل مجموعة</td><td>20</td><td>400</td></tr>
<tr><td>الفرق</td><td>4.0</td><td>0.3</td></tr>
<tr><td>القيمة الاحتمالية</td><td>0.21</td><td>0.67</td></tr>
<tr><td>فترة الثقة 95%</td><td><span dir="ltr" style="white-space:nowrap">−2.4</span> إلى 10.4</td><td><span dir="ltr" style="white-space:nowrap">−1.1</span> إلى 1.7</td></tr>
<tr><td>الاستنتاج</td><td>غير محسوم</td><td>لا فرق مهم</td></tr>
</tbody>
</table>
</div>
<p>تتوافق الدراسة A مع أثر ضار، ومع عدم وجود أثر، ومع فائدة كبيرة. فهي لا تقول إلا القليل جدًا. أما الدراسة B فتستبعد كل فرق قدره 3 نقاط أو أكثر. والدراسة B وحدها تدعم الجملة «لا يوجد فرق مهم».</p>
<div class="example-box">
<p><strong>الأفضل:</strong> للدراسة A: «لم تتمكن الدراسة من تحديد ما إذا كان العلاجان يختلفان (الفرق 4.0، فترة الثقة 95% من <span dir="ltr" style="white-space:nowrap">−2.4</span> إلى 10.4).»</p>
</div>
<h2>الخطأ 1: نسيان القوة</h2>
<p>القوة هي احتمال أن تكتشف الدراسة أثرًا بمقدار معيّن. ولأثر متوسط (<span dir="ltr" style="white-space:nowrap">d = 0.5</span>) واختبار ثنائي الطرف عند 5%:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">عدد الأشخاص في كل مجموعة</th><th scope="col">القوة</th></tr></thead>
<tbody>
<tr><td>20</td><td>34%</td></tr>
<tr><td>50</td><td>70%</td></tr>
<tr><td>64</td><td>80%</td></tr>
<tr><td>100</td><td>94%</td></tr>
</tbody>
</table>
</div>
<p>مع 20 شخصًا في كل مجموعة تفوّت الدراسة مثل هذا الأثر في نحو حالتين من كل ثلاث. فالنتيجة غير الدالّة كانت الأرجح منذ البداية.</p>
<h2>الخطأ 2: حساب القوة لاحقًا من الأثر المشاهد</h2>
<p>تحسب بعض التقارير «القوة المشاهدة» من الأثر الذي وُجد في الدراسة نفسها. ولا يضيف ذلك شيئًا، لأنه مجرد طريقة أخرى لكتابة القيمة الاحتمالية. ففي اختبار z تعطي <span dir="ltr" style="white-space:nowrap">p = 0.05</span> دائمًا قوة مشاهدة قدرها 50%، وتعطي القيم الاحتمالية الأكبر دائمًا قوة أقل (<span dir="ltr" style="white-space:nowrap">Hoenig &amp; Heisey, 2001</span>).</p>
<div class="example-box">
<p><strong>الأفضل:</strong> اذكر فترة الثقة. وعند التخطيط استخدم أصغر أثر ذي أهمية، لا الأثر المشاهد.</p>
</div>
<h2>الخطأ 3: مقارنة «دالّ» مع «غير دالّ»</h2>
<p>نتيجة العلاج دالّة لدى النساء (<span dir="ltr" style="white-space:nowrap">p = 0.03</span>) وغير دالّة لدى الرجال (<span dir="ltr" style="white-space:nowrap">p = 0.12</span>). ولا يُظهر هذا أن العلاج يفيد النساء فقط، فقد يكون الأثران متساويين تقريبًا. اختبر التفاعل، وهو الفرق بين الأثرين.</p>
<h2>الخطأ 4: «لم يحدث ذلك قط، إذن هو آمن»</h2>
<p>لم يقع أي عرض جانبي خطير لدى 30 مريضًا. التقدير 0%، لكن البيانات تتوافق مع خطر أعلى بكثير. فلو كان الخطر الحقيقي 9.5% لبقي احتمال ألا تقع أي حالة لدى 30 مريضًا 5%، لأن <span dir="ltr" style="white-space:nowrap">0.905<sup>30</sup> = 0.05</span>.</p>
<p>والتقريب السريع لهذا الحد الأعلى هو <span dir="ltr" style="white-space:nowrap">3/n</span>. ويعطي هنا <span dir="ltr" style="white-space:nowrap">3/30 = 10%</span>.</p>
<h2>الخطأ 5: «اتجاه نحو الدلالة»</h2>
<p>النتيجة التي فيها <span dir="ltr" style="white-space:nowrap">p = 0.08</span> لا «تتحرك» نحو 0.05. ولو جُمعت بيانات أكثر فقد ترتفع القيمة الاحتمالية أو تنخفض. صِف التقدير وعدم اليقين فيه بدلًا من ذلك.</p>
<h2>كيف تُظهر أن الأثر أصغر من أن يهمّ؟</h2>
<p>اختر أصغر فرق ذي أهمية قبل الدراسة. إذا وقعت فترة الثقة 90% كلها بين سالب هذه القيمة وموجبها، فإن اختبارين أحاديي الطرف عند مستوى 5% يدعمان التكافؤ. وفي الدراسة B تمتد فترة الثقة 90% من <span dir="ltr" style="white-space:nowrap">−0.9</span> إلى 1.5، وهي داخل المجال من <span dir="ltr" style="white-space:nowrap">−3</span> إلى 3 بوضوح.</p>
<p>في درس <a href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">فترات الثقة في التفسير</a> مستكشف لهذه القاعدة.</p>
<p>المرجع:</p>
<ul class="bullets">
<li><span dir="ltr">Hoenig, J. M., &amp; Heisey, D. M. (2001). The abuse of power: the pervasive fallacy of power calculations for data analysis. <em>The American Statistician</em>, 55(1), 19–24.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/inference/power-sample-size/underpowered-studies/">الدراسات ضعيفة القوة</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>غير دالّ لا يعني عدم وجود أثر</li>
<li>اقرأ الفترة: هل ما زالت تتضمن آثارًا مهمة؟</li>
<li>القوة المشاهدة تكرر القيمة الاحتمالية</li>
<li>قارن المجموعات باختبار الفرق بين آثارها</li>
<li>عدم وقوع أي حالة في عيّنة صغيرة لا يثبت الأمان</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/">→ السابق: مشكلة المقارنات المتعددة</a>
<a class="btn" href="/ar/applied-statistics/common-mistakes/overinterpretation-of-results/">التالي: المبالغة في تفسير النتائج ←</a>
</div>

</div>

</section>
