---
layout: default
title: "توزيع كاي تربيع والتباين"
description: "توزيع كاي تربيع وفترة الثقة لتباين المجتمع مع مثال محسوب، ولماذا تفشل هذه الفترة عندما لا تكون البيانات طبيعية مهما كبرت العيّنة."
permalink: /ar/probability/sampling-distributions/chi-square-and-variance/
lang: ar
sidebar: false
learning_resource: true
translation_pair: sd-chi-square-and-variance
---
<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 7</span> <span class="badge">توزيعات المعاينة</span> <span class="badge">الاستدلال عن التباين</span>
    </div>

    <h1>توزيع كاي تربيع والتباين</h1>

    <p><a href="/probability/sampling-distributions/chi-square-and-variance/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      المتوسطات مهمة، والتشتت لا يقل عنها أهمية.
    </p>

    <p class="lead">
      يقدّم توزيع كاي تربيع الأساس للاستدلال الإحصائي عن تباين المجتمع وانحرافه المعياري.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/ar/probability/sampling-distributions/t-distribution-and-t-test/">
         → الدرس السابق
      </a>

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/f-distribution-and-anova-preview/">
         التالي: توزيع F ومدخل إلى تحليل التباين ←
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>لماذا ندرس التباين؟</h2>

    <p>
      قد يكون لمجموعتي بيانات المتوسط نفسه ومستويان مختلفان جدًا من التشتت.
    </p>

    <div class="example-box">

      <p>
        درجات امتحان متقاربة جدًا حول 80
      </p>

      <p>
        درجات امتحان تمتد من 20 إلى 100
      </p>

    </div>

    <p>
      قد تشترك المجموعتان في المتوسط نفسه، لكن تشتتهما يروي قصتين مختلفتين تمامًا.
    </p>

    <h2>الحاجة إلى توزيع جديد</h2>

    <p>
      يساعد التوزيع الطبيعي في تحليل المتوسطات.
    </p>

    <p>
      ويساعد توزيع <span dir="ltr">t</span> في تحليل المتوسطات عندما يكون تشتت المجتمع مجهولًا.
    </p>

    <p>
      ولتحليل التباين نفسه يستعمل الإحصائيون توزيع كاي تربيع.
    </p>

    <h2>ما توزيع كاي تربيع؟</h2>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        توزيع كاي تربيع توزيع احتمالي ينشأ من مجاميع مربعات متغيرات طبيعية معيارية.
      </p>

    </div>

    <p>
      وهو من أهم التوزيعات في الاستدلال الإحصائي.
    </p>

    <h2>كيف يُبنى؟</h2>

    <p>
      لنفترض أن:
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr" style="white-space:nowrap">Z₁, Z₂, ..., Zₖ</span>
      </p>

    </div>

    <p>
      متغيرات طبيعية معيارية مستقلة.
    </p>

    <p>
      عندئذٍ يتبع مجموع مربعاتها توزيع كاي تربيع بعدد <span dir="ltr">k</span> من درجات الحرية:
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
    \sum_{i=1}^{k}Z_i^2\sim\chi^2_{k}
    \]
    </div>

    <h2>الخصائص الأساسية</h2>

    <ul class="bullets">

      <li>لا يأخذ إلا قيمًا غير سالبة</li>

      <li>ملتوٍ نحو اليمين</li>

      <li>يعتمد على درجات الحرية</li>

      <li>يُستعمل كثيرًا في الاستدلال</li>

    </ul>

    <h2>شكل التوزيع</h2>

    <p>
      تعطي درجات الحرية القليلة التواءً شديدًا نحو اليمين.
    </p>

    <p>
      وتجعل درجات الحرية الأكثر التوزيع أقرب إلى التماثل.
    </p>

    <div class="concept-box">

      <strong>ملاحظة:</strong>

      <p>
        كلما زادت درجات الحرية قلّ التواء توزيع كاي تربيع.
      </p>

    </div>

    <h2>درجات الحرية</h2>

    <p>
      تحدد درجات الحرية الشكل الدقيق لتوزيع كاي تربيع.
    </p>

    <p>
      لتقدير التباين:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \nu=n-1
    \]
    </div>


    <p>
      حيث:
    </p>

    <ul class="bullets">

      <li><span dir="ltr">n</span> = حجم العيّنة</li>

    </ul>

    <h2>الصلة بتباين العيّنة</h2>

    <p>
      من أهم النتائج في الإحصاء:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}
    \]
    </div>


    <p>
      عندما تكون المشاهدات مستقلة ومسحوبة من مجتمع طبيعي.
    </p>

    <p>
      تشكّل هذه النتيجة أساس الاستدلال عن التباين.
    </p>

    <h2>ماذا يعني ذلك؟</h2>

    <p>
      تباين العيّنة:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    S^2
    \]
    </div>


    <p>
      يتغير من عيّنة إلى أخرى.
    </p>

    <p>
      يصف توزيع كاي تربيع سلوك هذا التغير وصفًا دقيقًا.
    </p>

    <h2>تقدير تباين المجتمع</h2>

    <p>
      لا تعرف معظم الدراسات:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \sigma^2
    \]
    </div>


    <p>
      وهو تباين المجتمع الحقيقي.
    </p>

    <p>
      لذلك يقدّره الباحثون بالمقدار:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2
    \]
    </div>


    <p>
      من العيّنة.
    </p>

    <h2>فترات الثقة للتباين</h2>

    <p>
      ليكن <span dir="ltr">a</span> و<span dir="ltr">b</span> المئينين 2.5% و97.5% لتوزيع كاي تربيع بدرجات حرية <span dir="ltr" style="white-space:nowrap">n − 1</span>. للبيانات الطبيعية تكون فترة الثقة 95% للتباين <span dir="ltr">σ²</span>:
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
    \left[\frac{(n-1)s^2}{b},\ \frac{(n-1)s^2}{a}\right]
    \]
    </div>

    <p>
      يعطي المئين الأكبر الحد الأدنى. ويعطي أخذ الجذر التربيعي للحدين فترة للانحراف المعياري <span dir="ltr">σ</span>.
    </p>

    <div class="example-box">

      <p>
        <strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">n = 20</span> و<span dir="ltr" style="white-space:nowrap">s² = 25</span>، إذن <span dir="ltr" style="white-space:nowrap">(n − 1)s² = 475</span>.
      </p>

      <p>
        المئينان عند 19 درجة حرية: <span dir="ltr" style="white-space:nowrap">a = 8.907</span> و<span dir="ltr" style="white-space:nowrap">b = 32.852</span>.
      </p>

      <p>
        فترة 95% للتباين <span dir="ltr">σ²</span>: من <span dir="ltr" style="white-space:nowrap">475/32.852 = 14.46</span> إلى <span dir="ltr" style="white-space:nowrap">475/8.907 = 53.33</span>.
      </p>

      <p>
        فترة 95% للانحراف المعياري <span dir="ltr">σ</span>: من 3.80 إلى 7.30.
      </p>

    </div>

    <p>
      ليست الفترة متماثلة حول <span dir="ltr" style="white-space:nowrap">s² = 25</span>، لأن توزيع كاي تربيع ملتوٍ.
    </p>

    <h2>افتراض الطبيعية أساسي هنا</h2>

    <p>
      تصبح فترة <span dir="ltr">t</span> للمتوسط أكثر موثوقية كلما كبرت العيّنة، حتى إن لم تكن البيانات طبيعية، بشرط أن يكون تباين المجتمع منتهيًا. أما فترة كاي تربيع للتباين فلا.
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="التغطية الفعلية لفترة كاي تربيع 95% للتباين">

      <table style="display:table;min-width:0;white-space:normal">
        <caption>التغطية الفعلية لفترة 95% للتباين <span dir="ltr">σ²</span> (محاكاة، 400,000 عيّنة لكل خلية)</caption>
        <thead>
          <tr>
            <th scope="col">المجتمع</th>
            <th scope="col"><span dir="ltr" style="white-space:nowrap">n = 20</span></th>
            <th scope="col"><span dir="ltr" style="white-space:nowrap">n = 100</span></th>
            <th scope="col"><span dir="ltr">n</span> كبير جدًا</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>طبيعي</td>
            <td>95.0%</td>
            <td>95.0%</td>
            <td>95.0%</td>
          </tr>
          <tr>
            <td>منتظم</td>
            <td>99.6%</td>
            <td>99.8%</td>
            <td>99.8%</td>
          </tr>
          <tr>
            <td>لابلاس</td>
            <td>81.8%</td>
            <td>79.3%</td>
            <td>78.5%</td>
          </tr>
          <tr>
            <td>أسّي</td>
            <td>73.1%</td>
            <td>69.1%</td>
            <td>67.3%</td>
          </tr>
        </tbody>
      </table>

    </div>

    <p>
      السبب أن تباين <span dir="ltr">S²</span> يعتمد على ذيول المجتمع. فمع الذيول الثقيلة تكون الفترة أقصر مما ينبغي، ولا تصلح العيّنة الأكبر ذلك. وقد بيّن <span dir="ltr" style="white-space:nowrap">Box (1953)</span> المشكلة نفسها في الاختبارات التي تقارن التباينات.
    </p>

    <p>
      إذا كانت الطبيعية موضع شك فاستعمل طريقة لا تعتمد عليها، مثل فترة بوتستراب، أو اختبارًا حصينًا مثل اختبار ليفين عند مقارنة المجموعات. وقد تكون فترات بوتستراب للتباين أيضًا أقصر مما ينبغي في العيّنات الصغيرة من مجتمعات ثقيلة الذيول.
    </p>

    <p class="muted-mini">
      <span dir="ltr">Box, G. E. P. (1953). Non-normality and tests on variances. Biometrika, 40(3–4), 318–335.</span>
    </p>

    <h2>اختبارات الفرضيات عن التباين</h2>

    <p>
      قد يرغب الباحثون في اختبار ادعاءات مثل:
    </p>

    <div class="example-box">

      <p>
        تشتت العملية يساوي قيمة مستهدفة
      </p>

      <p>
        تغيّر ثبات التصنيع
      </p>

      <p>
        تفي أنظمة القياس بمعايير الجودة
      </p>

    </div>

    <p>
      للبيانات الطبيعية تُقارن الإحصاءة <span dir="ltr" style="white-space:nowrap">(n − 1)s²/σ₀²</span> بتوزيع كاي تربيع بدرجات حرية <span dir="ltr" style="white-space:nowrap">n − 1</span>، حيث <span dir="ltr">σ₀²</span> هو التباين المدّعى. ويعتمد هذا الاختبار على الطبيعية بقدر ما تعتمد عليها الفترة.
    </p>

    <h2>تطبيقات في ضبط الجودة</h2>

    <p>
      كثيرًا ما يكون التشتت أهم من المتوسط.
    </p>

    <p>
      تراقب الشركات المصنّعة التباين باستمرار لضمان جودة ثابتة للمنتج.
    </p>

    <div class="example-box">

      <p>
        حجوم تعبئة القوارير
      </p>

      <p>
        أبعاد القطع
      </p>

      <p>
        حدود التفاوت في الإنتاج
      </p>

    </div>

    <h2>تطبيقات في أنظمة القياس</h2>

    <p>
      كثيرًا ما يقيّم العلماء ما إذا كانت إجراءات القياس تعطي نتائج مستقرة وموثوقة.
    </p>

    <p>
      تساعد الطرائق المبنية على التباين في تقييم إحكام القياس.
    </p>

    <h2>اختبارات كاي تربيع لجودة المطابقة</h2>

    <p>
      إضافةً إلى تقدير التباين، تُستعمل طرائق كاي تربيع لمقارنة التكرارات المشاهدة بالتكرارات المتوقعة.
    </p>

    <div class="example-box">

      <p>
        فئات الاستبيانات
      </p>

      <p>
        أنماط الوراثة الجينية
      </p>

      <p>
        توزيعات تفضيلات العملاء
      </p>

    </div>

    <p>
      تظهر أهمية هذه التطبيقات لاحقًا في الاستدلال الإحصائي.
    </p>

    <h2>مقارنة التوزيعات المستعملة في الاستدلال</h2>

    <div class="table-wrap">

      <table>
<caption>التوزيعات المستخدمة في الاستدلال واستخدامها الرئيس</caption>

        <thead>

          <tr>
            <th scope="col">التوزيع</th>
            <th scope="col">الاستعمال الرئيس</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>الطبيعي <span dir="ltr">(Z)</span></td>
            <td>الاستدلال عن المتوسطات عندما يكون التشتت معلومًا</td>
          </tr>

          <tr>
            <td><span dir="ltr">t</span></td>
            <td>الاستدلال عن المتوسطات عندما يكون التشتت مقدَّرًا</td>
          </tr>

          <tr>
            <td>كاي تربيع</td>
            <td>الاستدلال عن التباين والتشتت</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>لماذا يهمّ التباين؟</h2>

    <p>
      تصف المتوسطات الموقع.
    </p>

    <p>
      وتصف التباينات الانتشار.
    </p>

    <p>
      وفهم الاثنين ضروري لفهم البيانات فهمًا كاملًا.
    </p>

    <h2>الخطوة التالية</h2>

    <p>
      يرغب الباحثون أحيانًا في مقارنة التشتت بين عدة مجموعات في الوقت نفسه.
    </p>

    <p>
      يتطلب ذلك توزيعًا مهمًا آخر:
    </p>

    <div class="example-box">

      <p>
        توزيع <span dir="ltr">F</span>
      </p>

    </div>

    <p>
      يشكّل توزيع <span dir="ltr">F</span> أساس تحليل التباين، وهو من أكثر الأساليب استعمالًا في التحليل الإحصائي.
    </p>

    <h2>نظرة إلى الأمام</h2>

    <p>
      يقدّم الدرس التالي توزيع <span dir="ltr">F</span> ومدخلًا إلى تحليل التباين <span dir="ltr">(ANOVA)</span>، وهو طريقة تُستعمل لمقارنة عدة مجموعات في الوقت نفسه.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>يُبنى توزيع كاي تربيع من مجاميع مربعات متغيرات طبيعية معيارية</li>

        <li>لا يأخذ قيمًا سالبة، وهو ملتوٍ نحو اليمين</li>

        <li>يعتمد شكله على درجات الحرية</li>

        <li>تصف توزيعات كاي تربيع سلوك تباينات العيّنات</li>

        <li>تُستعمل لتقدير تباين المجتمع واختباره</li>

        <li>تتطلب فترة كاي تربيع للتباين بيانات طبيعية، حتى في العيّنات الكبيرة</li>

        <li>طرائق كاي تربيع مهمة في ضبط الجودة وتحليل القياس</li>

        <li>توزيع كاي تربيع من التوزيعات الأساسية في الاستدلال الإحصائي</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/t-distribution-and-t-test/">
         → السابق: توزيع t واختبار t
      </a>

      <a class="btn"
         href="/ar/probability/sampling-distributions/f-distribution-and-anova-preview/">
         التالي: توزيع F ومدخل إلى تحليل التباين ←
      </a>

    </div>

  </div>

</section>