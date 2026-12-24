---
layout: default
title: "خاصية الثبات لتقدير الإمكان الأعظم"
description: "خاصية ثبات تقدير الإمكان الأعظم تحت التحويلات: نصها وإثباتها بالإمكان المستحث، مع أمثلة من نموذج برنولي والتوزيع الطبيعي."
permalink: /ar/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/
lang: ar
sidebar: false
learning_resource: true
translation_pair: invariance-property-of-mle
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 3</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">التحويل</span>
        <span class="badge">البنية</span>
      </div>

      <h1>3. خاصية الثبات لتقدير الإمكان الأعظم</h1>
      <p><a href="/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        إذا كان \(\hat{\theta}\) تقدير الإمكان الأعظم للمعلمة \(\theta\)، فإن تقدير الإمكان الأعظم للدالة \(g(\theta)\) هو ببساطة \(g(\hat{\theta})\).
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/maximum-likelihood-estimation/">العودة إلى الوحدة 3</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        يتحوّل تقدير الإمكان الأعظم بصورة طبيعية.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم خاصية الثبات لمقدِّرات الإمكان الأعظم وإثباتها وتفسير سبب صحتها.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) نص خاصية الثبات</h2>
  </div>

  <div class="card">
    لنفترض أن \(\hat{\theta}\) تعظّم \(L(\theta)\). ولدالة \(g(\theta)\) نعرّف
    <div class="esa-math-ltr" dir="ltr">\[
    \psi = g(\theta).
    \]</div>
  </div>

  <div class="card">
    عندئذ يكون تقدير الإمكان الأعظم للمعلمة \(\psi\)
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\psi}
    =
    g(\hat{\theta}).
    \]</div>
  </div>

  <p class="muted-mini">
    لا نحتاج إلى إعادة تعظيم الإمكان بدلالة \(\psi\).
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) لماذا يصح ذلك؟</h2>
  </div>

  <div class="card">
    <strong>الدوال المتباينة (واحد لواحد).</strong> إذا كانت <span dir="ltr" style="white-space:nowrap">g</span> متباينة فإن <span dir="ltr" style="white-space:nowrap">ψ</span> مجرد اسم جديد للمعلمة <span dir="ltr" style="white-space:nowrap">θ</span>. وإمكان <span dir="ltr" style="white-space:nowrap">ψ = g(θ)</span> هو إمكان تلك القيمة <span dir="ltr" style="white-space:nowrap">θ</span>، فتُبلغ أعلى نقطة في الموضع نفسه: <span dir="ltr" style="white-space:nowrap">ψ̂ = g(θ̂)</span>.
  </div>

  <div class="card">
    <strong>الدوال العامة.</strong> إذا أعطت عدة قيم للمعلمة <span dir="ltr" style="white-space:nowrap">θ</span> القيمة <span dir="ltr" style="white-space:nowrap">ψ</span> نفسها، وجب أولًا تعريف «إمكان <span dir="ltr" style="white-space:nowrap">ψ</span>». ويأخذ الإمكان المستحث أفضلها:
    <div class="esa-math-ltr" dir="ltr">\[
    L^*(\psi) = \sup_{\theta:\, g(\theta)=\psi} L(\theta).
    \]</div>
  </div>

  <div class="card">
    لا يمكن لأي قيمة من قيم الإمكان المستحث أن تتجاوز القيمة العظمى الكلية، والقيمة <span dir="ltr" style="white-space:nowrap">ψ̂ = g(θ̂)</span> تبلغها:
    <div class="esa-math-ltr" dir="ltr">\[
    L^*(\psi) \le L(\hat{\theta}) = L^*(g(\hat{\theta})).
    \]</div>
    إذن <span dir="ltr" style="white-space:nowrap">g(θ̂)</span> تعظّم الإمكان المستحث.
  </div>

  <p class="muted-mini">
    المرجع: <span dir="ltr">Zehna, P. W. (1966). Invariance of maximum likelihood estimators. <em>Annals of Mathematical Statistics</em>, 37, 744.</span>
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: نموذج برنولي</h2>
  </div>

  <div class="card">
    إذا كان \(X_i \sim \text{Bernoulli}(p)\)، فإن
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{p} = \bar{X}.
    \]</div>
  </div>

  <div class="card">
    لنفترض أننا نريد تقدير الإمكان الأعظم للمعلمة
    <div class="esa-math-ltr" dir="ltr">\[
    \psi = p(1-p).
    \]</div>
  </div>

  <div class="card">
    بخاصية الثبات:
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\psi}
    =
    \hat{p}(1-\hat{p})
    =
    \bar{X}(1-\bar{X}).
    \]</div>
  </div>

  <p>
    هذه الدالة ليست متباينة: فكل من <span dir="ltr" style="white-space:nowrap">p = 0.3</span> و<span dir="ltr" style="white-space:nowrap">p = 0.7</span> يعطي <span dir="ltr" style="white-space:nowrap">ψ = 0.21</span>. مع 7 نجاحات في 10 محاولات يكون الإمكان 0.002224 عند <span dir="ltr" style="white-space:nowrap">p = 0.7</span> و0.000075 عند <span dir="ltr" style="white-space:nowrap">p = 0.3</span>. والإمكان المستحث عند <span dir="ltr" style="white-space:nowrap">ψ = 0.21</span> هو القيمة الأكبر، و<span dir="ltr" style="white-space:nowrap">ψ̂ = 0.21</span> هو تقدير الإمكان الأعظم.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال: تباين التوزيع الطبيعي</h2>
  </div>

  <div class="card">
    إذا كان \(X_i \sim N(\mu,\sigma^2)\)، فإن تقدير الإمكان الأعظم للتباين \(\sigma^2\) هو
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2
    =
    \frac{1}{n}\sum (X_i-\bar{X})^2.
    \]</div>
  </div>

  <div class="card">
    ولذلك يكون تقدير الإمكان الأعظم للمعلمة \(\sigma\)
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}
    =
    \sqrt{\hat{\sigma}^2}.
    \]</div>
  </div>

  <p class="muted-mini">
    لا يلزم أي تعظيم إضافي.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) ما تعطيه خاصية الثبات وما لا تعطيه</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>الأهمية العملية</h3><p style="margin:0;">لا تحتاج تقديرات المعلمات المشتقة إلى تعظيم جديد.</p></div>
    <div class="card"><h3>عدم التحيز لا ينتقل</h3><p style="margin:0;">للمعلمة <span dir="ltr" style="white-space:nowrap">ψ = p(1 − p)</span> تكون القيمة المتوقعة للمقدِّر <span dir="ltr" style="white-space:nowrap">ψ̂</span> هي <span dir="ltr" style="white-space:nowrap">(n − 1)/n</span> مضروبة في <span dir="ltr" style="white-space:nowrap">ψ</span>. ومع <span dir="ltr" style="white-space:nowrap">n = 10</span> و<span dir="ltr" style="white-space:nowrap">p = 0.7</span> تساوي 0.189 لا 0.21.</p></div>
    <div class="card"><h3>منوال التوزيع البعدي ليس ثابتًا</h3><p style="margin:0;">تغيير معلمة الكثافة يضربها بمعامل جاكوبي قد ينقل القمة. وليس للإمكان معامل كهذا.</p></div>
    <div class="card"><h3>طريقة العزوم</h3><p style="margin:0;">يمكنك دائمًا التعويض بتقدير في <span dir="ltr" style="white-space:nowrap">g</span>، لكن النتيجة تتوقف على العزم الذي طابقته.</p></div>
  </div>

  <p>
    مثال على النقطة الأخيرة: لبيانات أسية <span dir="ltr" style="white-space:nowrap">1, 2, 6</span> يعطي العزم الأول المعدل <span dir="ltr" style="white-space:nowrap">1/3 = 0.333</span>، ويعطي العزم الثاني <span dir="ltr" style="white-space:nowrap">√(2/13.67) = 0.383</span>. وتقدير الإمكان الأعظم هو 0.333، وتقدير الإمكان الأعظم للمتوسط هو دائمًا مقلوب تقدير الإمكان الأعظم للمعدل.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>ذكر نص خاصية الثبات</li>
        <li>فهم سبب صحتها</li>
        <li>تطبيق الثبات في نماذج بسيطة</li>
        <li>إدراك أهميتها البنيوية</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن متى يوجد تقدير الإمكان الأعظم ومتى يكون وحيدًا.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/">
          تابع إلى الدرس 4 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 2: إيجاد تقدير الإمكان الأعظم بالتعظيم
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
