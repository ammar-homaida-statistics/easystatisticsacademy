---
layout: default
title: "الكفاءة وبلوغ الحد"
description: "تعريف كفاءة المقدِّر غير المتحيز بالنسبة إلى حد كرامر–راو الأدنى، ومتى يبلغ المقدِّر هذا الحد، مع مثالي نسبة العيّنة وتباينها."
permalink: /ar/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/
lang: ar
sidebar: false
learning_resource: true
translation_pair: efficiency-and-achieving-the-bound
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 5</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">الكفاءة</span>
        <span class="badge">حد كرامر–راو</span>
      </div>

      <h1>3. الكفاءة وبلوغ الحد</h1>
      <p><a href="/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تقيس الكفاءة مدى قرب تباين المقدِّر من أصغر قيمة نظرية يحددها حد كرامر–راو الأدنى.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/fisher-information-and-efficiency/">العودة إلى الوحدة 5</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        المقدِّر الكفء هو الذي يبلغ حد كرامر–راو.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف الكفاءة للمقدِّرات غير المتحيزة، وفهم معنى بلوغ حد كرامر–راو الأدنى.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) تعريف الكفاءة</h2>
  </div>

  <div class="card">
    للمقدِّر غير المتحيز \(\hat{\theta}\) ينص حد كرامر–راو على أن:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{I(\theta)}.
    \]</div>
  </div>

  <div class="card">
    تُعرَّف الكفاءة بالصيغة
    <div class="esa-math-ltr" dir="ltr">\[
    e(\hat{\theta})
    =
    \frac{\frac{1}{I(\theta)}}{\text{Var}(\hat{\theta})}
    \in (0,1].
    \]</div>
  </div>

  <p class="muted-mini">
    تساوي الكفاءة 1 إذا بلغ المقدِّر الحد.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) ما معنى بلوغ حد كرامر–راو؟</h2>
  </div>

  <div class="card">
    يُسمى المقدِّر غير المتحيز \(\hat{\theta}\) كفؤًا إذا كان
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta}) = \frac{1}{I(\theta)}.
    \]</div>
  </div>

  <p style="margin-top:.75rem;">
    وهذا يعني أنه لا يوجد مقدِّر غير متحيز تباينه أصغر.
  </p>

  <p class="muted-mini">
    المقدِّرات الكفؤة هي «الأفضل الممكن» بين المقدِّرات غير المتحيزة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) متى يتحقق الحد؟</h2>
  </div>

  <div class="card">
    في برهان حد كرامر–راو تتحقق المساواة تمامًا عندما يتناسب خطأ التقدير مع الدرجة:
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}-\theta = a(\theta)\,U(\theta)
    \quad \text{for every } \theta.
    \]</div>
  </div>

  <p>
    في النماذج المنتظمة لا يحدث هذا إلا في العائلات الأسية، ولمعلمات معينة منها فقط. يحقق ذلك متوسط توزيع برنولي أو بواسون أو التوزيع الطبيعي، ولا يحققه لوغاريتم الأرجحية في توزيع برنولي.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال: نسبة برنولي</h2>
  </div>

  <div class="card">
    إذا كان \(X_i \sim \text{Bernoulli}(p)\) فإن نسبة العيّنة
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{p}=\bar{X}
    \]</div>
    غير متحيزة، وتباينها
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{p}) = \frac{p(1-p)}{n}.
    \]</div>
  </div>

  <div class="card">
    حد كرامر–راو هو
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{1}{I(p)} = \frac{p(1-p)}{n}.
    \]</div>
  </div>

  <p class="muted-mini">
    إذن \(\hat{p}\) مقدِّر كفء.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) مثال: أفضل مقدِّر غير متحيز كفاءته دون 100%</h2>
  </div>

  <div class="card">
    لعدد <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات الطبيعية ذات المتوسط المجهول يكون <span dir="ltr" style="white-space:nowrap">S²</span> غير متحيز للمعلمة <span dir="ltr" style="white-space:nowrap">σ²</span>، و
    <div class="esa-math-ltr" dir="ltr">\[
    \operatorname{Var}(S^2) = \frac{2\sigma^4}{n-1}.
    \]</div>
    <div class="esa-math-ltr" dir="ltr">\[
    \text{CRLB} = \frac{2\sigma^4}{n}.
    \]</div>
  </div>

  <p>
    الكفاءة هي <span dir="ltr" style="white-space:nowrap">(n − 1)/n</span>: أي 90% عندما <span dir="ltr" style="white-space:nowrap">n = 10</span> و99% عندما <span dir="ltr" style="white-space:nowrap">n = 100</span>. ومع ذلك لا يوجد مقدِّر غير متحيز للمعلمة <span dir="ltr" style="white-space:nowrap">σ²</span> تباينه أصغر من تباين <span dir="ltr" style="white-space:nowrap">S²</span> (نظرية ليمان–شيفيه). فالفجوة تدل على أن الحد لا يمكن بلوغه هنا، لا على أن <span dir="ltr" style="white-space:nowrap">S²</span> مقدِّر ضعيف.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) قيد مهم</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>الحد خاص بالمقدِّرات غير المتحيزة</h3>
      <p style="margin:0;">
        قد يكون متوسط مربع الخطأ لمقدِّر متحيز أصغر منه لأي مقدِّر غير متحيز.
      </p>
    </div>

    <div class="card">
      <h3>لا يمكن بلوغه دائمًا</h3>
      <p style="margin:0;">
        في بعض النماذج لا يوجد أي مقدِّر غير متحيز يبلغ حد كرامر–راو.
      </p>
    </div>

  </div>

  <p class="muted-mini">
    حد كرامر–راو معيار للمقارنة وليس ضمانًا.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف الكفاءة باستخدام حد كرامر–راو</li>
        <li>فهم معنى «بلوغ الحد»</li>
        <li>رؤية مثال لمقدِّر كفء</li>
        <li>الاستعداد لجمعية المعلومات</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن كيف تتغير معلومات فيشر مع حجم العيّنة عند الاستقلال (الجمعية والبيانات المستقلة والمتماثلة التوزيع).
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/">
          تابع إلى الدرس 4 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 2: حد كرامر–راو الأدنى
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
