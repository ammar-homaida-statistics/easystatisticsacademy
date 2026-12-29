---
layout: default
title: "المقارنة المنصفة وقاعدة الخطأ المعياري الواحد"
seo_title: "قاعدة الخطأ المعياري الواحد ومقارنة النماذج"
description: "كيف يصنع الضبط غير المتكافئ فائزًا، وكيف تفضّل قاعدة الخطأ المعياري الواحد النماذج البسيطة، مع قائمة تحقق لمقارنة النماذج وشيفرة R وPython."
permalink: /ar/machine-learning/model-comparison/fair-comparison/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ml-fair-comparison
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 6</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">اختيار النموذج</span>
        <span class="badge">R وPython</span>
      </div>
      <h1>المقارنة المنصفة وقاعدة الخطأ المعياري الواحد</h1>
      <p><a href="/machine-learning/model-comparison/fair-comparison/" lang="en" dir="ltr">English version</a></p>
      <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
      <p class="lead">تفوز طريقة جديدة على طريقة قديمة. وقبل أن تصدق ذلك اسأل هل كانت للاثنتين الفرصة نفسها.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/model-comparison/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/machine-learning/">قسم تعلم الآلة</a>
      </div>
      <p class="muted-mini">يستعمل المثال سرعات 50 سيارة ومسافات توقفها، وهي مجموعة بيانات مدمجة في R.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) محاولات أكثر، حظ أكثر</h2>
  </div>

  <p>لنفترض أن الطريقتين A وB متساويتان في الجودة. جُرّبت A مرة واحدة بإعداداتها الافتراضية، وجُرّبت B بخمسين إعدادًا وعُرضت أفضل نتائجها. إذا كانت النتائج وعددها 51 مستقلة ولها التوزيع نفسه من دون تساوٍ، فازت B باحتمال <span dir="ltr" style="white-space:nowrap">50/51</span>، أي <span dir="ltr" style="white-space:nowrap">98%</span>. وليس في B ما هو أفضل سوى عدد المحاولات.</p>

  <p>ويسهل حساب حجم المكسب الوهمي. مع دقة حقيقية <span dir="ltr" style="white-space:nowrap">80%</span> و500 حالة تحقق يكون الخطأ المعياري لكل نتيجة 1.8 نقطة:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الدقة المتوقعة لأفضل نموذج بين نماذج متساوية">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">محاولات مستقلة</th><th scope="col">الدقة المتوقعة للأفضل</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td><span dir="ltr">80.0%</span></td></tr>
        <tr><th scope="row">5</th><td><span dir="ltr">82.1%</span></td></tr>
        <tr><th scope="row">20</th><td><span dir="ltr">83.3%</span></td></tr>
        <tr><th scope="row">50</th><td><span dir="ltr">83.9%</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>ونتائج الإعدادات في الواقع مترابطة، ولذلك يكون المكسب أصغر عادة، لكنه لا يختفي. والعلاج أن تنال الطريقتان جهد البحث نفسه، وأن تُقارنا على بيانات لم تشارك في البحث. ويحقق <a href="/ar/machine-learning/cross-validation/nested-cross-validation/">التحقق المتقاطع المتداخل</a> الأمرين.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) قاعدة الخطأ المعياري الواحد</h2>
  </div>

  <p>كثيرًا ما تكون لعدة نماذج أخطاء متقاربة جدًا، وتعود أصغر قيمة جزئيًا إلى الحظ. ولذلك اقترح بريمان وزملاؤه <span dir="ltr" style="white-space:nowrap">(1984)</span> لأشجار القرار قاعدة شاع استعمالها:</p>

  <ol class="bullets">
    <li>حدّد النموذج ذا أصغر خطأ في التحقق المتقاطع.</li>
    <li>أضف إلى خطئه خطأً معياريًا واحدًا. وهذا هو الحد.</li>
    <li>خذ أبسط نموذج لا يتجاوز خطؤه هذا الحد.</li>
  </ol>

  <p>للسيارات الخمسين تتنبأ كثيرات حدود من الدرجة 1 إلى 6 بمسافة التوقف (بالقدم) من السرعة، بالطيات العشر نفسها:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="أخطاء التحقق المتقاطع لستة كثيرات حدود">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">الدرجة</th><th scope="col">الخطأ</th><th scope="col">الخطأ المعياري</th><th scope="col">الخطأ ناقص الأفضل</th><th scope="col">خطؤه المعياري</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td><span dir="ltr">235.0</span></td><td><span dir="ltr">59.9</span></td><td><span dir="ltr">2.9</span></td><td><span dir="ltr">13.4</span></td></tr>
        <tr><th scope="row">2</th><td><span dir="ltr">232.0</span></td><td><span dir="ltr">61.4</span></td><td><span dir="ltr">0.0</span></td><td><span dir="ltr">—</span></td></tr>
        <tr><th scope="row">3</th><td><span dir="ltr">241.4</span></td><td><span dir="ltr">64.3</span></td><td><span dir="ltr">9.3</span></td><td><span dir="ltr">5.5</span></td></tr>
        <tr><th scope="row">4</th><td><span dir="ltr">246.2</span></td><td><span dir="ltr">59.3</span></td><td><span dir="ltr">14.2</span></td><td><span dir="ltr">14.4</span></td></tr>
        <tr><th scope="row">5</th><td><span dir="ltr">281.1</span></td><td><span dir="ltr">64.8</span></td><td><span dir="ltr">49.0</span></td><td><span dir="ltr">36.2</span></td></tr>
        <tr><th scope="row">6</th><td><span dir="ltr">325.4</span></td><td><span dir="ltr">84.6</span></td><td><span dir="ltr">93.3</span></td><td><span dir="ltr">72.5</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>للدرجة 2 أصغر خطأ. والحد <span dir="ltr" style="white-space:nowrap">232.0 + 61.4 = 293.4</span>، ويبقى الخط المستقيم دونه بكثير. فتختار القاعدة الدرجة 1.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) ما تستطيعه القاعدة وما لا تستطيعه</h2>
  </div>

  <ul class="bullets">
    <li>هي عُرف لا اختبار. فالدرجة 5 أيضًا دون الحد، مع أن خطأها أكبر من أصغر خطأ بنحو الخمس.</li>
    <li>خطؤها المعياري يصف نموذجًا واحدًا لا فرقًا. فالنماذج الستة كلها تتعثر عند السيارات نفسها، كما في الدرس 2، ولذلك يكون العمود المزدوج أكثر إفادة: يختلف الخط المستقيم والقطع المكافئ بمقدار 2.9 بخطأ معياري قدره 13.4.</li>
    <li>الخطآن المعياريان كلاهما تقريبيان، لأن الطيات تتشارك حالات التدريب.</li>
    <li>لا تستعمل القاعدة حين لا يهمك إلا خطأ التنبؤ. فالنموذج ذو أصغر خطأ هو عندئذ الخيار الطبيعي، وليست للبساطة قيمة بذاتها.</li>
  </ul>

  <p>والمعرفة بالموضوع تأتي أولًا. فالفيزياء توحي بأن مسافة الكبح تنمو مع مربع السرعة، وهذا سبب أفضل لاختيار منحنٍ من فرق قدره 2.9.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) الحساب في R وPython</h2>
  </div>

  <div class="clab"><div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>speed &lt;- cars$speed
dist &lt;- cars$dist
fold &lt;- rep(1:10, 5)               # the same ten folds for every model
x &lt;- (speed - 15) / 10

mse &lt;- matrix(NA, 10, 6)           # one row per fold, one column per degree
for (degree in 1:6) {
  X &lt;- outer(x, 0:degree, "^")
  for (f in 1:10) {
    test &lt;- fold == f
    b &lt;- lm.fit(X[!test, ], dist[!test])$coefficients
    mse[f, degree] &lt;- mean((dist[test] - X[test, ] %*% b)^2)
  }
}

error &lt;- colMeans(mse)
se &lt;- apply(mse, 2, sd) / sqrt(10)
best &lt;- which.min(error)
limit &lt;- error[best] + se[best]
gap &lt;- mse - mse[, best]           # differences from the best model, fold by fold
se_gap &lt;- apply(gap, 2, sd) / sqrt(10)
for (d in 1:6) {
  cat(d, sprintf("%.1f %.1f %.1f %.1f", error[d], se[d], mean(gap[, d]), se_gap[d]), "\n")
}
cat("best:", best, sprintf("limit: %.1f", limit), "chosen:", which(error &lt;= limit)[1], "\n")</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np

# Speed (mph) and stopping distance (ft) of 50 cars
speed = np.repeat([4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25],
                  [2, 2, 1, 1, 3, 2, 4, 4, 4, 3, 2, 3, 4, 3, 5, 1, 1, 4, 1])
dist = np.array([2, 10, 4, 22, 16, 10, 18, 26, 34, 17, 28, 14, 20, 24, 28, 26, 34,
                 34, 46, 26, 36, 60, 80, 20, 26, 54, 32, 40, 32, 40, 50, 42, 56, 76,
                 84, 36, 46, 68, 32, 48, 52, 56, 64, 66, 54, 70, 92, 93, 120, 85])
fold = np.arange(50) % 10          # the same ten folds for every model
x = (speed - 15) / 10

mse = np.empty((10, 6))            # one row per fold, one column per degree
for degree in range(1, 7):
    X = np.vander(x, degree + 1, increasing=True)
    for f in range(10):
        test = fold == f
        b = np.linalg.lstsq(X[~test], dist[~test], rcond=None)[0]
        mse[f, degree - 1] = np.mean((dist[test] - X[test] @ b)**2)

error = mse.mean(axis=0)
se = mse.std(axis=0, ddof=1) / np.sqrt(10)
best = np.argmin(error)
limit = error[best] + se[best]
gap = mse - mse[:, [best]]         # differences from the best model, fold by fold
se_gap = gap.std(axis=0, ddof=1) / np.sqrt(10)
for d in range(6):
    print(d + 1, f"{error[d]:.1f} {se[d]:.1f} {gap[:, d].mean():.1f} {se_gap[d]:.1f}")
print("best:", best + 1, f"limit: {limit:.1f}", "chosen:", np.argmax(error &lt;= limit) + 1)</code></pre>
    </div>
  </div>
  <p class="clab-output-label">المخرجات (Python؛ وتطبع R القيم نفسها)</p>
<pre class="clab-output" tabindex="0"><code>1 235.0 59.9 2.9 13.4
2 232.0 61.4 0.0 0.0
3 241.4 64.3 9.3 5.5
4 246.2 59.3 14.2 14.4
5 281.1 64.8 49.0 36.2
6 325.4 84.6 93.3 72.5
best: 2 limit: 293.4 chosen: 1</code></pre></div>

  <p>السيارات مرتبة بحسب السرعة، ولذلك توزّع الطيات المتعاقبة من 1 إلى 10 السرعات توزيعًا متوازنًا. أما في بياناتك فوزّع الطيات عشوائيًا.</p>

  <p>حمّل النصين البرمجيين: <a href="/machine-learning/model-comparison/fair-comparison/one-se.R" download dir="ltr">one-se.R</a> و<a href="/machine-learning/model-comparison/fair-comparison/one-se.py" download dir="ltr">one-se.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) قائمة تحقق لمقارنة منصفة</h2>
  </div>

  <ul class="bullets">
    <li>الحالات نفسها، والتقسيم أو الطيات نفسها، والمقياس نفسه لكل النماذج.</li>
    <li>المعلومات نفسها: لا يرى نموذج متنبئًا حُجب عن غيره، إلا إذا كان ذلك هو السؤال.</li>
    <li>جهد البحث نفسه عن الإعدادات، وكذلك لخط الأساس.</li>
    <li>المعالجة المسبقة داخل جزء التدريب، كما في درس <a href="/ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/">المعالجة المسبقة داخل التقسيم</a>.</li>
    <li>الفرق مع عدم يقينه، لا قيمتان منفصلتان.</li>
    <li>عدد النماذج والإعدادات التي جُرّبت، ومنها ما فشل.</li>
    <li>حكم على الأهمية العملية للمكسب.</li>
  </ul>

</section>

<section class="section">
  <div class="section-head">
    <h2>المراجع</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Breiman L, Friedman JH, Olshen RA, Stone CJ (1984). <em>Classification and Regression Trees</em>. Wadsworth.</span></li>
    <li><span dir="ltr">R documentation: ?cars (speed and stopping distances of cars).</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>كشف المقارنة ذات الجهد غير المتكافئ</li>
        <li>تطبيق قاعدة الخطأ المعياري الواحد</li>
        <li>بيان حدود القاعدة</li>
        <li>فحص مقارنة منشورة بقائمة تحقق</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/modeling/case-study/">دراسة حالة: نموذج يُختبر على أعشاش جديدة</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/model-comparison/paired-comparison/">الدرس 2: مقارنة نموذجين على الحالات نفسها</a></div>
      </div>
    </div>
  </div>
</section>

<script src="/js/code-lab.js" defer></script>
