---
layout: default
title: "توزيعات المعاينة كجسر"
description: "درس عربي يبيّن كيف تربط توزيعات المعاينة بين المقدِّرات والأخطاء المعيارية وفترات الثقة واختبارات الفرضيات، مع مختبر تفاعلي للتوزيع الدقيق."
permalink: /ar/inference/foundations/sampling-distributions-bridge/
lang: ar
sidebar: false
learning_resource: true
translation_pair: inf-sampling-distributions-bridge
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">الاستدلال</span>

      <span class="badge">الوحدة 1</span>

      <span class="badge">أسس الاستدلال</span>

      <span class="badge">مفهوم جوهري</span>

    </div>

    <h1>توزيعات المعاينة كجسر</h1>

    {% include lab-noscript.html %}

    <p><a href="/inference/foundations/sampling-distributions-bridge/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      يقوم الاستدلال الإحصائي على فكرة واحدة قوية: تتغير المقدِّرات من عيّنة إلى أخرى بطرق يمكن توقعها.
    </p>

    <p class="lead">
      تشكل توزيعات المعاينة الجسر بين نظرية الاحتمالات والاستدلال الإحصائي، لأنها تصف سلوك المقدِّرات عند تكرار المعاينة.
    </p>

    <div class="hero-actions">

      <a class="btn" href="/ar/inference/foundations/estimators-vs-estimates/">→ الدرس السابق</a>

      <a class="btn btn-outline" href="/ar/inference/foundations/standard-error-unit-of-uncertainty/">التالي: الخطأ المعياري — وحدة عدم اليقين ←</a>

    </div>

  </div>

</section>

<section>

  <div class="content-narrow">

    <h2>الحلقة المفقودة</h2>

    <p>
      قدمت الدروس السابقة:
    </p>

    <ul class="bullets">

      <li>المجتمعات</li>

      <li>المعلمات</li>

      <li>الإحصاءات</li>

      <li>المقدِّرات</li>

      <li>التقديرات</li>

    </ul>

    <p>
      لكن يبقى سؤال مهم:
    </p>

    <div class="example-box">

      <p>
        ما مقدار تغير المقدِّرات من عيّنة إلى أخرى؟
      </p>

    </div>

    <p>
      تجيب توزيعات المعاينة عن هذا السؤال.
    </p>

    <h2>استعادة الصورة الكاملة</h2>

    <p>
      المعلمات ثابتة لكنها مجهولة.
    </p>

    <p>
      المقدِّرات متغيرات عشوائية.
    </p>

    <p>
      بما أن المقدِّرات متغيرات عشوائية، فلا بد أن تكون لها توزيعات احتمالية.
    </p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>
        يسمى التوزيع الاحتمالي للمقدِّر توزيع المعاينة الخاص به.
      </p>

    </div>

    <h2>ما توزيع المعاينة؟</h2>

    <p>
      تخيل سحب عيّنات متكررة لها الحجم نفسه من المجتمع نفسه.
    </p>

    <p>
      احسب مقدِّرًا لكل عيّنة.
    </p>

    <div class="example-box">

      <p>
        متوسط العيّنة
      </p>

      <p>
        نسبة العيّنة
      </p>

      <p>
        تباين العيّنة
      </p>

    </div>

    <p>
      توزيع المقدِّر على كل العيّنات الممكنة هو توزيع المعاينة الخاص به.
    </p>

    <h2>تجربة ذهنية</h2>

    <p>
      لنفترض أن متوسط المجتمع الحقيقي هو:
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr">μ = 50</span>
      </p>

    </div>

    <p>
      قد تعطي العيّنات المتكررة:
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr">x̄ = 48</span>
      </p>

      <p>
        <span dir="ltr">x̄ = 52</span>
      </p>

      <p>
        <span dir="ltr">x̄ = 51</span>
      </p>

      <p>
        <span dir="ltr">x̄ = 49</span>
      </p>

      <p>
        <span dir="ltr">x̄ = 50</span>
      </p>

    </div>

    <p>
      هذه خمسة سحوبات من توزيع المعاينة لمتوسط العيّنة. أما التوزيع نفسه فيشمل كل قيمة يمكن أن يأخذها متوسط العيّنة، مع احتمالها.
    </p>

    <div class="concept-box" id="esa-sdist-lab" data-locale="ar" aria-labelledby="esa-sdist-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-sdist-title">مختبر تفاعلي: من بضعة سحوبات إلى توزيع المعاينة</h3>
    <p>يأخذ المجتمع القيم من 1 إلى 6. تعرض الأعمدة المصمتة توزيع المعاينة الدقيق لمتوسط <span dir="ltr">n</span> من المشاهدات المستقلة. وتعرض النقاط متوسطات العيّنات المسحوبة حتى الآن. ابدأ بـ 5 عيّنات، ثم اسحب المزيد.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>المجتمع
    <select id="esa-sdist-pop" style="display:block;width:100%"><option value="skewed">ملتوٍ: القيم الصغيرة شائعة</option><option value="flat">مستوٍ: حجر نرد متوازن</option><option value="ends">قمتان: 1 و6 في الغالب</option></select></label>
    <label>حجم العيّنة n
    <input dir="ltr" id="esa-sdist-n" type="number" min="1" max="30" step="1" value="5" style="display:block;width:100%"></label>
    <label>عدد العيّنات المسحوبة
    <input dir="ltr" id="esa-sdist-m" type="number" min="1" max="20000" step="1" value="5" style="display:block;width:100%"></label>
    <label>البذرة العشوائية
    <input dir="ltr" id="esa-sdist-seed" type="number" min="1" max="2147483646" step="1" value="132" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-sdist-hundred">100 عيّنة</button>
    <button type="button" class="btn btn-outline" id="esa-sdist-many">10,000 عيّنة</button>
    <button type="button" class="btn btn-outline" id="esa-sdist-new">عيّنات جديدة</button>
    <button type="button" class="btn btn-outline" id="esa-sdist-reset">إعادة الضبط</button>
    </p>
    <p id="esa-sdist-status" role="status" aria-live="polite"></p>
    <figure style="margin:0;max-width:520px">
    <svg dir="ltr" id="esa-sdist-chart" viewBox="0 0 360 220" role="img" aria-label="التوزيع الدقيق لمتوسط العيّنة والمتوسطات المسحوبة" style="width:100%;height:auto"></svg>
    <figcaption>الأعمدة: الاحتمال الدقيق لكل متوسط ممكن للعيّنة. النقاط: حصة العيّنات المسحوبة التي لها ذلك المتوسط.</figcaption>
    </figure>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="القيم الدقيقة والقيم من العيّنات المسحوبة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>التوزيع الدقيق والعيّنات المسحوبة</caption>
    <thead><tr><th scope="col">الكمية</th><th scope="col">الدقيق</th><th scope="col">المسحوب</th></tr></thead>
    <tbody id="esa-sdist-table"></tbody>
    </table>
    </div>
    <p>زيادة عدد العيّنات تقرّب النقاط من الأعمدة، لكنها لا تغيّر الأعمدة. لا يتغير توزيع المعاينة إلا بتغير المجتمع أو حجم العيّنة <span dir="ltr">n</span>.</p>
    </div>
    <script src="/js/sampling-distribution-lab.js" defer></script>

    <h2>لماذا تهمّ توزيعات المعاينة؟</h2>

    <p>
      يتوقف الاستدلال الإحصائي على فهم عدم اليقين.
    </p>

    <p>
      تصف توزيعات المعاينة مقدار تغير المقدِّر من عيّنة إلى أخرى.
    </p>

    <p>
      من دون توزيعات المعاينة لما وُجدت فترات الثقة ولا اختبارات الفرضيات.
    </p>

    <h2>الجسر بين الاحتمالات والاستدلال</h2>

    <p>
      تتوقع نظرية الاحتمالات سلوك المتغيرات العشوائية.
    </p>

    <p>
      المقدِّرات متغيرات عشوائية.
    </p>

    <p>
      لذلك تستطيع نظرية الاحتمالات وصف سلوك المقدِّرات.
    </p>

    <div class="concept-box">

      <strong>الجسر:</strong>

      <p>
        الاحتمالات ← توزيع المعاينة ← الاستدلال الإحصائي
      </p>

    </div>

    <h2>مركز توزيع المعاينة</h2>

    <p>
      من الخصائص المهمة مركزه.
    </p>

    <p>
      لمتوسط العيّنة:
    </p>

    <div class="esa-math-ltr">
\[
E[\bar X]=\mu
\]
</div>

    <p>
      يصيب متوسط العيّنة قيمة المجتمع الصحيحة في المتوسط.
    </p>

    <h2>انتشار توزيع المعاينة</h2>

    <p>
      ومن الخصائص المهمة أيضًا تباينه.
    </p>

    <p>
      لمتوسط <span dir="ltr">n</span> من المشاهدات المستقلة ذات التباين المنتهي <span dir="ltr">σ²</span>:
    </p>

    <div class="esa-math-ltr">
\[
\operatorname{Var}(\bar X)=\frac{\sigma^2}{n}
\]
</div>

    <p>
      تقيس هذه الكمية عدم اليقين الناتج عن المعاينة.
    </p>

    <h2>لماذا تفيد العيّنات الأكبر؟</h2>

    <p>
      مع ازدياد حجم العيّنة يصبح توزيع المعاينة للمتوسط أكثر تركزًا حول <span dir="ltr">μ</span>.
    </p>

    <p>
      يحدث هذا لأن:
    </p>

    <div class="esa-math-ltr">
\[
\operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n}
\]
</div>

    <p>
      يتناقص مع ازدياد <span dir="ltr">n</span>.
    </p>

    <p>
      تعطي العيّنات الأكبر تقديرات أكثر استقرارًا، لكنها لا تزيل التحيز: فالمقدِّر الذي يستهدف القيمة الخاطئة يتركز حول تلك القيمة الخاطئة.
    </p>

    <h2>الصلة بمبرهنة النهاية المركزية</h2>

    <p>
      يصبح كثير من توزيعات المعاينة طبيعيًا تقريبًا عندما يكون حجم العيّنة كبيرًا بما يكفي.
    </p>

    <p>
      تأتي هذه النتيجة من مبرهنة النهاية المركزية.
    </p>

    <div class="concept-box">

      <strong>النتيجة:</strong>

      <p>
        تقترب توزيعات المعاينة لكثير من المقدِّرات من التوزيع الطبيعي مع ازدياد حجم العيّنة. أما سحب مزيد من العيّنات بالحجم نفسه فليس له هذا الأثر.
      </p>

    </div>

    <h2>لماذا تهمّ الطبيعية؟</h2>

    <p>
      التوزيعات الطبيعية مريحة رياضيًا.
    </p>

    <p>
      عندما يكون توزيع المعاينة طبيعيًا تقريبًا، يسهل حساب الاحتمالات وعدم اليقين.
    </p>

    <p>
      يقود هذا مباشرة إلى الإجراءات الاستدلالية.
    </p>

    <h2>تأتي فترات الثقة من توزيعات المعاينة</h2>

    <p>
      تقيس فترات الثقة عدم اليقين بشأن معلمة.
    </p>

    <p>
      لبنائها يجب أن نعرف كيف يتغير المقدِّر.
    </p>

    <p>
      تأتي هذه المعلومة من توزيع المعاينة.
    </p>

    <h2>تأتي اختبارات الفرضيات من توزيعات المعاينة</h2>

    <p>
      يسأل اختبار الفرضيات:
    </p>

    <div class="example-box">

      <p>
        هل التقدير المشاهد غير مألوف؟
      </p>

    </div>

    <p>
      تتطلب الإجابة معرفة القيم المتوقعة عند تكرار المعاينة عندما تكون الفرضية الصفرية صحيحة.
    </p>

    <p>
      ومرة أخرى تأتي هذه المعلومة من توزيع المعاينة.
    </p>

    <h2>توزيعات المعاينة والأخطاء المعيارية</h2>

    <p>
      لكل توزيع معاينة تباين.
    </p>

    <p>
      ويلخص الخطأ المعياري هذا التباين.
    </p>

    <p>
      الخطأ المعياري من أهم الكميات في الاستدلال الإحصائي.
    </p>

    <h2>نظرة موحدة إلى الاستدلال</h2>

    <p>
      تتبع معظم الإجراءات الاستدلالية المنطق نفسه:
    </p>

    <ol>

      <li>حدد معلمة.</li>

      <li>اختر مقدِّرًا.</li>

      <li>ادرس توزيع المعاينة الخاص به.</li>

      <li>قِس عدم اليقين.</li>

      <li>استخلص الاستنتاجات.</li>

    </ol>

    <p>
      تربط توزيعات المعاينة بين كل الخطوات.
    </p>

    <h2>لماذا يهمّ هذا الدرس؟</h2>

    <p>
      يعتمد كل موضوع رئيسي في الاستدلال تقريبًا على توزيعات المعاينة.
    </p>

    <ul class="bullets">

      <li>الأخطاء المعيارية</li>

      <li>فترات الثقة</li>

      <li>اختبارات الفرضيات</li>

      <li>القيم الاحتمالية p</li>

      <li>الاستدلال في الانحدار</li>

      <li>تقييم نماذج تعلّم الآلة</li>

    </ul>

    <p>
      تعتمد كلها على فهم سلوك المقدِّرات عند تكرار المعاينة.
    </p>

    <div class="concept-box">

      <strong>الرسالة الأساسية:</strong>

      <p>
        توزيعات المعاينة هي الجسر الذي يربط نظرية الاحتمالات بالاستدلال الإحصائي.
      </p>

    </div>

    <h2>نظرة إلى الأمام</h2>

    <p>
      تصف توزيعات المعاينة عدم اليقين.
    </p>

    <p>
      ولاستخدام عدم اليقين هذا عمليًا نحتاج إلى مقياس عددي لمقداره.
    </p>

    <p>
      يقدم الدرس التالي الخطأ المعياري، الذي كثيرًا ما يوصف بأنه الوحدة الأساسية لعدم اليقين في الاستدلال.
    </p>

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>تصف توزيعات المعاينة تغير المقدِّرات عبر العيّنات المتكررة</li>

        <li>المقدِّرات متغيرات عشوائية، ولذلك لها توزيعات احتمالية</li>

        <li>تربط توزيعات المعاينة بين نظرية الاحتمالات والاستدلال</li>

        <li>يبيّن مركز توزيع المعاينة هل المقدِّر متحيز</li>

        <li>يعكس الانتشار عدم اليقين في المقدِّر</li>

        <li>تقلل العيّنات الأكبر تباين المعاينة</li>

        <li>تعتمد فترات الثقة واختبارات الفرضيات على توزيعات المعاينة</li>

        <li>توزيعات المعاينة هي أساس الاستدلال الإحصائي الحديث</li>

      </ul>

    </div>

    <div class="lesson-nav">

      <a class="btn btn-outline" href="/ar/inference/foundations/estimators-vs-estimates/">→ السابق: المقدِّرات مقابل التقديرات</a>

      <a class="btn" href="/ar/inference/foundations/standard-error-unit-of-uncertainty/">التالي: الخطأ المعياري — وحدة عدم اليقين ←</a>

    </div>

  </div>

</section>
