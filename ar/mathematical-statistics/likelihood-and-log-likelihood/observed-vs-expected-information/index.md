---
layout: default
title: "المعلومات المشاهدة مقابل المعلومات المتوقعة"
description: "المعلومات المشاهدة والمعلومات المتوقعة (معلومات فيشر): التعريف، وصلة انحناء لوغاريتم الإمكان بدقة المقدِّر، ومثال برنولي محسوب، وحدود التقريب."
permalink: /ar/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/
lang: ar
sidebar: false
learning_resource: true
translation_pair: observed-vs-expected-information
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 2</span>
        <span class="badge">الدرس 4</span>
        <span class="badge">الانحناء</span>
        <span class="badge">المعلومات</span>
      </div>

      <h1>4. المعلومات المشاهدة مقابل المعلومات المتوقعة</h1>
      <p><a href="/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        يرتبط انحناء لوغاريتم الإمكان ارتباطًا وثيقًا بدقة المقدِّر. والمعلومات تقيس هذا الانحناء.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/">العودة إلى الوحدة 2</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        الانحناء يقيس مدى اليقين.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف المعلومات المشاهدة والمتوقعة وفهم صلة الانحناء بتباين المقدِّر.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) المشتقة الثانية للوغاريتم الإمكان</h2>
  </div>

  <div class="card">
    المشتقة الثانية هي
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{\partial^2}{\partial \theta^2} \ell(\theta).
    \]</div>
  </div>

  <p style="margin-top:.75rem;">
    عند قيمة عظمى داخلية ملساء تكون هذه الكمية صفرًا أو سالبة، وهي سالبة عادة.
  </p>

  <div class="card">
    ومقدار الانحناء هو
    <div class="esa-math-ltr" dir="ltr">\[
    -\frac{\partial^2}{\partial \theta^2} \ell(\theta).
    \]</div>
  </div>

  <p class="muted-mini">
    الانحناء الأكبر يعني قمة أحدّ ودقة أعلى.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) المعلومات المشاهدة</h2>
  </div>

  <div class="card">
    دالة الانحناء للعيّنة المشاهدة هي
    <div class="esa-math-ltr" dir="ltr">\[
    J(\theta) = -\frac{\partial^2}{\partial \theta^2}\,\ell(\theta).
    \]</div>
    <strong>المعلومات المشاهدة</strong> هي قيمتها عند تقدير الإمكان الأعظم، <span dir="ltr" style="white-space:nowrap">J(θ̂)</span>.
  </div>

  <p>
    نقطة الحساب مهمة. فالخطأ المعياري لتقدير الإمكان الأعظم يستخدم الانحناء عند قمة لوغاريتم الإمكان، لا عند قيمة أخرى لـ <span dir="ltr" style="white-space:nowrap">θ</span>:
  </p>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \widehat{\operatorname{SE}}(\hat{\theta}) = \frac{1}{\sqrt{J(\hat{\theta})}}.
    \]</div>
  </div>

  <p class="muted-mini">
    وهي تعتمد على العيّنة المشاهدة بعينها.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) المعلومات المتوقعة (معلومات فيشر)</h2>
  </div>

  <div class="card">
    المعلومات المتوقعة هي
    <div class="esa-math-ltr" dir="ltr">\[
    I(\theta)
    =
    \mathbb{E}\left[
    -\frac{\partial^2}{\partial \theta^2} \ell(\theta)
    \right].
    \]</div>
  </div>

  <div class="card">
    وبشروط الانتظام،
    <div class="esa-math-ltr" dir="ltr">\[
    I(\theta)
    =
    \mathbb{E}\left[ U(\theta)^2 \right].
    \]</div>
  </div>

  <p class="muted-mini">
    معلومات فيشر خاصية للنموذج، لا لمجموعة بيانات بعينها.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) التفسير</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>إمكان حادّ</h3>
      <p style="margin:0;">
        معلومات كبيرة ← قمة ضيقة ← مقدِّر دقيق.
      </p>
    </div>

    <div class="card">
      <h3>إمكان مسطح</h3>
      <p style="margin:0;">
        معلومات قليلة ← قمة عريضة ← تباين كبير.
      </p>
    </div>

    <div class="card">
      <h3>المشاهدة مقابل المتوقعة</h3>
      <p style="margin:0;">
        تتغير المشاهدة من عيّنة إلى أخرى، والمتوقعة هي متوسط الانحناء النظري.
      </p>
    </div>

    <div class="card">
      <h3>الصلة بالتباين (تمهيد)</h3>
      <p style="margin:0;">
        في العيّنات الكبيرة من نموذج منتظم يكون <span dir="ltr" style="white-space:nowrap">Var(θ̂) ≈ 1/I(θ)</span>، حيث <span dir="ltr" style="white-space:nowrap">I(θ)</span> هي المعلومات في كل المشاهدات وعددها <span dir="ltr" style="white-space:nowrap">n</span>.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) مثال: نموذج برنولي</h2>
  </div>

  <div class="card">
    مع <span dir="ltr" style="white-space:nowrap">s</span> نجاحًا في <span dir="ltr" style="white-space:nowrap">n</span> محاولة،
    <div class="esa-math-ltr" dir="ltr">\[
    J(p) = \frac{s}{p^2} + \frac{n-s}{(1-p)^2}.
    \]</div>
    <div class="esa-math-ltr" dir="ltr">\[
    I(p) = \frac{n}{p(1-p)}.
    \]</div>
  </div>

  <p>
    خذ <span dir="ltr" style="white-space:nowrap">s = 7</span> و<span dir="ltr" style="white-space:nowrap">n = 10</span>، إذن <span dir="ltr" style="white-space:nowrap">p̂ = 0.7</span>. عند <span dir="ltr" style="white-space:nowrap">p̂</span> تتساوى الكميتان في هذا النموذج، وعند قيم أخرى لـ <span dir="ltr" style="white-space:nowrap">p</span> تختلفان.
  </p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الانحناء المشاهد والمعلومات المتوقعة عند سبعة نجاحات في عشر محاولات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption><span dir="ltr" style="white-space:nowrap">s = 7, n = 10</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">p</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">J(p)</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">I(p)</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">0.6</th><td>38.19</td><td>41.67</td></tr>
        <tr><th scope="row">0.7</th><td>47.62</td><td>47.62</td></tr>
        <tr><th scope="row">0.8</th><td>85.94</td><td>62.50</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    الخطأ المعياري المقدَّر هو <span dir="ltr" style="white-space:nowrap">1/√47.62 = 0.145</span>.
  </p>

  <p>
    في نماذج كثيرة تكون <span dir="ltr" style="white-space:nowrap">J(θ̂)</span> و<span dir="ltr" style="white-space:nowrap">I(θ̂)</span> عددين مختلفين، مثلًا لموقع توزيع كوشي. وكلتاهما تعطي أخطاء معيارية صالحة في العيّنات الكبيرة عندما يكون النموذج صحيحًا. وكثيرًا ما تعرض البرامج الصيغة المشاهدة.
  </p>

  <div class="card">
    <strong>حد التقريب.</strong> إذا كانت المشاهدات العشر كلها 0 فإن <span dir="ltr" style="white-space:nowrap">p̂ = 0</span> على الحد. ولا يمكن استخدام صيغة الانحناء هناك، وخطأ معياري يساوي صفرًا سيكون مضلِّلًا.
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف المعلومات المشاهدة</li>
        <li>تعريف المعلومات المتوقعة (معلومات فيشر)</li>
        <li>فهم التفسير القائم على الانحناء</li>
        <li>التهيئة لحد كرامر–راو الأدنى</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        قبل إثبات نتائج الكفاءة علينا أن نفهم الافتراضات التي تقوم عليها النظرية.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/">
          تابع إلى الدرس 5 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/score-function/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 3: دالة الدرجة
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
