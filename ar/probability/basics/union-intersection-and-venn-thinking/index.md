---
layout: default
title: "الاتحاد والتقاطع ومخططات فن"
description: "اتحاد الأحداث وتقاطعها ومتممها بمخططات فن، وقاعدة الجمع، ولماذا نطرح الجزء المشترك مرة واحدة، مع أمثلة من رمي حجر نرد."
permalink: /ar/probability/basics/union-intersection-and-venn-thinking/
lang: ar
sidebar: false
learning_resource: true
translation_pair: basics-union-intersection-and-venn-thinking
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span>
      <span class="badge">الوحدة 1</span>
      <span class="badge">الأساسيات</span>
      <span class="badge">الأحداث</span>
    </div>

    <h1>الاتحاد والتقاطع ومخططات فن</h1>

    <p><a href="/probability/basics/union-intersection-and-venn-thinking/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">كثيرًا ما نحتاج في الاحتمالات إلى دمج الأحداث.</p>

    <p class="lead">قد نريد معرفة احتمال وقوع حدث، أو وقوع حدث آخر، أو وقوعهما معًا. يقدم الاتحاد والتقاطع ومخططات فن إطارًا قويًا للتفكير في هذه العلاقات.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/basics/probability-axioms-and-basic-rules/">→ الدرس السابق: مسلّمات الاحتمال والقواعد الأساسية</a>
      <a class="btn btn-outline" href="/ar/probability/basics/equally-likely-and-counting-intuition/">التالي: النتائج المتساوية الاحتمال وفكرة العدّ ←</a>
    </div>

  </div>

</section>

<section class="section">

  <div class="content-narrow">

    <h2>لماذا ندمج الأحداث؟</h2>

    <p>تتضمن أسئلة احتمالية كثيرة أكثر من حدث واحد.</p>

    <div class="example-box">

      <p>ما احتمال سحب ورقة قلب أو ورقة ملك؟</p>

      <p>ما احتمال أن يدرس الطالب وينجح؟</p>

      <p>ما احتمال هطول المطر مع رياح قوية؟</p>

    </div>

    <p>للإجابة عن مثل هذه الأسئلة نحتاج إلى طرق لدمج الأحداث.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>يصف الاتحاد مواقف «أو»، ويصف التقاطع مواقف «و».</p>

    </div>

    <h2>الحدث A والحدث B</h2>

    <p>تُمثَّل الأحداث في الاحتمالات عادة بحروف لاتينية كبيرة.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A</span> = ظهور عدد زوجي</p>

      <p><span dir="ltr" style="white-space:nowrap">B</span> = ظهور عدد أكبر من 3</p>

    </div>

    <p>يمكننا دراسة كل حدث وحده، أو دراسة العلاقة بين الحدثين.</p>

    <h2>ما الاتحاد؟</h2>

    <p>يحتوي <strong>اتحاد</strong> حدثين (union) على النتائج التي تنتمي إلى الحدث A أو إلى الحدث B أو إلى كليهما.</p>

    <p>يُكتب الاتحاد هكذا:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    A\cup B
    \]
    </div>

    <p>يمكن قراءة الرمز ∪ على أنه «أو».</p>

    <h2>مثال على الاتحاد</h2>

    <p>لنفترض أننا رمينا حجر نرد.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A = {2,4,6}</span></p>

      <p><span dir="ltr" style="white-space:nowrap">B = {4,5,6}</span></p>

    </div>

    <p>يحتوي الاتحاد على كل نتيجة تظهر في أحد الحدثين على الأقل.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A ∪ B = {2,4,5,6}</span></p>

    </div>

    <p>لاحظ أن كل نتيجة تُكتب مرة واحدة فقط.</p>

    <h2>ما التقاطع؟</h2>

    <p>يحتوي <strong>تقاطع</strong> حدثين (intersection) على النتائج المشتركة بينهما.</p>

    <p>يُكتب التقاطع هكذا:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    A\cap B
    \]
    </div>

    <p>يمكن قراءة الرمز ∩ على أنه «و».</p>

    <h2>مثال على التقاطع</h2>

    <p>باستخدام الحدثين السابقين:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A = {2,4,6}</span></p>

      <p><span dir="ltr" style="white-space:nowrap">B = {4,5,6}</span></p>

    </div>

    <p>النتائج المشتركة هي:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A ∩ B = {4,6}</span></p>

    </div>

    <p>تنتمي هذه النتائج إلى الحدثين معًا.</p>

    <h2>معنى «أو»</h2>

    <p>في الاحتمالات تعني «أو» عادة «أو» الشاملة.</p>

    <p>ومعنى ذلك:</p>

    <ul class="bullets">

      <li>يقع الحدث A فقط</li>

      <li>يقع الحدث B فقط</li>

      <li>يقع الحدثان معًا</li>

    </ul>

    <p>تنتمي الحالات الثلاث كلها إلى الاتحاد.</p>

    <h2>معنى «و»</h2>

    <p>كلمة «و» أكثر تقييدًا بكثير.</p>

    <p>يجب أن تنتمي النتيجة إلى الحدثين معًا.</p>

    <p>تنتمي نتائج الجزء المشترك وحدها إلى التقاطع.</p>

    <h2>مخططات فن</h2>

    <p>تقدم مخططات فن (Venn diagrams) طريقة بصرية لتمثيل الأحداث.</p>

    <p>تمثل كل دائرة حدثًا، ويمثل المستطيل المحيط بها فضاء العيّنة.</p>

    <div class="example-box">

      <p>المستطيل ← فضاء العيّنة</p>

      <p>الدائرة A ← الحدث A</p>

      <p>الدائرة B ← الحدث B</p>

    </div>

    <p>يمثل الجزء المشترك بين الدائرتين التقاطع.</p>

    <h2>تصور الاتحاد</h2>

    <p>يشمل الاتحاد في مخطط فن كل المناطق التي تغطيها إحدى الدائرتين على الأقل.</p>

    <p>ويشمل ذلك:</p>

    <ul class="bullets">

      <li>A فقط</li>

      <li>B فقط</li>

      <li>الجزء المشترك</li>

    </ul>

    <p>كل ما يقع داخل إحدى الدائرتين ينتمي إلى الاتحاد.</p>

    <h2>تصور التقاطع</h2>

    <p>التقاطع في مخطط فن هو المنطقة المشتركة فقط.</p>

    <p>تحتوي هذه المنطقة على النتائج التي تنتمي إلى الحدثين معًا.</p>

    <h2>الأحداث المتنافية</h2>

    <p>لا يوجد بين بعض الأحداث أي جزء مشترك.</p>

    <p>تُسمى هذه الأحداث متنافية.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A</span> = ظهور العدد 1</p>

      <p><span dir="ltr" style="white-space:nowrap">B</span> = ظهور العدد 6</p>

    </div>

    <p>لا يمكن أن يقع هذان الحدثان معًا.</p>

    <p>تقاطعهما خالٍ.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    A\cap B=\varnothing
    \]
    </div>

    <h2>قاعدة الاتحاد للأحداث المتنافية</h2>

    <p>عندما لا يمكن أن يقع الحدثان معًا نجمع الاحتمالين ببساطة.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cup B)=P(A)+P(B)\quad(A\cap B=\varnothing)
    \]
    </div>

    <p>قُدمت هذه القاعدة في الدرس السابق.</p>

    <h2>عندما تتداخل الأحداث</h2>

    <p>يمكن أن تقع أزواج كثيرة من الأحداث معًا.</p>

    <p>عند وجود جزء مشترك يؤدي جمع الاحتمالين وحده إلى عدّ هذا الجزء مرتين.</p>

    <p>لذلك نحتاج إلى تصحيح.</p>

    <h2>قاعدة الجمع</h2>

    <p>لأي حدثين:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cup B)=P(A)+P(B)-P(A\cap B)
    \]
    </div>

    <p>نطرح الجزء المشترك مرة واحدة لتجنب العدّ المزدوج.</p>

    <h2>لماذا نطرح التقاطع؟</h2>

    <p>لنأخذ القيم:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">P(A) = 0.50</span></p>

      <p><span dir="ltr" style="white-space:nowrap">P(B) = 0.40</span></p>

      <p><span dir="ltr" style="white-space:nowrap">P(A ∩ B) = 0.10</span></p>

    </div>

    <p>إذا جمعنا فقط:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">0.50 + 0.40 = 0.90</span></p>

    </div>

    <p>يُحسب الجزء المشترك مرتين.</p>

    <p>بتطبيق قاعدة الجمع:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cup B)=0.50+0.40-0.10=0.80
    \]
    </div>

    <p>الاحتمال الصحيح هو 0.80.</p>

    <h2>المتمم في مخططات فن</h2>

    <p>تساعد مخططات فن أيضًا على تصور المتمم.</p>

    <p>يتكون متمم الحدث A من كل ما يقع خارج الدائرة A وداخل فضاء العيّنة.</p>

    <p>ترتبط هذه الفكرة مباشرة بقاعدة المتمم التي قدمناها من قبل.</p>

    <h2>التفكير بالمناطق</h2>

    <p>تشجع مخططات فن عادة مفيدة: النظر إلى الأحداث كمناطق من فضاء العيّنة.</p>

    <p>عندها يصبح الاحتمال مقدار الاحتمال المخصص لهذه المناطق.</p>

    <p>سيكون هذا المنظور مفيدًا جدًا في الموضوعات اللاحقة.</p>

    <h2>لماذا يهمّ التفكير بمخططات فن؟</h2>

    <p>تعتمد مفاهيم احتمالية مهمة كثيرة على العلاقات بين الأحداث.</p>

    <p>ومنها:</p>

    <ul class="bullets">

      <li>الاحتمال الشرطي</li>

      <li>الاستقلال</li>

      <li>نظرية بايز</li>

      <li>جداول التوافق</li>

      <li>الاستدلال الإحصائي</li>

    </ul>

    <p>تقدم مخططات فن أساسًا بديهيًا لها كلها.</p>

    <h2>ملخص سريع</h2>

    <div class="table-wrap">

      <table>
<caption>رموز الجمع بين الأحداث</caption>

        <thead>
          <tr>
            <th scope="col">الرمز</th>
            <th scope="col">المعنى</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">A ∪ B</span></td>
            <td>A أو B أو كلاهما</td>
          </tr>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">A ∩ B</span></td>
            <td>A وB معًا</td>
          </tr>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">Aᶜ</span></td>
            <td>ليس A</td>
          </tr>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">∅</span></td>
            <td>الحدث المستحيل</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>نظرة إلى الأمام</h2>

    <p>نفهم الآن كيف تُعرَّف الأحداث وكيف تُدمج.</p>

    <p>والسؤال التالي: كيف نعدّ النتائج فعلًا ونعيّن الاحتمالات؟</p>

    <p>يقدم الدرس التالي النتائج المتساوية الاحتمال وفكرة العدّ، وهما أساس كثير من حسابات الاحتمال الكلاسيكية.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>يمثل اتحاد الحدثين «A أو B»</li>

        <li>يمثل تقاطع الحدثين «A وB»</li>

        <li>تصوّر مخططات فن العلاقات بين الأحداث</li>

        <li>لا يوجد جزء مشترك بين الأحداث المتنافية</li>

        <li>تراعي قاعدة الجمع تداخل الأحداث</li>

        <li>يمثل المتمم النتائج الواقعة خارج الحدث</li>

        <li>التفكير بمخططات فن أساس للموضوعات الاحتمالية اللاحقة</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/basics/probability-axioms-and-basic-rules/">→ السابق: مسلّمات الاحتمال والقواعد الأساسية</a>
      <a class="btn" href="/ar/probability/basics/equally-likely-and-counting-intuition/">التالي: النتائج المتساوية الاحتمال وفكرة العدّ ←</a>
    </div>

  </div>

</section>
