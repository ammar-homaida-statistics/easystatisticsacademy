---
layout: default
title: "تحيز المعاينة مقابل التحيز الإحصائي"
description: "ينشأ تحيز المعاينة من طريقة جمع البيانات، أما التحيز الإحصائي فخاصية للمقدِّر، والأول يسبب الثاني عادةً. درس عربي مع مختبر تفاعلي."
permalink: /ar/inference/foundations/sampling-bias-vs-statistical-bias/
lang: ar
sidebar: false
learning_resource: true
translation_pair: inf-sampling-bias-vs-statistical-bias
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">الاستدلال</span>

      <span class="badge">الوحدة 1</span>

      <span class="badge">أسس الاستدلال</span>

      <span class="badge">تمييز حاسم</span>

    </div>

    <h1>تحيز المعاينة مقابل التحيز الإحصائي</h1>
    {% include lab-noscript.html %}

    <p><a href="/inference/foundations/sampling-bias-vs-statistical-bias/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      تظهر كلمة «التحيز» في كل أنحاء الإحصاء، لكنها لا تعني الشيء نفسه دائمًا.
    </p>

    <p class="lead">
      يصف تحيز المعاينة طريقة جمع البيانات، ويصف التحيز الإحصائي سلوك المقدِّر في المتوسط. وهما فكرتان مختلفتان، والأولى تسبب الثانية عادةً.
    </p>

    <div class="hero-actions">

      <a class="btn" href="/ar/inference/foundations/independence-and-random-sampling/">→ الدرس السابق</a>

      <a class="btn btn-outline" href="/ar/inference/foundations/practical-inference-what-can-we-claim/">التالي: الاستدلال عمليًا — ماذا يمكننا أن ندّعي؟ ←</a>

    </div>

  </div>

</section>

<section>

  <div class="content-narrow">

    <h2>لماذا هذا التمييز مهم؟</h2>

    <p>
      كثيرًا ما يسمع الطلاب كلمة التحيز فيظنون أنها تشير دائمًا إلى المشكلة نفسها.
    </p>

    <p>
      لكن في الواقع تحمل فكرتان مترابطتان الاسم نفسه.
    </p>

    <p>
      قد يؤدي الخلط بينهما إلى استنتاجات غير صحيحة عن جودة البيانات وأداء المقدِّر.
    </p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>
        يتعلق تحيز المعاينة بطريقة جمع البيانات. ويتعلق التحيز الإحصائي بمتوسط خطأ المقدِّر، وطريقة المعاينة المتحيزة أحد أسبابه الرئيسية.
      </p>

    </div>

    <h2>مصدران مختلفان للخطأ</h2>

    <div class="table-wrap">

      <table>
        <caption>مصدر كل نوع من التحيز</caption>

        <thead>

          <tr>
            <th scope="col">نوع التحيز</th>
            <th scope="col">المصدر</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>تحيز المعاينة</td>
            <td>عملية جمع البيانات</td>
          </tr>

          <tr>
            <td>التحيز الإحصائي</td>
            <td>المقدِّر أو طريقة المعاينة</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      قد يعطي كلاهما استنتاجات مضللة، لكنهما يحتاجان إلى حلول مختلفة.
    </p>

    <h2>ما تحيز المعاينة؟</h2>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        يحدث تحيز المعاينة عندما تفضّل عملية المعاينة بعض أفراد المجتمع على غيرهم بصورة منهجية.
      </p>

    </div>

    <p>
      فلا تمثل العيّنة الناتجة المجتمع المستهدف تمثيلًا صحيحًا.
    </p>

    <h2>مثال على تحيز المعاينة</h2>

    <p>
      تخيل تقدير متوسط دخل الأسر باستطلاع سكان الشقق الفاخرة فقط.
    </p>

    <div class="example-box">

      <p>
        المجتمع المستهدف: المدينة كلها
      </p>

      <p>
        العيّنة: سكان الشقق الفاخرة
      </p>

    </div>

    <p>
      تُمثَّل الأسر المرتفعة الدخل بأكثر من حصتها.
    </p>

    <p>
      العيّنة مشوهة بصورة منهجية.
    </p>

    <p>
      هذا تحيز معاينة.
    </p>

    <h2>مصادر شائعة لتحيز المعاينة</h2>

    <ul class="bullets">

      <li>المعاينة الميسَّرة</li>

      <li>استبيانات الاستجابة الطوعية</li>

      <li>أخطاء التغطية</li>

      <li>تحيز عدم الاستجابة</li>

      <li>آثار الاختيار</li>

    </ul>

    <p>
      تنشئ كلها عيّنات تختلف بصورة منهجية عن المجتمع المقصود.
    </p>

    <h2>لماذا تحيز المعاينة خطير؟</h2>

    <p>
      يؤثر تحيز المعاينة في مجموعة البيانات كلها.
    </p>

    <p>
      لا تستطيع صيغة أفضل وحدها إصلاح عيّنة متحيزة. وقد يفيد الترجيح بالأوزان، لكن بشرط توافر معلومات خارجية عن المجتمع وافتراضات معقولة.
    </p>

    <div class="concept-box">

      <strong>مبدأ مهم:</strong>

      <p>
        لا تستطيع البيانات وحدها عادةً أن تبيّن من الغائب. ويحتاج إصلاح العيّنة المتحيزة إلى معلومات من خارج العيّنة.
      </p>

    </div>

    <h2>ما التحيز الإحصائي؟</h2>

    <p>
      يصف التحيز الإحصائي متوسط المقدِّر على المدى الطويل.
    </p>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        يحدث التحيز الإحصائي عندما يقدّر المقدِّر معلمة المجتمع بأكثر من قيمتها أو بأقل منها بصورة منهجية.
      </p>

    </div>

    <p>
      يؤخذ المتوسط على كل العيّنات التي يمكن أن تنتجها عملية المعاينة. لذلك يتوقف التحيز الإحصائي على ثلاثة أمور: المقدِّر والمعلمة وطريقة المعاينة.
    </p>

    <h2>التعريف الرياضي</h2>

    <p>
      للمقدِّر:
    </p>

    <div class="esa-math-ltr">
\[
\widehat{\theta}
\]
</div>

    <p>
      الذي يقدّر:
    </p>

    <div class="esa-math-ltr">
\[
\theta
\]
</div>

    <p>
      يكون التحيز الإحصائي:
    </p>

    <div class="esa-math-ltr">
\[
\operatorname{Bias}(\widehat\theta)=E[\widehat\theta]-\theta
\]
</div>

    <h2>مثال على التحيز الإحصائي</h2>

    <p>
      لنفترض أن المعلمة الحقيقية تساوي:
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr">θ = 100</span>
      </p>

    </div>

    <p>
      وأن متوسط المقدِّر عبر العيّنات المتكررة:
    </p>

    <div class="example-box">

      <p>
        95
      </p>

    </div>

    <p>
      يقدّر هذا المقدِّر المعلمة بأقل من قيمتها بصورة منهجية.
    </p>

    <p>
      هذا تحيز إحصائي.
    </p>

    <h2>تحيز المعاينة مقابل التحيز الإحصائي</h2>

    <div class="table-wrap">

      <table>
        <caption>مقارنة تحيز المعاينة بالتحيز الإحصائي</caption>

        <thead>

          <tr>
            <th scope="col">السؤال</th>
            <th scope="col">تحيز المعاينة</th>
            <th scope="col">التحيز الإحصائي</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>ما الشيء المتحيز؟</td>
            <td>العيّنة نفسها</td>
            <td>المقدِّر نفسه</td>
          </tr>

          <tr>
            <td>مصدر المشكلة</td>
            <td>جمع البيانات</td>
            <td>الصيغة أو عملية المعاينة</td>
          </tr>

          <tr>
            <td>هل تفيد المعاينة العشوائية؟</td>
            <td>نعم</td>
            <td>في الجزء الناتج عن المعاينة فقط</td>
          </tr>

          <tr>
            <td>هل يستطيع مقدِّر جيد إصلاحه؟</td>
            <td>بمعلومات خارجية فقط، مثل حصص المجتمع المعلومة</td>
            <td>ربما</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>هل يمكن أن يجتمع الاثنان؟</h2>

    <p>
      نعم.
    </p>

    <p>
      قد تعاني الدراسة من:
    </p>

    <ul class="bullets">

      <li>تحيز المعاينة</li>

      <li>التحيز الإحصائي</li>

      <li>الاثنين معًا</li>

      <li>لا هذا ولا ذاك</li>

    </ul>

    <p>
      الاثنان ليسا منفصلين أحدهما عن الآخر. فإذا فضّلت المعاينة بعض المجموعات واختلفت النتيجة بين المجموعات، يصبح متوسط العيّنة مقدِّرًا متحيزًا إحصائيًا لمتوسط المجتمع.
    </p>

    <h2>تحيز من الصيغة</h2>

    <p>
      لنفترض أننا جمعنا عيّنة عشوائية تمامًا. قد يبقى المقدِّر متحيزًا بسبب صيغته.
    </p>

    <p>
      القيمة المتوقعة للتباين بالمقسوم عليه <span dir="ltr">n</span> هي <span dir="ltr" style="white-space:nowrap">(n − 1)σ²/n</span>. فعند <span dir="ltr" style="white-space:nowrap">n = 10</span> يكون أصغر مما ينبغي بنسبة 10% في المتوسط، وعند <span dir="ltr" style="white-space:nowrap">n = 100</span> بنسبة 1%. ويتقلص هذا النوع من التحيز كلما كبرت العيّنة.
    </p>

    <h2>تحيز من المعاينة</h2>

    <p>
      متوسط العيّنة غير متحيز في المعاينة العشوائية البسيطة. أما في المعاينة المشوهة فتكون الصيغة نفسها متحيزة عادةً.
    </p>

    <p>
      مثال: يعيش 30% من سكان مدينة في المنطقة A، ومتوسط الدخل فيها 70 (ألفًا). ويعيش الـ 70% الباقون في المنطقة B، ومتوسطها 40. المتوسط الحقيقي هو <span dir="ltr" style="white-space:nowrap">0.3 × 70 + 0.7 × 40 = 49</span>. ويصل استطلاع إلى سكان A بسهولة تعادل ضعف سهولة الوصول إلى سكان B:
    </p>

    <ul class="bullets">
    <li>حصة A في العيّنة: <span dir="ltr" style="white-space:nowrap">0.6/(0.6 + 0.7) = 46.2%</span></li>
    <li>متوسط التقديرات: <span dir="ltr">0.462 × 70 + 0.538 × 40 = 53.8</span></li>
    <li>التحيز: <span dir="ltr">+4.8</span>، مهما كان حجم العيّنة</li>
    </ul>

    <p>
      لا يفيد استطلاع أكبر، بل يعطي فترة أضيق حول القيمة الخاطئة.
    </p>

    <div class="concept-box" id="esa-sampbias-lab" data-locale="ar" aria-labelledby="esa-sampbias-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-sampbias-title">مختبر تفاعلي: بيانات أكثر والتحيز نفسه</h3>
    <p>المدينة المذكورة في المثال، بانحراف معياري 15 داخل كل منطقة. اختر كم مرة تزيد سهولة الوصول إلى المنطقة A، واختر حجم العيّنة.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>سهولة الوصول إلى A مقارنة بـ B (1 = بالتساوي)
    <input dir="ltr" id="esa-sampbias-k" type="number" min="0.1" max="10" step="any" value="2" style="display:block;width:100%"></label>
    <label>حجم العيّنة n
    <input dir="ltr" id="esa-sampbias-n" type="number" min="20" max="2000" step="1" value="100" style="display:block;width:100%"></label>
    <label>البذرة العشوائية
    <input dir="ltr" id="esa-sampbias-seed" type="number" min="1" max="2147483646" step="1" value="131" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-sampbias-large"><span dir="ltr">n = 1000</span></button>
    <button type="button" class="btn btn-outline" id="esa-sampbias-fair">الوصول إلى الاثنتين بالتساوي</button>
    <button type="button" class="btn btn-outline" id="esa-sampbias-new">عيّنات جديدة</button>
    <button type="button" class="btn btn-outline" id="esa-sampbias-reset">إعادة الضبط</button>
    </p>
    <p id="esa-sampbias-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="التحيز والخطأ المعياري والتغطية">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>النظرية و1,000 استطلاع محاكى</caption>
    <thead><tr><th scope="col">الكمية</th><th scope="col">النظرية</th><th scope="col">المحاكاة</th></tr></thead>
    <tbody id="esa-sampbias-table"></tbody>
    </table>
    </div>
    <figure style="margin:0;max-width:520px">
    <svg dir="ltr" id="esa-sampbias-chart" viewBox="0 0 360 230" role="img" aria-label="أول عشرين فترة 95% والمتوسط الحقيقي 49" style="width:100%;height:auto"></svg>
    <figcaption>أول 20 استطلاعًا. الخط الرأسي: المتوسط الحقيقي 49. تحتويه الفترات الزرقاء المتصلة، وتخطئه الفترات الحمراء المتقطعة.</figcaption>
    </figure>
    <p>الفترة هي المتوسط <span dir="ltr">± 1.96</span> من الأخطاء المعيارية. وتستخدم التغطية النظرية تقريبًا طبيعيًا، لذلك قد تختلف العيّنات الصغيرة بنقطة مئوية أو نقطتين.</p>
    </div>
    <script src="/js/sampling-bias-lab.js" defer></script>

    <p>
      بالقيم الافتراضية تحتوي نحو 37% فقط من الفترات العدد 49، بدلًا من 95%. وعند <span dir="ltr" style="white-space:nowrap">n = 1000</span> لا تكاد تحتويه أي فترة.
    </p>

    <h2>قد يفيد الترجيح بالأوزان</h2>

    <p>
      إذا كانت حصص المجتمع معلومة، أمكن إعطاء كل منطقة وزنها الصحيح: 0.3 مضروبًا في متوسط عيّنة A مع إضافة 0.7 مضروبًا في متوسط عيّنة B. وليس للتقدير الموزون تحيز في هذا المثال، لأن من نصل إليهم داخل كل منطقة عيّنة عشوائية من تلك المنطقة. وإذا لم يكونوا كذلك، تُبقي الأوزان بعض التحيز.
    </p>

    <h2>أي المشكلتين أخطر؟</h2>

    <p>
      من الناحية العملية كثيرًا ما يُعدّ تحيز المعاينة أخطر.
    </p>

    <p>
      كثيرًا ما يمكن حساب التحيز الناتج عن الصيغة وتصحيحه، وهو يتقلص عادةً مع نمو <span dir="ltr">n</span>.
    </p>

    <p>
      أما التحيز الناتج عن المعاينة فلا يتقلص مع <span dir="ltr">n</span>، ويكون مقداره مجهولًا عادةً.
    </p>

    <h2>أين تظهر هذه الأفكار؟</h2>

    <div class="table-wrap">

      <table>
        <caption>مصدر القلق الرئيسي في كل مجال</caption>

        <thead>

          <tr>
            <th scope="col">المجال</th>
            <th scope="col">مصدر القلق الرئيسي</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>تصميم المسوح</td>
            <td>تحيز المعاينة</td>
          </tr>

          <tr>
            <td>استطلاعات الرأي</td>
            <td>تحيز المعاينة</td>
          </tr>

          <tr>
            <td>نظرية المقدِّرات</td>
            <td>التحيز الإحصائي</td>
          </tr>

          <tr>
            <td>تعلّم الآلة</td>
            <td>كثيرًا ما يظهر الاثنان</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>تسلسل خطوات العمل بالبيانات</h2>

    <p>
      يتبع التحليل الإحصائي عمومًا هذا الترتيب:
    </p>

    <ol>

      <li>اجمع بيانات ممثِّلة</li>

      <li>اختر مقدِّرات مناسبة</li>

      <li>قِس عدم اليقين</li>

      <li>استخلص الاستنتاجات</li>

    </ol>

    <p>
      كثيرًا ما يكون للمشكلات التي تدخل مبكرًا في العملية أكبر أثر.
    </p>

    <h2>قاعدة عملية</h2>

    <div class="concept-box">

      <strong>تذكّر:</strong>

      <p>
        إذا كانت المسألة تتعلق بمن دخل العيّنة، ففكر في تحيز المعاينة.
      </p>

      <p>
        وإذا كانت تتعلق بموقع مركز التقديرات عبر العيّنات المتكررة، ففكر في التحيز الإحصائي، وافحص الصيغة والمعاينة معًا.
      </p>

    </div>

    <h2>الصورة الأوسع</h2>

    <p>
      يتطلب الاستدلال الموثوق أمرين:
    </p>

    <ul class="bullets">

      <li>عيّنات ممثِّلة</li>

      <li>مقدِّرات جيدة</li>

    </ul>

    <p>
      يهدد تحيز المعاينة التمثيل.
    </p>

    <p>
      ويهدد التحيز الإحصائي دقة المقدِّر.
    </p>

    <p>
      يساعد فهم الفرق على تشخيص المشكلات في التحليلات الواقعية.
    </p>

    <div class="concept-box">

      <strong>الرسالة الأساسية:</strong>

      <p>
        تحيز المعاينة مشكلة في جمع البيانات. والتحيز الإحصائي هو متوسط الخطأ الناتج عن المعاينة أو الصيغة أو كلتيهما. وتقلل زيادة البيانات الخطأ العشوائي، لا التحيز الناتج عن المعاينة.
      </p>

    </div>

    <h2>نظرة إلى الأمام</h2>

    <p>
      يهدف الاستدلال الإحصائي دائمًا إلى الإجابة عن سؤال عملي:
    </p>

    <div class="example-box">

      <p>
        ما الاستنتاجات المشروعة التي يمكن استخلاصها من البيانات؟
      </p>
    </div>

    <p>
      يجمع الدرس التالي الأفكار الرئيسية في هذه الوحدة، ويركز على الحدود العملية للادعاءات الإحصائية.
    </p>

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>تحيز المعاينة والتحيز الإحصائي مفهومان مختلفان</li>

        <li>ينشأ تحيز المعاينة من عملية جمع البيانات</li>

        <li>التحيز الإحصائي هو متوسط خطأ المقدِّر في ظل طريقة المعاينة الفعلية</li>

        <li>يؤثر تحيز المعاينة في التمثيل</li>

        <li>يؤثر التحيز الإحصائي في دقة المقدِّر</li>

        <li>تعطي العيّنة المتحيزة الأكبر فترة أضيق حول القيمة الخاطئة</li>

        <li>يجعل تحيز المعاينة متوسط العيّنة متحيزًا إحصائيًا عادةً، ويحتاج الترجيح بالأوزان إلى معلومات خارجية</li>

        <li>فهم التمييز ضروري لتقييم الاستنتاجات الإحصائية</li>

      </ul>

    </div>

    <div class="lesson-nav">

      <a class="btn btn-outline" href="/ar/inference/foundations/independence-and-random-sampling/">→ السابق: الاستقلال والمعاينة العشوائية</a>

      <a class="btn" href="/ar/inference/foundations/practical-inference-what-can-we-claim/">التالي: الاستدلال عمليًا — ماذا يمكننا أن ندّعي؟ ←</a>

    </div>

  </div>

</section>
