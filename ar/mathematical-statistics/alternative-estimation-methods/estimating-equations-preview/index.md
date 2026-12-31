---
layout: default
title: "معادلات التقدير (تمهيد)"
description: "تعريف المقدِّرات بوصفها حلولًا لمعادلات: العزوم والإمكان والوسيط ومقدِّر هوبر، مع الخطأ المعياري بصيغة الشطيرة في مثال محسوب."
permalink: /ar/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: estimating-equations-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 7</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">المعادلات</span>
        <span class="badge">التعميم</span>
      </div>

      <h1>2. معادلات التقدير (تمهيد)</h1>
      <p><a href="/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        يُعرَّف كثير من المقدِّرات بوصفها حلولًا لمعادلات. ويوحّد هذا المنظور طريقة العزوم والإمكان وأساليب التقدير الحديثة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/alternative-estimation-methods/">العودة إلى الوحدة 7</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        التقدير حل لمعادلات، وليس تعظيمًا لدوال فقط.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم كيفية تعريف المقدِّرات بوصفها حلولًا لمعادلات، وكيف يعمّم ذلك طريقة العزوم وطرق الإمكان.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) الفكرة العامة</h2>
  </div>

  <p>
    يُعرَّف كثير من المقدِّرات بأنه الحل <span dir="ltr" style="white-space:nowrap">θ̂</span> لمعادلة من الشكل
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \sum_{i=1}^{n} \psi(X_i,\hat{\theta}) = 0.
    \]</div>
  </div>
  <p>
    تحدد الدالة ψ ما الذي يُقدَّر، ومقدار ما تسهم به كل مشاهدة. ولكي تشير المعادلة إلى القيمة الحقيقية θ₀ يجب أن تكون <strong>غير متحيزة</strong>:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[\psi(X,\theta_0)] = 0.
    \]</div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مقدِّرات مألوفة بوصفها حالات خاصة</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>طريقة العزوم</h3>
      <p style="margin:0;">
        ψ هي الفرق بين إحدى قوى X وقيمتها المتوقعة. وفي حالة المتوسط <span dir="ltr" style="white-space:nowrap">ψ = x − θ</span>.
      </p>
    </div>

    <div class="card">
      <h3>الإمكان الأعظم</h3>
      <p style="margin:0;">
        ψ هي درجة المشاهدة الواحدة. ويصح ذلك عندما تقع القيمة العظمى داخل فضاء المعلمة.
      </p>
    </div>

    <div class="card">
      <h3>الوسيط</h3>
      <p style="margin:0;">
        ψ هي إشارة <span dir="ltr" style="white-space:nowrap">x − θ</span>. ويقع فوق الحل عدد من المشاهدات يساوي ما يقع تحته.
      </p>
    </div>

    <div class="card">
      <h3>مقدِّر هوبر</h3>
      <p style="margin:0;">
        ψ هي <span dir="ltr" style="white-space:nowrap">x − θ</span> مقصوصة عند <span dir="ltr" style="white-space:nowrap">−c</span> وc. وهو حل وسط بين المتوسط والوسيط.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال محلول: ثلاث معادلات ومجموعة بيانات واحدة</h2>
  </div>

  <p>
    لنأخذ البيانات 1 و2 و3 و4 و20. وفي مقدِّر هوبر نستخدم <span dir="ltr" style="white-space:nowrap">c = 4</span>.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="تقديرات المتوسط والوسيط وهوبر للمشاهدات الخمس نفسها">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>البيانات: <span dir="ltr" style="white-space:nowrap">1, 2, 3, 4, 20</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">ψ(x, θ)</span></th><th scope="col">التقدير</th><th scope="col">القيمة المحسوبة للمشاهدة 20</th></tr></thead>
      <tbody>
        <tr><th scope="row"><span dir="ltr" style="white-space:nowrap">x − θ</span></th><td><span dir="ltr">6.0</span></td><td><span dir="ltr">14</span></td></tr>
        <tr><th scope="row">إشارة <span dir="ltr" style="white-space:nowrap">x − θ</span></th><td><span dir="ltr">3.0</span></td><td><span dir="ltr">1</span></td></tr>
        <tr><th scope="row"><span dir="ltr" style="white-space:nowrap">x − θ</span> مقصوصة عند <span dir="ltr" style="white-space:nowrap">±4</span></th><td><span dir="ltr">3.5</span></td><td><span dir="ltr">4</span></td></tr>
      </tbody>
    </table>
  </div>
  <div class="card">
    <strong>التحقق من هوبر.</strong> عند <span dir="ltr" style="white-space:nowrap">θ = 3.5</span> تكون الفروق <span dir="ltr" style="white-space:nowrap">−2.5</span> و<span dir="ltr" style="white-space:nowrap">−1.5</span> و<span dir="ltr" style="white-space:nowrap">−0.5</span> و0.5 و16.5. ويُقص الأخير إلى 4، فيكون المجموع <span dir="ltr" style="white-space:nowrap">−4 + 4 = 0</span>.
  </div>
  <p>
    تسحب القيمة 20 المتوسط بعيدًا عن بقية البيانات. والدالة ψ المحدودة تحدّ من قدرة أي مشاهدة منفردة على السحب. وتعود الدروس التالية إلى هذه الفكرة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) الأخطاء المعيارية من دون النموذج الكامل</h2>
  </div>

  <p>
    بشروط الانتظام يكون الحل طبيعيًا تقاربيًا، وتباينه من صيغة <strong>الشطيرة</strong> (Sandwich):
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\hat{\theta}-\theta_0) \xrightarrow{d} N(0,\,B/A^2),
    \]</div>
  </div>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    A = -\frac{d}{d\theta}\,\mathbb{E}[\psi(X,\theta)]
    \]</div>
  </div>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    B = \mathbb{E}[\psi^2]
    \]</div>
  </div>
  <p>
    وكلاهما محسوب عند θ₀. وإذا كانت ψ درجة نموذج صحيح، فإن <span dir="ltr" style="white-space:nowrap">A = B = I₁(θ₀)</span>، ويُختزل التباين إلى <span dir="ltr" style="white-space:nowrap">1/I₁(θ₀)</span>.
  </p>
  <p>
    <strong>خذ التوقع أولًا ثم المشتقة.</strong> إذا كانت ψ ملساء فالترتيب غير مهم. أما في حالة الوسيط فهو مهم: ψ إشارة، ولذلك مشتقتها هي نفسها 0 حيثما وُجدت، وهذا يعطي <span dir="ltr" style="white-space:nowrap">A = 0</span>. لكن التوقع أملس: فهو <span dir="ltr" style="white-space:nowrap">1 − 2F(θ)</span>، حيث F دالة التوزيع التراكمي للبيانات. وبالكثافة f نحصل على <span dir="ltr" style="white-space:nowrap">A = 2f(θ₀)</span> و<span dir="ltr" style="white-space:nowrap">B = 1</span>، فيكون التباين <span dir="ltr" style="white-space:nowrap">1/(4f(θ₀)²)</span>. وللبيانات الطبيعية مع <span dir="ltr" style="white-space:nowrap">σ = 1</span> يساوي 1.571، مقابل 1 للمتوسط.
  </p>
  <div class="card">
    <strong>مثال.</strong> متوسط الأعداد 0 و1 و2 و5 و12 هو 4. وتعطي معادلة الدرجة لنموذج بواسون <span dir="ltr" style="white-space:nowrap">θ̂ = 4</span>، والخطأ المعياري لبواسون هو <span dir="ltr" style="white-space:nowrap">√(4/5) = 0.894</span>. وتباين البيانات بالقاسم n هو 18.8 وليس 4، ولذلك يكون الخطأ المعياري بصيغة الشطيرة <span dir="ltr" style="white-space:nowrap">√(18.8/5) = 1.939</span>. التقدير هو نفسه، أما الخطأ المعياري المبني على النموذج فأصغر مما ينبغي.
  </div>
  <p class="muted-mini">
    بخمس مشاهدات فقط تكون قيمة الشطيرة نفسها غير دقيقة. فالمثال يوضح الحساب، ولا يوصي بحجم عيّنة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) إلى أين تقود الفكرة؟</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>مقدِّرات M:</strong> الفئة العامة المدروسة هنا، ومنها المقدِّرات الحصينة.</li>
      <li><strong>طريقة العزوم المعمَّمة (GMM):</strong> معادلات أكثر من المعلمات. ولا يمكن عمومًا أن تساوي كلها الصفر، ولذلك تُصغَّر مسافة موزونة عن الصفر.</li>
      <li><strong>معادلات التقدير المعمَّمة (GEE):</strong> انحدار للقياسات المتكررة على الوحدات نفسها.</li>
    </ul>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف معادلة التقدير غير المتحيزة</li>
        <li>رؤية العزوم والإمكان والوسيط وهوبر بوصفها حالات خاصة</li>
        <li>حساب الخطأ المعياري بصيغة الشطيرة في حالة بسيطة</li>
        <li>الاستعداد للتقدير الحصين</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ننتقل الآن إلى منظور مختلف: التقدير البايزي المبني على التوزيعات البعدية.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/">
          تابع إلى الدرس 3 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/alternative-estimation-methods/method-of-moments/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 1: طريقة العزوم
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
