---
layout: default
title: "ما النموذج الإحصائي؟"
seo_title: "ما النموذج الإحصائي؟ التعريف الرسمي وسوء التوصيف"
description: "النموذج الإحصائي عائلة من التوزيعات الاحتمالية مفهرسة بمعلمة: التعريف الرسمي، وأنواع النماذج، ومعنى سوء توصيف النموذج، مع مثال محسوب."
permalink: /ar/mathematical-statistics/statistical-models/what-is-a-statistical-model/
lang: ar
sidebar: false
learning_resource: true
translation_pair: what-is-a-statistical-model
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 1</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">تعريف النموذج</span>
        <span class="badge">عائلة معلمية</span>
      </div>

      <h1>1. ما النموذج الإحصائي؟</h1>
      <p><a href="/mathematical-statistics/statistical-models/what-is-a-statistical-model/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        النموذج الإحصائي عائلة من التوزيعات الاحتمالية التي يمكن أن تكون قد ولّدت البيانات.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/statistical-models/">العودة إلى الوحدة 1</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تبدأ طرق الإمكان من نموذج.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف النموذج الإحصائي بأنه عائلة من التوزيعات، والتمييز بين النموذج والتوزيع الحقيقي للبيانات.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) الفكرة ببساطة</h2>
  </div>

  <p>
    يصف النموذج الإحصائي كيف يمكن أن تكون البيانات قد نتجت، بما في ذلك الجزء العشوائي. وهو لا يسمّي توزيعًا واحدًا، بل يضع عائلة من التوزيعات المرشحة، واحدًا لكل قيمة من قيم المعلمة، ثم تساعدنا البيانات على الاختيار بينها.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) التعريف الرسمي</h2>
  </div>

  <p>
    النموذج الإحصائي مجموعة من التوزيعات الاحتمالية للبيانات:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \mathcal{P}=\{P_\theta:\ \theta\in\Theta\}.
    \]</div>
  </div>
  <div class="card">
    <ul class="bullets">
      <li><span dir="ltr" style="white-space:nowrap">Θ</span> هو فضاء المعلمة، أي مجموعة القيم المسموح بها.</li>
      <li><span dir="ltr" style="white-space:nowrap">θ</span> هي المعلمة المجهولة، وقد تكون لها عدة مركّبات.</li>
      <li><span dir="ltr" style="white-space:nowrap">P<sub>θ</sub></span> هو توزيع البيانات عند هذه القيمة من <span dir="ltr" style="white-space:nowrap">θ</span>.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: النموذج الطبيعي</h2>
  </div>

  <p>
    إذا كانت المشاهدات مستقلة وتتبع كلها <span dir="ltr" style="white-space:nowrap">N(μ, σ²)</span>، فنموذج المشاهدة الواحدة هو
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \{N(\mu,\sigma^2):\ \mu\in\mathbb{R},\ \sigma^2>0\}.
    \]</div>
  </div>
  <p>
    كل زوج <span dir="ltr" style="white-space:nowrap">(μ, σ²)</span> عضو واحد في العائلة. والنموذج هو العائلة كلها مع افتراض الاستقلال.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) ثلاثة أنواع من النماذج</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="النماذج المعلمية وشبه المعلمية واللامعلمية">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النوع</th><th scope="col">المجهول</th><th scope="col">مثال</th></tr></thead>
      <tbody>
        <tr><th scope="row">معلمي</th><td>عدد منتهٍ من الأعداد</td><td>النموذج الطبيعي</td></tr>
        <tr><th scope="row">شبه معلمي</th><td>أعداد ودالة</td><td>انحدار خطي بأخطاء مجهولة الشكل</td></tr>
        <tr><th scope="row">لا معلمي</th><td>توزيع كامل أو دالة كاملة</td><td>كل التوزيعات التي لها كثافة</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    يتناول هذا المقرر النماذج المعلمية.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) النموذج افتراض</h2>
  </div>

  <p>
    إذا كان التوزيع الحقيقي عضوًا في العائلة فالنموذج <strong>صحيح التوصيف</strong>، وتوجد قيمة حقيقية للمعلمة. وإلا فالنموذج <strong>خاطئ التوصيف</strong>، ولا يكون أي عضو فيه صحيحًا تمامًا. ونادرًا ما تتبع البيانات الواقعية نموذجًا بدقة. والسؤال المفيد هو هل يؤثر الفرق في غرضك.
  </p>
  <div class="card">
    <strong>مثال.</strong> تتبع أزمنة الانتظار توزيعًا أسيًّا متوسطه 1، لكننا نستخدم نموذجًا طبيعيًا له المتوسط نفسه والتباين نفسه، وكلاهما يساوي 1.
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الاحتمالات وفق التوزيع الأسي الحقيقي ووفق نموذج طبيعي">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">الحدث</th><th scope="col">الحقيقي</th><th scope="col">النموذج الطبيعي</th></tr></thead>
      <tbody>
        <tr><th scope="row">زمن سالب</th><td>0%</td><td>15.9%</td></tr>
        <tr><th scope="row">أطول من 3</th><td>4.98%</td><td>2.28%</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    يصف النموذج المتوسط جيدًا، لكنه لا يصف الذيلين جيدًا. فقد يكون النموذج نفسه مناسبًا لسؤال وضعيفًا لسؤال آخر.
  </p>
  <p>
    عند سوء التوصيف يقترب مقدِّر الإمكان الأعظم عادةً من عضو العائلة الأقرب إلى الحقيقة بمعنى كولباك–لايبلر، وقد تكون الأخطاء المعيارية المعتادة خاطئة <span dir="ltr" style="white-space:nowrap">(White, 1982)</span>.
  </p>
  <p class="muted-mini">
    <span dir="ltr">White, H. (1982). Maximum likelihood estimation of misspecified models. Econometrica, 50(1), 1–25.</span>
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف النموذج بأنه عائلة من التوزيعات</li>
        <li>تسمية المعلمة وفضاء المعلمة</li>
        <li>التمييز بين النماذج المعلمية وغيرها</li>
        <li>شرح التوصيف الصحيح وسوء التوصيف</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن فضاء المعلمة وقابلية التحديد.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/">
          تابع إلى الدرس 2 ←
        </a>
      </div>
    </div>
  </div>
</section>
