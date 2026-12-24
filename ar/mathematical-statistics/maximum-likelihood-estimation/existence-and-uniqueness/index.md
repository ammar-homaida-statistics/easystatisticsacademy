---
layout: default
title: "وجود تقدير الإمكان الأعظم ووحدانيته"
description: "متى يوجد تقدير الإمكان الأعظم، ومتى يكون وحيدًا، ومتى يفشل: حلول الحد والتقعّر وتعدد القمم والإمكان غير المحدود."
permalink: /ar/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/
lang: ar
sidebar: false
learning_resource: true
translation_pair: existence-and-uniqueness
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 3</span>
        <span class="badge">الدرس 4</span>
        <span class="badge">التقعّر</span>
        <span class="badge">الحالات الشاذة</span>
      </div>

      <h1>4. وجود تقدير الإمكان الأعظم ووحدانيته</h1>
      <p><a href="/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        لا يوجد مقدِّر الإمكان الأعظم دائمًا، وإذا وُجد فقد لا يكون وحيدًا.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/maximum-likelihood-estimation/">العودة إلى الوحدة 3</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        يحتاج التعظيم إلى بنية مناسبة.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم الشروط التي يوجد عندها تقدير الإمكان الأعظم، ومتى يكون وحيدًا، والحالات الشائعة التي يفشل فيها.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) متى يوجد تقدير الإمكان الأعظم؟</h2>
  </div>

  <div class="card">
    يوجد تقدير الإمكان الأعظم إذا بلغ الإمكان أكبر قيمة له عند نقطة ما من فضاء المعلمة <span dir="ltr" style="white-space:nowrap">Θ</span>. وقد تقع هذه النقطة على الحد ما دام الحد ينتمي إلى <span dir="ltr" style="white-space:nowrap">Θ</span>.
  </div>

  <div class="card">
    <strong>شرط كافٍ:</strong> إذا كان <span dir="ltr" style="white-space:nowrap">Θ</span> مغلقًا ومحدودًا وكان الإمكان متصلًا، فهناك دائمًا قيمة عظمى.
  </div>

  <p>
    من دون هذه الشروط قد يحدث أحد أمرين:
  </p>

  <div class="card">
    <ul class="bullets">
      <li>يتزايد الإمكان بلا حد</li>
      <li>يقترب الإمكان من حده الأعلى عند نقطة لا تنتمي إلى <span dir="ltr" style="white-space:nowrap">Θ</span> فقط</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال: حالة الحد في نموذج برنولي</h2>
  </div>

  <div class="card">
    إذا كانت كل المشاهدات وعددها <span dir="ltr" style="white-space:nowrap">n</span> تساوي 1، فإن
    <div class="esa-math-ltr" dir="ltr">\[
    L(p) = p^n,
    \]</div>
    وهي دالة تتزايد حتى تبلغ <span dir="ltr" style="white-space:nowrap">p = 1</span>.
  </div>

  <div class="grid grid-2">
    <div class="card"><h3><span dir="ltr" style="white-space:nowrap">Θ = [0, 1]</span></h3><p style="margin:0;">يوجد تقدير الإمكان الأعظم ويساوي 1. وهو على الحد، والدرجة هناك تساوي <span dir="ltr" style="white-space:nowrap">n</span> لا 0.</p></div>
    <div class="card"><h3><span dir="ltr" style="white-space:nowrap">Θ = (0, 1)</span></h3><p style="margin:0;">لا يوجد تقدير الإمكان الأعظم. فلكل <span dir="ltr" style="white-space:nowrap">p</span> أصغر من 1 توجد قيمة أكبر منها إمكانها أعلى.</p></div>
  </div>

  <p>
    هذه ليست حالة نادرة. فمع <span dir="ltr" style="white-space:nowrap">p = 0.9</span> و<span dir="ltr" style="white-space:nowrap">n = 10</span> تكون كل المشاهدات 1 في 34.9% من العيّنات.
  </p>

  <p class="muted-mini">
    مساواة الدرجة بالصفر تجد القيم العظمى الداخلية فقط. تحقق دائمًا من الحد.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) متى يكون تقدير الإمكان الأعظم وحيدًا؟</h2>
  </div>

  <div class="card">
    إذا كان لوغاريتم الإمكان مقعّرًا تمامًا على فضاء معلمة محدّب (على شكل فترة)، فهناك قيمة معظِّمة واحدة <strong>على الأكثر</strong>. فإذا وُجد تقدير الإمكان الأعظم كان وحيدًا.
  </div>

  <div class="card">
    لمعلمة واحدة، من الشروط الكافية للتقعّر التام
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{\partial^2}{\partial \theta^2} \ell(\theta) < 0
    \quad \text{for all } \theta.
    \]</div>
  </div>

  <p>
    العكس غير صحيح: فالدالة <span dir="ltr" style="white-space:nowrap">−x⁴</span> مقعّرة تمامًا، لكن مشتقتها الثانية تساوي 0 عند <span dir="ltr" style="white-space:nowrap">x = 0</span>.
  </p>

  <p>
    لا يضمن التقعّر التام الوجود. ففي المثال أعلاه <span dir="ltr" style="white-space:nowrap">ℓ(p) = n log p</span> مقعّر تمامًا، ومع ذلك لا توجد قيمة عظمى على <span dir="ltr" style="white-space:nowrap">(0, 1)</span>.
  </p>

  <p class="muted-mini">
    في نماذج العائلة الأسية يكون لوغاريتم الإمكان مقعّرًا في المعلمة الطبيعية.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) عدم الوحدانية وتعدد القيم العظمى</h2>
  </div>

  <div class="card">
    <strong>قمة مستوية.</strong> لبيانات من التوزيع المنتظم <span dir="ltr" style="white-space:nowrap">(θ − 1/2, θ + 1/2)</span> يساوي الإمكان 1 لكل <span dir="ltr" style="white-space:nowrap">θ</span> تحقق
    <div class="esa-math-ltr" dir="ltr">\[
    X_{(n)}-\tfrac{1}{2}
    \le \theta \le
    X_{(1)}+\tfrac{1}{2}
    \]</div>
    ويساوي 0 فيما عدا ذلك. وللبيانات <span dir="ltr" style="white-space:nowrap">2.1, 2.4, 2.6</span> تكون كل قيمة <span dir="ltr" style="white-space:nowrap">θ</span> من 2.1 إلى 2.6 تقدير إمكان أعظم.
  </div>

  <div class="card">
    <strong>عدة قمم.</strong> قد يكون للإمكان في نماذج الخلائط عدة قيم عظمى محلية. وعندئذ قد تتقارب الخوارزميات العددية إلى حلول مختلفة بحسب القيم الابتدائية.
  </div>

  <p class="muted-mini">
    تجد الخوارزمية العددية قيمة عظمى محلية. استخدم عدة قيم ابتدائية وقارن بين قيم الإمكان.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) عدم الوجود: إمكان غير محدود</h2>
  </div>

  <div class="card">
    خذ مشاهدة واحدة <span dir="ltr" style="white-space:nowrap">x</span> من نموذج طبيعي متوسطه وتباينه مجهولان. عند <span dir="ltr" style="white-space:nowrap">μ = x</span> يكون الإمكان
    <div class="esa-math-ltr" dir="ltr">\[
    L(x,\sigma) = \frac{1}{\sigma\sqrt{2\pi}}.
    \]</div>
  </div>

  <div class="table-wrap" tabindex="0" role="region" aria-label="إمكان مشاهدة واحدة عند قيمتها نفسها لثلاثة انحرافات معيارية">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>مشاهدة واحدة، <span dir="ltr" style="white-space:nowrap">μ = x</span></caption>
      <thead><tr><th scope="col">σ</th><th scope="col"><span dir="ltr" style="white-space:nowrap">L(x, σ)</span></th></tr></thead>
      <tbody>
        <tr><td>1</td><td>0.399</td></tr>
        <tr><td>0.1</td><td>3.989</td></tr>
        <tr><td>0.01</td><td>39.894</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    يتزايد الإمكان بلا حد عندما تقترب <span dir="ltr" style="white-space:nowrap">σ</span> من 0، فلا يوجد تقدير إمكان أعظم. ومع مشاهدتين مختلفتين أو أكثر لا تظهر هذه المشكلة في النموذج الطبيعي. لكنها تعود في <strong>خليط</strong> من توزيعات طبيعية ذات تباينات منفصلة عند كل حجم عيّنة: إذ يمكن لإحدى المركّبات أن تتمركز تمامًا عند مشاهدة واحدة وأن ينكمش تباينها إلى 0.
  </p>

  <p class="muted-mini">
    عمليًا تُلاءَم الخلائط بوضع حد أدنى للتباينات أو بإضافة جزاء.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>معرفة متى يوجد تقدير الإمكان الأعظم</li>
        <li>فهم الحلول الواقعة على الحد</li>
        <li>فهم الوحدانية من خلال التقعّر</li>
        <li>تمييز الحالات غير المنتظمة والحالات متعددة القمم</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نحسب الآن تقديرات الإمكان الأعظم في العائلات المعلمية المعروفة.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/">
          تابع إلى الدرس 5 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 3: خاصية الثبات لتقدير الإمكان الأعظم
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
