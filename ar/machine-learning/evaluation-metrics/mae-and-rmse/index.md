---
layout: default
title: "MAE وRMSE: أخطاء التنبؤات العددية"
description: "قد يفضّل متوسط الخطأ المطلق وجذر متوسط مربع الخطأ نموذجين مختلفين. ما الذي يكافئه كل منهما، ومعامل التحديد على بيانات جديدة، مع شيفرة."
permalink: /ar/machine-learning/evaluation-metrics/mae-and-rmse/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mae-and-rmse
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 3</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">الانحدار</span>
        <span class="badge">R وPython</span>
      </div>
      <h1>MAE وRMSE: أخطاء التنبؤات العددية</h1>
      <p><a href="/machine-learning/evaluation-metrics/mae-and-rmse/" lang="en" dir="ltr">English version</a></p>
      <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
      <p class="lead">قد يتبادل نموذجان المراكز عندما يتغير المقياس. اختر المقياس قبل رؤية النتائج.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/evaluation-metrics/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>
      <p class="muted-mini">الأسعار مثال افتراضي.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) متوسطان للأخطاء نفسها</h2>
  </div>

  <p>خطأ التنبؤ هو القيمة الفعلية ناقص القيمة المتنبأ بها. ويشيع ملخصان: متوسط الخطأ المطلق (<span dir="ltr" style="white-space:nowrap">MAE</span>) وجذر متوسط مربع الخطأ (<span dir="ltr" style="white-space:nowrap">RMSE</span>):</p>

  <div class="card esa-math-ltr">
  \[
  \text{MAE}=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
  \]
  </div>

  <div class="card esa-math-ltr">
  \[
  \text{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
  \]
  </div>

  <p>لكليهما وحدة النتيجة المقيسة. ولا يقل <span dir="ltr" style="white-space:nowrap">RMSE</span> أبدًا عن <span dir="ltr" style="white-space:nowrap">MAE</span>، ولا يتساويان إلا إذا كان لكل الأخطاء المقدار المطلق نفسه. وعندما تكون الأخطاء طبيعية بمتوسط 0، يعادل <span dir="ltr" style="white-space:nowrap">RMSE</span> نحو 1.25 مرة من <span dir="ltr" style="white-space:nowrap">MAE</span> في العيّنات الكبيرة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) قد يختلفان في تحديد النموذج الأفضل</h2>
  </div>

  <p>يتنبأ نموذجان بأسعار خمس شقق، بآلاف الدولارات. ويتنبأ خط الأساس لكل شقة بمتوسط السعر في بيانات التدريب، وهو 15.</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الأسعار الفعلية والمتنبأ بها لخمس شقق">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>الأسعار (بآلاف الدولارات)</caption>
      <thead><tr><th scope="col">الفعلي</th><th scope="col">النموذج A</th><th scope="col">النموذج B</th><th scope="col">خط الأساس</th></tr></thead>
      <tbody>
        <tr><th scope="row">10</th><td>12</td><td>10</td><td>15</td></tr>
        <tr><th scope="row">12</th><td>10</td><td>12</td><td>15</td></tr>
        <tr><th scope="row">14</th><td>16</td><td>14</td><td>15</td></tr>
        <tr><th scope="row">16</th><td>14</td><td>16</td><td>15</td></tr>
        <tr><th scope="row">18</th><td>20</td><td>25</td><td>15</td></tr>
      </tbody>
    </table>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="ملخصات أخطاء نموذجين وخط أساس">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>أي النموذجين أفضل؟</caption>
      <thead><tr><th scope="col">المتنبئ بالسعر</th><th scope="col"><span dir="ltr" style="white-space:nowrap">MAE</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">RMSE</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">النموذج A</th><td>2.00</td><td>2.00</td></tr>
        <tr><th scope="row">النموذج B</th><td>1.40</td><td>3.13</td></tr>
        <tr><th scope="row">خط الأساس</th><td>2.60</td><td>3.00</td></tr>
      </tbody>
    </table>
  </div>

  <p>يخطئ النموذج A بمقدار 2 في كل مرة. والنموذج B مصيب تمامًا أربع مرات ومخطئ بمقدار 7 مرة واحدة. فبحسب <span dir="ltr" style="white-space:nowrap">MAE</span> يفوز B. وبحسب <span dir="ltr" style="white-space:nowrap">RMSE</span> يفوز A، ويكون B أسوأ حتى من خط الأساس.</p>

  <p>ليس أي من المقياسين خاطئًا. يناسب <span dir="ltr" style="white-space:nowrap">RMSE</span> الحالة التي يكون فيها خطأ واحد بمقدار 7 أسوأ من أخطاء صغيرة عدة لها المجموع نفسه. ويناسب <span dir="ltr" style="white-space:nowrap">MAE</span> الحالة التي يزداد فيها الضرر بنسبة الخطأ.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) كل مقياس يكافئ تنبؤًا مختلفًا</h2>
  </div>

  <p>خذ النتائج <span dir="ltr" style="white-space:nowrap">1, 2, 3, 4, 40</span>، وتنبأ بعدد واحد لها جميعًا. الوسيط 3 والمتوسط 10.</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الأخطاء عند التنبؤ بالوسيط أو بالمتوسط">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>تنبؤ واحد لخمس نتائج</caption>
      <thead><tr><th scope="col">التنبؤ</th><th scope="col"><span dir="ltr" style="white-space:nowrap">MAE</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">RMSE</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">3 (الوسيط)</th><td>8.2</td><td>16.6</td></tr>
        <tr><th scope="row">10 (المتوسط)</th><td>12.0</td><td>15.0</td></tr>
      </tbody>
    </table>
  </div>

  <p>وهذا صحيح عمومًا: يبلغ مربع الخطأ المتوقع أدنى قيمة عند متوسط النتيجة، ويبلغ الخطأ المطلق المتوقع أدنى قيمة عند وسيطها. وفي النتائج الملتوية، مثل الأسعار وأوقات الانتظار، يختلف الهدفان. فقرّر أولًا هل تريد التنبؤ بالمتوسط أم بالوسيط، ثم اختر المقياس الملائم (<span dir="ltr" style="white-space:nowrap">Gneiting, 2011</span>).</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) قارن بخط أساس</h2>
  </div>

  <p>لا تكون القيمة 3 للمقياس <span dir="ltr" style="white-space:nowrap">RMSE</span> جيدة أو سيئة إلا بالمقارنة. ويُجري معامل التحديد على البيانات الجديدة هذه المقارنة مع خط أساس يتجاهل المتنبئات:</p>

  <div class="card esa-math-ltr">
  \[
  R^2=1-\frac{\sum(y_i-\hat y_i)^2}{\sum(y_i-\bar y_{\text{train}})^2}
  \]
  </div>

  <p>يبلغ النموذج A القيمة <span dir="ltr" style="white-space:nowrap">1 − 20/45 = 0.56</span>، ويبلغ النموذج B القيمة <span dir="ltr" style="white-space:nowrap">1 − 49/45 = −0.09</span>. فعلى البيانات الجديدة قد يكون معامل التحديد سالبًا: وعندئذ يكون تنبؤ النموذج أسوأ من خط الأساس. وكثيرًا ما تضع البرامج متوسط بيانات الاختبار في المقام بدلًا من ذلك. فتصبح القيمتان 0.50 و<span dir="ltr" style="white-space:nowrap">−0.23</span>، لأن متوسط الاختبار 14 يلائم بيانات الاختبار أفضل من 15. اذكر أي صيغة تستخدم.</p>

  <p>واحذر الأخطاء المئوية. فالتنبؤ بـ 50 عندما تكون القيمة الفعلية 100 يعطي خطأً قدره 50%. والتنبؤ بـ 100 عندما تكون 50 يعطي 100%. ولذلك يحابي متوسط الخطأ المطلق المئوي التنبؤات المنخفضة أكثر مما ينبغي، ولا يكون معرَّفًا إذا كانت إحدى القيم الفعلية 0.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) في R وPython</h2>
  </div>

<div class="clab">
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code># Prices of five flats (thousand dollars) that no model has seen
actual &lt;- c(10, 12, 14, 16, 18)
a      &lt;- c(12, 10, 16, 14, 20)
b      &lt;- c(10, 12, 14, 16, 25)
base   &lt;- rep(15, 5)               # mean price in the training data

scores &lt;- function(actual, predicted, base) {
  e &lt;- actual - predicted
  c(MAE = mean(abs(e)), RMSE = sqrt(mean(e^2)),
    R2 = 1 - sum(e^2) / sum((actual - base)^2))
}
round(rbind(A = scores(actual, a, base),
            B = scores(actual, b, base),
            baseline = scores(actual, base, base)), 2)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>         MAE RMSE    R2
A        2.0 2.00  0.56
B        1.4 3.13 -0.09
baseline 2.6 3.00  0.00</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code># Prices of five flats (thousand dollars) that no model has seen
import numpy as np
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

actual = np.array([10, 12, 14, 16, 18])
a = np.array([12, 10, 16, 14, 20])
b = np.array([10, 12, 14, 16, 25])
base = np.repeat(15, 5)            # mean price in the training data

for name, p in [("A", a), ("B", b), ("baseline", base)]:
    r2 = 1 - ((actual - p) ** 2).sum() / ((actual - base) ** 2).sum()
    print(f"{name:8} MAE {mean_absolute_error(actual, p):.2f}"
          f"  RMSE {root_mean_squared_error(actual, p):.2f}  R2 {r2:.2f}")</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>A        MAE 2.00  RMSE 2.00  R2 0.56
B        MAE 1.40  RMSE 3.13  R2 -0.09
baseline MAE 2.60  RMSE 3.00  R2 0.00</code></pre>
  </div>
</div>
</div>
<script src="/js/code-lab.js" defer></script>

  <p>الناتج من R 4.3.3 وscikit-learn 1.9.1. للتنزيل: <a href="/machine-learning/evaluation-metrics/mae-and-rmse/metrics.R" download>metrics.R</a>، <a href="/machine-learning/evaluation-metrics/mae-and-rmse/metrics.py" download>metrics.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) ما مدى الثقة بالفرق؟</h2>
  </div>

  <p>خمس شقق تكفي لشرح المقاييس، لا لاختيار نموذج. <span dir="ltr" style="white-space:nowrap">MAE</span> متوسط، ولذلك فإن خطأه المعياري مع حالات اختبار مستقلة عددها n هو الانحراف المعياري للأخطاء المطلقة مقسومًا على <span dir="ltr" style="white-space:nowrap">√n</span>. أما <span dir="ltr" style="white-space:nowrap">RMSE</span> فكثيرًا ما يتوقف على أخطاء كبيرة قليلة، وعندئذ يكون أقل استقرارًا.</p>

  <p>قارن النموذجين على حالات الاختبار نفسها، وحلّل الفروق حالة بحالة، كما في <a href="/ar/inference/classical-tests/paired-t-test/">المقارنة المزدوجة</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>المرجع</h2>
  </div>

  <p class="muted-mini" dir="ltr">Gneiting, T. (2011). Making and evaluating point forecasts. Journal of the American Statistical Association, 106(494), 746–762.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>حساب <span dir="ltr" style="white-space:nowrap">MAE</span> و<span dir="ltr" style="white-space:nowrap">RMSE</span> وتفسيرهما</li>
        <li>اختيار المقياس الملائم للهدف: المتوسط أو الوسيط</li>
        <li>مقارنة كل نموذج بخط أساس</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <p style="margin:0;">أكملت هذه الوحدة. الوحدة 5 هي التالية بين الوحدات المنشورة.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/cross-validation/">الوحدة 5: التحقق المتقاطع</a>
        <a class="btn btn-outline" href="/ar/machine-learning/evaluation-metrics/">العودة إلى صفحة الوحدة</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/">الدرس 2: منحنى ROC والمساحة AUC واختيار العتبة</a></div>
      </div>
    </div>
  </div>
</section>
