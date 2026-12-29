---
layout: default
title: "خطوط الأساس: أفضل من ماذا؟"
description: "لماذا يحتاج كل نموذج إلى خط أساس: الفئة الأكثر شيوعًا والمتوسط والوسيط والقيمة الأخيرة، مع مثال قيمة R² فيه 0.79 ومع ذلك يخسر النموذج."
permalink: /ar/machine-learning/model-comparison/baselines/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ml-baselines
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 6</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">خطوط الأساس</span>
        <span class="badge">R وPython</span>
      </div>
      <h1>خطوط الأساس: أفضل من ماذا؟</h1>
      <p><a href="/machine-learning/model-comparison/baselines/" lang="en" dir="ltr">English version</a></p>
      <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
      <p class="lead">الخطأ 6.5 ليس جيدًا ولا سيئًا بذاته. إنما يكتسب معناه بجانب خطأ أبسط طريقة تستطيع أداء المهمة نفسها.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/model-comparison/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/machine-learning/">قسم تعلم الآلة</a>
      </div>
      <p class="muted-mini">الأعداد في هذا الدرس مصطنعة حتى تستطيع التحقق منها يدويًا.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) ما خط الأساس؟</h2>
  </div>

  <p><strong>خط الأساس</strong> قاعدة تنبؤ بسيطة جدًا تقيّمها على الحالات نفسها وبالمقياس نفسه مثل نموذجك. وهو يجيب عن سؤال واحد: كم يضيف النموذج؟</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="خطوط أساس شائعة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">المهمة</th><th scope="col">خط الأساس</th></tr></thead>
      <tbody>
        <tr><th scope="row">التصنيف</th><td>تنبأ دائمًا بالفئة الأكثر شيوعًا</td></tr>
        <tr><th scope="row">نتيجة عددية</th><td>تنبأ دائمًا بمتوسط بيانات التدريب أو وسيطها</td></tr>
        <tr><th scope="row">سلسلة زمنية</th><td>كرّر القيمة الأخيرة، أو قيمة الموسم نفسه من العام الماضي</td></tr>
        <tr><th scope="row">أي مهمة</th><td>القاعدة أو النموذج البسيط المستعمل اليوم</td></tr>
      </tbody>
    </table>
  </div>

  <p>ويجب أن يتعلم خط الأساس أيضًا من بيانات التدريب فقط. فإذا حسبت المتوسط من حالات الاختبار أعطيت خط الأساس معلومات لا تتوافر عند التنبؤ الفعلي.</p>

  <p>وفي التصنيف تعرف هذه الفكرة من درس <a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/">مصفوفة الالتباس</a>. إذا كان <span dir="ltr" style="white-space:nowrap">8%</span> من المرضى مصابين فإن القاعدة «لا أحد مصاب» تصيب في <span dir="ltr" style="white-space:nowrap">92%</span> من الحالات. والنموذج الذي دقته <span dir="ltr" style="white-space:nowrap">91%</span> أسوأ عندئذ من قاعدة لا تنظر إلى أي شيء، بهذا المقياس على الأقل. ولا تكتشف القاعدة أي مصاب، فالدقة على الأرجح هي المقياس الخاطئ هنا أيضًا.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) المقياس يختار الثابت</h2>
  </div>

  <p>ما العدد الواحد الذي يصلح أفضل تنبؤ لكل الحالات؟ يعتمد ذلك على المقياس. للقيم الخمس <span dir="ltr" style="white-space:nowrap">2, 3, 3, 4, 18</span> المتوسط 6 والوسيط 3:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="أخطاء تنبؤين ثابتين">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">التنبؤ</th><th scope="col">متوسط مربع الخطأ</th><th scope="col">متوسط الخطأ المطلق</th></tr></thead>
      <tbody>
        <tr><th scope="row">المتوسط: 6</th><td><span dir="ltr">36.4</span></td><td><span dir="ltr">4.8</span></td></tr>
        <tr><th scope="row">الوسيط: 3</th><td><span dir="ltr">45.4</span></td><td><span dir="ltr">3.4</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>للمتوسط أصغر مربع خطأ ممكن، وللوسيط أصغر خطأ مطلق ممكن. فقارن النموذج الذي تحكم عليه بمقياس RMSE بالمتوسط، والنموذج الذي تحكم عليه بمقياس MAE بالوسيط. والنموذج الذي لا يتفوق إلا على خط الأساس الخاطئ لم يثبت إلا القليل. ويشرح درس <a href="/ar/machine-learning/evaluation-metrics/mae-and-rmse/">MAE وRMSE وR²</a> المقياسين.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) قيمة R² عالية تخسر أمام الشهر الماضي</h2>
  </div>

  <p>باع متجر 97 وحدة في أحد الأشهر، وبين 100 و146 وحدة في كل من الأشهر الاثني عشر التالية. وتنبأ نموذج بهذه الأشهر الاثني عشر، وكانت قيمة R² له 0.79. هل هو مفيد؟</p>

  <p>تقارن R² النموذج بمتوسط الأشهر الاثني عشر. والمبيعات تنمو باطراد، فالمتوسط خصم سهل: فهو أعلى من اللازم في البداية وأقل من اللازم في النهاية. أما خط الأساس الطبيعي فهو «مثل الشهر الماضي». ومتوسط خطئه المطلق 4.08 وحدة، أما خطأ النموذج فهو 6.50.</p>

  <p>وتجمع <strong>درجة المهارة</strong> ذلك في عدد واحد:</p>

  <div class="card esa-math-ltr">
  \[
  \text{skill}=1-\frac{\text{error of the model}}{\text{error of the baseline}}
  \]
  </div>

  <p>وهي هنا <span dir="ltr" style="white-space:nowrap">1 − 6.50/4.08 = −0.59</span>. القيمة 1 تعني عدم وجود خطأ، والقيمة 0 تعني أن النموذج ليس أفضل من خط الأساس، والقيمة السالبة تعني أنه أسوأ. وإذا استُعملت مربعات الأخطاء وكان خط الأساس متوسط الحالات المقيَّمة كانت درجة المهارة هي R². ويوصي هايندمان وكولر <span dir="ltr" style="white-space:nowrap">(2006)</span> بمقارنة مشابهة للتنبؤات الزمنية: قسمة الأخطاء على متوسط خطأ قاعدة القيمة الأخيرة في بيانات التدريب.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) الحساب في R وPython</h2>
  </div>

  <div class="clab"><div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code># Step 1: one constant for every case: the mean or the median?
y &lt;- c(2, 3, 3, 4, 18)
for (name in c("mean", "median")) {
  guess &lt;- match.fun(name)(y)
  cat(name, guess, sprintf("MSE %.1f", mean((y - guess)^2)),
      sprintf("MAE %.1f", mean(abs(y - guess))), "\n")
}

# Step 2: monthly sales, a model, and "same as last month"
sales &lt;- c(97, 100, 104, 109, 111, 116, 121, 123, 128, 134, 137, 141, 146)
model &lt;- c(106, 98, 115, 105, 122, 114, 130, 121, 140, 130, 148, 139)
actual &lt;- sales[-1]
last &lt;- sales[-length(sales)]
r2 &lt;- 1 - sum((actual - model)^2) / sum((actual - mean(actual))^2)
mae_model &lt;- mean(abs(actual - model))
mae_last &lt;- mean(abs(actual - last))
cat(sprintf("R2 %.2f", r2), sprintf("MAE model %.2f", mae_model), sprintf("MAE last month %.2f", mae_last), "\n")
cat(sprintf("skill %.2f", 1 - mae_model / mae_last), "\n")</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np

# Step 1: one constant for every case: the mean or the median?
y = np.array([2, 3, 3, 4, 18])
for name, guess in (("mean", np.mean(y)), ("median", np.median(y))):
    print(name, guess, f"MSE {np.mean((y - guess)**2):.1f}", f"MAE {np.mean(np.abs(y - guess)):.1f}")

# Step 2: monthly sales, a model, and "same as last month"
sales = np.array([97, 100, 104, 109, 111, 116, 121, 123, 128, 134, 137, 141, 146])
model = np.array([106, 98, 115, 105, 122, 114, 130, 121, 140, 130, 148, 139])
actual, last = sales[1:], sales[:-1]
r2 = 1 - np.sum((actual - model)**2) / np.sum((actual - np.mean(actual))**2)
mae_model = np.mean(np.abs(actual - model))
mae_last = np.mean(np.abs(actual - last))
print(f"R2 {r2:.2f}", f"MAE model {mae_model:.2f}", f"MAE last month {mae_last:.2f}")
print(f"skill {1 - mae_model / mae_last:.2f}")</code></pre>
    </div>
  </div>
  <p class="clab-output-label">المخرجات (Python؛ وتطبع R القيم نفسها)</p>
<pre class="clab-output" tabindex="0"><code>mean 6.0 MSE 36.4 MAE 4.8
median 3.0 MSE 45.4 MAE 3.4
R2 0.79 MAE model 6.50 MAE last month 4.08
skill -0.59</code></pre></div>

  <p>حمّل النصين البرمجيين: <a href="/machine-learning/model-comparison/baselines/baselines.R" download dir="ltr">baselines.R</a> و<a href="/machine-learning/model-comparison/baselines/baselines.py" download dir="ltr">baselines.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) حدّان لهذه الفكرة</h2>
  </div>

  <ul class="bullets">
    <li>التفوق على خط الأساس لا يجعل النموذج مفيدًا. فقد لا يغطي التحسن الصغير تكلفة البيانات والصيانة وفقدان الشفافية.</li>
    <li>والخسارة أمام خط الأساس لا تجعل المتنبئات عديمة الفائدة. فقد يكون توصيف النموذج سيئًا، أو تكون العيّنة أصغر من أن تناسب تعقيده.</li>
  </ul>

  <div class="card"><strong>اذكر في التقرير:</strong> خط الأساس، وكيف حُسب، وخطأه على الحالات نفسها، ودرجة المهارة أو الفرق.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>المرجع</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Hyndman RJ, Koehler AB (2006). Another look at measures of forecast accuracy. <em>International Journal of Forecasting</em> 22(4), 679–688.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>اختيار خط أساس يناسب المهمة والمقياس</li>
        <li>تفسير كيف تخفي قيمة R² العالية نموذجًا ضعيفًا</li>
        <li>حساب درجة المهارة وقراءتها</li>
        <li>عرض النموذج بجانب خط أساسه</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/model-comparison/paired-comparison/">الدرس 2: مقارنة نموذجين على الحالات نفسها</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/model-comparison/">الوحدة 6: مقارنة النماذج وخطوط الأساس</a></div>
      </div>
    </div>
  </div>
</section>

<script src="/js/code-lab.js" defer></script>
