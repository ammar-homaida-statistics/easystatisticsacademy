---
layout: default
title: "قانون الأعداد الكبيرة"
description: "لماذا تستقر المتوسطات مع زيادة البيانات؟ شروط قانون الأعداد الكبيرة وحالات فشله، مع مختبر تفاعلي للنقود والتوزيع الأسي وتوزيع كوشي."
permalink: /ar/probability/lln-clt/law-of-large-numbers/
lang: ar
sidebar: false
learning_resource: true
translation_pair: lln-law-of-large-numbers
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 6</span> <span class="badge">الأعداد الكبيرة والحد المركزي</span> <span class="badge">نظرية أساسية</span>
    </div>

    <h1>قانون الأعداد الكبيرة</h1>
    {% include lab-noscript.html %}

    <p><a href="/probability/lln-clt/law-of-large-numbers/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تفسر إحدى أهم نتائج الاحتمالات لماذا تصبح المتوسطات أكثر موثوقية كلما جمعنا بيانات أكثر.</p>

    <p class="lead">يقدم قانون الأعداد الكبيرة أساس التقدير الإحصائي واستطلاعات الرأي والتجارب وعلم البيانات.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/lln-clt/convergence-intuition/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/probability/lln-clt/weak-vs-strong-lln/">التالي: القانون الضعيف والقانون القوي ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>ما قانون الأعداد الكبيرة؟</h2>

    <p>ينص قانون الأعداد الكبيرة <span dir="ltr" style="white-space:nowrap">(LLN)</span> على أن متوسطات العيّنات تميل إلى الاقتراب من المتوسط الحقيقي للمجتمع كلما زاد حجم العيّنة.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>مشاهدات أكثر تعطي متوسطات أكثر استقرارًا.</p>

    </div>

    <h2>السؤال الكبير</h2>

    <p>لنفترض أننا نلاحظ عملية عشوائية مرارًا.</p>

    <div class="example-box">

      <p>رمي قطعة نقود</p>

      <p>رمي حجر نرد</p>

      <p>قياس إنفاق الزبائن</p>

      <p>فحص منتجات مختارة عشوائيًا</p>

    </div>

    <p>هل سيستقر المتوسط في النهاية قرب القيمة الحقيقية؟</p>

    <p>يجيب قانون الأعداد الكبيرة: نعم، إذا كانت المشاهدات مستقلة ولها التوزيع نفسه وكان متوسطها منتهيًا.</p>

    <h2>مثال رمي قطعة نقود</h2>

    <p>ليكن:</p>

    <div class="example-box">

      <p>صورة = 1</p>

      <p>كتابة = 0</p>

    </div>

    <p>متوسط المجتمع هو:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \mu=E[X]=1(0.5)+0(0.5)=0.5
    \]
    </div>


    <p>لأن قطعة النقود المتوازنة تُظهر الصورة باحتمال 0.5.</p>

    <p>بعد رميات قليلة قد يتغير متوسط العيّنة كثيرًا.</p>

    <div class="example-box">

      <p>
        1.00
      </p>

      <p>
        0.75
      </p>

      <p>
        0.40
      </p>

      <p>
        0.67
      </p>

    </div>

    <p>كلما زاد عدد الرميات زاد احتمال أن يكون المتوسط قريبًا من 0.5.</p>

    <h2>متوسط العيّنة</h2>

    <p>للمشاهدات:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">X₁, X₂, ..., Xₙ</span></p>

    </div>

    <p>متوسط العيّنة هو:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \bar X_n=\frac1n\sum_{i=1}^{n}X_i
    \]
    </div>


    <p>يخص قانون الأعداد الكبيرة سلوك هذه الكمية عندما يصبح <span dir="ltr" style="white-space:nowrap">n</span> كبيرًا.</p>

    <h2>النتيجة الرئيسية</h2>

    <p>إذا كانت المشاهدات مستقلة ومتماثلة التوزيع ولها متوسط منتهٍ <span dir="ltr" style="white-space:nowrap">μ</span>،</p>

    <p>فإن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \bar X_n\xrightarrow{P}\mu\qquad(n\to\infty)
    \]
    </div>


    <p>كلما زاد حجم العيّنة.</p>

    <p>يتقارب متوسط العيّنة نحو متوسط المجتمع.</p>

    <h2>ماذا يعني هذا عمليًا؟</h2>

    <p>قد تكون العيّنات الصغيرة مضللة.</p>

    <p>تميل العيّنات الكبيرة إلى أن تكون أكثر تمثيلًا.</p>

    <div class="example-box">

      <p>10 إجابات في استطلاع ← تقدير غير مستقر</p>

      <p>10,000 إجابة في استطلاع ← تقدير أكثر استقرارًا بكثير</p>

    </div>

    <p>يفسر قانون الأعداد الكبيرة قيمة مجموعات البيانات الأكبر.</p>

    <h2>العشوائية لا تختفي</h2>

    <p>من الأخطاء الشائعة الظن أن النتائج تصبح محددة سلفًا.</p>

    <p>تبقى المشاهدات المفردة عشوائية.</p>

    <p>ما يستقر هو المتوسط.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>ينطبق قانون الأعداد الكبيرة على المتوسطات، لا على النتائج المفردة.</p>

    </div>

    <h2>مثال رمي حجر النرد</h2>

    <p>تخيل أننا نرمي حجر نرد متوازنًا مرارًا.</p>

    <p>متوسط المجتمع يساوي:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \mu=E[X]=3.5
    \]
    </div>


    <p>لأن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[X]=\frac{1+2+3+4+5+6}{6}=3.5
    \]
    </div>


    <p>قد تتذبذب المتوسطات الأولى كثيرًا.</p>

    <p>بعد آلاف الرميات يصبح المتوسط عادة قريبًا جدًا من 3.5.</p>

    <h2>لماذا يعمل القانون؟</h2>

    <p>الانحرافات الأولى لا تصححها الرميات اللاحقة، بل يخفّ أثرها فقط.</p>

    <p>لنفترض أن أول 100 رمية أعطت 60 صورة، أي بزيادة 10 على المتوقع. تعطي الرميات الـ 900 التالية 450 صورة في المتوسط. فيصبح المجموع 510 من 1,000: ما زالت الزيادة 10 صور، لكن النسبة أصبحت 0.51 بدلًا من 0.60.</p>

    <p>وزن كل مشاهدة في المتوسط <span dir="ltr" style="white-space:nowrap">1/n</span>، ولذلك يتناقص تأثير أي مشاهدة مفردة.</p>

    <h2>الصلة بالتشتت</h2>

    <p>يتناقص تشتت متوسط العيّنة كلما زاد حجم العيّنة.</p>

    <p>وعلى وجه التحديد:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \operatorname{Var}(\bar X_n)=\frac{\sigma^2}{n}
    \]
    </div>


    <p>عندما تكون المشاهدات مستقلة ومتماثلة التوزيع ولها تباين مشترك منتهٍ.</p>

    <p>كلما كبر <span dir="ltr" style="white-space:nowrap">n</span> صغر التباين.</p>

    <h2>لماذا تتحسن استطلاعات الرأي مع العيّنات الأكبر؟</h2>

    <p>تقدّر استطلاعات الانتخابات نسبًا في المجتمع.</p>

    <p>قد تنتج عن العيّنات الصغيرة أخطاء كبيرة.</p>

    <p>تعطي العيّنات الأكبر عادة تقديرات أقرب إلى الحقيقة.</p>

    <p>يقدم قانون الأعداد الكبيرة المبرر النظري لذلك.</p>

    <h2>تطبيقات قانون الأعداد الكبيرة</h2>

    <ul class="bullets">

      <li>معاينة المسوح</li>

      <li>مراقبة الجودة</li>

      <li>التجارب العلمية</li>

      <li>تعلم الآلة</li>

      <li>محاكاة مونت كارلو</li>

      <li>التوقعات المالية</li>

      <li>التجارب السريرية</li>

    </ul>

    <p>يعتمد على هذا المبدأ كل مجال قائم على البيانات تقريبًا.</p>

    <h2>عندما لا تتحقق الشروط</h2>

    <ul class="bullets">
    <li><strong>درجات الحرارة اليومية</strong> ليست مستقلة ولا متماثلة التوزيع: فالأيام الدافئة تتبع أيامًا دافئة، والصيف يختلف عن الشتاء. وتوجد قوانين للأعداد الكبيرة خاصة بالبيانات غير المستقلة، لكنها تحتاج إلى شروطها الخاصة، ويجب تحديد الهدف أولًا (مثل المتوسط السنوي على المدى الطويل في مناخ مستقر).</li>
    <li><strong>توزيع كوشي</strong> ليس له متوسط. فمتوسط <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات له توزيع المشاهدة الواحدة نفسه تمامًا، ولذلك لا يستقر أبدًا.</li>
    <li><strong>العيّنة المتحيزة</strong> يتقارب متوسطها أيضًا، لكن نحو قيمة خاطئة. انظر درس <a href="/inference/foundations/sampling-bias-vs-statistical-bias/" hreflang="en" lang="en" dir="ltr">Sampling Bias vs Statistical Bias (English)</a>.</li>
    </ul>

    <div class="concept-box" id="esa-running-lab" data-locale="ar" aria-labelledby="esa-running-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-running-title">مختبر تفاعلي: راقب المتوسط يستقر، أو لا يستقر</h3>
    <p>تُسحب ثلاث متتاليات مستقلة من التوزيع نفسه. ويعرض الشكل متوسط المشاهدات الأولى من كل متتالية.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>التوزيع
    <select id="esa-running-dist" style="display:block;width:100%"><option value="coin">قطعة نقود متوازنة (<span dir="ltr" style="white-space:nowrap">μ = 0.5</span>)</option><option value="exponential">أسي (<span dir="ltr" style="white-space:nowrap">μ = 1</span>)</option><option value="cauchy">كوشي (بلا متوسط)</option></select></label>
    <label>عدد المشاهدات
    <input dir="ltr" id="esa-running-n" type="number" min="100" max="100000" step="1" value="10000" style="display:block;width:100%"></label>
    <label>البذرة العشوائية
    <input dir="ltr" id="esa-running-seed" type="number" min="1" max="2147483646" step="1" value="131" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-running-new">متتاليات جديدة</button>
    <button type="button" class="btn btn-outline" id="esa-running-reset">إعادة الضبط</button>
    </p>
    <p id="esa-running-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="المتوسطات الجارية عند أحجام مختارة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>متوسط أول <span dir="ltr" style="white-space:nowrap">n</span> من المشاهدات</caption>
    <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">n</span></th><th scope="col">المسار 1</th><th scope="col">المسار 2</th><th scope="col">المسار 3</th><th scope="col"><span dir="ltr" style="white-space:nowrap">σ/√n</span></th></tr></thead>
    <tbody id="esa-running-table"></tbody>
    </table>
    </div>
    <figure style="margin:0;max-width:520px">
    <svg id="esa-running-chart" viewBox="0 0 360 230" role="img" aria-label="المتوسطات الجارية لثلاث متتاليات مقابل عدد المشاهدات" style="width:100%;height:auto"></svg>
    <figcaption>المسار 1 متصل، والمسار 2 متقطع، والمسار 3 منقّط. المحور الأفقي لوغاريتمي. والخط الأفقي المتقطع هو <span dir="ltr" style="white-space:nowrap">μ</span>. تُرسم القيم الواقعة خارج الشكل عند حافته، ويعرض الجدول القيم الدقيقة.</figcaption>
    </figure>
    </div>
    <script src="/js/running-mean-lab.js" defer></script>

    <p>في قطعة النقود والتوزيع الأسي تتجمع المتوسطات حول <span dir="ltr" style="white-space:nowrap">μ</span>، مع أن نحو نصف الخطوات المفردة تبتعد عنه. أما في توزيع كوشي فاحتمال أن يبعد المتوسط عن المركز أكثر من 1 هو 50% مهما كان <span dir="ltr" style="white-space:nowrap">n</span>.</p>

    <h2>ما الذي لا يقوله القانون؟</h2>

    <p>لا يضمن قانون الأعداد الكبيرة:</p>

    <ul class="bullets">

      <li>تقديرات تامة الدقة</li>

      <li>تقاربًا سريعًا</li>

      <li>غياب التذبذب في المستقبل</li>

      <li>نتائج دقيقة من بيانات متحيزة</li>

    </ul>

    <p>بل ينص على أن متوسطًا بعيدًا عن المتوسط الحقيقي يصبح أقل احتمالًا كلما كبرت العيّنة.</p>

    <h2>سوء الفهم في المقامرة</h2>

    <p>يظن بعض الناس خطأً أن قانون الأعداد الكبيرة يعني حدوث توازن على المدى القصير.</p>

    <div class="example-box">

      <p>«ظهرت الكتابة خمس مرات متتالية، إذن حان دور الصورة.»</p>

    </div>

    <p>هذا غير صحيح.</p>

    <p>تخص النظرية المتوسطات على المدى الطويل، لا التعويض الفوري عن النتائج الأخيرة.</p>

    <h2>لماذا هذه النظرية أساسية؟</h2>

    <p>يسعى الإحصاء إلى معرفة المجتمعات من خلال العيّنات.</p>

    <p>وكان هذا الهدف سيصبح مستحيلًا لو لم تقترب متوسطات العيّنات من قيم المجتمع.</p>

    <p>يفسر قانون الأعداد الكبيرة لماذا تحسّن زيادة البيانات الجيدة التقدير.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>توجد صيغ عدة لقانون الأعداد الكبيرة.</p>

    <p>يقارن الدرس التالي بين الصيغتين الضعيفة والقوية للنظرية، ويشرح الفرق الرياضي بينهما.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>ينص قانون الأعداد الكبيرة على أن متوسطات العيّنات تقترب من متوسطات المجتمعات</li>

        <li>تعطي العيّنات الأكبر عمومًا تقديرات أكثر استقرارًا</li>

        <li>تخص النظرية السلوك على المدى الطويل</li>

        <li>تبقى المشاهدات المفردة عشوائية</li>

        <li>يتناقص تشتت متوسطات العيّنات كلما زاد حجم العيّنة</li>

        <li>تقوم على هذه النظرية استطلاعات الرأي والتجارب والتقدير الإحصائي</li>

        <li>لا يعني قانون الأعداد الكبيرة توازن النتائج على المدى القصير</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/lln-clt/convergence-intuition/">→ السابق: فهم بديهي للتقارب</a>
      <a class="btn" href="/ar/probability/lln-clt/weak-vs-strong-lln/">التالي: القانون الضعيف والقانون القوي ←</a>
    </div>

  </div>

</section>
