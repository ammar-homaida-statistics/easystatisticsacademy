---
layout: default
title: "إحصاءة z وفترات الثقة"
description: "كيف تحوّل إحصاءة z التقدير إلى وحدات الخطأ المعياري، وكيف تُبنى فترة الثقة 95% وتُفسَّر تفسيرًا صحيحًا، مع أمثلة محسوبة."
permalink: /ar/probability/sampling-distributions/z-statistic-and-ci/
lang: ar
sidebar: false
learning_resource: true
translation_pair: sd-z-statistic-and-ci
---
<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 7</span> <span class="badge">توزيعات المعاينة</span> <span class="badge">الاستدلال</span>
    </div>

    <h1>إحصاءة z وفترات الثقة</h1>

    <p><a href="/probability/sampling-distributions/z-statistic-and-ci/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      تتغير المقدِّرات من عيّنة إلى أخرى، لكن الأخطاء المعيارية تخبرنا بمقدار التغير المتوقع.
    </p>

    <p class="lead">
      تستعمل إحصاءات <span dir="ltr">z</span> وفترات الثقة هذه المعلومة لقياس عدم اليقين واستخلاص النتائج عن معالم المجتمع المجهولة.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/ar/probability/sampling-distributions/standard-error-and-estimators/">
         → الدرس السابق
      </a>

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/t-distribution-and-t-test/">
         التالي: توزيع t واختبار t ←
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>لماذا يهمّ التوحيد المعياري؟</h2>

    <p>
      تستعمل المتغيرات المختلفة وحدات مختلفة.
    </p>

    <div class="example-box">

      <p>
        الدولارات
      </p>

      <p>
        الكيلوغرامات
      </p>

      <p>
        درجات الاختبارات
      </p>

      <p>
        النسب المئوية
      </p>

    </div>

    <p>
      للحكم على بُعد نتيجة عن قيمة مرجعية يعبّر الإحصائيون عن هذا البعد بوحدات معيارية.
    </p>

    <p>
      تسمى هذه العملية التوحيد المعياري.
    </p>

    <h2>إحصاءة z</h2>

    <p>
      تقيس إحصاءة <span dir="ltr">z</span> مدى بُعد التقدير عن قيمة مستهدفة بوحدات الخطأ المعياري.
    </p>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        تخبرنا إحصاءة <span dir="ltr">z</span> بعدد الأخطاء المعيارية التي يقع بها التقدير فوق قيمة مرجعية أو تحتها.
      </p>

    </div>

    <p>
      وهي تقيس الدليل ضد القيمة المرجعية، لا حجم الفرق. فعند الفرق نفسه تتضاعف قيمة z عندما تصبح العيّنة أربعة أمثالها. ولذلك لا تبيّن قيم z من دراسات مختلفة الأحجام أي الأثرين أكبر.
    </p>

    <h2>الصيغة</h2>

    <p>
      الصيغة العامة لإحصاءة <span dir="ltr">z</span>، حيث <span dir="ltr">θ̂</span> هو التقدير و<span dir="ltr">θ₀</span> هي القيمة المرجعية:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    Z=\frac{\hat\theta-\theta_0}{\operatorname{SE}(\hat\theta)}
    \]
    </div>


    <p>
      يقيس البسط المسافة عن القيمة المستهدفة.
    </p>

    <p>
      يقيس المقام هذه المسافة نسبةً إلى تغير المعاينة المتوقع.
    </p>

    <h2>تفسير قيم z</h2>

    <div class="table-wrap">

      <table>
<caption>معنى بعض قيم z</caption>

        <thead>

          <tr>
            <th scope="col">قيمة <span dir="ltr">z</span></th>
            <th scope="col">التفسير</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>0</td>
            <td>عند القيمة المرجعية تمامًا</td>
          </tr>

          <tr>
            <td>1</td>
            <td>أعلى بخطأ معياري واحد</td>
          </tr>

          <tr>
            <td><span dir="ltr">−1</span></td>
            <td>أدنى بخطأ معياري واحد</td>
          </tr>

          <tr>
            <td>2</td>
            <td>أعلى بخطأين معياريين</td>
          </tr>

          <tr>
            <td><span dir="ltr">−2</span></td>
            <td>أدنى بخطأين معياريين</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>مثال: متوسط العيّنة</h2>

    <p>
      لنفترض أن:
    </p>

    <div class="example-box">

      <p>
        متوسط العيّنة = 105
      </p>

      <p>
        القيمة المرجعية = 100
      </p>

      <p>
        الخطأ المعياري = 2
      </p>

    </div>

    <p>
      عندئذٍ:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    Z=\frac{105-100}{2}=2.5
    \]
    </div>


    <p>
      يقع التقدير فوق القيمة المرجعية بمقدار 2.5 خطأ معياري.
    </p>

    <h2>التوزيع الطبيعي المعياري</h2>

    <p>
      في حالات كثيرة تتبع إحصاءات <span dir="ltr">z</span> التوزيع الطبيعي المعياري:
    </p>

    <div class="example-box">

      <p>
        المتوسط = 0
      </p>

      <p>
        الانحراف المعياري = 1
      </p>

    </div>

    <p>
      يتيح ذلك حساب الاحتمالات من جداول التوزيع الطبيعي المعياري أو بالبرامج.
    </p>

    <h2>قاعدة 95%</h2>

    <p>
      للتوزيع الطبيعي المعياري:
    </p>

    <div class="example-box">

      <p>
        يقع نحو 95% من القيم ضمن <span dir="ltr">±1.96</span> انحراف معياري من المتوسط.
      </p>

    </div>

    <p>
      هذه الحقيقة أساس أكثر فترات الثقة شيوعًا.
    </p>

    <h2>ما فترة الثقة؟</h2>

    <p>
      تقدّم فترة الثقة مدى من القيم المعقولة لمعلمة مجهولة للمجتمع.
    </p>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        تجمع فترة الثقة بين التقدير وهامش الخطأ للتعبير عن عدم اليقين.
      </p>

    </div>

    <h2>البنية العامة</h2>

    <p>
      تأخذ فترات الثقة الصورة الآتية، حيث <span dir="ltr">c</span> هي القيمة الحرجة:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \hat\theta\pmc\,\operatorname{SE}(\hat\theta)
    \]
    </div>


    <p>
      يعتمد هامش الخطأ على الخطأ المعياري ومستوى الثقة.
    </p>

    <h2>صيغة فترة الثقة 95%</h2>

    <p>
      في كثير من حالات العيّنات الكبيرة:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \hat\theta\pm1.96\,\operatorname{SE}(\hat\theta)
    \]
    </div>


    <p>
      يعطي ذلك فترة ثقة تقريبية بمستوى 95%.
    </p>

    <h2>مثال على فترة الثقة</h2>

    <p>
      لنفترض أن:
    </p>

    <div class="example-box">

      <p>
        متوسط العيّنة = 50
      </p>

      <p>
        الخطأ المعياري = 3
      </p>

    </div>

    <p>
      هامش الخطأ هو:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \operatorname{ME}=1.96\,\operatorname{SE}
    \]
    </div>


    <p>
      إذن:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \hat\theta\pm\operatorname{ME}
    \]
    </div>


    <p>
      فنحصل على:
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr">[44.12, 55.88]</span>
      </p>

    </div>

    <h2>تفسير فترة الثقة</h2>

    <p>
      من التفسيرات الشائعة:
    </p>

    <div class="example-box">

      <p>
        نحن واثقون بنسبة 95% بأن معلمة المجتمع تقع داخل الفترة.
      </p>

    </div>

    <p>
      تعكس الفترة عدم اليقين الناتج عن تغير المعاينة.
    </p>

    <h2>ما الذي لا تعنيه الثقة؟</h2>

    <p>
      كثيرًا ما يُساء فهم فترات الثقة.
    </p>

    <p>
      لا تعني فترة الثقة 95% ما يلي:
    </p>

    <div class="example-box">

      <p>
        يوجد احتمال 95% أن تكون المعلمة داخل هذه الفترة بعينها.
      </p>

    </div>

    <p>
      المعلمة ثابتة.
    </p>

    <p>
      أما الفترة فعشوائية لأنها تعتمد على العيّنة.
    </p>

    <h2>مستوى الثقة والاتساع</h2>

    <p>
      تتطلب الثقة الأعلى فترات أوسع.
    </p>

    <div class="table-wrap">

      <table>
<caption>المضاعفات لمستويات الثقة الشائعة</caption>

        <thead>

          <tr>
            <th scope="col">مستوى الثقة</th>
            <th scope="col">المضاعِف التقريبي</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>90%</td>
            <td>1.645</td>
          </tr>

          <tr>
            <td>95%</td>
            <td>1.96</td>
          </tr>

          <tr>
            <td>99%</td>
            <td>2.576</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      تعني الثقة الأكبر قبول مدى أوسع من القيم المعقولة.
    </p>

    <h2>دور حجم العيّنة</h2>

    <p>
      بما أن:
    </p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n}
    \]
    </div>


    <p>
      فإن العيّنات الأكبر تخفض الخطأ المعياري.
    </p>

    <p>
      تعطي الأخطاء المعيارية الأصغر فترات ثقة أضيق.
    </p>

    <p>
      ولذلك تعطي العيّنات الأكبر تقديرات أكثر إحكامًا.
    </p>

    <h2>لماذا تهمّ إحصاءات z؟</h2>

    <p>
      تقدّم إحصاءات <span dir="ltr">z</span> لغة مشتركة لقياس الدليل وعدم اليقين.
    </p>

    <p>
      وهي تظهر في:
    </p>

    <ul class="bullets">

      <li>فترات الثقة</li>

      <li>اختبار الفرضيات</li>

      <li>تحليل الانحدار</li>

      <li>تقييم نماذج تعلم الآلة</li>

    </ul>

    <h2>الصورة الكاملة</h2>

    <p>
      تقدّم المقدِّرات ملخصات عددية.
    </p>

    <p>
      وتقيس الأخطاء المعيارية عدم اليقين.
    </p>

    <p>
      وتحوّل إحصاءات <span dir="ltr">z</span> النتائج إلى مقياس معياري.
    </p>

    <p>
      وتجمع فترات الثقة بين الثلاثة لتبيّن ما توحي به البيانات عن معالم المجتمع المجهولة.
    </p>

    <h2>نظرة إلى الأمام</h2>

    <p>
      تعمل إحصاءة <span dir="ltr">z</span> جيدًا عندما يكون تشتت المجتمع معلومًا أو تكون العيّنات كبيرة.
    </p>

    <p>
      في التطبيق يكون تشتت المجتمع مجهولًا في الغالب.
    </p>

    <p>
      يقدّم الدرس التالي توزيع <span dir="ltr">t</span> واختبارات <span dir="ltr">t</span> التي تعالج هذه الحالة الشائعة.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>تقيس إحصاءات <span dir="ltr">z</span> المسافة بوحدات الخطأ المعياري</li>

        <li>التوزيع الطبيعي المعياري أساس كثير من طرائق الاستدلال</li>

        <li>تقدّم فترات الثقة مدى من القيم المعقولة للمعلمة</li>

        <li>تستعمل فترة الثقة 95% غالبًا المضاعِف 1.96</li>

        <li>تجمع فترات الثقة بين التقديرات وهوامش الخطأ</li>

        <li>تعطي العيّنات الأكبر فترات ثقة أضيق</li>

        <li>إحصاءات <span dir="ltr">z</span> وفترات الثقة أدوات أساسية في الاستدلال</li>

        <li>وهي تعتمد مباشرة على توزيعات المعاينة والأخطاء المعيارية</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/standard-error-and-estimators/">
         → السابق: الخطأ المعياري والمقدِّرات
      </a>

      <a class="btn"
         href="/ar/probability/sampling-distributions/t-distribution-and-t-test/">
         التالي: توزيع t واختبار t ←
      </a>

    </div>

  </div>

</section>