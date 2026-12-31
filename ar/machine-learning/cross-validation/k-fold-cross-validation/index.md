---
layout: default
title: "التحقق المتقاطع بعدد k من الطيات"
description: "كيف يعمل التحقق المتقاطع بعدد k من الطيات، وماذا يقدّر، ولماذا يكبر الخطأ مع الطيات القليلة، وطريقة ترك مشاهدة واحدة، مع شيفرة R وPython."
permalink: /ar/machine-learning/cross-validation/k-fold-cross-validation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: k-fold-cross-validation
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 5</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">الطيات</span>
        <span class="badge">R وPython</span>
      </div>
      <h1>التحقق المتقاطع بعدد k من الطيات</h1>
      <p><a href="/machine-learning/cross-validation/k-fold-cross-validation/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">في التحقق المتقاطع تختبر كلُّ حالة النموذجَ مرة واحدة، ولا تختبر أبدًا نموذجًا سبق أن رآها.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/cross-validation/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/machine-learning/">قسم تعلم الآلة</a>
      </div>
      <p class="muted-mini">قبل أن تبدأ: <a href="/ar/modeling/model-fit-comparison/train-vs-test/">أداء التدريب مقابل أداء الاختبار</a>.</p>
      <noscript><p class="muted-mini">دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) الخطوات</h2>
  </div>

  <p>مجموعة الاختبار الواحدة تهدر البيانات: فحالاتها لا تساعد في ملاءمة النموذج، وتعتمد النتيجة على الحالات التي وقعت فيها. أما التحقق المتقاطع فيستخدم كل الحالات للغرضين معًا، ولكن ليس في الوقت نفسه أبدًا.</p>

  <ol class="bullets">
    <li>قسّم الحالات عشوائيًا إلى k من المجموعات المتقاربة الحجم، وتسمى <strong>الطيات</strong>.</li>
    <li>اترك الطية الأولى جانبًا. لائم النموذج على بقية الطيات، ثم تنبأ بالحالات المتروكة.</li>
    <li>كرّر ذلك مع كل طية. وهكذا يُتنبأ بكل حالة مرة واحدة.</li>
    <li>احسب متوسط أخطاء جميع الحالات.</li>
    <li>لائم النموذج على جميع الحالات. وهذا هو النموذج الذي تستخدمه.</li>
  </ol>

  <p>النماذج التي عددها k في الخطوة 2 ليست إلا أداة للقياس، ثم تُهمَل.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال بعشر حالات</h2>
  </div>

  <p>نقارن بين خط مستقيم وقطع مكافئ ومنحنى من الدرجة الثالثة لعشر نقاط. ويحسب البرنامجان ثلاثة متوسطات لمربع الخطأ: على بيانات التدريب، وبالتحقق المتقاطع بعدد 5 طيات، وبترك حالة واحدة في كل مرة.</p>

<div class="clab">

<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- 1:10
y &lt;- c(2.1, 3.9, 5.2, 7.4, 7.9, 9.6, 9.8, 11.4, 11.1, 12.0)
fold &lt;- rep(1:5, 2)   # with real data: sample(rep(1:5, length.out = n))

for (degree in 1:3) {
  X &lt;- outer(x, 0:degree, "^")   # columns 1, x, x^2, ...
  fit &lt;- lm.fit(X, y)
  error &lt;- numeric(10)
  for (f in 1:5) {
    test &lt;- fold == f
    b &lt;- lm.fit(X[!test, ], y[!test])$coefficients
    error[test] &lt;- y[test] - X[test, ] %*% b
  }
  h &lt;- hat(X, intercept = FALSE)
  cat(degree, sprintf("%.3f", c(mean(fit$residuals^2), mean(error^2),
                                mean((fit$residuals / (1 - h))^2))), "\n")
}</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>1 0.526 0.819 0.920 
2 0.104 0.194 0.177 
3 0.104 0.329 0.264 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np

x = np.arange(1, 11)
y = np.array([2.1, 3.9, 5.2, 7.4, 7.9, 9.6, 9.8, 11.4, 11.1, 12.0])
fold = np.tile(range(1, 6), 2)   # with real data: rng.permutation(np.arange(n) % 5)

for degree in (1, 2, 3):
    X = np.vander(x, degree + 1, increasing=True)   # columns 1, x, x^2, ...
    residual = y - X @ np.linalg.lstsq(X, y)[0]
    error = np.empty(10)
    for f in range(1, 6):
        test = fold == f
        b = np.linalg.lstsq(X[~test], y[~test])[0]
        error[test] = y[test] - X[test] @ b
    h = np.diag(X @ np.linalg.pinv(X))
    print(degree, *(f"{np.mean(e**2):.3f}" for e in (residual, error, residual / (1 - h))))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>1 0.526 0.819 0.920
2 0.104 0.194 0.177
3 0.104 0.329 0.264</code></pre>
  </div>
</div>

</div>
<script src="/js/code-lab.js" defer></script>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="ثلاثة متوسطات لمربع الخطأ لثلاثة منحنيات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>متوسط مربع الخطأ</caption>
      <thead><tr><th scope="col">المنحنى</th><th scope="col">التدريب</th><th scope="col">5 طيات</th><th scope="col">ترك حالة واحدة</th></tr></thead>
      <tbody>
        <tr><th scope="row">خط مستقيم</th><td>0.526</td><td>0.819</td><td>0.920</td></tr>
        <tr><th scope="row">قطع مكافئ</th><td>0.104</td><td>0.194</td><td>0.177</td></tr>
        <tr><th scope="row">درجة ثالثة</th><td>0.104</td><td>0.329</td><td>0.264</td></tr>
      </tbody>
    </table>
  </div>

  <p>لا يستطيع خطأ التدريب التمييز بين القطع المكافئ ومنحنى الدرجة الثالثة. أما التحقق المتقاطع فيفضّل القطع المكافئ: فلمنحنى الدرجة الثالثة الخطأ الأكبر في النسختين كلتيهما.</p>
  <p>النقاط العشر قليلة، وقد يكون الاختيار خاطئًا. حاكينا 200,000 مجموعة بيانات من هذا النوع يكون فيها القطع المكافئ هو المنحنى الحقيقي. وفي 20% منها ظل التحقق المتقاطع بعدد 5 طيات يفضّل منحنى الدرجة الثالثة. فاقرأ النتيجة بوصفها دليلًا لا برهانًا.</p>

  <p>للتنزيل: <a href="/machine-learning/cross-validation/k-fold-cross-validation/cv.R" download><span dir="ltr">cv.R</span></a>، <a href="/machine-learning/cross-validation/k-fold-cross-validation/cv.py" download><span dir="ltr">cv.py</span></a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) ترك حالة واحدة في كل مرة</h2>
  </div>

  <p>إذا كان k مساويًا لعدد الحالات، احتوت كل طية على حالة واحدة. وفي النماذج الملاءَمة بالمربعات الصغرى لا يحتاج ذلك إلى تكرار الملاءمة. فباستخدام البقية eᵢ والرفع hᵢ للنموذج الملاءَم مرة واحدة على جميع الحالات وعددها n:</p>

  <div class="card esa-math-ltr">
  \[
  \text{CV}=\frac{1}{n}\sum_{i=1}^{n}\left(\frac{e_i}{1-h_i}\right)^2
  \]
  </div>

  <p>يستخدم البرنامجان أعلاه هذه الصيغة. وهي تبيّن لماذا يكون خطأ التدريب أصغر من اللازم: فالحالة ذات <a href="/ar/modeling/diagnostics/leverage/">الرفع</a> العالي تجذب المنحنى نحوها فتصغر بقيتها.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) كم عدد الطيات؟</h2>
  </div>

  <p>كل نموذج من النماذج التي عددها k يُلاءَم على حالات أقل من النموذج النهائي، فتكون تنبؤاته أسوأ قليلًا. ولذلك يميل التحقق المتقاطع إلى إعطاء خطأ أكبر قليلًا من الصحيح. ففي انحدار خطي له 10 متنبئات ذات توزيع طبيعي و50 حالة وتباين خطأ يساوي 1 يمكن حساب الأخطاء المتوقعة حسابًا مضبوطًا:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="متوسط مربع خطأ التنبؤ المتوقع حسب عدد الطيات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>مربع الخطأ المتوقع على حالات جديدة</caption>
      <thead><tr><th scope="col">الطيات</th><th scope="col">حالات الملاءمة</th><th scope="col">الخطأ المتوقع</th></tr></thead>
      <tbody>
        <tr><th scope="row">2</th><td>25</td><td>1.840</td></tr>
        <tr><th scope="row">5</th><td>40</td><td>1.391</td></tr>
        <tr><th scope="row">10</th><td>45</td><td>1.332</td></tr>
        <tr><th scope="row">50</th><td>49</td><td>1.296</td></tr>
        <tr><th scope="row">النموذج النهائي</th><td>50</td><td>1.288</td></tr>
      </tbody>
    </table>
  </div>

  <p>طيتان قليلتان جدًا هنا بوضوح. ومع 5 أو 10 طيات تكون المبالغة صغيرة، وكلاهما اختيار شائع. ويكاد ترك حالة واحدة يخلو من هذا التحيز، لكنه يحتاج إلى n من عمليات الملاءمة حين لا توجد صيغة مختصرة، ولا يستطيع إبقاء الحالات المترابطة معًا. أما خطأ التدريب في هذا المثال فيبلغ نحو 0.78، أي أقل منها جميعًا بكثير.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) ماذا يصف هذا العدد؟</h2>
  </div>

  <p>من الطبيعي أن نقرأ النتيجة على أنها خطأ النموذج النهائي. لكن بيتس وهاستي وتيبشيراني <span dir="ltr">(2024)</span> أثبتوا في حالة الانحدار الخطي أن هذا ليس دقيقًا تمامًا. فالتحقق المتقاطع يقدّر <strong>متوسط</strong> خطأ النماذج الملاءَمة بالطريقة نفسها على عيّنات أخرى بهذا الحجم، ولا يقول إلا القليل عن كون عيّنتك أنت عيّنة محظوظة.</p>

  <div class="card"><strong>قاعدة.</strong> يحكم التحقق المتقاطع على الوصفة كلها: إعداد البيانات والاختيارات والملاءمة. ويجب تكرار كل خطوة تتعلم من البيانات داخل كل طية.</div>

  <p>وما يحدث خلاف ذلك مبيّن في درس <a href="/ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/">المعالجة المسبقة داخل التقسيم</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>المراجع</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Bates S, Hastie T, Tibshirani R (2024). Cross-validation: what does it estimate and how well does it do it? <em>Journal of the American Statistical Association</em> 119(546), 1434–1445.</span></li>
    <li><span dir="ltr">Stone M (1974). Cross-validatory choice and assessment of statistical predictions. <em>Journal of the Royal Statistical Society, Series B</em> 36(2), 111–147.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تنفيذ التحقق المتقاطع بعدد k من الطيات</li>
        <li>استخدام صيغة ترك حالة واحدة مع المربعات الصغرى</li>
        <li>تفسير مبالغة الطيات القليلة في الخطأ</li>
        <li>بيان ما الذي تقدّره النتيجة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/cross-validation/repeated-and-grouped-cross-validation/">الدرس 2: التحقق المتقاطع المتكرر والطبقي وحسب المجموعات</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/evaluation-metrics/">الوحدة 3: مقاييس التقييم</a></div>
      </div>
    </div>
  </div>
</section>
