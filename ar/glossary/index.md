---
layout: default
title: "مسرد المصطلحات الإحصائية: عربي–إنجليزي"
description: "مسرد قابل للبحث يضم 139 مصطلحًا إحصائيًا بالعربية والإنجليزية، مع تعريف قصير لكل مصطلح ورابط إلى الدرس الكامل."
permalink: /ar/glossary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: glossary
structured_data: glossary
---

<style>
.esa-gloss-tools{display:grid;gap:.75rem}
.esa-gloss-tools label{display:block;font-weight:700;margin-bottom:.25rem}
.esa-gloss-tools input,.esa-gloss-tools select{width:100%;box-sizing:border-box;min-height:44px;padding:.5rem .7rem;font:inherit;border:1px solid #5b6b7a;border-radius:8px;background:#fff;color:#102a43}
.esa-gloss-tools :focus-visible{outline:3px solid #0b6b67;outline-offset:2px}
.esa-gloss-list{display:grid;gap:.75rem;margin:1rem 0 0}
.esa-gloss-list>div{border:1px solid #dce7ec;border-radius:10px;padding:.8rem 1rem;background:#fff;scroll-margin-top:180px}
.esa-gloss-list>div:target{border-color:#087f7a;box-shadow:0 0 0 2px #087f7a}
.esa-gloss-list dt{font-weight:800;color:#102a43;overflow-wrap:anywhere}
.esa-gloss-list dt span{display:inline-block;font-weight:600;color:#40566b}
.esa-gloss-list dd{margin:.35rem 0 0}
.esa-gloss [hidden]{display:none!important}
@media(min-width:760px){.esa-gloss-tools{grid-template-columns:2fr 1fr}.esa-gloss-list{grid-template-columns:1fr 1fr}}
</style>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row"><span class="badge">مسرد</span><span class="badge">عربي وإنجليزي</span><span class="badge">139 مصطلحًا</span></div>
      <h1>مسرد المصطلحات الإحصائية</h1>
      <p><a href="/glossary/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">تعريفات قصيرة لـ 139 مصطلحًا إحصائيًا، مع الاسم الإنجليزي لكل مصطلح ورابط إلى الدرس الذي يشرحه.</p>
      <p class="muted-mini">التعريفات مختصرة عمدًا. ويعطي الدرس الشروط والصيغ والأمثلة.</p>
      <noscript><p class="muted-mini">يحتاج البحث إلى JavaScript. ومن دونه تُعرض القائمة كاملة.</p></noscript>
    </div>
  </div>
</section>

<div class="esa-gloss" id="esa-gloss" data-locale="ar" data-none="لا يوجد مصطلح مطابق. جرّب كلمة أقصر أو اختر كل الموضوعات.">
<section class="section" id="esa-gloss-controls" hidden>
  <div class="card esa-gloss-tools" role="search" aria-label="البحث في المسرد">
    <div><label for="esa-gloss-q">ابحث عن مصطلح بالعربية أو الإنجليزية</label><input id="esa-gloss-q" type="search" autocomplete="off" maxlength="60" aria-describedby="esa-gloss-status"></div>
    <div><label for="esa-gloss-topic">الموضوع</label><select id="esa-gloss-topic"><option value="">كل الموضوعات</option><option value="foundations">البيانات وتصميم الدراسات</option><option value="descriptive">وصف البيانات</option><option value="probability">الاحتمالات</option><option value="inference">الاستدلال الإحصائي</option><option value="modeling">الانحدار والنماذج</option><option value="theory">نظرية التقدير</option></select></div>
    <div><button class="btn btn-outline" type="button" id="esa-gloss-reset">اعرض كل المصطلحات</button></div>
  </div>
  <p id="esa-gloss-status" role="status" aria-live="polite">عدد المصطلحات المعروضة: 139</p>
</section>


<section class="section" id="topic-foundations" data-topic="foundations">
  <div class="section-head"><h2>البيانات وتصميم الدراسات</h2></div>
  <dl class="esa-gloss-list">
    <div id="population"><dt>المجتمع الإحصائي — <span lang="en" dir="ltr">Population</span></dt><dd>كل الوحدات التي يتناولها السؤال. <a href="/ar/foundations/populations/" aria-label="الدرس: المجتمع الإحصائي">الدرس</a></dd></div>
    <div id="sample"><dt>العيّنة — <span lang="en" dir="ltr">Sample</span></dt><dd>الوحدات التي شوهدت فعلًا. <a href="/ar/foundations/samples/" aria-label="الدرس: العيّنة">الدرس</a></dd></div>
    <div id="parameter"><dt>المعلمة — <span lang="en" dir="ltr">Parameter</span></dt><dd>عدد ثابت يصف مجتمعًا أو نموذجًا، ويكون عادة مجهولًا. <a href="/ar/foundations/parameters/" aria-label="الدرس: المعلمة">الدرس</a></dd></div>
    <div id="statistic"><dt>الإحصاءة — <span lang="en" dir="ltr">Statistic</span></dt><dd>عدد يُحسب من بيانات العيّنة. <a href="/ar/foundations/statistics/" aria-label="الدرس: الإحصاءة">الدرس</a></dd></div>
    <div id="variable"><dt>المتغير — <span lang="en" dir="ltr">Variable</span></dt><dd>خاصية يمكن أن تختلف من وحدة إلى أخرى. <a href="/ar/foundations/variables/" aria-label="الدرس: المتغير">الدرس</a></dd></div>
    <div id="nominal"><dt>المقياس الاسمي — <span lang="en" dir="ltr">Nominal scale</span></dt><dd>فئات بلا ترتيب، مثل فصيلة الدم. <a href="/ar/descriptive/data-variables/nominal-vs-ordinal/" aria-label="الدرس: المقياس الاسمي">الدرس</a></dd></div>
    <div id="ordinal"><dt>المقياس الرتبي — <span lang="en" dir="ltr">Ordinal scale</span></dt><dd>فئات مرتبة دون مسافة محددة بينها. <a href="/ar/descriptive/data-variables/nominal-vs-ordinal/" aria-label="الدرس: المقياس الرتبي">الدرس</a></dd></div>
    <div id="random-sampling"><dt>المعاينة العشوائية — <span lang="en" dir="ltr">Random sampling</span></dt><dd>اختيار الوحدات بعملية عشوائية احتمالاتها معلومة. <a href="/ar/inference/foundations/independence-and-random-sampling/" aria-label="الدرس: المعاينة العشوائية">الدرس</a></dd></div>
    <div id="random-assignment"><dt>التوزيع العشوائي على المجموعات — <span lang="en" dir="ltr">Random assignment</span></dt><dd>استخدام العشوائية لتحديد المعالجة التي تتلقاها كل وحدة. <a href="/ar/foundations/experiments/" aria-label="الدرس: التوزيع العشوائي على المجموعات">الدرس</a></dd></div>
    <div id="observational-study"><dt>الدراسة الرصدية — <span lang="en" dir="ltr">Observational study</span></dt><dd>دراسة لا يحدد فيها الباحث المعالجات. <a href="/ar/foundations/observational-studies/" aria-label="الدرس: الدراسة الرصدية">الدرس</a></dd></div>
    <div id="sampling-bias"><dt>تحيز المعاينة — <span lang="en" dir="ltr">Sampling bias</span></dt><dd>فرق منهجي بين العيّنة والمجتمع سببه طريقة دخول الوحدات إلى العيّنة. <a href="/ar/inference/foundations/sampling-bias-vs-statistical-bias/" aria-label="الدرس: تحيز المعاينة">الدرس</a></dd></div>
    <div id="confounding"><dt>الإرباك — <span lang="en" dir="ltr">Confounding</span></dt><dd>اختلاط الأثر المدروس بأثر سبب مشترك للتعرض والنتيجة. <a href="/ar/modeling/multiple-regression/confounding/" aria-label="الدرس: الإرباك">الدرس</a></dd></div>
    <div id="missing-data"><dt>البيانات المفقودة — <span lang="en" dir="ltr">Missing data</span></dt><dd>قيم كان من المقرر تسجيلها ولم تُسجَّل. <a href="/ar/foundations/missing-data/" aria-label="الدرس: البيانات المفقودة">الدرس</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-descriptive" data-topic="descriptive">
  <div class="section-head"><h2>وصف البيانات</h2></div>
  <dl class="esa-gloss-list">
    <div id="mean"><dt>المتوسط الحسابي — <span lang="en" dir="ltr">Mean</span></dt><dd>مجموع القيم مقسومًا على عددها. <a href="/ar/descriptive/center/arithmetic-mean/" aria-label="الدرس: المتوسط الحسابي">الدرس</a></dd></div>
    <div id="median"><dt>الوسيط — <span lang="en" dir="ltr">Median</span></dt><dd>القيمة الوسطى في البيانات المرتبة، أو متوسط القيمتين الوسطيين. <a href="/ar/descriptive/center/median/" aria-label="الدرس: الوسيط">الدرس</a></dd></div>
    <div id="mode"><dt>المنوال — <span lang="en" dir="ltr">Mode</span></dt><dd>القيمة الأكثر تكرارًا، وقد يكون هناك أكثر من منوال. <a href="/ar/descriptive/center/mode/" aria-label="الدرس: المنوال">الدرس</a></dd></div>
    <div id="trimmed-mean"><dt>المتوسط المشذَّب — <span lang="en" dir="ltr">Trimmed mean</span></dt><dd>المتوسط بعد حذف نسبة ثابتة من أصغر القيم وأكبرها. <a href="/ar/descriptive/center/trimmed-mean/" aria-label="الدرس: المتوسط المشذَّب">الدرس</a></dd></div>
    <div id="weighted-mean"><dt>المتوسط المرجّح — <span lang="en" dir="ltr">Weighted mean</span></dt><dd>متوسط يكون فيه لبعض القيم وزن أكبر من غيرها: مجموع حواصل ضرب الأوزان في القيم مقسومًا على مجموع الأوزان. <a href="/ar/descriptive/center/weighted-mean/" aria-label="الدرس: المتوسط المرجّح">الدرس</a></dd></div>
    <div id="variability"><dt>التشتت — <span lang="en" dir="ltr">Variability</span></dt><dd>مقدار اختلاف القيم بعضها عن بعض. <a href="/ar/descriptive/spread/what-is-variability/" aria-label="الدرس: التشتت">الدرس</a></dd></div>
    <div id="variance"><dt>التباين — <span lang="en" dir="ltr">Variance</span></dt><dd>متوسط مربعات المسافات عن المتوسط. وتُقسم صيغة العيّنة على <span dir="ltr" style="white-space:nowrap">n − 1</span>. <a href="/ar/descriptive/spread/variance/" aria-label="الدرس: التباين">الدرس</a></dd></div>
    <div id="standard-deviation"><dt>الانحراف المعياري — <span lang="en" dir="ltr">Standard deviation</span></dt><dd>الجذر التربيعي للتباين، بوحدات البيانات نفسها. <a href="/ar/descriptive/spread/standard-deviation/" aria-label="الدرس: الانحراف المعياري">الدرس</a></dd></div>
    <div id="range"><dt>المدى — <span lang="en" dir="ltr">Range</span></dt><dd>أكبر قيمة ناقص أصغر قيمة. وهو يميل إلى الازدياد مع حجم العيّنة. <a href="/ar/descriptive/spread/range/" aria-label="الدرس: المدى">الدرس</a></dd></div>
    <div id="iqr"><dt>المدى الربيعي — <span lang="en" dir="ltr">Interquartile range</span></dt><dd>المسافة بين الربيع الأول والربيع الثالث. <a href="/ar/descriptive/spread/interquartile-range/" aria-label="الدرس: المدى الربيعي">الدرس</a></dd></div>
    <div id="coefficient-of-variation"><dt>معامل الاختلاف — <span lang="en" dir="ltr">Coefficient of variation</span></dt><dd>الانحراف المعياري مقسومًا على المتوسط. وليس له وحدة، ويحتاج إلى مقياس له صفر حقيقي. <a href="/ar/descriptive/spread/coefficient-of-variation/" aria-label="الدرس: معامل الاختلاف">الدرس</a></dd></div>
    <div id="percentile"><dt>المئين — <span lang="en" dir="ltr">Percentile</span></dt><dd>قيمة تقع دونها نسبة مئوية معينة من البيانات تقريبًا. <a href="/ar/descriptive/tabular-summaries/cumulative-frequency/" aria-label="الدرس: المئين">الدرس</a></dd></div>
    <div id="skewness"><dt>الالتواء — <span lang="en" dir="ltr">Skewness</span></dt><dd>غياب التماثل: أحد الذيلين أطول أو أثقل من الآخر. <a href="/ar/descriptive/shape/symmetry-and-skewness/" aria-label="الدرس: الالتواء">الدرس</a></dd></div>
    <div id="z-score"><dt>الدرجة المعيارية — <span lang="en" dir="ltr">Z-score</span></dt><dd>بُعد القيمة عن المتوسط مقيسًا بعدد الانحرافات المعيارية. <a href="/ar/descriptive/shape/z-scores/" aria-label="الدرس: الدرجة المعيارية">الدرس</a></dd></div>
    <div id="outlier"><dt>القيمة الشاذة — <span lang="en" dir="ltr">Outlier</span></dt><dd>قيمة بعيدة عن نمط بقية البيانات، وليست خطأً بالضرورة. <a href="/ar/foundations/outliers-conceptual-introduction/" aria-label="الدرس: القيمة الشاذة">الدرس</a></dd></div>
    <div id="histogram"><dt>المدرّج التكراري — <span lang="en" dir="ltr">Histogram</span></dt><dd>رسم يعرض متغيرًا عدديًا بأعمدة فوق فترات. <a href="/ar/descriptive/visualization/histograms/" aria-label="الدرس: المدرّج التكراري">الدرس</a></dd></div>
    <div id="boxplot"><dt>المخطط الصندوقي — <span lang="en" dir="ltr">Boxplot</span></dt><dd>رسم للوسيط والربيعين والقيم الأبعد. <a href="/ar/descriptive/visualization/boxplots/" aria-label="الدرس: المخطط الصندوقي">الدرس</a></dd></div>
    <div id="contingency-table"><dt>جدول التوافق — <span lang="en" dir="ltr">Contingency table</span></dt><dd>جدول تكرارات لتوليفات متغيرين فئويين. <a href="/ar/descriptive/tabular-summaries/contingency-tables/" aria-label="الدرس: جدول التوافق">الدرس</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-probability" data-topic="probability">
  <div class="section-head"><h2>الاحتمالات</h2></div>
  <dl class="esa-gloss-list">
    <div id="sample-space"><dt>فضاء العيّنة — <span lang="en" dir="ltr">Sample space</span></dt><dd>مجموعة كل النتائج الممكنة. <a href="/ar/probability/basics/outcomes-sample-spaces-events/" aria-label="الدرس: فضاء العيّنة">الدرس</a></dd></div>
    <div id="event"><dt>الحدث — <span lang="en" dir="ltr">Event</span></dt><dd>مجموعة من النتائج يُسنَد إليها احتمال. <a href="/ar/probability/basics/outcomes-sample-spaces-events/" aria-label="الدرس: الحدث">الدرس</a></dd></div>
    <div id="independence"><dt>الاستقلال — <span lang="en" dir="ltr">Independence</span></dt><dd>معرفة وقوع أحد الحدثين لا تغيّر احتمال الآخر. <a href="/ar/probability/basics/independence-vs-disjointness/" aria-label="الدرس: الاستقلال">الدرس</a></dd></div>
    <div id="conditional-probability"><dt>الاحتمال الشرطي — <span lang="en" dir="ltr">Conditional probability</span></dt><dd>احتمال حدث بشرط وقوع حدث آخر. <a href="/ar/probability/conditional/what-is-conditional-probability/" aria-label="الدرس: الاحتمال الشرطي">الدرس</a></dd></div>
    <div id="bayes-theorem"><dt>نظرية بايز — <span lang="en" dir="ltr">Bayes’ theorem</span></dt><dd>قاعدة تحوّل <span dir="ltr" style="white-space:nowrap">P(B ∣ A)</span> إلى <span dir="ltr" style="white-space:nowrap">P(A ∣ B)</span> بالاستعانة بالاحتمال القبلي للحدث <span dir="ltr" style="white-space:nowrap">A</span>. <a href="/ar/probability/conditional/bayes-theorem/" aria-label="الدرس: نظرية بايز">الدرس</a></dd></div>
    <div id="random-variable"><dt>المتغير العشوائي — <span lang="en" dir="ltr">Random variable</span></dt><dd>قاعدة تُسنِد عددًا إلى كل نتيجة. <a href="/ar/probability/random-variables/what-is-a-random-variable/" aria-label="الدرس: المتغير العشوائي">الدرس</a></dd></div>
    <div id="cdf"><dt>دالة التوزيع التراكمي — <span lang="en" dir="ltr">Cumulative distribution function</span></dt><dd><span dir="ltr" style="white-space:nowrap">F(x) = P(X ≤ x)</span>، أي احتمال قيمة لا تتجاوز <span dir="ltr" style="white-space:nowrap">x</span>. <a href="/ar/probability/random-variables/cumulative-distribution-function/" aria-label="الدرس: دالة التوزيع التراكمي">الدرس</a></dd></div>
    <div id="expected-value"><dt>القيمة المتوقعة — <span lang="en" dir="ltr">Expected value</span></dt><dd>متوسط المتغير العشوائي المرجّح بالاحتمالات، إن وُجد. <a href="/ar/probability/random-variables/expectation/" aria-label="الدرس: القيمة المتوقعة">الدرس</a></dd></div>
    <div id="covariance"><dt>التغاير — <span lang="en" dir="ltr">Covariance</span></dt><dd>القيمة المتوقعة لحاصل ضرب انحرافي متغيرين عن متوسطيهما. <a href="/ar/probability/expectation-variance/covariance/" aria-label="الدرس: التغاير">الدرس</a></dd></div>
    <div id="correlation"><dt>الارتباط — <span lang="en" dir="ltr">Correlation</span></dt><dd>التغاير مقسومًا على الانحرافين المعياريين، ويقيس العلاقة الخطية من <span dir="ltr" style="white-space:nowrap">−1</span> إلى 1. <a href="/ar/probability/expectation-variance/correlation/" aria-label="الدرس: الارتباط">الدرس</a></dd></div>
    <div id="normal-distribution"><dt>التوزيع الطبيعي — <span lang="en" dir="ltr">Normal distribution</span></dt><dd>توزيع متماثل على شكل جرس يحدده متوسطه وتباينه. <a href="/ar/probability/distributions/normal-distribution/" aria-label="الدرس: التوزيع الطبيعي">الدرس</a></dd></div>
    <div id="binomial-distribution"><dt>التوزيع ذو الحدين — <span lang="en" dir="ltr">Binomial distribution</span></dt><dd>عدد النجاحات في عدد ثابت من المحاولات المستقلة ذات الاحتمال نفسه. <a href="/ar/probability/distributions/binomial-distribution/" aria-label="الدرس: التوزيع ذو الحدين">الدرس</a></dd></div>
    <div id="law-of-large-numbers"><dt>قانون الأعداد الكبيرة — <span lang="en" dir="ltr">Law of large numbers</span></dt><dd>يقترب متوسط السحوبات المستقلة من القيمة المتوقعة كلما كبر <span dir="ltr" style="white-space:nowrap">n</span>، إن وُجدت هذه القيمة. <a href="/ar/probability/lln-clt/law-of-large-numbers/" aria-label="الدرس: قانون الأعداد الكبيرة">الدرس</a></dd></div>
    <div id="central-limit-theorem"><dt>نظرية النهاية المركزية — <span lang="en" dir="ltr">Central limit theorem</span></dt><dd>للسحوبات المستقلة ذات التباين المنتهي يصبح متوسط العيّنة المعيَّر طبيعيًا تقريبًا كلما كبر <span dir="ltr" style="white-space:nowrap">n</span>. <a href="/ar/probability/lln-clt/central-limit-theorem/" aria-label="الدرس: نظرية النهاية المركزية">الدرس</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-inference" data-topic="inference">
  <div class="section-head"><h2>الاستدلال الإحصائي</h2></div>
  <dl class="esa-gloss-list">
    <div id="estimator"><dt>المقدِّر — <span lang="en" dir="ltr">Estimator</span></dt><dd>قاعدة تحسب تقديرًا من أي عيّنة ممكنة. <a href="/ar/inference/foundations/estimators-vs-estimates/" aria-label="الدرس: المقدِّر">الدرس</a></dd></div>
    <div id="estimate"><dt>التقدير — <span lang="en" dir="ltr">Estimate</span></dt><dd>العدد الذي تعطيه القاعدة للعيّنة المشاهدة. <a href="/ar/inference/foundations/estimators-vs-estimates/" aria-label="الدرس: التقدير">الدرس</a></dd></div>
    <div id="sampling-distribution"><dt>توزيع المعاينة — <span lang="en" dir="ltr">Sampling distribution</span></dt><dd>توزيع إحصاءة عبر عيّنات متكررة من الحجم نفسه. <a href="/ar/probability/sampling-distributions/what-is-a-sampling-distribution/" aria-label="الدرس: توزيع المعاينة">الدرس</a></dd></div>
    <div id="standard-error"><dt>الخطأ المعياري — <span lang="en" dir="ltr">Standard error</span></dt><dd>الانحراف المعياري لتوزيع معاينة إحصاءة، أو تقدير له. <a href="/ar/inference/foundations/standard-error-unit-of-uncertainty/" aria-label="الدرس: الخطأ المعياري">الدرس</a></dd></div>
    <div id="confidence-interval"><dt>فترة الثقة — <span lang="en" dir="ltr">Confidence interval</span></dt><dd>فترة تنتجها طريقة تغطي المعلمة في نسبة محددة من العيّنات المتكررة. <a href="/ar/inference/confidence-intervals/what-is-a-confidence-interval/" aria-label="الدرس: فترة الثقة">الدرس</a></dd></div>
    <div id="margin-of-error"><dt>هامش الخطأ — <span lang="en" dir="ltr">Margin of error</span></dt><dd>نصف عرض فترة الثقة المتماثلة. <a href="/ar/inference/confidence-intervals/interval-blueprint-estimate-plus-minus/" aria-label="الدرس: هامش الخطأ">الدرس</a></dd></div>
    <div id="critical-value"><dt>القيمة الحرجة — <span lang="en" dir="ltr">Critical value</span></dt><dd>مئين من توزيع مرجعي يحدد عرض الفترة أو حدّ رفض الفرضية. <a href="/ar/inference/confidence-intervals/critical-values-z-and-t/" aria-label="الدرس: القيمة الحرجة">الدرس</a></dd></div>
    <div id="confidence-level"><dt>مستوى الثقة — <span lang="en" dir="ltr">Confidence level</span></dt><dd>نسبة العيّنات المتكررة التي تغطي فيها طريقة الفترة المعلمة، إذا تحققت افتراضاتها. <a href="/ar/inference/confidence-intervals/critical-values-z-and-t/" aria-label="الدرس: مستوى الثقة">الدرس</a></dd></div>
    <div id="coverage"><dt>احتمال التغطية — <span lang="en" dir="ltr">Coverage probability</span></dt><dd>النسبة الفعلية للعيّنات التي تحتوي فيها الفترة على المعلمة. وقد تختلف عن المستوى المعلن إذا لم يتحقق افتراض. <a href="/ar/inference/confidence-intervals/what-is-a-confidence-interval/" aria-label="الدرس: احتمال التغطية">الدرس</a></dd></div>
    <div id="null-hypothesis"><dt>الفرضية الصفرية — <span lang="en" dir="ltr">Null hypothesis</span></dt><dd>العبارة المتعلقة بالمعلمة التي يقيّمها الاختبار. <a href="/ar/inference/hypothesis-testing/null-and-alternative/" aria-label="الدرس: الفرضية الصفرية">الدرس</a></dd></div>
    <div id="alternative-hypothesis"><dt>الفرضية البديلة — <span lang="en" dir="ltr">Alternative hypothesis</span></dt><dd>قيم المعلمة التي تبحث الدراسة عن دليل لصالحها ضد الفرضية الصفرية، في الاتجاهين أو في اتجاه محدد مسبقًا. <a href="/ar/inference/hypothesis-testing/null-and-alternative/" aria-label="الدرس: الفرضية البديلة">الدرس</a></dd></div>
    <div id="test-statistic"><dt>إحصائية الاختبار — <span lang="en" dir="ltr">Test statistic</span></dt><dd>عدد يُحسب من العيّنة ويكون توزيعه معلومًا إذا صحّت الفرضية الصفرية والافتراضات. <a href="/ar/inference/hypothesis-testing/test-statistic-standardization/" aria-label="الدرس: إحصائية الاختبار">الدرس</a></dd></div>
    <div id="p-value"><dt>القيمة الاحتمالية — <span lang="en" dir="ltr">P-value</span></dt><dd>احتمال نتيجة متطرفة بقدر النتيجة المشاهدة أو أكثر، محسوبًا تحت الفرضية الصفرية والنموذج. <a href="/ar/inference/hypothesis-testing/p-value-meaning/" aria-label="الدرس: القيمة الاحتمالية">الدرس</a></dd></div>
    <div id="significance-level"><dt>مستوى الدلالة — <span lang="en" dir="ltr">Significance level</span></dt><dd>أكبر احتمال مقبول للخطأ من النوع الأول، ويُحدَّد قبل الاطلاع على البيانات. <a href="/ar/inference/hypothesis-testing/significance-level-alpha/" aria-label="الدرس: مستوى الدلالة">الدرس</a></dd></div>
    <div id="one-sided-test"><dt>الاختبار أحادي الطرف — <span lang="en" dir="ltr">One-sided test</span></dt><dd>اختبار لا يحتسب الدليل إلا في اتجاه واحد. ويجب اختيار الاتجاه قبل رؤية البيانات. <a href="/ar/inference/hypothesis-testing/one-sided-vs-two-sided/" aria-label="الدرس: الاختبار أحادي الطرف">الدرس</a></dd></div>
    <div id="type-1-error"><dt>الخطأ من النوع الأول — <span lang="en" dir="ltr">Type I error</span></dt><dd>رفض فرضية صفرية صحيحة. <a href="/ar/inference/hypothesis-testing/type1-type2-errors/" aria-label="الدرس: الخطأ من النوع الأول">الدرس</a></dd></div>
    <div id="type-2-error"><dt>الخطأ من النوع الثاني — <span lang="en" dir="ltr">Type II error</span></dt><dd>عدم رفض فرضية صفرية خاطئة. <a href="/ar/inference/hypothesis-testing/type1-type2-errors/" aria-label="الدرس: الخطأ من النوع الثاني">الدرس</a></dd></div>
    <div id="power"><dt>القوة الإحصائية — <span lang="en" dir="ltr">Statistical power</span></dt><dd>احتمال رفض الفرضية الصفرية عندما تصح فرضية بديلة محددة. <a href="/ar/inference/power-sample-size/what-is-statistical-power/" aria-label="الدرس: القوة الإحصائية">الدرس</a></dd></div>
    <div id="effect-size"><dt>حجم الأثر — <span lang="en" dir="ltr">Effect size</span></dt><dd>مقدار الفرق أو العلاقة، بالوحدات الأصلية أو المعيارية. <a href="/ar/inference/power-sample-size/effect-size-and-practical-importance/" aria-label="الدرس: حجم الأثر">الدرس</a></dd></div>
    <div id="minimum-important-difference"><dt>الحد الأدنى للفرق المهم — <span lang="en" dir="ltr">Minimum important difference</span></dt><dd>أصغر أثر يهمّ في الواقع العملي، ويحدده خبراء المجال لا البيانات. <a href="/ar/inference/hypothesis-testing/practical-significance/" aria-label="الدرس: الحد الأدنى للفرق المهم">الدرس</a></dd></div>
    <div id="degrees-of-freedom"><dt>درجات الحرية — <span lang="en" dir="ltr">Degrees of freedom</span></dt><dd>عدد المعلومات المستقلة المتبقية لتقدير التشتت. <a href="/ar/probability/sampling-distributions/t-distribution-and-t-test/" aria-label="الدرس: درجات الحرية">الدرس</a></dd></div>
    <div id="paired-data"><dt>البيانات المزدوجة — <span lang="en" dir="ltr">Paired data</span></dt><dd>قياسان مرتبطان، مثل قياسَي ما قبل وما بعد لشخص واحد. وتُحلَّل الفروق بينهما. <a href="/ar/inference/confidence-intervals/ci-for-paired-mean-difference/" aria-label="الدرس: البيانات المزدوجة">الدرس</a></dd></div>
    <div id="design-effect"><dt>أثر التصميم — <span lang="en" dir="ltr">Design effect</span></dt><dd>تباين التقدير بتصميم المعاينة الفعلي مقسومًا على تباينه بمعاينة عشوائية بسيطة بالحجم نفسه. <a href="/ar/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/" aria-label="الدرس: أثر التصميم">الدرس</a></dd></div>
    <div id="anova"><dt>تحليل التباين — <span lang="en" dir="ltr">Analysis of variance</span></dt><dd>مقارنة عدة متوسطات من خلال التباين بين المجموعات وداخلها. <a href="/ar/inference/classical-tests/one-way-anova-f-test/" aria-label="الدرس: تحليل التباين">الدرس</a></dd></div>
    <div id="multiple-testing"><dt>الاختبارات المتعددة — <span lang="en" dir="ltr">Multiple testing</span></dt><dd>إجراء اختبارات كثيرة، مما يزيد احتمال نتيجة إيجابية كاذبة واحدة على الأقل. <a href="/ar/inference/interpretation-reporting/multiple-testing-and-false-positives/" aria-label="الدرس: الاختبارات المتعددة">الدرس</a></dd></div>
    <div id="false-discovery-rate"><dt>معدل الاكتشافات الكاذبة — <span lang="en" dir="ltr">False discovery rate</span></dt><dd>النسبة المتوقعة للرفض الخاطئ بين كل حالات الرفض، وتُعد 0 إذا لم يُرفض شيء. <a href="/ar/inference/interpretation-reporting/multiple-testing-and-false-positives/" aria-label="الدرس: معدل الاكتشافات الكاذبة">الدرس</a></dd></div>
    <div id="bootstrap"><dt>بوتستراب — <span lang="en" dir="ltr">Bootstrap</span></dt><dd>تقدير عدم اليقين بإعادة المعاينة من البيانات المشاهدة مع الإرجاع. <a href="/ar/inference/assumptions-robustness/bootstrap-as-robust-tool/" aria-label="الدرس: بوتستراب">الدرس</a></dd></div>
    <div id="permutation-test"><dt>اختبار التباديل — <span lang="en" dir="ltr">Permutation test</span></dt><dd>يقارن النتيجة المشاهدة بالنتائج بعد تبديل أسماء المجموعات بكل الطرق الممكنة أو بطرق عشوائية كثيرة. <a href="/ar/code-lab/advanced/resampling/permutation-test/" aria-label="الدرس: اختبار التباديل">الدرس</a></dd></div>
    <div id="robustness"><dt>الحصانة — <span lang="en" dir="ltr">Robustness</span></dt><dd>ضآلة تغيّر نتائج الطريقة عند الإخلال المعتدل بافتراضاتها. <a href="/ar/inference/assumptions-robustness/assumptions-vs-robustness-mindset/" aria-label="الدرس: الحصانة">الدرس</a></dd></div>
    <div id="risk-ratio"><dt>نسبة الخطر — <span lang="en" dir="ltr">Risk ratio</span></dt><dd>احتمال النتيجة في مجموعة مقسومًا على احتمالها في مجموعة أخرى. <a href="/ar/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/" aria-label="الدرس: نسبة الخطر">الدرس</a></dd></div>
    <div id="e-value"><dt>القيمة E — <span lang="en" dir="ltr">E-value</span></dt><dd>أصغر نسبة خطر يحتاج إليها سبب مشترك غير مقيس، بالقدر نفسه مع التعرض ومع النتيجة، ليفسر الارتباط المشاهد كله. <a href="/ar/applied-statistics/practice/understanding-limitations/" aria-label="الدرس: القيمة E">الدرس</a></dd></div>
    <div id="reproducibility"><dt>قابلية إعادة الإنتاج — <span lang="en" dir="ltr">Reproducibility</span></dt><dd>تعطي البيانات نفسها والشيفرة نفسها الأعداد نفسها. ولا يعني ذلك أن التحليل صحيح. <a href="/ar/applied-statistics/reporting/transparency-and-reproducibility/" aria-label="الدرس: قابلية إعادة الإنتاج">الدرس</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-modeling" data-topic="modeling">
  <div class="section-head"><h2>الانحدار والنماذج</h2></div>
  <dl class="esa-gloss-list">
    <div id="regression"><dt>الانحدار — <span lang="en" dir="ltr">Regression</span></dt><dd>نموذج لكيفية تغيّر متوسط النتيجة مع المتنبئات. <a href="/ar/modeling/simple-linear-regression/what-is-regression/" aria-label="الدرس: الانحدار">الدرس</a></dd></div>
    <div id="regression-to-the-mean"><dt>الانحدار نحو المتوسط — <span lang="en" dir="ltr">Regression to the mean</span></dt><dd>تميل الوحدات المختارة لقيمة أولى متطرفة إلى الاقتراب من المتوسط في القياس التالي، حتى من دون أي معالجة. <a href="/ar/applied-statistics/common-mistakes/overinterpretation-of-results/" aria-label="الدرس: الانحدار نحو المتوسط">الدرس</a></dd></div>
    <div id="slope"><dt>الميل — <span lang="en" dir="ltr">Slope</span></dt><dd>الفرق في متوسط النتيجة المقابل لفرق وحدة واحدة في المتنبئ. <a href="/ar/modeling/simple-linear-regression/slope/" aria-label="الدرس: الميل">الدرس</a></dd></div>
    <div id="intercept"><dt>الحد الثابت — <span lang="en" dir="ltr">Intercept</span></dt><dd>متوسط النتيجة عندما تساوي كل المتنبئات 0. <a href="/ar/modeling/simple-linear-regression/intercept/" aria-label="الدرس: الحد الثابت">الدرس</a></dd></div>
    <div id="residual"><dt>البقية — <span lang="en" dir="ltr">Residual</span></dt><dd>القيمة المشاهدة ناقص القيمة الملائَمة. <a href="/ar/modeling/simple-linear-regression/residuals/" aria-label="الدرس: البقية">الدرس</a></dd></div>
    <div id="least-squares"><dt>المربعات الصغرى — <span lang="en" dir="ltr">Least squares</span></dt><dd>اختيار المعاملات التي تجعل مجموع مربعات البواقي أصغر ما يمكن. <a href="/ar/modeling/simple-linear-regression/least-squares/" aria-label="الدرس: المربعات الصغرى">الدرس</a></dd></div>
    <div id="r-squared"><dt>معامل التحديد — <span lang="en" dir="ltr">R-squared</span></dt><dd>نسبة تغيّر النتيجة في العيّنة التي يفسرها النموذج الملائَم. <a href="/ar/modeling/simple-linear-regression/r-squared/" aria-label="الدرس: معامل التحديد">الدرس</a></dd></div>
    <div id="prediction-interval"><dt>فترة التنبؤ — <span lang="en" dir="ltr">Prediction interval</span></dt><dd>فترة لمشاهدة جديدة واحدة. وهي أعرض من فترة الثقة للمتوسط عند النقطة نفسها. <a href="/ar/modeling/simple-linear-regression/prediction/" aria-label="الدرس: فترة التنبؤ">الدرس</a></dd></div>
    <div id="extrapolation"><dt>الاستقراء الخارجي — <span lang="en" dir="ltr">Extrapolation</span></dt><dd>التنبؤ خارج مدى البيانات. ولا تستطيع البيانات أن تبيّن هل ما زال النموذج صحيحًا هناك. <a href="/ar/modeling/simple-linear-regression/prediction/" aria-label="الدرس: الاستقراء الخارجي">الدرس</a></dd></div>
    <div id="homoscedasticity"><dt>تجانس التباين — <span lang="en" dir="ltr">Homoscedasticity</span></dt><dd>للأخطاء التباين نفسه عند كل قيم المتنبئات. <a href="/ar/modeling/assumptions/homoscedasticity/" aria-label="الدرس: تجانس التباين">الدرس</a></dd></div>
    <div id="heteroscedasticity"><dt>عدم تجانس التباين — <span lang="en" dir="ltr">Heteroscedasticity</span></dt><dd>يتغير تباين الأخطاء مع المتنبئات أو المتوسط، فقد تكون الاختبارات والفترات المعتادة خاطئة. <a href="/ar/modeling/diagnostics/heteroscedasticity/" aria-label="الدرس: عدم تجانس التباين">الدرس</a></dd></div>
    <div id="leverage"><dt>الرفع — <span lang="en" dir="ltr">Leverage</span></dt><dd>بُعد قيم متنبئات المشاهدة عن مركز بقية المشاهدات، ومن ثم مدى قدرتها على جذب قيمتها الملائَمة. <a href="/ar/modeling/diagnostics/leverage/" aria-label="الدرس: الرفع">الدرس</a></dd></div>
    <div id="cooks-distance"><dt>مسافة كوك — <span lang="en" dir="ltr">Cook’s distance</span></dt><dd>مقياس لمقدار تغيّر كل القيم الملائَمة عند حذف مشاهدة واحدة. <a href="/ar/modeling/diagnostics/cooks-distance/" aria-label="الدرس: مسافة كوك">الدرس</a></dd></div>
    <div id="multicollinearity"><dt>التعددية الخطية — <span lang="en" dir="ltr">Multicollinearity</span></dt><dd>علاقات خطية قوية بين المتنبئات تجعل المعاملات المنفردة غير دقيقة. <a href="/ar/modeling/multiple-regression/multicollinearity/" aria-label="الدرس: التعددية الخطية">الدرس</a></dd></div>
    <div id="variance-inflation-factor"><dt>عامل تضخم التباين — <span lang="en" dir="ltr">Variance inflation factor</span></dt><dd>عدد المرات التي يكبر بها تباين المعامل مقارنةً بحالة عدم ارتباط متنبئه بالمتنبئات الأخرى. <a href="/ar/modeling/multiple-regression/multicollinearity/" aria-label="الدرس: عامل تضخم التباين">الدرس</a></dd></div>
    <div id="dummy-variable"><dt>المتغير الصوري — <span lang="en" dir="ltr">Dummy variable</span></dt><dd>متغير قيمته 0 أو 1 يدل على فئة. ويحتاج عامل عدد فئاته k، مع وجود حد ثابت، إلى متغيرات صورية عددها أقل من k بواحد. <a href="/ar/modeling/multiple-regression/dummy-variables/" aria-label="الدرس: المتغير الصوري">الدرس</a></dd></div>
    <div id="mediator"><dt>المتغير الوسيط — <span lang="en" dir="ltr">Mediator</span></dt><dd>متغير يقع على الطريق من السبب إلى النتيجة. والتعديل به يحذف الجزء من الأثر الذي يمر عبره. <a href="/ar/modeling/multiple-regression/confounding/" aria-label="الدرس: المتغير الوسيط">الدرس</a></dd></div>
    <div id="collider"><dt>المتغير المصادم — <span lang="en" dir="ltr">Collider</span></dt><dd>متغير يؤثر فيه المتنبئ والنتيجة معًا. وقد يُحدث التعديل به ارتباطًا زائفًا. <a href="/ar/modeling/multiple-regression/confounding/" aria-label="الدرس: المتغير المصادم">الدرس</a></dd></div>
    <div id="interaction"><dt>التفاعل — <span lang="en" dir="ltr">Interaction</span></dt><dd>يتوقف أثر متنبئ على قيمة متنبئ آخر. <a href="/ar/modeling/multiple-regression/interactions/" aria-label="الدرس: التفاعل">الدرس</a></dd></div>
    <div id="odds-ratio"><dt>نسبة الأرجحية — <span lang="en" dir="ltr">Odds ratio</span></dt><dd>أرجحية الحدث في مجموعة مقسومة على أرجحيته في مجموعة أخرى. <a href="/ar/modeling/extensions/odds/" aria-label="الدرس: نسبة الأرجحية">الدرس</a></dd></div>
    <div id="logistic-regression"><dt>الانحدار اللوجستي — <span lang="en" dir="ltr">Logistic regression</span></dt><dd>نموذج خطي في لوغاريتم أرجحية نتيجة ثنائية. <a href="/ar/modeling/extensions/logistic-regression/" aria-label="الدرس: الانحدار اللوجستي">الدرس</a></dd></div>
    <div id="link-function"><dt>دالة الربط — <span lang="en" dir="ltr">Link function</span></dt><dd>دالة متوسط النتيجة التي يساويها النموذج الخطي المعمَّم بالمتنبئ الخطي. <a href="/ar/modeling/extensions/link-functions/" aria-label="الدرس: دالة الربط">الدرس</a></dd></div>
    <div id="overdispersion"><dt>فرط التشتت — <span lang="en" dir="ltr">Overdispersion</span></dt><dd>تتغير بيانات العدّ أكثر مما يسمح به النموذج، مثل تباين أكبر من المتوسط في انحدار بواسون. <a href="/ar/modeling/extensions/glm/" aria-label="الدرس: فرط التشتت">الدرس</a></dd></div>
    <div id="robust-standard-error"><dt>الخطأ المعياري الحصين — <span lang="en" dir="ltr">Robust standard error</span></dt><dd>خطأ معياري يبقى صالحًا في العيّنات الكبيرة حين لا يكون تباين الأخطاء ثابتًا. <a href="/ar/modeling/diagnostics/heteroscedasticity/" aria-label="الدرس: الخطأ المعياري الحصين">الدرس</a></dd></div>
    <div id="overfitting"><dt>فرط الملاءمة — <span lang="en" dir="ltr">Overfitting</span></dt><dd>يتبع النموذج ضجيج بياناته فيكون تنبؤه بالبيانات الجديدة أسوأ. <a href="/ar/modeling/model-fit-comparison/overfitting/" aria-label="الدرس: فرط الملاءمة">الدرس</a></dd></div>
    <div id="underfitting"><dt>نقص الملاءمة — <span lang="en" dir="ltr">Underfitting</span></dt><dd>نموذج أبسط من اللازم يفوته من البنية ما يمكن للبيانات أن تُظهره. <a href="/ar/modeling/model-fit-comparison/underfitting/" aria-label="الدرس: نقص الملاءمة">الدرس</a></dd></div>
    <div id="bias-variance-tradeoff"><dt>المفاضلة بين التحيز والتباين — <span lang="en" dir="ltr">Bias–variance tradeoff</span></dt><dd>النماذج البسيطة تخطئ الحقيقة بالطريقة نفسها كل مرة، والمرنة تتغير من عيّنة إلى أخرى. والحجم الأفضل يوازن بينهما. <a href="/ar/modeling/model-fit-comparison/underfitting/" aria-label="الدرس: المفاضلة بين التحيز والتباين">الدرس</a></dd></div>
    <div id="adjusted-r-squared"><dt>معامل التحديد المعدَّل — <span lang="en" dir="ltr">Adjusted R-squared</span></dt><dd>معامل التحديد بعد تصحيحه لعدد المعاملات. ولا يرتفع عند إضافة متنبئ إلا إذا تجاوزت القيمة المطلقة لإحصاءة t له 1. <a href="/ar/modeling/model-fit-comparison/adjusted-r-squared/" aria-label="الدرس: معامل التحديد المعدَّل">الدرس</a></dd></div>
    <div id="nested-models"><dt>نماذج متداخلة — <span lang="en" dir="ltr">Nested models</span></dt><dd>يكون نموذجان متداخلين إذا نتج الأصغر عن الأكبر بقيد، مثل جعل بعض المعاملات أصفارًا. <a href="/ar/courses/regression/module-2/hypothesis-tests-model-comparison/" aria-label="الدرس: نماذج متداخلة">الدرس</a></dd></div>
    <div id="aic"><dt>معيار أكايكي للمعلومات — <span lang="en" dir="ltr">Akaike information criterion</span></dt><dd>يُختصر AIC: مقياس للملاءمة يُضاف إليه 2 لكل معلمة. ويقارن النماذج بحسب جودة تنبؤها المتوقعة ببيانات جديدة. <a href="/ar/modeling/model-fit-comparison/aic-bic/" aria-label="الدرس: معيار أكايكي للمعلومات">الدرس</a></dd></div>
    <div id="bic"><dt>معيار المعلومات البايزي — <span lang="en" dir="ltr">Bayesian information criterion</span></dt><dd>يُختصر BIC: يشبه AIC، لكن كلفة كل معلمة هي لوغاريتم حجم العيّنة، فيفضّل النماذج الأصغر. <a href="/ar/modeling/model-fit-comparison/aic-bic/" aria-label="الدرس: معيار المعلومات البايزي">الدرس</a></dd></div>
    <div id="cross-validation"><dt>التحقق المتقاطع — <span lang="en" dir="ltr">Cross-validation</span></dt><dd>التنبؤ بكل حالة بنموذج لُوئم من دونها، ثم حساب متوسط الأخطاء. <a href="/ar/machine-learning/cross-validation/k-fold-cross-validation/" aria-label="الدرس: التحقق المتقاطع">الدرس</a></dd></div>
    <div id="one-standard-error-rule"><dt>قاعدة الخطأ المعياري الواحد — <span lang="en" dir="ltr">One-standard-error rule</span></dt><dd>اختيار أبسط نموذج لا يزيد خطؤه في التحقق المتقاطع على أصغر خطأ بأكثر من خطأ معياري واحد. <a href="/ar/machine-learning/model-comparison/fair-comparison/" aria-label="الدرس: قاعدة الخطأ المعياري الواحد">الدرس</a></dd></div>
    <div id="data-leakage"><dt>تسرب البيانات — <span lang="en" dir="ltr">Data leakage</span></dt><dd>دخول معلومات من بيانات الاختبار، أو من وقت لاحق للتنبؤ، إلى تدريب النموذج. <a href="/ar/machine-learning/split-and-leakage/types-of-data-leakage/" aria-label="الدرس: تسرب البيانات">الدرس</a></dd></div>
    <div id="baseline-model"><dt>نموذج خط الأساس — <span lang="en" dir="ltr">Baseline model</span></dt><dd>تنبؤ بسيط جدًا، مثل المتوسط أو آخر قيمة، يجب أن يتفوق عليه كل نموذج آخر. <a href="/ar/machine-learning/model-comparison/baselines/" aria-label="الدرس: نموذج خط الأساس">الدرس</a></dd></div>
    <div id="skill-score"><dt>درجة المهارة — <span lang="en" dir="ltr">Skill score</span></dt><dd>النسبة التي يخفض بها النموذج خطأ خط الأساس. الصفر يعني عدم وجود مكسب، والقيمة السالبة تعني أداء أسوأ. <a href="/ar/machine-learning/model-comparison/baselines/" aria-label="الدرس: درجة المهارة">الدرس</a></dd></div>
    <div id="prevalence"><dt>الانتشار — <span lang="en" dir="ltr">Prevalence</span></dt><dd>نسبة الوحدات التي لديها الحالة. <a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="الدرس: الانتشار">الدرس</a></dd></div>
    <div id="sensitivity"><dt>الحساسية — <span lang="en" dir="ltr">Sensitivity</span></dt><dd>نسبة الوحدات التي لديها الحالة ويصنّفها الاختبار أو النموذج موجبة. <a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="الدرس: الحساسية">الدرس</a></dd></div>
    <div id="specificity"><dt>النوعية — <span lang="en" dir="ltr">Specificity</span></dt><dd>نسبة الوحدات التي ليست لديها الحالة ويصنّفها الاختبار أو النموذج سالبة. <a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="الدرس: النوعية">الدرس</a></dd></div>
    <div id="positive-predictive-value"><dt>القيمة التنبؤية الموجبة — <span lang="en" dir="ltr">Positive predictive value</span></dt><dd>نسبة النتائج الموجبة الصحيحة، وتُسمى بالإنجليزية <span dir="ltr">precision</span> أيضًا. وتعتمد على الانتشار. <a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="الدرس: القيمة التنبؤية الموجبة">الدرس</a></dd></div>
    <div id="auc"><dt>المساحة تحت منحنى ROC — <span lang="en" dir="ltr">Area under the ROC curve</span></dt><dd>احتمال أن تحصل حالة عشوائية لديها الصفة على درجة أعلى من حالة عشوائية ليست لديها. ويُحسب التعادل نصفًا. <a href="/ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/" aria-label="الدرس: المساحة تحت منحنى ROC">الدرس</a></dd></div>
    <div id="calibration"><dt>المعايرة — <span lang="en" dir="ltr">Calibration</span></dt><dd>توافق الاحتمالات المتنبأ بها مع النسب المشاهدة: من الحالات التي قُدّر احتمالها بنسبة 20% تحدث النتيجة في نحو 20%. <a href="/ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/" aria-label="الدرس: المعايرة">الدرس</a></dd></div>
    <div id="rmse"><dt>جذر متوسط مربع الخطأ — <span lang="en" dir="ltr">Root mean squared error</span></dt><dd>الجذر التربيعي لمتوسط مربع خطأ التنبؤ، بوحدات النتيجة نفسها. <a href="/ar/machine-learning/evaluation-metrics/mae-and-rmse/" aria-label="الدرس: جذر متوسط مربع الخطأ">الدرس</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-theory" data-topic="theory">
  <div class="section-head"><h2>نظرية التقدير</h2></div>
  <dl class="esa-gloss-list">
    <div id="likelihood"><dt>الإمكان — <span lang="en" dir="ltr">Likelihood</span></dt><dd>احتمال البيانات المشاهدة أو كثافتها بوصفه دالة في المعلمة. <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" aria-label="الدرس: الإمكان">الدرس</a></dd></div>
    <div id="likelihood-ratio"><dt>نسبة الإمكان — <span lang="en" dir="ltr">Likelihood ratio</span></dt><dd>الإمكان عند قيمة للمعلمة مقسومًا على الإمكان عند قيمة أخرى. وتبيّن النسبة كم مرة تفسر الأولى البيانات نفسها أفضل. <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" aria-label="الدرس: نسبة الإمكان">الدرس</a></dd></div>
    <div id="mle"><dt>تقدير الإمكان الأعظم — <span lang="en" dir="ltr">Maximum likelihood estimate</span></dt><dd>قيمة المعلمة ذات الإمكان الأكبر، إن وُجدت. <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/" aria-label="الدرس: تقدير الإمكان الأعظم">الدرس</a></dd></div>
    <div id="invariance"><dt>ثبات تقدير الإمكان الأعظم — <span lang="en" dir="ltr">Invariance of the MLE</span></dt><dd>تقدير الإمكان الأعظم لدالة في معلمة هو تلك الدالة محسوبة عند التقدير. <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/" aria-label="الدرس: ثبات تقدير الإمكان الأعظم">الدرس</a></dd></div>
    <div id="score-function"><dt>دالة الدرجة — <span lang="en" dir="ltr">Score function</span></dt><dd>مشتقة لوغاريتم الإمكان بالنسبة إلى المعلمة. <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/score-function/" aria-label="الدرس: دالة الدرجة">الدرس</a></dd></div>
    <div id="fisher-information"><dt>معلومات فيشر — <span lang="en" dir="ltr">Fisher information</span></dt><dd>تباين الدرجة عند القيمة الحقيقية للمعلمة، بشروط الانتظام. <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/" aria-label="الدرس: معلومات فيشر">الدرس</a></dd></div>
    <div id="identifiability"><dt>قابلية التحديد — <span lang="en" dir="ltr">Identifiability</span></dt><dd>تعطي القيم المختلفة للمعلمة توزيعات مختلفة للبيانات. <a href="/ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/" aria-label="الدرس: قابلية التحديد">الدرس</a></dd></div>
    <div id="estimator-bias"><dt>تحيز المقدِّر — <span lang="en" dir="ltr">Bias of an estimator</span></dt><dd>القيمة المتوقعة للمقدِّر ناقص المعلمة. <a href="/ar/inference/foundations/bias-and-variance-intuition/" aria-label="الدرس: تحيز المقدِّر">الدرس</a></dd></div>
    <div id="mean-squared-error"><dt>متوسط مربع الخطأ — <span lang="en" dir="ltr">Mean squared error</span></dt><dd>تباين المقدِّر مضافًا إليه مربع تحيزه. <a href="/ar/inference/foundations/what-makes-good-estimator/" aria-label="الدرس: متوسط مربع الخطأ">الدرس</a></dd></div>
    <div id="relative-efficiency"><dt>الكفاءة النسبية — <span lang="en" dir="ltr">Relative efficiency</span></dt><dd>نسبة تبايني مقدِّرين غير متحيزين للمعلمة نفسها. وهي تتوقف على النموذج. <a href="/ar/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/" aria-label="الدرس: الكفاءة النسبية">الدرس</a></dd></div>
    <div id="consistency"><dt>الاتساق — <span lang="en" dir="ltr">Consistency</span></dt><dd>يتقارب المقدِّر في الاحتمال إلى المعلمة كلما كبر حجم العيّنة. <a href="/ar/mathematical-statistics/estimator-properties/consistency-basic-idea/" aria-label="الدرس: الاتساق">الدرس</a></dd></div>
    <div id="sufficiency"><dt>الكفاية — <span lang="en" dir="ltr">Sufficiency</span></dt><dd>تكون الإحصاءة كافية إذا كان توزيع البيانات بمعلومية قيمتها لا يتوقف على المعلمة. <a href="/ar/mathematical-statistics/estimator-properties/sufficiency-preview/" aria-label="الدرس: الكفاية">الدرس</a></dd></div>
    <div id="cramer-rao"><dt>حد كرامر–راو الأدنى — <span lang="en" dir="ltr">Cramér–Rao lower bound</span></dt><dd>بشروط الانتظام لا يقل تباين أي مقدِّر غير متحيز عن هذا الحد. <a href="/ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" aria-label="الدرس: حد كرامر–راو الأدنى">الدرس</a></dd></div>
    <div id="asymptotic"><dt>تقاربي — <span lang="en" dir="ltr">Asymptotic</span></dt><dd>يصف النهاية عندما يكبر حجم العيّنة بلا حد. وهو تقريب عند أي عيّنة منتهية. <a href="/ar/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/" aria-label="الدرس: تقاربي">الدرس</a></dd></div>
    <div id="delta-method"><dt>طريقة دلتا — <span lang="en" dir="ltr">Delta method</span></dt><dd>تقرّب تباين دالة ملساء في مقدِّر بمربع المشتقة مضروبًا في تباين المقدِّر. <a href="/ar/mathematical-statistics/asymptotic-theory/delta-method/" aria-label="الدرس: طريقة دلتا">الدرس</a></dd></div>
    <div id="method-of-moments"><dt>طريقة العزوم — <span lang="en" dir="ltr">Method of moments</span></dt><dd>تقدّر المعلمات بمساواة العزوم النظرية بعزوم العيّنة. <a href="/ar/mathematical-statistics/alternative-estimation-methods/method-of-moments/" aria-label="الدرس: طريقة العزوم">الدرس</a></dd></div>
    <div id="shrinkage"><dt>الانكماش — <span lang="en" dir="ltr">Shrinkage</span></dt><dd>تحريك التقدير نحو هدف. وقد يعوّض انخفاض التباين عن التحيز المضاف. <a href="/ar/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/" aria-label="الدرس: الانكماش">الدرس</a></dd></div>
    <div id="posterior-distribution"><dt>التوزيع البعدي — <span lang="en" dir="ltr">Posterior distribution</span></dt><dd>التوزيع الذي يصف عدم اليقين حول معلمة بعد رؤية البيانات، وينتج عن التوزيع القبلي والإمكان. <a href="/ar/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/" aria-label="الدرس: التوزيع البعدي">الدرس</a></dd></div>
    <div id="breakdown-point"><dt>نقطة الانهيار — <span lang="en" dir="ltr">Breakdown point</span></dt><dd>أصغر نسبة من القيم الخاطئة تستطيع أن تنقل التقدير بلا حد. وهي قريبة من 0 للمتوسط ونحو النصف للوسيط. <a href="/ar/mathematical-statistics/alternative-estimation-methods/robustness-preview/" aria-label="الدرس: نقطة الانهيار">الدرس</a></dd></div>
  </dl>
</section>
</div>

<script src="/js/glossary.js" defer></script>
