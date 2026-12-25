---
layout: default
title: "سوء تفسير القيم الاحتمالية"
description: "ما تقوله القيمة الاحتمالية وما لا تقوله: النتائج الإيجابية الكاذبة بين النتائج الدالّة، وتكرار الدراسة، والحد 0.05، والفحص المتكرر للبيانات."
permalink: /ar/applied-statistics/common-mistakes/misinterpreting-p-values/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mistakes-p-values
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 5</span>
      <span class="badge">الأخطاء</span>
      <span class="badge">القيم الاحتمالية</span>
    </div>

    <h1>سوء تفسير القيم الاحتمالية</h1>
    <p><a href="/applied-statistics/common-mistakes/misinterpreting-p-values/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تجيب القيمة الاحتمالية عن سؤال ضيق واحد. وتأتي معظم الأخطاء من مطالبتها بالإجابة عن سؤال آخر.</p>
    <p class="lead">يستخدم هذا الدرس أعداد الدراسات ليبيّن الفرق.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/">التالي: مشكلة المقارنات المتعددة ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>ما القيمة الاحتمالية؟</h2>
<div class="concept-box">
<strong>تعريف:</strong>
<p>القيمة الاحتمالية هي احتمال الحصول على نتيجة متطرفة بقدر النتيجة المشاهدة على الأقل، محسوبًا كما لو كانت الفرضية الصفرية وسائر افتراضات النموذج صحيحة.</p>
</div>
<p>تعني القيمة الاحتمالية الصغيرة أن البيانات لا تلائم النموذج كله جيدًا. فقد تكون الفرضية الصفرية خاطئة، وقد يكون افتراض آخر خاطئًا أيضًا، مثل الاستقلال أو التوزيع العشوائي على المجموعات. وقد نشرت الجمعية الإحصائية الأمريكية بيانًا في هذا الموضوع عام 2016 (Wasserstein وLazar).</p>
<h2>الخطأ 1: «<span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span>، إذن احتمال صحة النتيجة 95%»</h2>
<p>تخيّل 1,000 دراسة لـ 1,000 فكرة مختلفة. مستوى الاختبار 5% وقوته 80%. ويتوقف عدد النتائج الدالّة الكاذبة على عدد الأفكار الصحيحة:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">100 صحيحة من 1,000</th><th scope="col">500 صحيحة من 1,000</th></tr></thead>
<tbody>
<tr><td>آثار حقيقية اكتُشفت</td><td>80</td><td>400</td></tr>
<tr><td>نتائج إيجابية كاذبة</td><td>45</td><td>25</td></tr>
<tr><td>النتائج الدالّة</td><td>125</td><td>425</td></tr>
<tr><td>نسبة الكاذبة بين الدالّة</td><td>36%</td><td>6%</td></tr>
</tbody>
</table>
</div>
<p>حدّ القيمة الاحتمالية واحد في العمودين، لكن نسبة النتائج الكاذبة ليست واحدة. فهي تتوقف أيضًا على القوة وعلى مدى معقولية الأفكار قبل الدراسة.</p>
<h2>الخطأ 2: «<span dir="ltr" style="white-space:nowrap">p = 0.05</span>، إذن سينجح تكرار الدراسة على الأرجح»</h2>
<p>لنفترض أن الدراسة الأولى أعطت <span dir="ltr" style="white-space:nowrap">p = 0.05</span> وأن الأثر الحقيقي يساوي الأثر المشاهد تمامًا. عندئذ يكون احتمال أن تبلغ دراسة جديدة مطابقة <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span> هو 50% فقط. ومع <span dir="ltr" style="white-space:nowrap">p = 0.005</span> يكون 80%. وفي التطبيق كثيرًا ما يكون الاحتمال أقل، لأن الآثار الدالّة المنشورة تميل إلى أن تكون أكبر من الحقيقة.</p>
<h2>الخطأ 3: معاملة 0.05 كأنه حدّ بين الحقيقة والخطأ</h2>
<p>النتيجة التي فيها <span dir="ltr" style="white-space:nowrap">p = 0.04</span> تقابل <span dir="ltr" style="white-space:nowrap">z = 2.05</span>، والنتيجة <span dir="ltr" style="white-space:nowrap">p = 0.06</span> تقابل <span dir="ltr" style="white-space:nowrap">z = 1.88</span>. والدليل متماثل تقريبًا. فتسمية إحداهما «أثرًا» والأخرى «لا أثر» تضخّم فرقًا ضئيلًا جدًا.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> اذكر القيمة الاحتمالية الدقيقة مع التقدير وفترته: «الفرق 3.1 نقطة، فترة الثقة 95% من <span dir="ltr" style="white-space:nowrap">−0.1</span> إلى 6.3، <span dir="ltr" style="white-space:nowrap">p = 0.06</span>».</p>
</div>
<h2>الخطأ 4: الفحص مرة بعد مرة</h2>
<p>يضيف فريق 10 أشخاص إلى كل مجموعة، ثم يختبر، ويتوقف حالما يصبح <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span>. ولا يوجد أثر حقيقي. وكلما كثرت مرات الفحص زادت المرات التي «يجدون» فيها أثرًا:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>اختبار t لعيّنتين عند مستوى 5% من دون أثر حقيقي (1,000,000 دراسة محاكاة)</caption>
<thead><tr><th scope="col">مرات الفحص</th><th scope="col">معدل النتائج الإيجابية الكاذبة</th></tr></thead>
<tbody>
<tr><td>1</td><td>5%</td></tr>
<tr><td>2</td><td>8%</td></tr>
<tr><td>5</td><td>14%</td></tr>
<tr><td>10</td><td>20%</td></tr>
</tbody>
</table>
</div>
<div class="example-box">
<p><strong>الأفضل:</strong> حدّد حجم العيّنة مسبقًا، أو خطّط للفحوص المرحلية بطريقة تتابعية جماعية تصحح أثرها.</p>
</div>
<h2>الخطأ 5: قراءة حجم الأثر من p</h2>
<p>تمزج القيمة الاحتمالية بين حجم الأثر وحجم العيّنة. فقد يعطي أثر ضئيل في عيّنة ضخمة قيمة احتمالية صغيرة جدًا. وفي درس <a href="/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/">أخطاء التفسير الشائعة</a> أعداد محسوبة.</p>
<h2>أسئلة لا تجيب عنها القيمة الاحتمالية</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">السؤال</th><th scope="col">ما الذي يساعد؟</th></tr></thead>
<tbody>
<tr><td>ما مقدار الأثر؟</td><td>التقدير وفترة الثقة</td></tr>
<tr><td>هل هو مهم؟</td><td>أصغر فرق ذي أهمية</td></tr>
<tr><td>هل الفرضية صحيحة على الأرجح؟</td><td>الأدلة السابقة، والتحليل البايزي</td></tr>
<tr><td>هل أُجريت الدراسة جيدًا؟</td><td>التصميم، وخطة الدراسة، وجودة البيانات</td></tr>
</tbody>
</table>
</div>
<p>المراجع:</p>
<ul class="bullets">
<li><span dir="ltr">Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA’s statement on p-values: context, process, and purpose. <em>The American Statistician</em>, 70(2), 129–133.</span></li>
<li><span dir="ltr">Greenland, S., Senn, S. J., Rothman, K. J., Carlin, J. B., Poole, C., Goodman, S. N., &amp; Altman, D. G. (2016). Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. <em>European Journal of Epidemiology</em>, 31(4), 337–350.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/inference/hypothesis-testing/p-value-meaning/">معنى القيمة الاحتمالية</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تُحسب القيمة الاحتمالية كما لو كانت الفرضية الصفرية صحيحة؛ وليست احتمال صحتها</li>
<li>تتوقف نسبة النتائج الكاذبة أيضًا على القوة وعلى المعقولية السابقة</li>
<li>النتيجة التي فيها <span dir="ltr" style="white-space:nowrap">p = 0.05</span> ينجح تكرارها في نحو نصف الحالات فقط، حتى لو كان التقدير صحيحًا تمامًا</li>
<li>0.04 و0.06 دليلان متماثلان تقريبًا</li>
<li>الفحوص المتكررة غير المخطط لها ترفع معدل النتائج الإيجابية الكاذبة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/">→ السابق: اختيار الاختبار الإحصائي الخاطئ</a>
<a class="btn" href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/">التالي: مشكلة المقارنات المتعددة ←</a>
</div>

</div>

</section>
