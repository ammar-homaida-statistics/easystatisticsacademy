---
layout: default
title: "الكفاءة ومقارنة المقدِّرات"
description: "مقارنة المقدِّرات بالتباين ومتوسط مربع الخطأ، والكفاءة النسبية والتقاربية للمتوسط والوسيط، والصلة بحد كرامر–راو الأدنى."
permalink: /ar/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/
lang: ar
sidebar: false
learning_resource: true
translation_pair: efficiency-and-comparing-estimators
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 4</span>
        <span class="badge">الدرس 4</span>
        <span class="badge">الكفاءة</span>
        <span class="badge">المقارنة</span>
      </div>

      <h1>4. الكفاءة ومقارنة المقدِّرات</h1>
      <p><a href="/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        عند وجود عدة مقدِّرات للمعلمة نفسها نحتاج إلى معايير واضحة لتحديد الأفضل منها.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/estimator-properties/">العودة إلى الوحدة 4</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        التباين الأصغر يعني تشتتًا أقل للتقديرات. ومتوسط مربع الخطأ الأصغر يعني خطأ مربعًا أقل في المتوسط، بما فيه التحيز.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      مقارنة المقدِّرات بالتباين ومتوسط مربع الخطأ، وتعريف مفهوم الكفاءة النسبية.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) مقارنة المقدِّرات غير المتحيزة</h2>
  </div>

  <div class="card">
    افترض أن \(\hat{\theta}_1\) و\(\hat{\theta}_2\) غير متحيزين.
  </div>

  <div class="card">
    نفضّل المقدِّر ذا التباين الأصغر:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta}_1) < \text{Var}(\hat{\theta}_2).
    \]</div>
  </div>

  <p class="muted-mini">
    بين المقدِّرات غير المتحيزة يعني التباين الأصغر دقة أعلى.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مقارنة المقدِّرات عمومًا</h2>
  </div>

  <div class="card">
    نقارن في الحالة العامة متوسط مربع الخطأ:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{MSE}(\hat{\theta})
    =
    \text{Var}(\hat{\theta})
    +
    \text{Bias}(\hat{\theta})^2.
    \]</div>
  </div>

  <p>
    يعتمد متوسط مربع الخطأ عادةً على المعلمة المجهولة، ولذلك كثيرًا ما لا يوجد فائز في كل الحالات. قارن متوسط العيّنة <span dir="ltr" style="white-space:nowrap">X̄</span> بالمقدِّر المنكمش <span dir="ltr" style="white-space:nowrap">0.8 X̄</span> لبيانات طبيعية مع <span dir="ltr" style="white-space:nowrap">σ = 1</span> و<span dir="ltr" style="white-space:nowrap">n = 10</span>:
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="متوسط مربع الخطأ لمتوسط العيّنة وللمتوسط المنكمش عند أربع قيم للمتوسط الحقيقي">
    <table style="display:table;min-width:0;white-space:normal">
      <caption><span dir="ltr" style="white-space:nowrap">MSE = 0.064 + 0.04 μ²</span> للمقدِّر <span dir="ltr" style="white-space:nowrap">0.8 X̄</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">μ</span> الحقيقي</th><th scope="col"><span dir="ltr" style="white-space:nowrap">MSE(X̄)</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">MSE(0.8 X̄)</span></th></tr></thead>
      <tbody>
        <tr><td>0</td><td>0.100</td><td>0.064</td></tr>
        <tr><td>0.5</td><td>0.100</td><td>0.074</td></tr>
        <tr><td>1</td><td>0.100</td><td>0.104</td></tr>
        <tr><td>2</td><td>0.100</td><td>0.224</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    يفيد الانكماش نحو 0 عندما تكون <span dir="ltr" style="white-space:nowrap">|μ|</span> أصغر من 0.95، ويضر عندما تكون أكبر.
  </p>

  <p class="muted-mini">
    هذه هي الفكرة وراء مقدِّرات الانكماش: فهي تفيد عندما تكون القيمة المستهدفة تخمينًا جيدًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) الكفاءة النسبية</h2>
  </div>

  <div class="card">
    الكفاءة النسبية للمقدِّر \(\hat{\theta}_1\) بالنسبة إلى \(\hat{\theta}_2\) هي
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Eff}(\hat{\theta}_1, \hat{\theta}_2)
    =
    \frac{\text{Var}(\hat{\theta}_2)}{\text{Var}(\hat{\theta}_1)}.
    \]</div>
  </div>

  <p class="muted-mini">
    إذا زادت هذه النسبة على 1 كان المقدِّر الأول أكفأ. وُضع هذا التعريف للمقدِّرات غير المتحيزة. أما المتحيزة فقارن متوسط مربع الخطأ لها.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال: المتوسط مقابل مشاهدة واحدة</h2>
  </div>

  <div class="card">
    لبيانات مستقلة ومتماثلة التوزيع تباينها \(\sigma^2\):
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\bar{X})
    =
    \frac{\sigma^2}{n}.
    \]</div>
  </div>

  <div class="card">
    ولمشاهدة واحدة:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(X_1) = \sigma^2.
    \]</div>
  </div>

  <p class="muted-mini">
    الكفاءة النسبية هي <span dir="ltr" style="white-space:nowrap">n</span>: فاستخدام مشاهدة واحدة يهدر معلومات المشاهدات الباقية وعددها <span dir="ltr" style="white-space:nowrap">n − 1</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) الكفاءة في العيّنات المحدودة مقابل الكفاءة التقاربية</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>العيّنات المحدودة</h3><p style="margin:0;">قارن التباينات الدقيقة عند قيمة <span dir="ltr" style="white-space:nowrap">n</span> المعطاة.</p></div>
    <div class="card"><h3>التقاربية</h3><p style="margin:0;">قارن تباينات التوزيعات التقاربية للمقدار <span dir="ltr" style="white-space:nowrap">√n (T − θ)</span>، حيث <span dir="ltr" style="white-space:nowrap">T</span> هو المقدِّر.</p></div>
  </div>

  <p>
    الضرب في <span dir="ltr" style="white-space:nowrap">√n</span> ضروري. فالتباينان الأصليان لمقدِّرين متسقين يقتربان عادةً من 0 كلاهما، ومقارنة 0 مع 0 لا تفيد شيئًا.
  </p>

  <div class="card">
    لوسيط العيّنة، حيث <span dir="ltr" style="white-space:nowrap">f</span> الكثافة عند المركز <span dir="ltr" style="white-space:nowrap">θ</span>،
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\text{median}-\theta)
    \xrightarrow{d}
    N\left(0,\frac{1}{4f(\theta)^2}\right).
    \]</div>
  </div>

  <div class="table-wrap" tabindex="0" role="region" aria-label="التباين التقاربي للمتوسط والوسيط لتوزيعين تباينهما 1">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>التباينات التقاربية بعد الضرب في <span dir="ltr" style="white-space:nowrap">√n</span></caption>
      <thead><tr><th scope="col">البيانات (<span dir="ltr" style="white-space:nowrap">σ² = 1</span>)</th><th scope="col">المتوسط</th><th scope="col">الوسيط</th><th scope="col">كفاءة الوسيط</th></tr></thead>
      <tbody>
        <tr><td>طبيعي</td><td>1</td><td>1.571</td><td>0.637</td></tr>
        <tr><td>لابلاس</td><td>1</td><td>0.5</td><td>2</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    للبيانات الطبيعية يحتاج الوسيط إلى مشاهدات أكثر من المتوسط بنحو 57% لبلوغ الدقة نفسها. ولبيانات لابلاس يحتاج إلى نصف العدد فقط.
  </p>

  <p class="muted-mini">
    الكفاءة خاصية للمقدِّر والنموذج معًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) هل توجد أفضل قيمة ممكنة؟</h2>
  </div>

  <div class="card">
    في النموذج المنتظم لا يمكن أن يقل تباين مقدِّر غير متحيز عن حد كرامر–راو:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{n I_1(\theta)}.
    \]</div>
  </div>

  <p>
    لمتوسط البيانات الطبيعية يساوي الحد <span dir="ltr" style="white-space:nowrap">σ²/n</span>. ويبلغه متوسط العيّنة، فلا يوجد مقدِّر غير متحيز أفضل منه. البرهان في <a href="/ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">الوحدة 5: حد كرامر–راو الأدنى</a>.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>مقارنة المقدِّرات غير المتحيزة بالتباين</li>
        <li>مقارنة المقدِّرات عمومًا بمتوسط مربع الخطأ</li>
        <li>تعريف الكفاءة النسبية</li>
        <li>الاستعداد لحدود الكفاءة المبنية على المعلومات</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نقدّم الآن تمهيدًا للكفاية، ونرى كيف تحتفظ بعض الإحصاءات بكل المعلومات عن المعلمة.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/estimator-properties/sufficiency-preview/">
          تابع إلى الدرس 5 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/estimator-properties/consistency-basic-idea/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 3: الاتساق
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
