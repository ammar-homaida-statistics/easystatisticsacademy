---
layout: default
title: "فضاء المعلمة وقابلية التحديد"
description: "فضاء المعلمة وقابلية التحديد بأمثلة محلولة: متى تعطي قيم مختلفة للمعلمة التوزيع نفسه، وكيف يُصلَح النموذج، وما الذي يبقى قابلًا للتقدير."
permalink: /ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/
lang: ar
sidebar: false
learning_resource: true
translation_pair: parameter-space-and-identifiability
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 1</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">فضاء المعلمة</span>
        <span class="badge">قابلية التحديد</span>
      </div>

      <h1>2. فضاء المعلمة وقابلية التحديد</h1>
      <p><a href="/mathematical-statistics/statistical-models/parameter-space-and-identifiability/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        تكون المعلمة قابلة للتحديد إذا أدت القيم المختلفة إلى توزيعات مختلفة للبيانات. وإلا فلا يمكن للبيانات أن تميز بين هذه القيم.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/statistical-models/">العودة إلى الوحدة 1</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        زيادة البيانات لا تعالج معلمة غير قابلة للتحديد.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      وصف فضاء المعلمة، والتحقق من قابلية المعلمة للتحديد، ومعرفة ما يمكن تقديره عندما لا تكون كذلك.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) فضاء المعلمة</h2>
  </div>

  <p>
    يضم فضاء المعلمة <span dir="ltr" style="white-space:nowrap">Θ</span> كل القيم المسموح بها للمعلمة:
  </p>
  <div class="card">
    <ul class="bullets">
      <li>برنولي: <span dir="ltr" style="white-space:nowrap">0 &lt; p &lt; 1</span>، أو <span dir="ltr" style="white-space:nowrap">0 ≤ p ≤ 1</span> إذا سُمح بنقطتي الطرفين</li>
      <li>الطبيعي بتباين معلوم: كل قيمة حقيقية لـ <span dir="ltr" style="white-space:nowrap">μ</span></li>
      <li>الطبيعي والمعلمتان مجهولتان: كل قيمة حقيقية لـ <span dir="ltr" style="white-space:nowrap">μ</span> وكل <span dir="ltr" style="white-space:nowrap">σ² &gt; 0</span></li>
    </ul>
  </div>
  <p>
    الاختيار مهم. فمع 10 نجاحات في 10 محاولات يكون تقدير الإمكان الأعظم 1 إذا كان <span dir="ltr" style="white-space:nowrap">Θ = [0, 1]</span>، ولا يوجد إذا كان <span dir="ltr" style="white-space:nowrap">Θ = (0, 1)</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) قابلية التحديد</h2>
  </div>

  <p>
    يكون النموذج قابلًا للتحديد إذا أعطت قيم المعلمة المختلفة دائمًا توزيعات مختلفة:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    P_{\theta_1}=P_{\theta_2}\ \Rightarrow\ \theta_1=\theta_2.
    \]</div>
  </div>
  <p>
    هذه خاصية للنموذج لا للعيّنة. فإذا أعطت قيمتان التوزيع نفسه فلن تفصل بينهما أي كمية من البيانات.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) المثال 1: المربع وحده يهم</h2>
  </div>

  <p>
    ليتبع <span dir="ltr" style="white-space:nowrap">X</span> التوزيع <span dir="ltr" style="white-space:nowrap">N(θ², 1)</span> مع أي قيمة حقيقية لـ <span dir="ltr" style="white-space:nowrap">θ</span>. القيمتان 2 و<span dir="ltr" style="white-space:nowrap">−2</span> تعطيان كلتاهما <span dir="ltr" style="white-space:nowrap">N(4, 1)</span>، فالمعلمة <span dir="ltr" style="white-space:nowrap">θ</span> غير قابلة للتحديد. أما الدالة <span dir="ltr" style="white-space:nowrap">θ²</span> فقابلة للتحديد، وكذلك المقدار <span dir="ltr" style="white-space:nowrap">|θ|</span>. الإشارة هي التي تضيع.
  </p>
  <p>
    <strong>الإصلاح:</strong> قصر الفضاء على <span dir="ltr" style="white-space:nowrap">θ ≥ 0</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) المثال 2: المجموع وحده يهم</h2>
  </div>

  <p>
    ليتبع <span dir="ltr" style="white-space:nowrap">X</span> التوزيع <span dir="ltr" style="white-space:nowrap">N(a + b, 1)</span>. لمشاهدة واحدة <span dir="ltr" style="white-space:nowrap">x = 3</span> يكون لوغاريتم الإمكان، دون الحد الثابت، <span dir="ltr" style="white-space:nowrap">−(3 − a − b)²/2</span>:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="لوغاريتم الإمكان لأربعة أزواج من المعلمات عند مشاهدة واحدة تساوي ثلاثة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">a</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">b</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">a + b</span></th><th scope="col">لوغاريتم الإمكان</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td>2</td><td>3</td><td>0</td></tr>
        <tr><th scope="row">0</th><td>3</td><td>3</td><td>0</td></tr>
        <tr><th scope="row">5</th><td><span dir="ltr" style="white-space:nowrap">−2</span></td><td>3</td><td>0</td></tr>
        <tr><th scope="row">1</th><td>1</td><td>2</td><td><span dir="ltr" style="white-space:nowrap">−0.5</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    الأزواج الثلاثة الأولى متساوية في الجودة، وكذلك كل زوج يحقق <span dir="ltr" style="white-space:nowrap">a + b = 3</span>. فلدالة الإمكان حافة ممتدة بدلًا من قمة.
  </p>
  <p>
    يحدث الأمر نفسه في انحدار له حد ثابت ومتغير مؤشر <strong>لكل</strong> مجموعة. والإصلاح المعتاد هو حذف أحد المؤشرات، انظر <a href="/ar/modeling/multiple-regression/dummy-variables/">المتغيرات الصورية</a>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) ماذا يعني غياب قابلية التحديد للتقدير؟</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>لا يمكن لأي مقدِّر أن يكون متسقًا لـ <span dir="ltr" style="white-space:nowrap">θ</span> عند كل قيمة في <span dir="ltr" style="white-space:nowrap">Θ</span>، لأن للبيانات التوزيع نفسه عند قيمتين مختلفتين.</li>
      <li>يبقى تقدير الدوال القابلة للتحديد ممكنًا: <span dir="ltr" style="white-space:nowrap">θ²</span> في المثال 1 و<span dir="ltr" style="white-space:nowrap">a + b</span> في المثال 2. وكثيرًا ما تعتمد التنبؤات على هذه الدوال وحدها.</li>
      <li>قد تطبع البرامج إجابة مع ذلك. لكنها تعتمد على نقطة البداية أو على قيد خفي، لا على البيانات.</li>
    </ul>
  </div>
  <div class="card">
    <strong>تبديل التسميات.</strong> في خليط من توزيعين طبيعيين يعطي تبادل اسمي المركّبتين التوزيع نفسه. فالمركّبتان قابلتان للتحديد باستثناء ترتيبهما. ولا ضرر في ذلك إذا ثبّتَّ ترتيبًا، مثل <span dir="ltr" style="white-space:nowrap">μ₁ &lt; μ₂</span>، وكانت المركّبتان مختلفتين فعلًا.
  </div>
  <p>
    قابلية التحديد شرط ضروري للتقدير المتسق لـ <span dir="ltr" style="white-space:nowrap">θ</span>، لكنها لا تكفي. ويعرض درس <a href="/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/" hreflang="en" lang="en" dir="ltr">Consistency of the MLE (English)</a> الشروط الأخرى.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>كتابة فضاء المعلمة لنموذج</li>
        <li>التحقق من قابلية التحديد انطلاقًا من التعريف</li>
        <li>إصلاح نموذج بفرض قيد</li>
        <li>بيان ما يمكن تقديره دون قابلية التحديد</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن افتراضي الاستقلال وتماثل التوزيع وبنية النموذج.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/">
          تابع إلى الدرس 3 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/statistical-models/what-is-a-statistical-model/">
            الدرس 1: ما النموذج الإحصائي؟
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
