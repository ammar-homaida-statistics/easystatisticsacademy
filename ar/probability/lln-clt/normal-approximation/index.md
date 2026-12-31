---
layout: default
title: "التقريب الطبيعي"
description: "كيف نقرّب متوسطات العيّنات ونسبها والتوزيع ذا الحدين بالتوزيع الطبيعي، وكيف يعمل تصحيح الاستمرارية، ومتى يكون التقريب ضعيفًا."
permalink: /ar/probability/lln-clt/normal-approximation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: lln-normal-approximation
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 6</span> <span class="badge">الأعداد الكبيرة والحد المركزي</span> <span class="badge">التطبيقات</span>
    </div>

    <h1>التقريب الطبيعي</h1>

    <p><a href="/probability/lln-clt/normal-approximation/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تكمن قوة نظرية الحد المركزي في أنها تتيح تقريب توزيعات احتمالية معقدة بتوزيع طبيعي.</p>

    <p class="lead">تجعل هذه الفكرة كثيرًا من الحسابات أبسط بكثير، وتشكّل الجسر العملي بين نظرية الاحتمالات والاستدلال الإحصائي.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/lln-clt/central-limit-theorem/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/probability/lln-clt/inference-bridge/">التالي: لماذا ينجح الاستدلال؟ ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>ما التقريب الطبيعي؟</h2>

    <p>يعني التقريب الطبيعي استبدال توزيع معقد بتوزيع طبيعي يتصرف بطريقة مشابهة.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>عندما تكون أحجام العيّنات كبيرة بما يكفي، يمكن معاملة كثير من الإحصاءات على أنها طبيعية تقريبًا.</p>

    </div>

    <h2>لماذا نقرّب؟</h2>

    <p>حسابات الاحتمالات الدقيقة صعبة في أحيان كثيرة.</p>

    <div class="example-box">

      <p>التوزيعات الكبيرة ذات الحدين</p>

      <p>متوسطات عيّنات من مجتمعات مجهولة</p>

      <p>عمليات عدّ معقدة</p>

    </div>

    <p>يقدم التوزيع الطبيعي تقريبًا سهلًا يكون غالبًا دقيقًا إلى حد لافت.</p>

    <h2>دور نظرية الحد المركزي</h2>

    <p>تخبرنا نظرية الحد المركزي أن متوسطات العيّنات تميل نحو التوزيع الطبيعي.</p>

    <p>وعلى وجه التحديد:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \frac{\sqrt n(\bar X-\mu)}{\sigma}\ \overset{d}{\longrightarrow}\ N(0,1)\quad(\sigma^2<\infty,\ \sigma>0)
    \]
    </div>


    <p>عندما يكون حجم العيّنة كبيرًا بما يكفي.</p>

    <p>يتحسن التقريب عمومًا كلما زاد حجم العيّنة.</p>

    <h2>تقريب متوسطات العيّنات</h2>

    <p>لنفترض أن لمجتمع ما:</p>

    <div class="example-box">

      <p>المتوسط = <span dir="ltr" style="white-space:nowrap">μ</span></p>

      <p>الانحراف المعياري = <span dir="ltr" style="white-space:nowrap">σ</span></p>

    </div>

    <p>عندئذ إذا كان <span dir="ltr" style="white-space:nowrap">n</span> كبيرًا:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \bar X\ \dot\sim\ N\!\left(\mu,\frac{\sigma^2}{n}\right)
    \]
    </div>


    <p>تقريبًا.</p>

    <p>يتيح هذا حساب الاحتمالات باستعمال المنحنى الطبيعي.</p>

    <h2>الخطأ المعياري</h2>

    <p>الانحراف المعياري لتوزيع المعاينة هو:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n}
    \]
    </div>


    <p>ويُسمى الخطأ المعياري.</p>

    <p>يحدد الخطأ المعياري تشتت متوسطات العيّنات.</p>

    <h2>استعمال الدرجات المعيارية</h2>

    <p>عندما يتوفر تقريب طبيعي، يمكن حساب الاحتمالات باستعمال القيم المعيارية.</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    Z=\frac{\bar X-\mu}{\sigma/\sqrt n}
    \]
    </div>


    <p>يحوّل هذا متوسطات العيّنات إلى قيم طبيعية معيارية.</p>

    <h2>مثال: متوسط الأطوال</h2>

    <p>لنفترض أن لمجتمع ما:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">μ = 170 cm</span></p>

      <p><span dir="ltr" style="white-space:nowrap">σ = 12 cm</span></p>

      <p><span dir="ltr" style="white-space:nowrap">n = 100</span></p>

    </div>

    <p>عندئذ:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \bar X\ \dot\sim\ N\!\left(170,\frac{12^2}{100}\right),\quad \operatorname{SE}(\bar X)=\frac{12}{10}=1.2\ \mathrm{cm}
    \]
    </div>


    <p>توزيع متوسطات العيّنات أضيق بكثير من توزيع المجتمع الأصلي.</p>

    <h2>لماذا متوسطات العيّنات أقل تشتتًا؟</h2>

    <p>تتفاوت المشاهدات المفردة تفاوتًا كبيرًا.</p>

    <p>تخفف المتوسطات التقلبات العشوائية.</p>

    <p>كلما زاد حجم العيّنة، زاد تركّز توزيع المعاينة حول متوسط المجتمع.</p>

    <h2>التقريب الطبيعي للنسب</h2>

    <p>تنطبق نظرية الحد المركزي أيضًا على نسب العيّنات.</p>

    <p>إذا كان:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    p=P(X_i=1)
    \]
    </div>


    <p>هي النسبة الحقيقية في المجتمع، فإن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \hat p\ \dot\sim\ N\!\left(p,\frac{p(1-p)}{n}\right)
    \]
    </div>


    <p>لأحجام عيّنات كبيرة بما يكفي.</p>

    <h2>مثال: نتائج استطلاع</h2>

    <p>لنفترض:</p>

    <div class="example-box">

      <p>التأييد الحقيقي = 60%</p>

      <p>حجم العيّنة = 400</p>

    </div>

    <p>تتغير نسبة العيّنة من عيّنة إلى أخرى، لكن توزيعها طبيعي تقريبًا.</p>

    <p>تقوم استطلاعات الرأي على هذه الحقيقة.</p>

    <h2>التقريب الطبيعي للتوزيع ذي الحدين</h2>

    <p>يمكن كثيرًا تقريب التوزيعات الكبيرة ذات الحدين بتوزيع طبيعي.</p>

    <p>إذا كان:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    X\sim\operatorname{Binomial}(n,p)
    \]
    </div>


    <p>فإنه عندما يكون <span dir="ltr" style="white-space:nowrap">n</span> كبيرًا بما يكفي:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    X\ \dot\sim\ N\!\left(np,np(1-p)\right)
    \]
    </div>


    <p>يبسّط هذا التقريب حسابات الاحتمالات كثيرًا.</p>

    <h2>تصحيح الاستمرارية</h2>

    <p>التوزيعات ذات الحدين منفصلة، والتوزيعات الطبيعية متصلة. يعامل تصحيح الاستمرارية كل عدد صحيح <span dir="ltr" style="white-space:nowrap">k</span> على أنه الفترة من <span dir="ltr" style="white-space:nowrap">k − 0.5</span> إلى <span dir="ltr" style="white-space:nowrap">k + 0.5</span>. وتعتمد القيمة المستعملة على الحدث:</p>

    <div class="table-wrap">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>الأحداث والمساحة الطبيعية المقابلة</caption>
    <thead><tr><th scope="col">الحدث</th><th scope="col">المساحة تحت المنحنى الطبيعي</th></tr></thead>
    <tbody>
    <tr><td><span dir="ltr" style="white-space:nowrap">P(X ≤ 10)</span></td><td>أقل من 10.5</td></tr>
    <tr><td><span dir="ltr" style="white-space:nowrap">P(X &lt; 10)</span></td><td>أقل من 9.5</td></tr>
    <tr><td><span dir="ltr" style="white-space:nowrap">P(X ≥ 20)</span></td><td>أكبر من 19.5</td></tr>
    <tr><td><span dir="ltr" style="white-space:nowrap">P(X &gt; 20)</span></td><td>أكبر من 20.5</td></tr>
    <tr><td><span dir="ltr" style="white-space:nowrap">P(X = 10)</span></td><td>بين 9.5 و10.5</td></tr>
    </tbody>
    </table>
    </div>

    <p>مثال: للمتغير <span dir="ltr" style="white-space:nowrap">X</span> توزيع <span dir="ltr" style="white-space:nowrap">Binomial(40, 0.3)</span>، ومتوسطه 12 وانحرافه المعياري <span dir="ltr" style="white-space:nowrap">√8.4 = 2.898</span>. نريد <span dir="ltr" style="white-space:nowrap">P(X ≤ 10)</span>.</p>

    <ul class="bullets">
    <li>القيمة الدقيقة: 0.309</li>
    <li>من دون تصحيح: <span dir="ltr" style="white-space:nowrap">z = (10 − 12)/2.898</span>، أي <span dir="ltr" style="white-space:nowrap">−0.69</span>، والاحتمال 0.245</li>
    <li>مع التصحيح: <span dir="ltr" style="white-space:nowrap">z = (10.5 − 12)/2.898</span>، أي <span dir="ltr" style="white-space:nowrap">−0.52</span>، والاحتمال 0.302</li>
    </ul>

    <p>عندما يتوفر برنامج إحصائي، استعمل الاحتمال الدقيق من التوزيع ذي الحدين.</p>

    <h2>متى يكون التقريب الطبيعي جيدًا؟</h2>

    <ul class="bullets">

      <li>أحجام عيّنات كبيرة</li>

      <li>مشاهدات مستقلة</li>

      <li>التواء معتدل</li>

      <li>تباين منتهٍ</li>

    </ul>

    <p>في هذه الظروف يكون التقريب جيدًا غالبًا. وفي حالة العدّ ذي الحدين، من الفحوص الشائعة أن يكون كل من <span dir="ltr" style="white-space:nowrap">np</span> و<span dir="ltr" style="white-space:nowrap">n(1 − p)</span> لا يقل عن 10.</p>

    <h2>متى يلزم الحذر؟</h2>

    <ul class="bullets">

      <li>عيّنات صغيرة جدًا</li>

      <li>التواء شديد</li>

      <li>مجتمعات ذات ذيول ثقيلة</li>

      <li>اعتماد قوي</li>

    </ul>

    <p>في هذه الحالات قد يكون التقريب الطبيعي ضعيفًا.</p>

    <h2>لماذا غيّر التقريب الطبيعي الإحصاء؟</h2>

    <p>قبل الحواسيب الحديثة كانت حسابات الاحتمالات الدقيقة غير عملية في أحيان كثيرة.</p>

    <p>أتاحت التقريبات الطبيعية للإحصائيين حل مسائل معقدة باستعمال الجداول ورياضيات بسيطة نسبيًا.</p>

    <p>وما زالت التقريبات الطبيعية أساسية حتى اليوم.</p>

    <h2>الصلة بالاستدلال الإحصائي</h2>

    <p>تعتمد طرق استدلالية كثيرة على التقريبات الطبيعية.</p>

    <ul class="bullets">

      <li>فترات الثقة</li>

      <li>اختبارات الفرضيات</li>

      <li>حسابات هامش الخطأ</li>

      <li>الاستدلال في الانحدار</li>

    </ul>

    <p>توجد أيضًا طرق دقيقة، مثل فترة <span dir="ltr" style="white-space:nowrap">t</span> للبيانات الطبيعية والاختبار الدقيق ذي الحدين.</p>

    <h2>الجسر إلى الاستدلال</h2>

    <p>تقدم نظرية الحد المركزي نموذجًا احتماليًا لمتوسطات العيّنات ونسبها.</p>

    <p>عندما نعرف كيف تتصرف إحصاءات العيّنات، يمكننا أن نبدأ بصياغة عبارات عن معلمات المجتمع المجهولة.</p>

    <p>يمثل هذا الانتقال بداية الاستدلال الإحصائي.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>يربط الدرس التالي نظرية الاحتمالات بالإحصاء الاستدلالي.</p>

    <p>ويشرح كيف يقدم قانون الأعداد الكبيرة ونظرية الحد المركزي أساس التقدير وفترات الثقة واختبار الفرضيات.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>يستبدل التقريب الطبيعي توزيعات معقدة بتوزيعات طبيعية</li>

        <li>تبرر نظرية الحد المركزي كثيرًا من التقريبات الطبيعية</li>

        <li>متوسطات العيّنات طبيعية تقريبًا في العيّنات الكبيرة</li>

        <li>الخطأ المعياري يساوي <span dir="ltr" style="white-space:nowrap">σ/√n</span></li>

        <li>نسب العيّنات طبيعية تقريبًا أيضًا في الظروف المناسبة</li>

        <li>يمكن كثيرًا تقريب التوزيعات الكبيرة ذات الحدين بتوزيعات طبيعية</li>

        <li>يقوم على التقريب الطبيعي كثير من الإجراءات الإحصائية</li>

        <li>وهو يقدم الجسر من الاحتمالات إلى الاستدلال</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/lln-clt/central-limit-theorem/">→ السابق: نظرية الحد المركزي</a>
      <a class="btn" href="/ar/probability/lln-clt/inference-bridge/">التالي: لماذا ينجح الاستدلال؟ ←</a>
    </div>

  </div>

</section>
