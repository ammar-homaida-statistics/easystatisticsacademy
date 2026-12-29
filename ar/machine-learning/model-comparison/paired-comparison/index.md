---
layout: default
title: "مقارنة نموذجين على الحالات نفسها"
description: "النموذجان اللذان يُختبران على الحالات نفسها يكوّنان أزواجًا. اعرف لماذا لا تهم إلا حالات الاختلاف، وكيف يستعملها اختبار ماكنمار، مع مختبر تفاعلي."
permalink: /ar/machine-learning/model-comparison/paired-comparison/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ml-paired-comparison
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 6</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">بيانات مزدوجة</span>
        <span class="badge">مختبر تفاعلي</span>
      </div>
      <h1>مقارنة نموذجين على الحالات نفسها</h1>
      <p><a href="/machine-learning/model-comparison/paired-comparison/" lang="en" dir="ltr">English version</a></p>
      {% include lab-noscript.html %}
      <p class="lead">يصيب النموذج A في <span dir="ltr" style="white-space:nowrap">80%</span> من 200 حالة اختبار، والنموذج B في <span dir="ltr" style="white-space:nowrap">85%</span>. هل B أفضل؟ لا تستطيع النسبتان وحدهما الإجابة.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/model-comparison/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/machine-learning/">قسم تعلم الآلة</a>
      </div>
      <p class="muted-mini">يحاكي المختبر 4,000 مجموعة اختبار في متصفحك.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) لا تهم إلا حالات الاختلاف</h2>
  </div>

  <p>اختُبر النموذجان على الحالات نفسها وعددها 200، فتعطي كل حالة زوجًا من النتائج:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نتائج نموذجين على 200 حالة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النموذج A</th><th scope="col">B مصيب</th><th scope="col">B مخطئ</th></tr></thead>
      <tbody>
        <tr><th scope="row">A مصيب</th><td><span dir="ltr">155</span></td><td><span dir="ltr">5</span></td></tr>
        <tr><th scope="row">A مخطئ</th><td><span dir="ltr">15</span></td><td><span dir="ltr">25</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>في 155 حالة يصيب الاثنان، وفي 25 يخطئ الاثنان. ولا تقول هذه الحالات وعددها 180 شيئًا عن النموذج الأفضل. ويأتي الفرق من الحالات العشرين الأخرى: في 15 منها يصيب B وحده، وفي 5 يصيب A وحده. فالفرق <span dir="ltr" style="white-space:nowrap">(15 − 5)/200 = 5</span> نقاط مئوية.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) فترتان للفرق نفسه</h2>
  </div>

  <p>لتكن u نسبة الحالات التي يصيب فيها نموذج واحد بالضبط (وهي هنا 0.10)، وd الفرق (0.05). الخطأ المعياري للفرق المزدوج هو</p>

  <div class="card esa-math-ltr">
  \[
  \operatorname{SE}(d)=\sqrt{\frac{u-d^2}{n}}
  \]
  </div>

  <p>وتستعمل تقارير كثيرة بدلًا منه صيغة المجموعتين المستقلتين، كأن لكل نموذج 200 حالة خاصة به:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="طريقتان لحساب الفترة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">الطريقة</th><th scope="col">الخطأ المعياري</th><th scope="col">فترة <span dir="ltr" style="white-space:nowrap">95%</span> بالنقاط</th></tr></thead>
      <tbody>
        <tr><th scope="row">مزدوجة</th><td><span dir="ltr">0.0221</span></td><td>من 0.7 إلى 9.3</td></tr>
        <tr><th scope="row">كأنهما منفصلتان</th><td><span dir="ltr">0.0379</span></td><td>من <span dir="ltr" style="white-space:nowrap">−2.4</span> إلى 12.4</td></tr>
      </tbody>
    </table>
  </div>

  <p>تحتوي الفترة الثانية على 0 وتخفي الفرق. فالنموذجان يجدان الحالات نفسها سهلة والحالات نفسها صعبة، فترتفع نتائجهما وتنخفض معًا. وتزيل الصيغة المزدوجة هذا الجزء المشترك. وللسبب نفسه لا تصلح فترتان منفصلتان، واحدة لكل نموذج، للحكم على الفرق: فقد تتداخلان مع أن الفرق المزدوج واضح.</p>

  <p>وللقيمة الاحتمالية يسأل <a href="/ar/inference/classical-tests/mcnemar-test/">اختبار ماكنمار</a> هل تتوافق النتيجة 5 مقابل 15 مع عملة منصفة. ويعطي الاختبار الدقيق <span dir="ltr" style="white-space:nowrap">p = 0.041</span>. وهو الخيار الأكثر أمانًا حين تكون حالات الاختلاف قليلة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) الحساب في R وPython</h2>
  </div>

  <div class="clab"><div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>both &lt;- 155; only_a &lt;- 5; only_b &lt;- 15; none &lt;- 25   # 200 test cases
n &lt;- both + only_a + only_b + none
a &lt;- (both + only_a) / n
b &lt;- (both + only_b) / n
d &lt;- b - a

paired &lt;- sqrt(((only_a + only_b) / n - d^2) / n)
separate &lt;- sqrt(a * (1 - a) / n + b * (1 - b) / n)
cat(sprintf("accuracy %.3f %.3f difference %.3f\n", a, b, d))
for (name in c("paired", "as if separate")) {
  se &lt;- if (name == "paired") paired else separate
  cat(sprintf("%s: SE %.4f, 95%% CI %.3f to %.3f\n", name, se, d - 1.96 * se, d + 1.96 * se))
}
p &lt;- binom.test(only_a, only_a + only_b, 0.5)$p.value
cat(sprintf("exact McNemar p = %.3f\n", p))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
from scipy import stats

both, only_a, only_b, none = 155, 5, 15, 25      # 200 test cases
n = both + only_a + only_b + none
a, b = (both + only_a) / n, (both + only_b) / n
d = b - a

paired = np.sqrt(((only_a + only_b) / n - d**2) / n)
separate = np.sqrt(a * (1 - a) / n + b * (1 - b) / n)
print(f"accuracy {a:.3f} {b:.3f} difference {d:.3f}")
for name, se in (("paired", paired), ("as if separate", separate)):
    print(f"{name}: SE {se:.4f}, 95% CI {d - 1.96 * se:.3f} to {d + 1.96 * se:.3f}")
p = stats.binomtest(only_a, only_a + only_b, 0.5).pvalue
print(f"exact McNemar p = {p:.3f}")</code></pre>
    </div>
  </div>
  <p class="clab-output-label">المخرجات (Python؛ وتطبع R القيم نفسها)</p>
<pre class="clab-output" tabindex="0"><code>accuracy 0.800 0.850 difference 0.050
paired: SE 0.0221, 95% CI 0.007 to 0.093
as if separate: SE 0.0379, 95% CI -0.024 to 0.124
exact McNemar p = 0.041</code></pre></div>

  <p>حمّل النصين البرمجيين: <a href="/machine-learning/model-comparison/paired-comparison/compare.R" download dir="ltr">compare.R</a> و<a href="/machine-learning/model-comparison/paired-comparison/compare.py" download dir="ltr">compare.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) مختبر تفاعلي</h2>
  </div>

  <p>هنا تعرف الحقيقة: النموذج B أفضل بعدد النقاط الذي تدخله. يسحب المختبر مجموعات اختبار، ويعدّ كم مرة تجد كل صيغة فرقًا، أي كم مرة لا تحتوي فترتها ذات <span dir="ltr" style="white-space:nowrap">95%</span> على 0. و«الاختلاف» هو نسبة الحالات التي يصيب فيها نموذج واحد بالضبط.</p>

  <div class="card" id="esa-mdiff-lab" data-locale="ar" aria-labelledby="esa-mdiff-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-mdiff-title">زوجي أم منفصل؟</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">حالات الاختبار
        <input dir="ltr" id="esa-mdiff-n" type="number" min="50" max="2000" step="1" value="200" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">دقة النموذج A (%)
        <input dir="ltr" id="esa-mdiff-acc" type="number" min="50" max="99" step="any" value="80" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">B ناقص A (نقاط)
        <input dir="ltr" id="esa-mdiff-diff" type="number" min="0" max="20" step="any" value="5" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">الاختلاف (%)
        <input dir="ltr" id="esa-mdiff-dis" type="number" min="1" max="50" step="any" value="11" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">البذرة
        <input dir="ltr" id="esa-mdiff-seed" type="number" min="1" max="999999" step="1" value="153" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-mdiff-new">بيانات جديدة</button>
      <button type="button" class="btn btn-outline" id="esa-mdiff-reset">إعادة الضبط</button>
    </div>
    <p id="esa-mdiff-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>4,000 مجموعة اختبار من المحاكاة: كم مرة وُجد فرق، ومتوسط نصف عرض الفترة</caption>
      <thead><tr><th scope="col">الطريقة</th><th scope="col">وُجد فرق</th><th scope="col">± نقاط</th></tr></thead>
      <tbody id="esa-mdiff-table"></tbody>
    </table>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-mdiff-chart" dir="ltr" viewBox="0 0 360 70" role="img" aria-label="نسبة مجموعات الاختبار التي وُجد فيها فرق" style="width:100%;height:auto"></svg>
      <figcaption>الأعمدة بترتيب الجدول. الطول الكامل يعني <span dir="ltr">100%</span>.</figcaption>
    </figure>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>ابدأ بالقيم الابتدائية. تجد المقارنة المزدوجة الفرق في <span dir="ltr" style="white-space:nowrap">60.8%</span> من مجموعات الاختبار، والصيغة الأخرى في <span dir="ltr" style="white-space:nowrap">15.0%</span>. ونصفا العرض 4.5 و7.4 نقطة.</li>
      <li>اجعل الفرق 0. كل فرق يُوجد الآن إنذار كاذب: <span dir="ltr" style="white-space:nowrap">5.3%</span> للمقارنة المزدوجة، وهو قريب من <span dir="ltr" style="white-space:nowrap">5%</span> الموعودة، و<span dir="ltr" style="white-space:nowrap">0.0%</span> للصيغة الأخرى. وهي ليست حذرة هنا، بل لا ترى.</li>
      <li>أعد الضبط واجعل الاختلاف 30. ونموذجان يخطئان باستقلال أحدهما عن الآخر يختلفان بهذا القدر تقريبًا (<span dir="ltr" style="white-space:nowrap">29%</span>). ولا يفيد التزاوج عندئذ: <span dir="ltr" style="white-space:nowrap">25.4%</span> و<span dir="ltr" style="white-space:nowrap">25.9%</span>.</li>
      <li>أعد الضبط واجعل حالات الاختبار 350. تجد المقارنة المزدوجة الفرق الآن في <span dir="ltr" style="white-space:nowrap">82.2%</span> من مجموعات الاختبار.</li>
    </ul>
  </div>
  <script src="/js/model-difference-lab.js" defer></script>

  <p>كم حالة اختبار تحتاج؟ لقوة <span dir="ltr" style="white-space:nowrap">80%</span> عند مستوى <span dir="ltr" style="white-space:nowrap">5%</span> يحتاج فرق قدره 5 نقاط مع اختلاف <span dir="ltr" style="white-space:nowrap">11%</span> إلى نحو 343 حالة في المقارنة المزدوجة. أما مجموعتا اختبار منفصلتان فتحتاج كل منهما إلى نحو 903 حالات.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) النتائج العددية والتحقق المتقاطع</h2>
  </div>

  <p>والفكرة نفسها في التنبؤات العددية. احسب خسارة النموذجين لكل حالة، مثل مربع الخطأ، وخذ الفرق حالة بحالة، واستعمل متوسط هذه الفروق وخطأها المعياري.</p>

  <p>ومع التحقق المتقاطع استعمل الطيات نفسها للنموذجين. لكن لا تثق باختبار t بسيط لفروق الطيات. فمجموعات التدريب في الطيات المختلفة متداخلة، ولذلك ليست الطيات مستقلة. وقد وجد ديتريش <span dir="ltr" style="white-space:nowrap">(1998)</span> أن مثل هذا الاختبار على 10 طيات يعطي إنذارات كاذبة أكثر من اللازم بعض الشيء، وأن الاختبار نفسه على تقسيمات عشوائية متكررة يعطي منها أكثر بكثير من اللازم. ويدرس نادو وبنجيو <span dir="ltr" style="white-space:nowrap">(2003)</span> طرقًا لتصحيح التباين.</p>

  <p>وتقارن طرق مجموعة الاختبار الواحدة نموذجين <em>لوئما بالفعل</em>. وهي لا تبيّن ماذا يحدث لو دُرّب الاثنان من جديد على بيانات أخرى. وهي تفترض أيضًا استقلال الحالات. فإذا ظهر المريض الواحد عدة مرات فقارن بين النموذجين مريضًا بمريض.</p>

  <div class="card"><strong>اذكر في التقرير:</strong> عدد حالات الاختبار، والأعداد الأربعة أو نسبة الاختلاف، والفرق مع فترة مزدوجة، وهل استُعملت مجموعة الاختبار من قبل.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>المراجع</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Dietterich TG (1998). Approximate statistical tests for comparing supervised classification learning algorithms. <em>Neural Computation</em> 10(7), 1895–1923.</span></li>
    <li><span dir="ltr">Nadeau C, Bengio Y (2003). Inference for the generalization error. <em>Machine Learning</em> 52(3), 239–281.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>بناء جدول الاتفاق والاختلاف</li>
        <li>حساب فترة مزدوجة للفرق في الدقة</li>
        <li>تفسير لماذا تضلل الفترات المنفصلة</li>
        <li>الحكم على المقارنات المبنية على التحقق المتقاطع</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/model-comparison/fair-comparison/">الدرس 3: المقارنة المنصفة وقاعدة الخطأ المعياري الواحد</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/model-comparison/baselines/">الدرس 1: خطوط الأساس: أفضل من ماذا؟</a></div>
      </div>
    </div>
  </div>
</section>

<script src="/js/code-lab.js" defer></script>
