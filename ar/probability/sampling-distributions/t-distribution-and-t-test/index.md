---
layout: default
title: "توزيع t واختبار t"
description: "لماذا نحتاج إلى توزيع t عندما يكون الانحراف المعياري للمجتمع مجهولًا؟ درجات الحرية وفترات الثقة واختبار t، مع مستكشف تفاعلي."
permalink: /ar/probability/sampling-distributions/t-distribution-and-t-test/
lang: ar
sidebar: false
learning_resource: true
translation_pair: sd-t-distribution
---
<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 7</span> <span class="badge">توزيعات المعاينة</span> <span class="badge">الاستدلال</span>
    </div>

    <h1>توزيع t واختبار t</h1>
{% include lab-noscript.html %}

    <p><a href="/probability/sampling-distributions/t-distribution-and-t-test/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      يعمل توزيع <span dir="ltr">z</span> جيدًا عندما يكون تشتت المجتمع معلومًا.
    </p>

    <p class="lead">
      في التطبيق نادرًا ما تكون الانحرافات المعيارية للمجتمع معلومة. يقدّم توزيع <span dir="ltr">t</span> الحل، وهو أساس أحد أهم الإجراءات الإحصائية: اختبار <span dir="ltr">t</span>.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/ar/probability/sampling-distributions/z-statistic-and-ci/">
         → الدرس السابق
      </a>

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/chi-square-and-variance/">
         التالي: توزيع كاي تربيع والتباين ←
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>مشكلة طرائق z</h2>

    <p>
      استعملت فترات الثقة وإحصاءات <span dir="ltr">z</span> السابقة الصيغة:
    </p>

    
    <div class="esa-t-equation" role="region" tabindex="0" aria-label="الصيغة 1 في درس توزيع t">
<div class="esa-math-ltr" dir="ltr">
\[
    Z=\frac{\bar X-\mu_0}{\sigma/\sqrt n}
    \]
    </div>
</div>


    <p>
      حيث:
    </p>

    <ul class="bullets">

      <li><span dir="ltr">σ</span> = الانحراف المعياري للمجتمع</li>

    </ul>

    <p>
      تكمن الصعوبة في أن <span dir="ltr">σ</span> مجهول في العادة.
    </p>

    <p>
      لا تملك معظم الدراسات الفعلية إلا بيانات العيّنة.
    </p>

    <h2>الحل</h2>

    <p>
      بدلًا من استعمال الانحراف المعياري للمجتمع نقدّره بالانحراف المعياري للعيّنة:
    </p>

    
    <div class="esa-t-equation" role="region" tabindex="0" aria-label="الصيغة 2 في درس توزيع t">
<div class="esa-math-ltr" dir="ltr">
\[
    s
    \]
    </div>
</div>


    <p>
      يضيف هذا الاستبدال قدرًا آخر من عدم اليقين.
    </p>

    <p>
      ويأخذ توزيع <span dir="ltr">t</span> هذا القدر في الحسبان.
    </p>

    <h2>ما توزيع t؟</h2>

    <p>
      توزيع <span dir="ltr">t</span> توزيع احتمالي يُستعمل عندما يكون تشتت المجتمع مجهولًا ويجب تقديره من العيّنة.
    </p>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        توزيع <span dir="ltr">t</span> عائلة من التوزيعات تشبه التوزيع الطبيعي، لكن ذيولها أثقل.
      </p>

    </div>

    <h2>لماذا الذيول أثقل؟</h2>

    <p>
      لأن <span dir="ltr">σ</span> مقدَّر وليس معلومًا، تكون التقديرات أقل يقينًا.
    </p>

    <p>
      يعكس توزيع <span dir="ltr">t</span> هذا القدر الإضافي من عدم اليقين بوضع احتمال أكبر في الذيلين.
    </p>

    <div class="example-box">

      <p>
        تصبح القيم الأكثر تطرفًا أكثر احتمالًا بقليل.
      </p>

    </div>

    <h2>مقارنة التوزيع الطبيعي بتوزيع t</h2>

    <div class="table-wrap">

      <table>
<caption>مقارنة التوزيع الطبيعي وتوزيع t</caption>

        <thead>

          <tr>
            <th scope="col">الخاصية</th>
            <th scope="col">التوزيع الطبيعي</th>
            <th scope="col">توزيع <span dir="ltr">t</span></th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>المركز</td>
            <td>0</td>
            <td>0</td>
          </tr>

          <tr>
            <td>التماثل</td>
            <td>متماثل</td>
            <td>متماثل</td>
          </tr>

          <tr>
            <td>الذيول</td>
            <td>أخف</td>
            <td>أثقل</td>
          </tr>

          <tr>
            <td>يعتمد على حجم العيّنة</td>
            <td>لا</td>
            <td>نعم</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>درجات الحرية</h2>

    <p>
      يتحدد كل توزيع <span dir="ltr">t</span> بدرجات حريته.
    </p>

    <p>
      لمتوسط عيّنة واحدة:
    </p>

    
    <div class="esa-t-equation" role="region" tabindex="0" aria-label="الصيغة 3 في درس توزيع t">
<div class="esa-math-ltr" dir="ltr">
\[
    \nu=n-1
    \]
    </div>
</div>


    <p>
      حيث:
    </p>

    <ul class="bullets">

      <li><span dir="ltr">n</span> = حجم العيّنة</li>

    </ul>

    <h2>أثر درجات الحرية</h2>

    <p>
      تعطي درجات الحرية القليلة ذيولًا أثقل.
    </p>

    <p>
      وتجعل درجات الحرية الكثيرة توزيع <span dir="ltr">t</span> شبيهًا بالتوزيع الطبيعي.
    </p>

    <div class="concept-box">

      <strong>فكرة أساسية:</strong>

      <p>
        كلما زاد حجم العيّنة اقترب توزيع <span dir="ltr">t</span> من التوزيع الطبيعي المعياري.
      </p>

    </div>


    <style>
      .esa-t-equation{max-width:100%;min-width:0;overflow-x:auto}
      .esa-t-equation mjx-container[display="true"]{width:max-content;min-width:100%;text-align:left;direction:ltr}
      .esa-t-equation:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
    </style>
    <!-- Batch #64: reference Student t-vs-normal explorer -->
    <section class="concept-box" id="esa-t-normal-explorer" data-locale="ar" aria-labelledby="esa-t-normal-heading">
      <h2 id="esa-t-normal-heading">المستكشف التفاعلي: توزيع t مقابل التوزيع الطبيعي</h2>
      <p>قارن توزيع <strong>ستيودنت <span dir="ltr">t</span></strong> المرجعي بالتوزيع <strong>الطبيعي المعياري</strong>. لمتوسط عيّنة واحدة يعطي حجم العيّنة <em><span dir="ltr">n</span></em> درجات الحرية <em><span dir="ltr" style="white-space:nowrap">ν = n − 1</span></em>. لاحظ كيف تتغير القيم الحرجة وهامش خطأ توضيحي عندما يتغير <span dir="ltr">n</span> ومستوى الثقة.</p>
      <div class="esa-t-normal-fields">
        <div><label for="esa-t-normal-n">حجم العيّنة <span dir="ltr">n</span>: <output id="esa-t-normal-n-value" for="esa-t-normal-n" dir="ltr">10</output></label>
          <input id="esa-t-normal-n" type="range" min="2" max="121" step="1" value="10">
          <p class="muted-mini">درجات الحرية <span dir="ltr" style="white-space:nowrap">ν = n − 1</span>: <output id="esa-t-normal-df" dir="ltr">9</output></p></div>
        <div><label for="esa-t-normal-confidence">مستوى الثقة (ذو طرفين)</label>
          <select id="esa-t-normal-confidence"><option value="90">90%</option><option value="95" selected>95%</option><option value="99">99%</option></select>
          <p class="muted-mini">مساحة كل من الذيلين الأعلى والأدنى <span dir="ltr">α/2</span>: <output id="esa-t-normal-tail" dir="ltr">2.5%</output></p></div>
      </div>
      <div class="esa-t-normal-figure">
        <svg dir="ltr" id="esa-t-normal-plot" role="img" viewBox="0 0 660 278" aria-label="منحنيا توزيع ستيودنت t والتوزيع الطبيعي عند n = 10"></svg>
      </div>
      <p class="muted-mini"><span class="esa-t-key">━</span> الأزرق: توزيع ستيودنت <span dir="ltr">t</span> <span class="esa-n-key">┄</span> الأخضر المتقطع: التوزيع الطبيعي المعياري. تشير الخطوط الرأسية إلى القيم الحرجة ذات الطرفين عندما تقع داخل مدى <span dir="ltr">x</span> المعروض <span dir="ltr" style="white-space:nowrap">(−6, 6)</span>.</p>
      <div class="esa-t-normal-results" role="status" aria-live="polite" aria-atomic="true">
        <p>قيمة <span dir="ltr">t</span> الحرجة الموجبة ذات الطرفين: <strong><output id="esa-t-normal-tcrit" dir="ltr">—</output></strong></p>
        <p>قيمة <span dir="ltr">z</span> الحرجة الموجبة ذات الطرفين: <strong><output id="esa-t-normal-zcrit" dir="ltr">1.9600</output></strong></p>
        <p>هامش الخطأ التوضيحي لتوزيع <span dir="ltr">t</span>، أي <span dir="ltr" style="white-space:nowrap">t* × 1/√n</span>: <strong><output id="esa-t-normal-tmargin" dir="ltr">—</output></strong></p>
        <p>هامش الخطأ التوضيحي لتوزيع <span dir="ltr">z</span>، أي <span dir="ltr" style="white-space:nowrap">z* × 1/√n</span>: <strong><output id="esa-t-normal-zmargin" dir="ltr">—</output></strong></p>
        <p>نسبة القيمة الحرجة <span dir="ltr">t/z</span>: <strong><output id="esa-t-normal-ratio" dir="ltr">—</output></strong></p>
      </div>
      <p class="muted-mini" id="esa-t-normal-note"></p>
      <button type="button" class="btn btn-outline" id="esa-t-normal-reset">إعادة ضبط المثال</button>
      <p class="muted-mini"><strong>التفسير:</strong> تستعمل مقارنات القيم الحرجة مستوى الثقة نفسه ذا الطرفين. تستعمل فترة الثقة بتوزيع ستيودنت <span dir="ltr">t</span> المقدار <em><span dir="ltr">s</span></em> تقديرًا للانحراف المعياري المجهول <span dir="ltr">σ</span> للمجتمع، أما مقارنة <span dir="ltr">z</span> فتفترض أن <span dir="ltr">σ</span> معلوم. ووضع القيمة العددية للانحرافين مساوية لـ 1 للتوضيح فقط، ولا يجعل افتراضات الطريقتين قابلة للتبادل. وعندما تكون البيانات طبيعية تمامًا ومستقلة ومتماثلة التوزيع، تتبع إحصاءة <span dir="ltr">t</span> لعيّنة واحدة توزيع <span dir="ltr">t</span> بدرجات حرية <span dir="ltr">n−1</span> تحت الفرضية الصفرية.</p>
    </section>
    <style>
      #esa-t-normal-explorer{min-width:0;max-width:100%;overflow-wrap:anywhere}
      #esa-t-normal-explorer .esa-t-normal-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:14px 0}
      #esa-t-normal-explorer .esa-t-normal-fields>div{min-width:0}
      #esa-t-normal-explorer label{display:block;font-weight:650;margin-bottom:8px}
      #esa-t-normal-explorer input[type="range"],#esa-t-normal-explorer select{
        display:block;box-sizing:border-box;width:100%;min-width:0;max-width:100%;margin:0;font:inherit}
      #esa-t-normal-explorer select{background:var(--surface);color:var(--text);padding:10px;border:1px solid var(--border-strong);border-radius:8px}
      #esa-t-normal-explorer :is(input,select,button):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
      #esa-t-normal-explorer svg{display:block;max-width:100%;width:100%;height:auto;margin:8px auto}
      #esa-t-normal-explorer .esa-t-normal-results p{margin:7px 0}
      #esa-t-normal-explorer output{font-variant-numeric:tabular-nums}
      #esa-t-normal-explorer .esa-t-key{color:#245fd4;font-weight:800}
      #esa-t-normal-explorer .esa-n-key{color:#0f766e;font-weight:800}
      @media(max-width:600px){#esa-t-normal-explorer .esa-t-normal-fields{grid-template-columns:minmax(0,1fr)}}
    </style>
    <script src="{{ '/js/student-t-normal-explorer.js' | relative_url }}" defer></script>

    <h2>إحصاءة t</h2>

    <p>
      تُحسب إحصاءة <span dir="ltr">t</span> بطريقة مشابهة لإحصاءة <span dir="ltr">z</span>.
    </p>

    <p>
      الفرق هو استعمال الانحراف المعياري للعيّنة.
    </p>

    
    <div class="esa-t-equation" role="region" tabindex="0" aria-label="الصيغة 4 في درس توزيع t">
<div class="esa-math-ltr" dir="ltr">
\[
    T=\frac{\bar X-\mu_0}{S/\sqrt n}\sim t_{n-1}
    \]
    </div>
</div>


    <p>
      تتبع هذه الإحصاءة توزيع <span dir="ltr">t</span> بدرجات حرية <span dir="ltr">n−1</span> تحت الفرضية الصفرية <span dir="ltr">H₀</span> إذا كانت المشاهدات مستقلة ومتماثلة التوزيع من مجتمع طبيعي.
    </p>

    <h2>تفسير إحصاءة t</h2>

    <p>
      تقيس إحصاءة <span dir="ltr">t</span> عدد الأخطاء المعيارية المقدَّرة التي تفصل متوسط العيّنة عن متوسط مفترض للمجتمع.
    </p>

    <div class="example-box">

      <p>
        <span dir="ltr" style="white-space:nowrap">t = 0</span> ← متوسط العيّنة يساوي المتوسط المفترض
      </p>

      <p>
        <span dir="ltr">t</span> موجبة كبيرة ← متوسط العيّنة فوقه بأخطاء معيارية مقدَّرة كثيرة
      </p>

      <p>
        <span dir="ltr">t</span> سالبة كبيرة ← متوسط العيّنة دونه بأخطاء معيارية مقدَّرة كثيرة
      </p>

    </div>

    <p>
      لا تعني قيمة t الكبيرة فرقًا كبيرًا، لأن الخطأ المعياري يتقلص كلما كبرت العيّنة. ففرق قدره 0.1 انحراف معياري يعطي <span dir="ltr" style="white-space:nowrap">t = 5</span> عندما <span dir="ltr" style="white-space:nowrap">n = 2,500</span>، وفرق قدره 0.5 انحراف معياري لا يعطي إلا <span dir="ltr" style="white-space:nowrap">t = 2</span> عندما <span dir="ltr" style="white-space:nowrap">n = 16</span>. اذكر الفرق وفترة ثقته مع قيمة t.
    </p>

    <h2>ما اختبار t؟</h2>

    <p>
      يقيّم اختبار <span dir="ltr">t</span> ما إذا كانت بيانات العيّنة المشاهدة تقدّم دليلًا ضد متوسط مفترض للمجتمع.
    </p>

    <div class="concept-box">

      <strong>الغرض:</strong>

      <p>
        تحديد ما إذا كان الفرق أكبر مما يُتوقع من تغير المعاينة وحده.
      </p>

    </div>

    <h2>مثال بسيط</h2>

    <p>
      لنفترض أن شركة مصنّعة تدّعي:
    </p>

    <div class="example-box">

      <p>
        متوسط عمر البطارية = 10 ساعات
      </p>

    </div>

    <p>
      تُختبر عيّنة من البطاريات.
    </p>

    <p>
      إذا اختلف متوسط العيّنة كثيرًا عن 10 ساعات، يمكن لاختبار <span dir="ltr">t</span> أن يحدد ما إذا كان الفرق ذا دلالة إحصائية.
    </p>

    <h2>منطق اختبار t</h2>

    <ol>

      <li>افترض متوسطًا للمجتمع.</li>

      <li>اجمع بيانات العيّنة.</li>

      <li>احسب إحصاءة <span dir="ltr">t</span>.</li>

      <li>قيّم مدى غرابة النتيجة لو كان الافتراض صحيحًا.</li>

    </ol>

    <h2>فترات الثقة باستعمال t</h2>

    <p>
      تستعمل فترات الثقة للمتوسطات توزيع <span dir="ltr">t</span> في الغالب.
    </p>

    <p>
      البنية العامة هي:
    </p>

    
    <div class="esa-t-equation" role="region" tabindex="0" aria-label="الصيغة 5 في درس توزيع t">
<div class="esa-math-ltr" dir="ltr">
\[
    \bar x\pm t_{n-1,\,1-\alpha/2}\frac{s}{\sqrt n}
    \]
    </div>
</div>


    <p>
      حيث:
    </p>

    <ul class="bullets">

      <li><span dir="ltr">t*</span> قيمة حرجة من توزيع <span dir="ltr">t</span></li>

      <li><span dir="ltr">s</span> هو الانحراف المعياري للعيّنة</li>

    </ul>

    <h2>لماذا تحتاج العيّنات الصغيرة إلى طرائق t؟</h2>

    <p>
      تحمل العيّنات الصغيرة قدرًا أكبر من عدم اليقين.
    </p>

    <p>
      تأخذ ذيول توزيع <span dir="ltr">t</span> الأثقل هذا القدر في الحسبان، وتعطي فترات ثقة أوسع.
    </p>

    <p>
      وتقدّم الفترات الأوسع تقييمًا أكثر واقعية للإحكام.
    </p>

    <h2>أنواع شائعة من اختبارات t</h2>

    <ul class="bullets">

      <li>اختبار <span dir="ltr">t</span> لعيّنة واحدة</li>

      <li>اختبار <span dir="ltr">t</span> لعيّنتين</li>

      <li>اختبار <span dir="ltr">t</span> للعيّنات المزدوجة</li>

    </ul>

    <p>
      تجيب هذه الاختبارات عن أسئلة بحثية مختلفة، لكنها تشترك في المبادئ نفسها.
    </p>

    <h2>افتراضات طرائق t</h2>

    <ul class="bullets">

      <li>معاينة عشوائية</li>

      <li>مشاهدات مستقلة</li>

      <li>مجتمع قريب من الطبيعي عندما تكون العيّنات صغيرة</li>

    </ul>

    <p>
      كثيرًا ما تخفف العيّنات الكبيرة الحساسية لافتراض الطبيعية.
    </p>

    <h2>متى تتشابه z وt؟</h2>

    <p>
      كلما كبر حجم العيّنة:
    </p>

    
    <div class="esa-t-equation" role="region" tabindex="0" aria-label="الصيغة 6 في درس توزيع t">
<div class="esa-math-ltr" dir="ltr">
\[
    t_{\nu}\ \xrightarrow{d}\ N(0,1)\quad(\nu\to\infty)
    \]
    </div>
</div>


    <p>
      يصغر الفرق بين طرائق <span dir="ltr">z</span> وطرائق <span dir="ltr">t</span> شيئًا فشيئًا.
    </p>

    <p>
      وفي العيّنات الكبيرة جدًا تكون النتائج متطابقة تقريبًا في الغالب.
    </p>

    <h2>لماذا يهمّ توزيع t؟</h2>

    <p>
      لا يُعرف الانحراف المعياري للمجتمع في معظم التحليلات الفعلية.
    </p>

    <p>
      يتيح توزيع <span dir="ltr">t</span> استدلالًا صحيحًا رغم عدم اليقين هذا.
    </p>

    <p>
      وهو من أكثر الأدوات استعمالًا في الإحصاء التطبيقي.
    </p>

    <h2>نظرة إلى الأمام</h2>

    <p>
      ليس توزيع <span dir="ltr">t</span> توزيع المعاينة المهم الوحيد.
    </p>

    <p>
      يظهر توزيع أساسي آخر عند دراسة التشتت نفسه.
    </p>

    <p>
      يقدّم الدرس التالي توزيع كاي تربيع، ويبيّن كيف يُستعمل في تقدير التباين والاستدلال عنه.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>يُستعمل توزيع <span dir="ltr">t</span> عندما يكون الانحراف المعياري للمجتمع مجهولًا</li>

        <li>يشبه التوزيع الطبيعي لكن ذيوله أثقل</li>

        <li>تحدد درجات الحرية شكله الدقيق</li>

        <li>يقترب توزيع <span dir="ltr">t</span> من التوزيع الطبيعي كلما زاد حجم العيّنة</li>

        <li>تستعمل إحصاءة <span dir="ltr">t</span> الانحراف المعياري للعيّنة</li>

        <li>تقيّم اختبارات <span dir="ltr">t</span> الادعاءات عن متوسطات المجتمعات</li>

        <li>تأخذ فترات الثقة المبنية على <span dir="ltr">t</span> عدم اليقين الإضافي في الحسبان</li>

        <li>توزيع <span dir="ltr">t</span> من أهم أدوات الاستدلال الإحصائي</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/ar/probability/sampling-distributions/z-statistic-and-ci/">
         → السابق: إحصاءة z وفترات الثقة
      </a>

      <a class="btn"
         href="/ar/probability/sampling-distributions/chi-square-and-variance/">
         التالي: توزيع كاي تربيع والتباين ←
      </a>

    </div>

  </div>

</section>