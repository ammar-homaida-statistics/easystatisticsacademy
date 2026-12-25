---
layout: default
title: "معلومات فيشر (التعريف)"
description: "تعريف معلومات فيشر بالانحناء المتوقع للوغاريتم الإمكان وبتباين الدرجة، وتفسيرها مقياسًا للدقة، مع مثال برنولي وحالة عدة معلمات."
permalink: /ar/mathematical-statistics/fisher-information-and-efficiency/fisher-information-definition/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fisher-information-definition
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 5</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">المعلومات</span>
        <span class="badge">الانحناء</span>
      </div>

      <h1>1. معلومات فيشر (التعريف)</h1>
      <p><a href="/mathematical-statistics/fisher-information-and-efficiency/fisher-information-definition/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تقيس معلومات فيشر مقدار انحناء لوغاريتم الإمكان، في المتوسط، عند القيمة الحقيقية للمعلمة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/fisher-information-and-efficiency/">العودة إلى الوحدة 5</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        الانحناء الأكبر يعني معلومات أكثر.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف معلومات فيشر تعريفًا دقيقًا، وتفسيرها مقياسًا لدقة المقدِّر.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) التعريف بالانحناء المتوقع</h2>
  </div>

  <div class="card">
    ليكن لوغاريتم الإمكان
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\theta).
    \]</div>
  </div>

  <div class="card">
    تُعرَّف معلومات فيشر بالصيغة
    <div class="esa-math-ltr" dir="ltr">\[
    I(\theta)
    =
    \mathbb{E}\!\left[
      -\frac{\partial^2}{\partial \theta^2} \ell(\theta)
    \right].
    \]</div>
  </div>

  <p class="muted-mini">
    وهي الانحناء المتوقع للوغاريتم الإمكان.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) التعريف بدالة الدرجة</h2>
  </div>

  <div class="card">
    دالة الدرجة هي
    <div class="esa-math-ltr" dir="ltr">\[
    U(\theta) = \frac{\partial}{\partial \theta}\,\ell(\theta).
    \]</div>
  </div>

  <div class="card">
    بشروط الانتظام يكون متوسطها عند القيمة الحقيقية صفرًا، ومن ثم
    <div class="esa-math-ltr" dir="ltr">\[
    I(\theta) = \mathbb{E}[U(\theta)^2] = \operatorname{Var}(U(\theta)).
    \]</div>
  </div>

  <p>
    <strong>ما هذه الشروط؟</strong> يجب ألا تعتمد مجموعة القيم الممكنة للبيانات على <span dir="ltr" style="white-space:nowrap">θ</span>، وأن يكون لوغاريتم الكثافة قابلًا للاشتقاق مرتين بالنسبة إلى <span dir="ltr" style="white-space:nowrap">θ</span>، وأن يجوز تبديل ترتيب الاشتقاق والتكامل. ودون هذه الشروط قد يختلف التعريفان.
  </p>

  <div class="card">
    <strong>عندما لا تتحقق.</strong> لعدد <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات من <span dir="ltr" style="white-space:nowrap">Uniform(0, θ)</span> يكون <span dir="ltr" style="white-space:nowrap">ℓ(θ) = −n log θ</span> لكل <span dir="ltr" style="white-space:nowrap">θ</span> أكبر من أكبر مشاهدة. والدرجة هي <span dir="ltr" style="white-space:nowrap">−n/θ</span>، ومتوسطها ليس صفرًا أبدًا. ومتوسط مربعها <span dir="ltr" style="white-space:nowrap">n²/θ²</span>، لكن الانحناء المتوقع <span dir="ltr" style="white-space:nowrap">−n/θ²</span>. فالصيغتان مختلفتان، ولا تنطبق نتائج هذه الوحدة على هذا النموذج.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) التفسير</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>إمكان حاد</h3>
      <p style="margin:0;">
        قيمة كبيرة للمقدار \(I(\theta)\): قمة ضيقة، ويمكن بلوغ تباين صغير.
      </p>
    </div>

    <div class="card">
      <h3>إمكان مسطح</h3>
      <p style="margin:0;">
        قيمة صغيرة للمقدار \(I(\theta)\): قمة عريضة، وتباين كل مقدِّر غير متحيز كبير.
      </p>
    </div>

    <div class="card">
      <h3>حجم العيّنة</h3>
      <p style="margin:0;">
        للبيانات المستقلة والمتماثلة التوزيع من نموذج منتظم تتناسب المعلومات مع \(n\).
      </p>
    </div>

    <div class="card">
      <h3>خاصية للنموذج</h3>
      <p style="margin:0;">
        تعتمد معلومات فيشر على النموذج وعلى المعلمة.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال: نموذج برنولي</h2>
  </div>

  <div class="card">
    لعدد <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات المستقلة من <span dir="ltr" style="white-space:nowrap">Bernoulli(p)</span>،
    <div class="esa-math-ltr" dir="ltr">\[
    I(p) = \frac{n}{p(1-p)}.
    \]</div>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="معلومات فيشر ومقلوب جذرها التربيعي لعشرين مشاهدة من توزيع برنولي">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption><span dir="ltr" style="white-space:nowrap">n = 20</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">p</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">I(p)</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">1/√I(p)</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td>80.0</td><td>0.112</td></tr>
        <tr><th scope="row">0.3</th><td>95.2</td><td>0.102</td></tr>
        <tr><th scope="row">0.1</th><td>222.2</td><td>0.067</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    تبلغ المعلومات أدنى قيمة عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span>، حيث يكون تباين النتائج أكبر ما يمكن. والعمود الأخير هو أصغر انحراف معياري ممكن لمقدِّر غير متحيز للمعلمة <span dir="ltr" style="white-space:nowrap">p</span>.
  </p>

  <div class="card">
    <strong>تعتمد المعلومات على مقياس المعلمة.</strong> للوغاريتم الأرجحية <span dir="ltr" style="white-space:nowrap">log(p/(1 − p))</span> تكون المعلومات <span dir="ltr" style="white-space:nowrap">n p(1 − p)</span>، وهي الآن في أعلى قيمة عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span>. فعبارة «معلومات أكثر» لا معنى لها إلا لمعلمة محددة.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) عدة معلمات</h2>
  </div>

  <p>
    عند وجود عدة معلمات تصبح المعلومات مصفوفة. لعدد <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات من توزيع طبيعي معلمتاه <span dir="ltr" style="white-space:nowrap">μ</span> و<span dir="ltr" style="white-space:nowrap">σ²</span>:
  </p>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    I(\mu,\sigma^2) =
    \begin{pmatrix}
    n/\sigma^2 & 0\\
    0 & n/(2\sigma^4)
    \end{pmatrix}.
    \]</div>
  </div>

  <p class="muted-mini">
    يعني الصفران أن الجهل بإحدى المعلمتين لا يقلل، في العيّنات الكبيرة، دقة تقدير الأخرى.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف معلومات فيشر بالانحناء</li>
        <li>تعريفها بتباين الدرجة</li>
        <li>تفسيرها هندسيًا</li>
        <li>الاستعداد لحد كرامر–راو الأدنى</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نشتق الآن الحد الأدنى الأساسي لتباين المقدِّرات غير المتحيزة.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">
          تابع إلى الدرس 2 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الوحدة السابقة</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/estimator-properties/" style="color:#1a73e8; text-decoration:underline;">
            الوحدة 4: خصائص المقدِّرات
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
