---
layout: default
title: "جمعية المعلومات والبيانات المستقلة المتماثلة"
description: "لماذا تُجمع معلومات فيشر للمشاهدات المستقلة، ولماذا تتناسب مع حجم العيّنة، وكيف يقلل الارتباط بين المشاهدات المعلومات الفعلية."
permalink: /ar/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/
lang: ar
sidebar: false
learning_resource: true
translation_pair: information-additivity-and-iid
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 5</span>
        <span class="badge">الدرس 4</span>
        <span class="badge">الجمعية</span>
        <span class="badge">مستقلة ومتماثلة التوزيع</span>
      </div>

      <h1>4. جمعية المعلومات والبيانات المستقلة المتماثلة</h1>
      <p><a href="/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        عند الاستقلال تُجمع معلومات فيشر التي تقدمها كل مشاهدة. وهذا يفسر لماذا تتحسن الدقة مع زيادة حجم العيّنة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/fisher-information-and-efficiency/">العودة إلى الوحدة 5</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تنمو المعلومات خطيًا مع <span dir="ltr" style="white-space:nowrap">n</span> للبيانات المستقلة والمتماثلة التوزيع.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم سبب جمع معلومات فيشر للمشاهدات المستقلة، وسبب تناسبها عادةً مع حجم العيّنة.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) لوغاريتم الإمكان للبيانات المستقلة المتماثلة</h2>
  </div>

  <div class="card">
    للمشاهدات المستقلة والمتماثلة التوزيع:
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\theta)
    =
    \sum_{i=1}^n \log f(X_i;\theta).
    \]</div>
  </div>

  <p class="muted-mini">
    لوغاريتم الإمكان الكلي مجموع.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) جمعية الدرجة</h2>
  </div>

  <div class="card">
    تصبح الدرجة
    <div class="esa-math-ltr" dir="ltr">\[
    U(\theta)
    =
    \sum_{i=1}^n U_i(\theta).
    \]</div>
  </div>

  <p>
    وعند الاستقلال:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(U(\theta))
    =
    \sum_{i=1}^n \text{Var}(U_i(\theta)).
    \]</div>
  </p>

  <p class="muted-mini">
    يجعل الاستقلال التغاير بين المشاهدات المختلفة صفرًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) جمعية المعلومات</h2>
  </div>

  <div class="card">
    بما أن
    <div class="esa-math-ltr" dir="ltr">\[
    I(\theta) = \mathbb{E}[U(\theta)^2],
    \]</div>
    نحصل على
    <div class="esa-math-ltr" dir="ltr">\[
    I_n(\theta)
    =
    n I_1(\theta).
    \]</div>
  </div>

  <p class="muted-mini">
    الاستقلال يعطي المجموع، وتماثل التوزيعات يجعل الحدود كلها متساوية، فينتج <span dir="ltr" style="white-space:nowrap">n</span> ضرب حد واحد.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) النتيجة لحد كرامر–راو</h2>
  </div>

  <div class="card">
    يصبح حد كرامر–راو للمقدِّر غير المتحيز
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{n I_1(\theta)}.
    \]</div>
  </div>

  <p>
    كلما زاد \(n\) انخفض الحد الأدنى.
  </p>

  <p class="muted-mini">
    يتقلص حد التباين مثل <span dir="ltr" style="white-space:nowrap">1/n</span>، ولذلك يتقلص حد الانحراف المعياري مثل <span dir="ltr" style="white-space:nowrap">1/√n</span>. فأربعة أضعاف البيانات تخفضه إلى النصف.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) أثر عدم الاستقلال</h2>
  </div>

  <p>
    افترض أن لعدد <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات الطبيعية متوسطًا مشتركًا <span dir="ltr" style="white-space:nowrap">μ</span> وتباينًا <span dir="ltr" style="white-space:nowrap">σ²</span>، وأن الارتباط بين كل زوج منها هو <span dir="ltr" style="white-space:nowrap">ρ</span> نفسه. عندئذٍ تكون المعلومات عن <span dir="ltr" style="white-space:nowrap">μ</span>
  </p>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    I_n(\mu) = \frac{n}{\sigma^2\,[1+(n-1)\rho]}.
    \]</div>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="المعلومات عن المتوسط مع الارتباط ودونه، بوحدة مقلوب سيغما تربيع">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>المعلومات عن <span dir="ltr" style="white-space:nowrap">μ</span> بوحدة <span dir="ltr" style="white-space:nowrap">1/σ²</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">n</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">ρ = 0</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">ρ = 0.1</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">10</th><td>10</td><td>5.26</td></tr>
        <tr><th scope="row">100</th><td>100</td><td>9.17</td></tr>
        <tr><th scope="row">1,000</th><td>1,000</td><td>9.91</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    عندما <span dir="ltr" style="white-space:nowrap">ρ = 0.1</span> لا يمكن أن تتجاوز المعلومات <span dir="ltr" style="white-space:nowrap">1/(ρσ²) = 10/σ²</span> مهما كبر <span dir="ltr" style="white-space:nowrap">n</span>. ومعاملة البيانات غير المستقلة كأنها مستقلة قد تبالغ كثيرًا في تقدير الدقة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) الفكرة الحدسية</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>بيانات أكثر، انحناء أكبر</h3>
      <p style="margin:0;">
        يصبح لوغاريتم الإمكان أكثر حدة.
      </p>
    </div>

    <div class="card">
      <h3>بيانات أكثر، تباين أصغر</h3>
      <p style="margin:0;">
        يتقلص حد التباين متناسبًا مع \(1/n\).
      </p>
    </div>

    <div class="card">
      <h3>الاستقلال مهم</h3>
      <p style="margin:0;">
        عدم الاستقلال يُسقط الجمعية، كما يبيّن الجدول.
      </p>
    </div>

    <div class="card">
      <h3>أساس للنظرية التقاربية</h3>
      <p style="margin:0;">
        يؤدي لاحقًا إلى التقريب الطبيعي.
      </p>
    </div>

  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>فهم سبب جمع المعلومات عند الاستقلال</li>
        <li>رؤية التناسب الخطي مع حجم العيّنة</li>
        <li>ربط الجمعية بتقلص التباين</li>
        <li>الاستعداد للنظرية التقاربية لمقدِّر الإمكان الأعظم</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نقدّم الآن تمهيدًا يبيّن كيف تحدد معلومات فيشر التباين التقاربي لمقدِّر الإمكان الأعظم.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/">
          تابع إلى الدرس 5 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 3: الكفاءة
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
