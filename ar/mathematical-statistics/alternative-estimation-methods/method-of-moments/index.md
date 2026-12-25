---
layout: default
title: "طريقة العزوم"
seo_title: "طريقة العزوم في التقدير الإحصائي"
description: "مساواة عزوم العيّنة بالعزوم النظرية لبناء المقدِّرات، مع مثال توزيع غاما وحالة يناقض فيها التقدير البيانات، ومقارنة بالإمكان الأعظم."
permalink: /ar/mathematical-statistics/alternative-estimation-methods/method-of-moments/
lang: ar
sidebar: false
learning_resource: true
translation_pair: method-of-moments
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 7</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">العزوم</span>
        <span class="badge">التقدير</span>
      </div>

      <h1>1. طريقة العزوم</h1>
      <p><a href="/mathematical-statistics/alternative-estimation-methods/method-of-moments/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تبني طريقة العزوم (Method of moments) المقدِّرات بمطابقة العزوم النظرية للتوزيع مع عزوم العيّنة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/alternative-estimation-methods/">العودة إلى الوحدة 7</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تقدير يقوم على مطابقة بنية النموذج مع البيانات المشاهدة.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم كيفية الحصول على المقدِّرات بمساواة عزوم العيّنة بالعزوم النظرية للنموذج.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) عزوم المجتمع وعزوم العيّنة</h2>
  </div>

  <p>
    عزم المجتمع من الرتبة k هو القيمة المتوقعة للقوة k، إن وُجدت:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \mu_k = \mathbb{E}[X^k].
    \]</div>
  </div>
  <p>
    يضع عزم العيّنة من الرتبة k المتوسط مكان القيمة المتوقعة:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    m_k = \frac{1}{n}\sum_{i=1}^{n} X_i^k.
    \]</div>
  </div>
  <p>
    بحسب قانون الأعداد الكبيرة، يتقارب عزم العيّنة إلى عزم المجتمع كلما كان عزم المجتمع منتهيًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) الطريقة</h2>
  </div>

  <p>
    اكتب عزوم المجتمع بوصفها دوال في المعلمات، وساوِها بعزوم العيّنة، ثم حُلَّ المعادلات لإيجاد المعلمات. ويحتاج النموذج ذو p من المعلمات عادةً إلى أول p من العزوم.
  </p>
  <p>
    في حالة المتوسط μ يعطي العزم الأول متوسط العيّنة. وفي حالة التباين يعطي العزمان الأول والثاني
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2 = m_2 - m_1^2 = \frac{1}{n}\sum_i (X_i-\bar{X})^2.
    \]</div>
  </div>
  <p class="muted-mini">
    القاسم هو n وليس <span dir="ltr" style="white-space:nowrap">n − 1</span>. ومقدِّر العزوم للتباين متحيز في العيّنات الصغيرة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال محلول بمعلمتين</h2>
  </div>

  <p>
    لتوزيع غاما بمعلمة الشكل α ومعلمة القياس β متوسط يساوي αβ وتباين يساوي αβ². ويعطي حل المعادلتين
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\beta} = \frac{\hat{\sigma}^2}{\bar{X}},\quad \hat{\alpha} = \frac{\bar{X}^2}{\hat{\sigma}^2}.
    \]</div>
  </div>
  <p>
    في البيانات 2 و4 و6 و8 و10 يساوي المتوسط 6، ويساوي التباين بالقاسم n القيمة 8. إذن <span dir="ltr" style="white-space:nowrap">β̂ = 8/6 = 1.333</span> و<span dir="ltr" style="white-space:nowrap">α̂ = 36/8 = 4.5</span>.
  </p>
  <p>
    ليس لمقدِّر الإمكان الأعظم للمعلمة α صيغة مغلقة. وهنا تكون الطريقة في أفضل حالات نفعها: فهي تعطي تقديرًا سريعًا يصلح أيضًا نقطة بداية للتعظيم العددي.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) عندما يكون الجواب مستحيلًا</h2>
  </div>

  <p>
    في التوزيع المنتظم <span dir="ltr" style="white-space:nowrap">Uniform(0, θ)</span> يساوي المتوسط <span dir="ltr" style="white-space:nowrap">θ/2</span>، ولذلك يكون مقدِّر العزوم ضعف متوسط العيّنة.
  </p>
  <div class="card">
    لنفترض أننا شاهدنا 1 و2 و9. المتوسط 4، إذن <span dir="ltr" style="white-space:nowrap">θ̂ = 8</span>. لكن المشاهدة 9 مستحيلة إذا كان <span dir="ltr" style="white-space:nowrap">θ = 8</span>. فالطريقة لا تستخدم إلا المتوسط، وتتجاهل المعلومات الموجودة في أكبر قيمة.
  </div>
  <p>
    المقدِّر المبني على القيمة العظمى، أي أكبر مشاهدة مضروبة في <span dir="ltr" style="white-space:nowrap">(n + 1)/n</span>، غير متحيز أيضًا وأدق بكثير:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="تباينا مقدِّرين غير متحيزين للحد الأعلى للتوزيع المنتظم">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>التباين مقسومًا على <span dir="ltr" style="white-space:nowrap">θ²</span></caption>
      <thead><tr><th scope="col">n</th><th scope="col">ضعف المتوسط، <span dir="ltr" style="white-space:nowrap">1/(3n)</span></th><th scope="col">من القيمة العظمى، <span dir="ltr" style="white-space:nowrap">1/(n(n + 2))</span></th></tr></thead>
      <tbody>
        <tr><th scope="row"><span dir="ltr">10</span></th><td><span dir="ltr">0.03333</span></td><td><span dir="ltr">0.00833</span></td></tr>
        <tr><th scope="row"><span dir="ltr">50</span></th><td><span dir="ltr">0.00667</span></td><td><span dir="ltr">0.00038</span></td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) نقاط القوة والحدود</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>بسيطة</h3>
      <p style="margin:0;">
        كثيرًا ما تعطي صيغًا مغلقة، ولا تحتاج إلى الإمكان الكامل.
      </p>
    </div>

    <div class="card">
      <h3>متسقة</h3>
      <p style="margin:0;">
        المقدِّرات متسقة إذا وُجدت العزوم وكان الحل دالة متصلة فيها.
      </p>
    </div>

    <div class="card">
      <h3>ليست وحيدة</h3>
      <p style="margin:0;">
        معدل بواسون يساوي المتوسط ويساوي التباين أيضًا، ولذلك تعطي العزوم المختلفة مقدِّرات مختلفة.
      </p>
    </div>

    <div class="card">
      <h3>ليست ممكنة دائمًا</h3>
      <p style="margin:0;">
        ليس لتوزيع كوشي متوسط، فلا يوجد عزم أول لمطابقته.
      </p>
    </div>

  </div>
  <p style="margin-top:.75rem;">
    في العيّنات الكبيرة من نموذج منتظم صحيح، لا تقل دقة مقدِّر الإمكان الأعظم عن دقة مقدِّر العزوم. ويتطابق المقدِّران في حالة متوسط النموذج الطبيعي أو نموذج بواسون أو نموذج برنولي.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف عزوم المجتمع وعزوم العيّنة</li>
        <li>حل معادلات العزوم لمعلمة واحدة ولمعلمتين</li>
        <li>التعرف على التقديرات التي تناقض البيانات</li>
        <li>مقارنة مقدِّرات العزوم بالإمكان الأعظم</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نعمّم الآن طريقة العزوم باستخدام معادلات التقدير.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/">
          تابع إلى الدرس 2 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الوحدة السابقة</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/asymptotic-theory/" style="color:#1a73e8; text-decoration:underline;">
            الوحدة 6: النظرية التقاربية
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
