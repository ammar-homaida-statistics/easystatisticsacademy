---
layout: default
title: "مشكلة المقارنات المتعددة"
description: "لماذا تنتج الاختبارات الكثيرة نتائج إيجابية كاذبة، وأين تختبئ المقارنات، وكيف تعالج بونفيروني وهولم وبنيامين–هوخبرغ القيم الاحتمالية نفسها."
permalink: /ar/applied-statistics/common-mistakes/multiple-comparisons-problem/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mistakes-multiple-comparisons
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 5</span>
      <span class="badge">الأخطاء</span>
      <span class="badge">الاختبارات المتعددة</span>
    </div>

    <h1>مشكلة المقارنات المتعددة</h1>
    <p><a href="/applied-statistics/common-mistakes/multiple-comparisons-problem/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">احتمال الإنذار الكاذب في اختبار واحد 5%. وفي عشرين اختبارًا يكون الاحتمال أكبر بكثير.</p>
    <p class="lead">يبيّن هذا الدرس أين تختبئ الاختبارات الإضافية، ويقارن بين ثلاثة تصحيحات شائعة.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">التالي: سوء تفسير النتائج غير الدالّة ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>كيف يتزايد الخطأ؟</h2>
<p>لنفترض أنه لا يوجد أي أثر وأن كل اختبار يُجرى عند مستوى 5%. إذا كان عدد الاختبارات المستقلة k، فإن احتمال ظهور نتيجة إيجابية كاذبة واحدة على الأقل هو <span dir="ltr" style="white-space:nowrap">1 − 0.95<sup>k</sup></span>:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الاختبارات</th><th scope="col">نتيجة إيجابية كاذبة واحدة على الأقل</th></tr></thead>
<tbody>
<tr><td>1</td><td>5%</td></tr>
<tr><td>5</td><td>23%</td></tr>
<tr><td>10</td><td>40%</td></tr>
<tr><td>20</td><td>64%</td></tr>
<tr><td>100</td><td>99.4%</td></tr>
</tbody>
</table>
</div>
<p>كثيرًا ما تكون الاختبارات الفعلية مترابطة، وعندئذ يكون الاحتمال أصغر في العادة. ولا يمكن أن يتجاوز <span dir="ltr" style="white-space:nowrap">k × 5%</span> مهما كان الترابط.</p>
<h2>أين تختبئ المقارنات؟</h2>
<ul class="bullets">
<li><strong>المجموعات:</strong> 4 مجموعات تعطي 6 أزواج، و6 مجموعات تعطي 15 زوجًا</li>
<li><strong>النتائج المقيسة:</strong> عشرة استبيانات، واحد منها دالّ</li>
<li><strong>المجموعات الجزئية:</strong> الرجال والنساء والشباب وكبار السن، وهكذا</li>
<li><strong>خيارات التحليل:</strong> مع القيم الشاذة أو من دونها، وحدود فصل مختلفة، ومتغيرات مصاحبة مختلفة</li>
<li><strong>مرات الفحص:</strong> إعادة الاختبار بعد كل دفعة جديدة من البيانات</li>
</ul>
<p>وتُحسب أيضًا الاختبارات التي أُجريت ولم تُذكر. فالقارئ الذي يرى نتيجة دالّة واحدة يحتاج إلى أن يعرف أنها أفضل نتيجة من عشرين.</p>
<h2>مثال مشهور</h2>
<p>وضع Bennett وزملاؤه سمكة سلمون ميتة في جهاز تصوير الدماغ وعرضوا عليها صور أشخاص. وقارن التحليل عددًا كبيرًا جدًا من الأحجام الدماغية الصغيرة. ومن دون تصحيح للمقارنات المتعددة بدا بعضها «نشطًا». وبعد التصحيحات المعتادة لم يبقَ أي منها.</p>
<h2>ثلاثة تصحيحات للبيانات نفسها</h2>
<p>تعطي خمسة اختبارات القيم الاحتمالية 0.001 و0.012 و0.021 و0.040 و0.300. وتقارن كل طريقة القيم المرتبة بحدودها الخاصة:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"><span dir="ltr">p</span></th><th scope="col">بونفيروني</th><th scope="col">هولم</th><th scope="col"><span dir="ltr">BH</span></th></tr></thead>
<tbody>
<tr><td>0.001</td><td>0.010 ✓</td><td>0.0100 ✓</td><td>0.01 ✓</td></tr>
<tr><td>0.012</td><td>0.010 ✗</td><td>0.0125 ✓</td><td>0.02 ✓</td></tr>
<tr><td>0.021</td><td>0.010 ✗</td><td>0.0167 ✗</td><td>0.03 ✓</td></tr>
<tr><td>0.040</td><td>0.010 ✗</td><td>0.0250 ✗</td><td>0.04 ✓</td></tr>
<tr><td>0.300</td><td>0.010 ✗</td><td>0.0500 ✗</td><td>0.05 ✗</td></tr>
<tr><td>مجموع ✓</td><td>1</td><td>2</td><td>4</td></tr>
</tbody>
</table>
</div>
<ul class="bullets">
<li>تستخدم طريقة <strong>بونفيروني</strong> الحد <span dir="ltr" style="white-space:nowrap">0.05/5</span> لكل اختبار.</li>
<li>وتستخدم طريقة <strong>هولم</strong> الحد <span dir="ltr" style="white-space:nowrap">0.05/5</span> ثم <span dir="ltr" style="white-space:nowrap">0.05/4</span> ثم <span dir="ltr" style="white-space:nowrap">0.05/3</span> وهكذا، وتتوقف عند أول إخفاق. وهي توفر حماية بونفيروني نفسها، ولا ترفض أقل منها أبدًا.</li>
<li>وتبحث طريقة <strong>بنيامين–هوخبرغ (BH)</strong> عن أكبر رتبة i تحقق <span dir="ltr" style="white-space:nowrap">p ≤ 0.05 × i/5</span>، وترفض ذلك الاختبار وكل الاختبارات ذات القيم الاحتمالية الأصغر.</li>
</ul>
<h2>لا تَعِد هذه الطرق بالشيء نفسه</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الطريقة</th><th scope="col">ما الذي يبقى دون 5%؟</th></tr></thead>
<tbody>
<tr><td>بونفيروني وهولم</td><td>احتمال ظهور <em>أي</em> نتيجة إيجابية كاذبة</td></tr>
<tr><td>بنيامين–هوخبرغ</td><td><em>النسبة</em> المتوقعة للنتائج الإيجابية الكاذبة بين النتائج الدالّة</td></tr>
</tbody>
</table>
</div>
<p>تصلح طريقتا بونفيروني وهولم مهما كان الترابط بين الاختبارات. أما الضمان الأساسي لطريقة بنيامين–هوخبرغ فيحتاج إلى اختبارات مستقلة أو إلى أنواع معينة من الترابط الموجب.</p>
<p>استخدم النوع الأول عندما يكون إنذار كاذب واحد مكلفًا، كما في تجربة تأكيدية. واستخدم الثاني للفرز الأولي، حيث يُعاد فحص النتائج لاحقًا.</p>
<h2>متى يلزم التصحيح؟</h2>
<p>لا توجد قاعدة تناسب كل دراسة. والسؤال المفيد هو: هل سأعلن النجاح إذا كان <em>أي</em> من هذه الاختبارات دالًّا؟ إذا كان الجواب نعم، فهي عائلة واحدة وتحتاج إلى تصحيح. أما نتيجة رئيسة واحدة اختيرت مسبقًا فلا تحتاج إليه.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «اختبرنا 12 نتيجة. وبعد تصحيح هولم بقيت واحدة دالّة. أما النتائج الأخرى فاستكشافية.»</p>
</div>
<p>المراجع:</p>
<ul class="bullets">
<li><span dir="ltr">Holm, S. (1979). A simple sequentially rejective multiple test procedure. <em>Scandinavian Journal of Statistics</em>, 6(2), 65–70.</span></li>
<li><span dir="ltr">Benjamini, Y., &amp; Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. <em>Journal of the Royal Statistical Society, Series B</em>, 57(1), 289–300.</span></li>
<li><span dir="ltr">Bennett, C. M., Baird, A. A., Miller, M. B., &amp; Wolford, G. L. Neural correlates of interspecies perspective taking in the post-mortem Atlantic salmon: an argument for proper multiple comparisons correction. <em>Journal of Serendipitous and Unexpected Results</em>, 1(1), 1–5. (First presented as a poster in 2009.)</span></li>
</ul>
<p>جرّب قيمك الاحتمالية في مختبر درس <a href="/ar/inference/interpretation-reporting/multiple-testing-and-false-positives/">الاختبارات المتعددة والنتائج الإيجابية الكاذبة</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يزداد احتمال النتيجة الإيجابية الكاذبة بسرعة مع عدد الاختبارات</li>
<li>الاختبارات غير المذكورة والخيارات المرنة تُحسب أيضًا</li>
<li>يحمي تصحيح هولم مثل بونفيروني، ولا يرفض أقل منه أبدًا</li>
<li>تضبط طريقة بنيامين–هوخبرغ نسبة متوقعة، لا احتمال وقوع أي خطأ</li>
<li>اذكر عدد الاختبارات التي أُجريت</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">→ السابق: سوء تفسير القيم الاحتمالية</a>
<a class="btn" href="/ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">التالي: سوء تفسير النتائج غير الدالّة ←</a>
</div>

</div>

</section>
