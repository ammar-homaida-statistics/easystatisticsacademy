---
layout: default
title: "المعالجة المسبقة داخل التقسيم"
description: "لماذا يجعل اختيار المتنبئات قبل التحقق المتقاطع الضجيج يبدو قادرًا على التنبؤ، مع مختبر تفاعلي وشيفرة صحيحة في R وPython."
permalink: /ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/
lang: ar
sidebar: false
learning_resource: true
translation_pair: preprocessing-inside-the-split
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 2</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">خط السير</span>
        <span class="badge">مختبر تفاعلي</span>
      </div>
      <h1>المعالجة المسبقة داخل التقسيم</h1>
{% include lab-noscript.html %}
      <p><a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">كل خطوة تتعلم شيئًا من البيانات جزء من النموذج. ويجب تكرارها في كل جزء تدريب، وألا ترى حالات الاختبار أبدًا.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/split-and-leakage/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>
      <p class="muted-mini">تنطبق القاعدة على التقسيم الواحد وعلى كل طية من طيات التحقق المتقاطع.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) أي الخطوات تتعلم من البيانات؟</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="خطوات التحضير وما تتعلمه من البيانات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>خطوات تحضير شائعة</caption>
      <thead><tr><th scope="col">الخطوة</th><th scope="col">تتعلم</th><th scope="col">هل تستخدم النتيجة؟</th></tr></thead>
      <tbody>
        <tr><th scope="row">توحيد المقياس</th><td>المتوسطات والانحرافات المعيارية</td><td>لا</td></tr>
        <tr><th scope="row">تعويض القيم المفقودة</th><td>القيم البديلة</td><td>أحيانًا</td></tr>
        <tr><th scope="row">اختيار المتنبئات بحسب علاقتها بالنتيجة</th><td>المتنبئات التي تبقى</td><td>نعم</td></tr>
        <tr><th scope="row">ضبط أحد الإعدادات</th><td>أفضل قيمة</td><td>نعم</td></tr>
        <tr><th scope="row">نسخ حالات فئة نادرة</th><td>لا شيء، لكنها تنشئ نسخًا</td><td>نعم</td></tr>
      </tbody>
    </table>
  </div>

  <p>الخطوات التي تستخدم النتيجة هي الخطرة. أما توحيد المقياس بكل الصفوف فلا يغيّر النتيجة عادةً إلا قليلًا، لأنه لا ينقل معلومات عن نتائج حالات الاختبار. وهو مع ذلك خطأ، وتنفيذه الصحيح لا يكلّف شيئًا. وتغيير الوحدات أو أخذ اللوغاريتم لا يتعلم شيئًا، ويجوز في أي وقت.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) لماذا يضر الاختيار كثيرًا؟</h2>
  </div>

  <p>لنأخذ 50 حالة و<span dir="ltr">1,000</span> متنبئ كلها ضجيج محض. عند مستوى 5% يبدو نحو <span dir="ltr" style="white-space:nowrap">1,000 × 0.05 = 50</span> منها دالًا بالمصادفة. وأقوى عشرة منها تفصل بين الفئتين جيدًا <strong>في هذه الحالات وعددها 50</strong>. وإذا قُسمت الحالات إلى طيات بعد ذلك فقط، تكون كل طية اختبار قد أسهمت من قبل في اختيار المتنبئات.</p>

  <p>وصف أمبرواز وماكلاكلان (2002) تحيز الاختيار هذا في بيانات التعبير الجيني، حيث تُقاس آلاف الجينات لدى بضع عشرات من المرضى.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) مختبر تفاعلي</h2>
  </div>

  <p>في كل مجموعة بيانات فئتان متساويتا الحجم. يُبقي المختبر المتنبئات ذات أكبر إحصاءات t، ويضع الحالة في الفئة ذات المتوسط الأقرب. ويقارن طريقتين للتحقق المتقاطع بعدد 5 طيات بالدقة المضبوطة على حالات جديدة. وإذا أدخلت فرقًا أكبر من 0، اختلفت المتنبئات الخمسة الأولى بين الفئتين بهذا العدد من الانحرافات المعيارية.</p>

  <div class="card" id="esa-leak-lab" data-locale="ar" aria-labelledby="esa-leak-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-leak-title">الاختيار قبل التقسيم أو داخله</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">الحالات
        <input dir="ltr" id="esa-leak-n" type="number" min="20" max="100" step="10" value="50" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">المتنبئات
        <input dir="ltr" id="esa-leak-p" type="number" min="10" max="2000" step="1" value="1000" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">المختار منها
        <input dir="ltr" id="esa-leak-k" type="number" min="1" max="20" step="1" value="10" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">الفرق بالانحراف المعياري
        <input dir="ltr" id="esa-leak-effect" type="number" min="0" max="1.5" step="any" value="0" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">البذرة
        <input dir="ltr" id="esa-leak-seed" type="number" min="1" max="999999" step="1" value="140" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-leak-new">بيانات جديدة</button>
      <button type="button" class="btn btn-outline" id="esa-leak-reset">إعادة الضبط</button>
    </div>
    <p id="esa-leak-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>متوسط الدقة عبر 50 مجموعة بيانات</caption>
      <thead><tr><th scope="col">الطريقة</th><th scope="col">الدقة</th></tr></thead>
      <tbody id="esa-leak-table"></tbody>
    </table>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-leak-chart" dir="ltr" viewBox="0 0 360 134" role="img" aria-label="متوسط الدقة للطرق الثلاث" style="width:100%;height:auto"></svg>
      <figcaption>الأعمدة بترتيب الجدول. الخط المتقطع: 50%، أي التخمين المحض.</figcaption>
    </figure>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>ابدأ بالقيم الابتدائية. لا يرتبط أي متنبئ بالنتيجة، ومع ذلك يعلن الاختيار قبل التقسيم 87.2%.</li>
      <li>اجعل عدد المتنبئات 10. تبقى كلها ولا يُختار شيء، فتتساوى النتيجتان الأوليان.</li>
      <li>أعد الضبط واجعل الفرق 1. تحمل خمسة متنبئات الآن معلومات حقيقية. ويبقى الاختيار قبل التقسيم مبالغًا في وعوده: 92.3% مقابل دقة حقيقية 73.1%.</li>
      <li>اجعل الآن عدد الحالات 100. تصغر الفجوة لكنها لا تختفي.</li>
    </ul>
  </div>
  <script src="/js/leakage-selection-lab.js" defer></script>

  <p>قد تقل نتيجة الاختيار داخل كل طية قليلًا عن الدقة الحقيقية: فكل طية تتدرب على 80% من الحالات، بينما يستخدم النموذج النهائي كل الحالات.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) الخطأ والصواب في الشيفرة</h2>
  </div>

  <p>ينشئ البرنامجان مجموعة بيانات واحدة من الضجيج المحض. والدقة الحقيقية 50%. وتختلف النتائج بين اللغتين لاختلاف الأعداد العشوائية.</p>

<div class="clab">
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0" dir="ltr"><code>set.seed(140)
x &lt;- matrix(rnorm(50 * 1000), 50)   # 1000 predictors, all noise
y &lt;- rep(0:1, each = 25)
fold &lt;- c(sample(rep(1:5, 5)), sample(rep(1:5, 5)))

top10 &lt;- function(x, y) {
  t &lt;- apply(x, 2, function(v) abs(t.test(v ~ y, var.equal = TRUE)$statistic))
  order(-t)[1:10]
}
classify &lt;- function(train, y, new) {   # nearest class mean
  a &lt;- colMeans(train[y == 0, ])
  b &lt;- colMeans(train[y == 1, ])
  as.integer(colSums((t(new) - b)^2) &lt; colSums((t(new) - a)^2))
}</code></pre>
<pre class="r" tabindex="0" dir="ltr"><code># Wrong: the ten predictors are chosen with all 50 outcomes
s &lt;- top10(x, y)
hit &lt;- logical(50)
for (f in 1:5) {
  te &lt;- fold == f
  hit[te] &lt;- classify(x[!te, s], y[!te], x[te, s]) == y[te]
}
mean(hit)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0" dir="ltr"><code>[1] 0.8</code></pre>
<pre class="r" tabindex="0" dir="ltr"><code># Right: the choice is repeated in every training part
for (f in 1:5) {
  te &lt;- fold == f
  s &lt;- top10(x[!te, ], y[!te])
  hit[te] &lt;- classify(x[!te, s], y[!te], x[te, s]) == y[te]
}
mean(hit)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0" dir="ltr"><code>[1] 0.42</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0" dir="ltr"><code>import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(140)
X = rng.normal(size=(50, 1000))   # 1000 predictors, all noise
y = np.repeat([0, 1], 25)
folds = StratifiedKFold(5, shuffle=True, random_state=140)</code></pre>
<pre class="python" tabindex="0" dir="ltr"><code># Wrong: the ten predictors are chosen with all 50 outcomes
X10 = SelectKBest(f_classif, k=10).fit_transform(X, y)
print(cross_val_score(GaussianNB(), X10, y, cv=folds).mean())</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0" dir="ltr"><code>0.8200000000000001</code></pre>
<pre class="python" tabindex="0" dir="ltr"><code># Right: the choice is part of the model and is repeated in every training part
model = make_pipeline(SelectKBest(f_classif, k=10), GaussianNB())
print(cross_val_score(model, X, y, cv=folds).mean())</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0" dir="ltr"><code>0.52</code></pre>
  </div>
</div>
</div>
<script src="/js/code-lab.js" defer></script>

  <p>تتغير النتيجتان الصادقتان 0.42 و0.52 حول 0.50 لأن مجموعة بيانات واحدة من 50 حالة تعطي تقديرًا كثير الضجيج. والناتج من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">scikit-learn 1.10.0</span>. للتنزيل: <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/leakage.R" dir="ltr" download>leakage.R</a>، <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/leakage.py" dir="ltr" download>leakage.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) اختيار الإعدادات تعلّم أيضًا</h2>
  </div>

  <p>كم متنبئًا نُبقي: 5 أم 10 أم 20؟ إذا جرّبت الثلاثة وأعلنت أفضل نتيجة للتحقق المتقاطع، كانت تلك النتيجة متفائلة أكثر مما ينبغي أيضًا. اختر العدد داخل كل جزء تدريب بتحقق متقاطع ثانٍ فيه. ويسمى هذا التحقق المتقاطع <strong>المتداخل</strong>. وتؤدي الغرض نفسه مجموعة اختبار منفصلة تُستخدم مرة واحدة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) ما الذي لا يصلحه ذلك؟</h2>
  </div>

  <p>لا يزيل خط السير الصحيح تسرب الهدف ولا النسخ ولا المرضى المشتركين. ولا يجعل العيّنة الصغيرة غنية بالمعلومات. إنه يضمن فقط أن يصف التقدير الإجراء كله بصدق.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>المرجع</h2>
  </div>

  <p class="muted-mini" dir="ltr" lang="en">Ambroise, C. and McLachlan, G. J. (2002). Selection bias in gene extraction on the basis of microarray gene-expression data. Proceedings of the National Academy of Sciences, 99(10), 6562–6566.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تمييز خطوات التحضير التي تتعلم من البيانات</li>
        <li>شرح سبب ظهور الضجيج قادرًا على التنبؤ الجيد</li>
        <li>تكرار الاختيار والضبط داخل كل جزء تدريب</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <p style="margin:0;">أكملت هذه الوحدة. وتبيّن الوحدة التالية كيف نقيس جودة التنبؤات.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/evaluation-metrics/">التالي: الوحدة 3 — مقاييس التقييم</a>
        <a class="btn btn-outline" href="/ar/machine-learning/split-and-leakage/">العودة إلى صفحة الوحدة</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/split-and-leakage/types-of-data-leakage/">الدرس 2: أنواع تسرب البيانات</a></div>
      </div>
    </div>
  </div>
</section>
