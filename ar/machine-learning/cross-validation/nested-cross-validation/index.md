---
layout: default
title: "اختيار النموذج وتقييمه: التحقق المتقاطع المتداخل"
description: "لماذا تكون أفضل نتيجة في التحقق المتقاطع أفضل من الحقيقة، وكيف يفصل التحقق المتداخل بين الاختيار والتقييم، وماذا نعرض، مع مختبر تفاعلي."
permalink: /ar/machine-learning/cross-validation/nested-cross-validation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: nested-cross-validation
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 5</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">اختيار النموذج</span>
        <span class="badge">مختبر تفاعلي</span>
      </div>
      <h1>اختيار النموذج وتقييمه: التحقق المتقاطع المتداخل</h1>
      <p><a href="/machine-learning/cross-validation/nested-cross-validation/" lang="en" dir="ltr">English version</a></p>
      {% include lab-noscript.html %}
      <p class="lead">التحقق المتقاطع طريقة جيدة لاختيار النموذج. لكن خطأ النموذج الفائز ليس طريقة جيدة لوصفه.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/cross-validation/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/machine-learning/">قسم تعلم الآلة</a>
      </div>
      <p class="muted-mini">يحاكي المختبر 200 مجموعة بيانات في متصفحك.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) الفائز كان محظوظًا أيضًا</h2>
  </div>

  <p>تقارن 50 نموذجًا بالتحقق المتقاطع وتأخذ النموذج ذا أصغر خطأ. في كل نتيجة من النتائج وعددها 50 شيء من المصادفة. وأصغرها يعود إلى نموذج جيد، أو محظوظ، أو كليهما. وللأخطاء المقدَّرة لعدد m من النماذج:</p>

  <div class="card esa-math-ltr">
  \[
  \mathbb{E}\left[\min_{j}\widehat{\text{Err}}_j\right]\le\min_{j}\mathbb{E}\left[\widehat{\text{Err}}_j\right]
  \]
  </div>

  <p>ولذلك تكون أصغر قيمة أصغر من اللازم في المتوسط، حتى لو كان كل تقدير بمفرده منصفًا. وهذه مشكلة مختلفة عن المشكلة في درس <a href="/ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/">المعالجة المسبقة داخل التقسيم</a>: فهنا جرى التحقق من كل نموذج بصورة صحيحة، لكن المقارنة هي التي استهلكت النتيجة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) مختبر تفاعلي</h2>
  </div>

  <p>كل نموذج مرشح خط مستقيم له متنبئ خاص به. ولا يمكن أن يكون الأثر إلا للمتنبئ الأول، وكل ما عداه ضجيج. وتباين الخطأ يساوي 1، فلا يمكن أن يقل الخطأ الحقيقي لأي نموذج عن 1. يختار المختبر المرشح ذا أصغر خطأ في التحقق المتقاطع بعدد 5 طيات، ثم يقارن هذا الخطأ بالخطأ المضبوط على حالات جديدة.</p>

  <div class="card" id="esa-nest-lab" data-locale="ar" aria-labelledby="esa-nest-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-nest-title">الأفضل بين نماذج كثيرة</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">الحالات
        <input dir="ltr" id="esa-nest-n" type="number" min="20" max="200" step="10" value="50" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">النماذج المرشحة
        <input dir="ltr" id="esa-nest-m" type="number" min="1" max="200" step="1" value="50" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">أثر المتنبئ الأول
        <input dir="ltr" id="esa-nest-effect" type="number" min="0" max="1" step="any" value="0" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">البذرة
        <input dir="ltr" id="esa-nest-seed" type="number" min="1" max="999999" step="1" value="149" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-nest-new">بيانات جديدة</button>
      <button type="button" class="btn btn-outline" id="esa-nest-reset">إعادة الضبط</button>
    </div>
    <p id="esa-nest-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>متوسط مربع الخطأ عبر 200 مجموعة بيانات</caption>
      <thead><tr><th scope="col">القيمة</th><th scope="col">الخطأ</th></tr></thead>
      <tbody id="esa-nest-table"></tbody>
    </table>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-nest-chart" dir="ltr" viewBox="0 0 360 134" role="img" aria-label="متوسط مربع الخطأ للقيم الأربع" style="width:100%;height:auto"></svg>
      <figcaption>الأعمدة بترتيب الجدول.</figcaption>
    </figure>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>ابدأ بالقيم الابتدائية. المتنبئات كلها وعددها 50 عديمة الفائدة. أصغر خطأ في التحقق المتقاطع 0.945، لكن الخطأ الحقيقي 1.144. وهذا أسوأ من عدم استخدام أي متنبئ: 1.021.</li>
      <li>اجعل عدد النماذج المرشحة 1. لا يُختار شيء، ويقترب التحقق المتقاطع من الحقيقة: 1.044 و1.040.</li>
      <li>اجعله 200. يتحسن الوعد (0.886) وتسوء الحقيقة (1.194).</li>
      <li>أعد الضبط واجعل الأثر 0.5. يُختار المتنبئ الصحيح الآن في 69% من مجموعات البيانات، ويصبح الاختيار مفيدًا: 1.163 بدلًا من 1.274. لكن أصغر خطأ، وهو 1.046، ما زال أفضل من الحقيقة.</li>
    </ul>
  </div>
  <script src="/js/nested-cv-lab.js" defer></script>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) التحقق المتقاطع المتداخل</h2>
  </div>

  <p>ينتج الحل من قاعدة الدرس 1: الاختيار خطوة تتعلم من البيانات، فيجب تكراره داخل كل طية.</p>

  <ol class="bullets">
    <li><strong>الحلقة الخارجية:</strong> اترك طية واحدة للتقييم.</li>
    <li><strong>الحلقة الداخلية:</strong> قارن بين جميع المرشحين بالتحقق المتقاطع داخل الحالات الباقية، واختر الأفضل.</li>
    <li>لائم النموذج المختار على الحالات الباقية، وتنبأ بالطية المتروكة.</li>
    <li>كرّر ذلك مع كل طية خارجية، واحسب متوسط الأخطاء.</li>
    <li>وللحصول على النموذج النهائي نفّذ الحلقة الداخلية مرة واحدة على جميع الحالات.</li>
  </ol>

  <p>قد تختار الطيات الخارجية المختلفة نماذج مختلفة. وهذا ليس خطأً. فالنتيجة تصف الإجراء «اختر أفضل هؤلاء المرشحين ولائمه»، ولا تصف نموذجًا بعينه. وإذا تغيّر الاختيار من طية إلى أخرى فالبيانات لا تفضّل مرشحًا بوضوح، وهذا يستحق الذكر.</p>

  <p>في المختبر يعطي التحقق المتداخل 1.202 بالقيم الابتدائية، أي أعلى قليلًا من الحقيقة 1.144، لأن كل طية خارجية تستخدم 40 حالة فقط من 50. وقد وجد فارما وسايمون <span dir="ltr">(2006)</span> النمط نفسه في مصنِّفات بيانات التعبير الجيني: فخطأ الفائز بعد الضبط كان أصغر من اللازم بوضوح، أما التحقق المتداخل فاقترب كثيرًا من الخطأ على بيانات مستقلة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) متى نحتاج إليه؟</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="ماذا نستخدم لكل غرض">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">الغرض</th><th scope="col">ماذا نستخدم</th></tr></thead>
      <tbody>
        <tr><th scope="row">تقييم نموذج واحد محدد مسبقًا</th><td>التحقق المتقاطع</td></tr>
        <tr><th scope="row">اختيار نموذج دون ادعاء بشأن خطئه</th><td>التحقق المتقاطع</td></tr>
        <tr><th scope="row">اختيار نموذج وعرض خطئه</th><td>التحقق المتقاطع المتداخل، أو مجموعة اختبار تُستخدم مرة واحدة</td></tr>
      </tbody>
    </table>
  </div>

  <p>يكبر التحيز مع عدد المرشحين ويصغر مع عدد الحالات. فمع ثلاثة مرشحين وآلاف الحالات قد لا يكون مهمًا. أما مع 200 مرشح و50 حالة فقد يحوّل الضجيج إلى اكتشاف.</p>

  <div class="card"><strong>اذكر في التقرير:</strong> عدد المرشحين والإعدادات التي قورنت، ونوع الطيات وعددها في الحلقتين، وهل بقيت المجموعات معًا، والخطأ من التحقق المتداخل، وخطأ خط أساس بسيط.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>المرجع</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Varma S, Simon R (2006). Bias in error estimation when using cross-validation for model selection. <em>BMC Bioinformatics</em> 7, 91.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تفسير سبب كون أصغر خطأ أصغر من اللازم</li>
        <li>وصف الحلقتين الخارجية والداخلية</li>
        <li>تحديد متى نحتاج إلى التحقق المتداخل</li>
        <li>عرض البحث عن نموذج بأمانة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/model-comparison/">الوحدة 6: مقارنة النماذج وخطوط الأساس</a>
        <a class="btn btn-outline" href="/ar/modeling/case-study/">دراسة حالة: نموذج يُختبر على أعشاش جديدة</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/cross-validation/repeated-and-grouped-cross-validation/">الدرس 2: التحقق المتقاطع المتكرر والطبقي وحسب المجموعات</a></div>
      </div>
    </div>
  </div>
</section>
