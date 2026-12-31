---
layout: default
title: "الخطأ المعياري والمقدِّرات"
description: "ما المقدِّر؟ ولماذا يتغير بين العيّنات؟ شرح الخطأ المعياري للمتوسط وللنسبة، والفرق بينه وبين الانحراف المعياري، وأثر حجم العيّنة."
permalink: /ar/probability/sampling-distributions/standard-error-and-estimators/
lang: ar
sidebar: false
learning_resource: true
translation_pair: sd-standard-error-and-estimators
---
<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 7</span> <span class="badge">توزيعات المعاينة</span> <span class="badge">أساسيات الاستدلال</span>
    </div>

    <h1>الخطأ المعياري والمقدِّرات</h1>

    <p><a href="/probability/sampling-distributions/standard-error-and-estimators/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      يبدأ الاستدلال الإحصائي بالتقدير.
    </p>

    <p class="lead">
      يأتي كل تقدير من عيّنة، ولذلك يحمل قدرًا من عدم اليقين. يقيس الخطأ المعياري هذا القدر ويساعدنا على معرفة مدى موثوقية التقدير.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/ar/probability/sampling-distributions/what-is-a-sampling-distribution/">
         → الدرس السابق
      </a>

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/z-statistic-and-ci/">
         التالي: إحصاءة z وفترات الثقة ←
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>ما المقدِّر؟</h2>

    <p>
      المقدِّر قاعدة أو صيغة تُستعمل لتقدير معلمة مجهولة للمجتمع من بيانات العيّنة.
    </p>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        المقدِّر إحصاءة صُمّمت لتقدير معلمة للمجتمع.
      </p>

    </div>

    <h2>المعلمة مقابل المقدِّر</h2>

    <div class="table-wrap">

      <table>
<caption>معلمات المجتمع ومقدِّراتها</caption>

        <thead>

          <tr>
            <th scope="col">مقدار المجتمع</th>
            <th scope="col">المقدِّر</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td><span dir="ltr">μ</span> (متوسط المجتمع)</td>
            <td><span dir="ltr">x̄</span> (متوسط العيّنة)</td>
          </tr>

          <tr>
            <td><span dir="ltr">p</span> (نسبة المجتمع)</td>
            <td><span dir="ltr">p̂</span> (نسبة العيّنة)</td>
          </tr>

          <tr>
            <td><span dir="ltr">σ²</span> (تباين المجتمع)</td>
            <td><span dir="ltr">s²</span> (تباين العيّنة)</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      المعالم ثابتة لكنها مجهولة.
    </p>

    <p>
      المقدِّرات عشوائية لأن العيّنات تتغير.
    </p>

    <h2>لماذا تتغير التقديرات؟</h2>

    <p>
      تعطي العيّنات المختلفة تقديرات مختلفة.
    </p>

    <div class="example-box">

      <p>
        العيّنة 1 ← المتوسط = 48
      </p>

      <p>
        العيّنة 2 ← المتوسط = 52
      </p>

      <p>
        العيّنة 3 ← المتوسط = 50
      </p>

    </div>

    <p>
      ليس أي من هذه التقديرات خاطئًا بالضرورة.
    </p>

    <p>
      هي تختلف بسبب تغير المعاينة.
    </p>

    <h2>توزيع المعاينة للمقدِّر</h2>

    <p>
      لكل مقدِّر توزيع معاينة.
    </p>

    <p>
      فمثلًا متوسط العيّنة:
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i
\]
    </div>

    <p>
      له توزيع عبر العيّنات المتكررة.
    </p>

    <p>
      يصف هذا التوزيع كيف تتغير التقديرات من عيّنة إلى أخرى.
    </p>

    <h2>المقدِّرات الجيدة</h2>

    <p>
      يريد الإحصائيون عادةً مقدِّرات تكون:
    </p>

    <ul class="bullets">

      <li>دقيقة</li>

      <li>غير متحيزة</li>

      <li>متسقة</li>

      <li>مستقرة</li>

    </ul>

    <p>
      يرتبط الاستقرار ارتباطًا وثيقًا بالخطأ المعياري.
    </p>

    <h2>ما الخطأ المعياري؟</h2>

    <p>
      يقيس الخطأ المعياري تغير المقدِّر عبر العيّنات المتكررة.
    </p>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        الخطأ المعياري هو الانحراف المعياري لتوزيع المعاينة.
      </p>

    </div>

    <h2>لماذا يهمّ الخطأ المعياري؟</h2>

    <p>
      قد يكون لمقدِّرين المركز نفسه ومستويان مختلفان من التشتت.
    </p>

    <div class="example-box">

      <p>
        خطأ معياري صغير ← تقديرات محكمة
      </p>

      <p>
        خطأ معياري كبير ← تقديرات أقل إحكامًا
      </p>

    </div>

    <p>
      الإحكام من أهم مفاهيم الاستدلال.
    </p>

    <h2>الخطأ المعياري للمتوسط</h2>

    <p>
      للمشاهدات المستقلة المتماثلة التوزيع ذات تباين المجتمع المنتهي <span dir="ltr">σ²</span> (وحجم عيّنة <span dir="ltr" style="white-space:nowrap">n ≥ 1</span>):
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{SE}(\bar X)=\sqrt{\operatorname{Var}(\bar X)}=\frac{\sigma}{\sqrt n}
\]
    </div>

    <p>
      حيث:
    </p>

    <ul class="bullets">

      <li><span dir="ltr">σ</span> = الانحراف المعياري للمجتمع</li>

      <li><span dir="ltr">n</span> = حجم العيّنة</li>

    </ul>

    <p>
      إذا كان <span dir="ltr">σ</span> مجهولًا فإن التقدير التعويضي المعتاد للخطأ المعياري للمتوسط هو <span dir="ltr">s/√n</span>، حيث <span dir="ltr">s</span> هو الانحراف المعياري للعيّنة. ويختلف هذا الخطأ المعياري المقدَّر عن الخطأ المعياري النظري الذي يستعمل <span dir="ltr">σ</span>.
    </p>

    <h2>فهم الصيغة</h2>

    <p>
      تكشف الصيغة حقيقة مهمة:
    </p>

    <p>
      إذا بقي توزيع المجتمع نفسه وكانت المعاينة مستقلة، فإن زيادة حجم العيّنة تخفض عدم يقين المعاينة للمتوسط.
    </p>

    <p>
      لأن:
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{SE}(\bar X)\propto\frac{1}{\sqrt n}
\]
    </div>

    <p>
      تعطي العيّنات الأكبر تقديرات أكثر إحكامًا.
    </p>

    <h2>مثال: متوسطات العيّنات</h2>

    <p>
      لنفترض أن:
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr">σ = 20</span>
      </p>

      <p>
        <span dir="ltr" style="white-space:nowrap">n = 100</span>
      </p>

    </div>

    <p>
      عندئذٍ:
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{SE}(\bar X)=\frac{20}{\sqrt{100}}=2
\]
    </div>

    <p>
      تتقلب متوسطات العيّنات عادةً بنحو 2 وحدة حول متوسط المجتمع.
    </p>

    <h2>الخطأ المعياري مقابل الانحراف المعياري</h2>

    <p>
      كثيرًا ما يُخلط بين هذين المفهومين.
    </p>

    <div class="table-wrap">

      <table>
<caption>مقارنة الانحراف المعياري والخطأ المعياري</caption>

        <thead>

          <tr>
            <th scope="col">الانحراف المعياري</th>
            <th scope="col">الخطأ المعياري</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>تشتت البيانات</td>
            <td>تشتت التقديرات</td>
          </tr>

          <tr>
            <td>يصف المشاهدات</td>
            <td>يصف إحصاءة</td>
          </tr>

          <tr>
            <td>خاصية للمجتمع</td>
            <td>خاصية للمعاينة</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>تفسير بصري</h2>

    <p>
      تخيّل أنك تسحب عيّنات مرارًا وتحسب متوسطاتها.
    </p>

    <p>
      يقيس الخطأ المعياري انتشار هذه المتوسطات.
    </p>

    <div class="example-box">

      <p>
        انتشار صغير ← خطأ معياري صغير
      </p>

      <p>
        انتشار كبير ← خطأ معياري كبير
      </p>

    </div>

    <h2>الخطأ المعياري لنسبة العيّنة</h2>

    <p>
      لنسبة العيّنة:
    </p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{SE}(\widehat p)=\sqrt{\frac{p(1-p)}{n}},\qquad
\widehat{\operatorname{SE}}(\widehat p)=\sqrt{\frac{\widehat p(1-\widehat p)}{n}}
\]
    </div>

    <p>
      في <span dir="ltr">n</span> من محاولات برنولي المستقلة المتماثلة التوزيع، <span dir="ltr">p</span> هو احتمال النجاح الحقيقي في المجتمع و<span dir="ltr">p̂</span> هو نسبة العيّنة. الصيغة الأولى هي الخطأ المعياري النظري، والثانية تقديره التعويضي باستعمال <span dir="ltr">p̂</span> عندما يكون <span dir="ltr">p</span> مجهولًا. ولا تنطبق هاتان الصيغتان كما هما على السحوبات غير المستقلة أو على المعاينة من دون إرجاع من مجتمع منتهٍ صغير.
    </p>

    <h2>لماذا لحجم العيّنة أثر كبير؟</h2>

    <p>
      لننظر في زيادة حجم العيّنة:
    </p>

    <div class="table-wrap">

      <table>
<caption>حجم العيّنة ومقدار الخطأ المعياري</caption>

        <thead>

          <tr>
            <th scope="col">حجم العيّنة</th>
            <th scope="col">الأثر في الخطأ المعياري</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>25</td>
            <td>كبير نسبيًا</td>
          </tr>

          <tr>
            <td>100</td>
            <td>نصف السابق</td>
          </tr>

          <tr>
            <td>400</td>
            <td>نصف السابق أيضًا</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      تخفض العيّنات الأكبر عدم اليقين، لكن التحسن يتبع علاقة الجذر التربيعي.
    </p>

    <h2>المقدِّرات والإحكام</h2>

    <p>
      لا يكفي أن يكون المقدِّر المفيد متمركزًا في المكان الصحيح.
    </p>

    <p>
      بل ينبغي أن يكون خطؤه المعياري صغيرًا بدرجة معقولة.
    </p>

    <p>
      يتطلب التقدير الدقيق الصواب والإحكام معًا.
    </p>

    <h2>الصلة بفترات الثقة</h2>

    <p>
      يحدد الخطأ المعياري مقدار اتساع فترة الثقة.
    </p>

    <div class="example-box">

      <p>
        خطأ معياري أصغر ← فترة أضيق
      </p>

      <p>
        خطأ معياري أكبر ← فترة أوسع
      </p>

    </div>

    <p>
      تستعمل كثير من فترات الثقة الشائعة المبنية على التوزيع الطبيعي وتوزيع <span dir="ltr">t</span> قيمة حرجة مضروبة في خطأ معياري مقدَّر، لكن ليست كل فترات الثقة على هذه الصورة المتماثلة.
    </p>

    <h2>الصلة باختبار الفرضيات</h2>

    <p>
      تقارن اختبارات الفرضيات النتائج المشاهدة بالتغير المتوقع.
    </p>

    <p>
      يقدّم الخطأ المعياري المقياس لهذه المقارنات.
    </p>

    <p>
      للأخطاء المعيارية دور مركزي في اختبارات <span dir="ltr">z</span> و<span dir="ltr">t</span> الشائعة، لكن الاختبارات الدقيقة والاختبارات المبنية على العشوأة لا يلزم التعبير عنها بخطأ معياري.
    </p>

    <h2>الصورة الكاملة</h2>

    <p>
      تساعدنا المقدِّرات على معرفة المعالم المجهولة.
    </p>

    <p>
      وتقيس الأخطاء المعيارية مقدار تقلب هذه التقديرات.
    </p>

    <p>
      ويشكّلان معًا أساس الاستدلال الإحصائي الحديث.
    </p>

    <h2>نظرة إلى الأمام</h2>

    <p>
      متى عرفنا التقدير وخطأه المعياري استطعنا تحويل النتيجة إلى مقياس معياري وبناء فترات الثقة.
    </p>

    <p>
      يقدّم الدرس التالي إحصاءات <span dir="ltr">z</span>، ويبيّن كيف تُبنى فترات الثقة من توزيعات المعاينة.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>المقدِّر إحصاءة تُستعمل لتقدير معلمة للمجتمع</li>

        <li>تتغير المقدِّرات لأن العيّنات تتغير</li>

        <li>لكل مقدِّر توزيع معاينة</li>

        <li>الخطأ المعياري هو الانحراف المعياري لتوزيع المعاينة</li>

        <li>الأخطاء المعيارية الأصغر تعني تقديرات أكثر إحكامًا</li>

        <li>الخطأ المعياري للمتوسط يساوي <span dir="ltr">σ/√n</span></li>

        <li>يتناقص الخطأ المعياري كلما زاد حجم العيّنة</li>

        <li>تعتمد فترات الثقة واختبارات الفرضيات على الأخطاء المعيارية</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/what-is-a-sampling-distribution/">
         → السابق: ما توزيع المعاينة؟
      </a>

      <a class="btn"
         href="/ar/probability/sampling-distributions/z-statistic-and-ci/">
         التالي: إحصاءة z وفترات الثقة ←
      </a>

    </div>

  </div>

</section>