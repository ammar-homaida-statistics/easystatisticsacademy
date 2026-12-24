---
layout: default
title: "تعريف التقدير بالإمكان الأعظم"
description: "تعريف مقدِّر الإمكان الأعظم بوصفه القيمة المعظِّمة على فضاء المعلمة، والفرق بين التقدير والمقدِّر، وكيف يحدد النموذج الجواب."
permalink: /ar/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/
lang: ar
sidebar: false
learning_resource: true
translation_pair: definition-of-mle
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 3</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">MLE</span>
        <span class="badge">التعظيم</span>
      </div>

      <h1>1. تعريف التقدير بالإمكان الأعظم</h1>
      <p><a href="/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تقدير الإمكان الأعظم هو قيمة المعلمة التي تكون عندها البيانات المشاهدة أعلى احتمالًا أو كثافة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/maximum-likelihood-estimation/">العودة إلى الوحدة 3</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        الإمكان الأعظم مسألة تعظيم على فضاء المعلمة.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف مقدِّر الإمكان الأعظم، والتمييز بين التقدير والمقدِّر، ومعرفة كيف يتوقف الناتج على النموذج وعلى فضاء المعلمة.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) التعريف</h2>
  </div>

  <p>
    ليكن <span dir="ltr" style="white-space:nowrap">L(θ)</span> <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/">إمكان</a> البيانات المشاهدة، ولتكن <span dir="ltr" style="white-space:nowrap">Θ</span> مجموعة قيم المعلمة المسموح بها. تقدير الإمكان الأعظم هو قيمة في <span dir="ltr" style="white-space:nowrap">Θ</span> يبلغ عندها الإمكان أكبر قيمة له:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}=\arg\max_{\theta\in\Theta} L(\theta).
    \]</div>
  </div>
  <p>
    ولأن اللوغاريتم متزايد تمامًا، فهذا يكافئ تعظيم لوغاريتم الإمكان <span dir="ltr" style="white-space:nowrap">ℓ(θ)</span>.
  </p>
  <div class="card">
    <ul class="bullets">
      <li><strong>التقدير:</strong> العدد المحسوب من عيّنة مشاهدة واحدة.</li>
      <li><strong>المقدِّر:</strong> القاعدة التي تعطي عددًا لكل عيّنة ممكنة. وهو متغير عشوائي، ولذلك له تحيز وتباين وتوزيع معاينة.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) ما يقوله التعريف وما لا يقوله</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>تقدير الإمكان الأعظم هو القيمة التي تكون عندها البيانات المشاهدة أعلى احتمالًا (البيانات المنفصلة) أو أعلى كثافة (البيانات المتصلة).</li>
      <li>وهو <strong>ليس</strong> القيمة الأكثر احتمالًا للمعلمة، فهذه العبارة تحتاج إلى توزيع قبلي.</li>
      <li>ارتفاع الإمكان أمر نسبي. فأفضل قيمة في نموذج رديء تصف البيانات وصفًا رديئًا أيضًا.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: 7 نجاحات في 10 محاولات</h2>
  </div>

  <p>
    في نموذج برنولي مع <span dir="ltr" style="white-space:nowrap">Θ = [0, 1]</span> تقع القيمة العظمى عند نسبة العيّنة:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{p}=\frac{s}{n}=\frac{7}{10}=0.7.
    \]</div>
  </div>
  <p>
    يشتق الدرس التالي هذه النتيجة. ويمكنك رؤية المنحنى في <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/">مستكشف الإمكان</a>.
  </p>
  <div class="card">
    <strong>فضاء معلمة مختلف.</strong> لنفترض أننا نعلم أن قطعة النقود من أحد نوعين: <span dir="ltr" style="white-space:nowrap">p = 0.3</span> أو <span dir="ltr" style="white-space:nowrap">p = 0.5</span>. عندئذ <span dir="ltr" style="white-space:nowrap">Θ = {0.3, 0.5}</span>. احتمالا الحصول على 7 نجاحات هما 0.009 و0.117، فيكون تقدير الإمكان الأعظم 0.5. لا حاجة هنا إلى مشتقة، ويختلف الجواب عن 0.7 لأن <span dir="ltr" style="white-space:nowrap">Θ</span> مختلف.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) النموذج هو الذي يحدد المقدِّر</h2>
  </div>

  <p>
    خذ المشاهدات الثلاث <span dir="ltr" style="white-space:nowrap">1, 2, 9</span>. تؤدي النماذج المختلفة إلى تقديرات إمكان أعظم مختلفة:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="تقديرات الإمكان الأعظم للمشاهدات الثلاث نفسها في ثلاثة نماذج">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النموذج</th><th scope="col">المعلمة</th><th scope="col">تقدير الإمكان الأعظم</th></tr></thead>
      <tbody>
        <tr><th scope="row">الطبيعي</th><td>المتوسط</td><td>متوسط البيانات = 4</td></tr>
        <tr><th scope="row">لابلاس</th><td>المركز</td><td>وسيط البيانات = 2</td></tr>
        <tr><th scope="row">المنتظم <span dir="ltr" style="white-space:nowrap">(0, θ)</span></th><td>الطرف <span dir="ltr" style="white-space:nowrap">θ</span></td><td>أكبر قيمة = 9</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    لا يستخدم الإمكان البيانات إلا من خلال النموذج. تحقق من النموذج قبل أن تثق بالتقدير.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) هل توجد القيمة العظمى دائمًا؟</h2>
  </div>

  <p>
    لا. فقد لا يكون للإمكان قيمة عظمى في <span dir="ltr" style="white-space:nowrap">Θ</span>، وقد تكون له عدة قيم معظِّمة، وقد يتزايد بلا حد. يعرض الدرس 4، <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/">الوجود والوحدانية</a>، الشروط والأمثلة. وعندما نكتب «تقدير الإمكان الأعظم» بصيغة التعريف فإننا نفترض أنه موجود ووحيد.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف تقدير الإمكان الأعظم بأنه القيمة المعظِّمة على <span dir="ltr" style="white-space:nowrap">Θ</span></li>
        <li>التمييز بين التقدير والمقدِّر</li>
        <li>تجنّب قراءة تقدير الإمكان الأعظم على أنه القيمة الأكثر احتمالًا للمعلمة</li>
        <li>إدراك دور النموذج وفضاء المعلمة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نحسب الآن تقديرات الإمكان الأعظم صراحة بحل معادلات الإمكان.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/">
          تابع إلى الدرس 2 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الوحدة السابقة</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/" style="color:#1a73e8; text-decoration:underline;">
            الوحدة 2 — الإمكان ولوغاريتم الإمكان
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
