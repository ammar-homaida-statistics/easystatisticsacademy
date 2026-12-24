---
layout: default
title: "مسلّمات الاحتمال والقواعد الأساسية"
description: "مسلّمات الاحتمال الثلاث وقاعدة المتمم بأمثلة محسوبة، ومتى يكون مجموع احتمالات النتائج 1، ولماذا يختلف فضاء العيّنة المتصل."
permalink: /ar/probability/basics/probability-axioms-and-basic-rules/
lang: ar
sidebar: false
learning_resource: true
translation_pair: basics-probability-axioms-and-basic-rules
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span>
      <span class="badge">الوحدة 1</span>
      <span class="badge">الأساسيات</span>
      <span class="badge">القواعد الأساسية</span>
    </div>

    <h1>مسلّمات الاحتمال والقواعد الأساسية</h1>

    <p><a href="/probability/basics/probability-axioms-and-basic-rules/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">يقوم كل حساب احتمالي على مجموعة صغيرة من المبادئ الأساسية.</p>

    <p class="lead">تُسمى هذه المبادئ مسلّمات الاحتمال، وهي تعرّف الاحتمال وتضع القواعد التي يجب أن يلتزم بها كل نموذج احتمالي صحيح.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/basics/outcomes-sample-spaces-events/">→ الدرس السابق: النتائج وفضاء العيّنة والأحداث</a>
      <a class="btn btn-outline" href="/ar/probability/basics/union-intersection-and-venn-thinking/">التالي: الاتحاد والتقاطع ومخططات فن ←</a>
    </div>

  </div>

</section>

<section class="section">

  <div class="content-narrow">

    <h2>لماذا نحتاج إلى قواعد؟</h2>

    <p>الاحتمال ليس مجرد حدس.</p>

    <p>إنه نظام رياضي تحكمه قواعد دقيقة.</p>

    <p>من دون هذه القواعد قد تصبح حسابات الاحتمالات متناقضة.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>مسلّمات الاحتمال هي الأساس الذي تُبنى عليه نظرية الاحتمالات كلها.</p>

    </div>

    <h2>مسلّمات الاحتمال الثلاث</h2>

    <p>صاغ عالم الرياضيات أندريه كولموغوروف (Andrey Kolmogorov) الأسس الحديثة للاحتمالات، القائمة على نظرية القياس، عام 1933.</p>

    <p>يجب أن يحقق كل نموذج احتمالي صحيح هذه المسلّمات.</p>

    <h2>المسلّمة 1: لا يمكن أن يكون الاحتمال سالبًا</h2>

    <p>يجب أن يكون احتمال أي حدث أكبر من الصفر أو مساويًا له.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)\ge 0
    \]
    </div>

    <p>لا معنى للاحتمالات السالبة.</p>

    <div class="example-box">

      <p>صحيح: 0.25</p>

      <p>صحيح: 0.80</p>

      <p>غير صحيح: <span dir="ltr" style="white-space:nowrap">−0.15</span></p>

    </div>

    <h2>المسلّمة 2: احتمال فضاء العيّنة يساوي 1</h2>

    <p>احتمال وقوع نتيجة ما من فضاء العيّنة يساوي 1 دائمًا.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(S)=1
    \]
    </div>

    <p>بما أن فضاء العيّنة يحتوي على كل النتائج الممكنة، فلا بد أن يقع شيء منه.</p>

    <div class="example-box">

      <p>رمي حجر نرد:</p>

      <p><span dir="ltr" style="white-space:nowrap">S = {1,2,3,4,5,6}</span></p>

      <p><span dir="ltr" style="white-space:nowrap">P(S) = 1</span></p>

    </div>

    <h2>المسلّمة 3: جمع احتمالات الأحداث المتنافية</h2>

    <p>المسلّمة الثالثة هي <strong>الجمعية القابلة للعدّ</strong> (countable additivity): تُجمع الاحتمالات لأي متتالية قابلة للعدّ من أحداث متنافية مثنى مثنى. وتنتج عنها مباشرة الصيغة المألوفة لحدثين.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    \begin{aligned}
P\left(\bigcup_{i=1}^{\infty}A_i\right)&=\sum_{i=1}^{\infty}P(A_i),\\
P(A\cup B)&=P(A)+P(B).
\end{aligned}
    \]
    </div>

    <p>تنطبق صيغة جمع الاحتمالين المبيّنة هنا عندما يكون A وB متنافيين. أما إذا تداخل الحدثان فيجب طرح الجزء المشترك.</p>

    <div class="example-box">

      <p>رمي حجر نرد:</p>

      <p><span dir="ltr" style="white-space:nowrap">A</span> = ظهور العدد 1</p>

      <p><span dir="ltr" style="white-space:nowrap">B</span> = ظهور العدد 2</p>

    </div>

    <p>بما أن النتيجتين لا يمكن أن تقعا في الرمية نفسها، يمكن جمع الاحتمالين مباشرة.</p>

    <h2>ما الأحداث المتنافية؟</h2>

    <p>يكون الحدثان متنافيين إذا لم يمكن أن يقعا في الوقت نفسه.</p>

    <div class="example-box">

      <p>رمي حجر نرد:</p>

      <p>الحدث <span dir="ltr" style="white-space:nowrap">A = {1}</span></p>

      <p>الحدث <span dir="ltr" style="white-space:nowrap">B = {2}</span></p>

    </div>

    <p>لا يمكن أن تعطي رمية واحدة النتيجتين معًا، لذلك فالحدثان متنافيان.</p>

    <h2>مقياس الاحتمال</h2>

    <p>تنتج عن المسلّمات الثلاث معًا قاعدة مهمة.</p>

    <p>يجب أن يقع كل احتمال بين 0 و1.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    0\le P(A)\le 1
    \]
    </div>

    <p>تنطبق هذه القاعدة على كل حدث.</p>

    <h2>الأحداث المستحيلة</h2>

    <p>احتمال الحدث المستحيل يساوي صفرًا.</p>

    <div class="example-box">

      <p>ظهور العدد 7 عند رمي حجر نرد عادي ذي ستة أوجه.</p>
    </div>

    <p>بما أن هذه النتيجة لا يمكن أن تقع:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(\varnothing)=0
    \]
    </div>

    <h2>الأحداث المؤكدة</h2>

    <p>احتمال الحدث المؤكد يساوي واحدًا.</p>

    <div class="example-box">

      <p>ظهور عدد بين 1 و6 عند رمي حجر نرد عادي.</p>
    </div>

    <p>بما أن هذا الحدث لا بد أن يقع:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(S)=1
    \]
    </div>

    <h2>مجموع احتمالات كل النتائج يساوي 1</h2>

    <p>عندما يمكن سرد النتائج واحدة تلو الأخرى (فضاء عيّنة منتهٍ أو قابل للعدّ)، يكون مجموع احتمالاتها 1.</p>

    <div class="example-box">

      <p>حجر نرد متوازن:</p>

      <p><span dir="ltr">1/6 + 1/6 + 1/6 + 1/6 + 1/6 + 1/6 = 1</span></p>

    </div>

    <p>تنتج هذه القاعدة عن المسلّمتين 2 و3.</p>

    <p>ولا تنطبق على فضاء العيّنة المتصل. فعند اختيار لحظة عشوائية بين 0 و10 دقائق يكون احتمال كل لحظة مفردة 0، ولا توجد قائمة من احتمالات النتائج لنجمعها. هنا ترتبط الاحتمالات بالفترات: احتمال الفترة من 2 إلى 4 دقائق يساوي 0.2.</p>

    <h2>مثال: قطعة نقود متوازنة</h2>

    <p>فضاء العيّنة:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S = {H, T}</span></p>
    </div>

    <p>بما أن القطعة متوازنة:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">P(H) = 0.5</span></p>

      <p><span dir="ltr" style="white-space:nowrap">P(T) = 0.5</span></p>

    </div>

    <p>لاحظ أن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(H)+P(T)=0.5+0.5=1
    \]
    </div>

    <h2>قاعدة المتمم</h2>

    <p>لكل حدث متمم.</p>

    <p>يتكون المتمم من كل النتائج التي لا ينتمي أي منها إلى الحدث.</p>

    <div class="example-box">

      <p>الحدث:</p>

      <p>ظهور عدد زوجي.</p>

      <p>المتمم:</p>

      <p>ظهور عدد فردي.</p>

    </div>

    <p>مجموع احتمال الحدث واحتمال متممه يجب أن يساوي 1.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)+P(A^{c})=1,\qquad P(A^{c})=1-P(A)
    \]
    </div>

    <h2>مثال على المتمم</h2>

    <p>لنفترض أن:</p>

    <div class="example-box">

      <p>احتمال المطر: <span dir="ltr" style="white-space:nowrap">P(A) = 0.30</span></p>
    </div>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A^{c})=1-0.30=0.70
    \]
    </div>

    <p>احتمال عدم هطول المطر 0.70.</p>

    <h2>لماذا تفيد قاعدة المتمم؟</h2>

    <p>أحيانًا يكون حساب احتمال المتمم أسهل من حساب احتمال الحدث نفسه.</p>

    <p>تزداد أهمية هذه الفكرة في مسائل الاحتمالات اللاحقة.</p>

    <h2>التحقق من حسابات الاحتمالات</h2>

    <p>تقدم المسلّمات طريقة بسيطة للتحقق من الحسابات.</p>

    <p>اسأل:</p>

    <ul class="bullets">

      <li>هل يقع كل احتمال بين 0 و1؟</li>

      <li>هل مجموع الاحتمالات صحيح؟</li>

      <li>هل احتمال فضاء العيّنة يساوي 1؟</li>

      <li>هل تتحقق قاعدة المتمم؟</li>

    </ul>

    <p>إذا لم يتحقق ذلك فهناك خطأ ما.</p>

    <h2>أساس كل ما يأتي</h2>

    <p>قد تبدو مسلّمات الاحتمال بسيطة، لكن كل صيغة احتمالية تقريبًا تنتج عنها.</p>

    <p>الاحتمال الشرطي ونظرية بايز والمتغيرات العشوائية والتوزيعات الاحتمالية والاستدلال الإحصائي كلها تعتمد على هذه القواعد.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>يمكن دمج الأحداث بطرق مختلفة.</p>

    <p>قد نريد احتمال وقوع حدث، أو وقوع حدث آخر، أو وقوعهما معًا.</p>

    <p>يقدم الدرس التالي الاتحاد والتقاطع ومخططات فن، وهي إطار بصري للتفكير في الأحداث.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>تقوم نظرية الاحتمالات على ثلاث مسلّمات أساسية</li>

        <li>لا يمكن أن يكون الاحتمال سالبًا</li>

        <li>احتمال فضاء العيّنة يساوي 1 دائمًا</li>

        <li>يمكن جمع احتمالات الأحداث المتنافية</li>

        <li>يقع كل احتمال بين 0 و1</li>

        <li>تنص قاعدة المتمم على أن <span dir="ltr" style="white-space:nowrap">P(Aᶜ) = 1 − P(A)</span></li>

        <li>كل المفاهيم الاحتمالية اللاحقة مبنية على هذه القواعد الأساسية</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/basics/outcomes-sample-spaces-events/">→ السابق: النتائج وفضاء العيّنة والأحداث</a>
      <a class="btn" href="/ar/probability/basics/union-intersection-and-venn-thinking/">التالي: الاتحاد والتقاطع ومخططات فن ←</a>
    </div>

  </div>

</section>
