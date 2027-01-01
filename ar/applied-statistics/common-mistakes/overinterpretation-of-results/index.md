---
layout: default
title: "المبالغة في تفسير النتائج"
description: "ست طرق لادعاء أكثر مما تدعمه البيانات: من المجموعات إلى الأفراد، والقيم المتطرفة التي تعود نحو المتوسط، والاستقراء، والأسباب، والنتائج الاستكشافية."
permalink: /ar/applied-statistics/common-mistakes/overinterpretation-of-results/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mistakes-overinterpretation
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 5</span>
      <span class="badge">الأخطاء</span>
      <span class="badge">التفسير</span>
    </div>

    <h1>المبالغة في تفسير النتائج</h1>
    <p><a href="/applied-statistics/common-mistakes/overinterpretation-of-results/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">قد ينتهي تحليل صحيح بجملة خاطئة.</p>
    <p class="lead">يجمع هذا الدرس ستة استنتاجات تتجاوز البيانات، ومع كل منها صيغة أكثر أمانًا.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/reporting/">الوحدة التالية: إعداد تقارير النتائج ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>1. من المتوسط إلى الجميع</h2>
<p>يحسّن علاج المتوسط بمقدار <span dir="ltr" style="white-space:nowrap">d = 0.4</span> من الانحراف المعياري. ولا يعني هذا أن كل مريض يتحسن. فالمتوسط نفسه ينتج إذا استفاد جميع المرضى قليلًا، أو إذا استفاد بعضهم كثيرًا وساءت حالة آخرين.</p>
<p>ولا تحسم النسب المحسوبة من المجموعتين هذا السؤال. فإذا كانت الدرجات موزعة طبيعيًا وبتشتت متساوٍ، يقع 66% من المرضى المعالَجين فوق متوسط المجموعة الضابطة. ويصح هذا أيضًا لو استفاد كل مريض بالمقدار نفسه تمامًا، أي 0.4 من الانحراف المعياري. فالنسبة 66% ليست نسبة المرضى المستفيدين. وقد شوهد كل مريض مع العلاج أو من دونه، ولم يُشاهَد في الحالتين معًا، ولذلك تُظهر البيانات الأثر المتوسط لا الأثر في كل شخص.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «كانت درجات المرضى في مجموعة العلاج أعلى في المتوسط.»</p>
</div>
<h2>2. من المجموعات إلى الأفراد</h2>
<p>تعلن ثلاث مدارس متوسط وقت الدراسة ومتوسط الدرجات لطلابها:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المدرسة</th><th scope="col">متوسط الساعات</th><th scope="col">متوسط الدرجات</th></tr></thead>
<tbody>
<tr><td><span dir="ltr">A</span></td><td>2</td><td>60</td></tr>
<tr><td><span dir="ltr">B</span></td><td>4</td><td>70</td></tr>
<tr><td><span dir="ltr">C</span></td><td>6</td><td>80</td></tr>
</tbody>
</table>
</div>
<p>عند المقارنة بين المدارس تقترن ساعتان إضافيتان بزيادة 10 نقاط. والآن انظر إلى الطلاب أنفسهم:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>ساعات ثلاثة طلاب من كل مدرسة ودرجاتهم</caption>
<thead><tr><th scope="col">المدرسة</th><th scope="col">الطلاب</th></tr></thead>
<tbody>
<tr><td><span dir="ltr">A</span></td><td>1 س: 62، 2 س: 60، 3 س: 58</td></tr>
<tr><td><span dir="ltr">B</span></td><td>3 س: 72، 4 س: 70، 5 س: 68</td></tr>
<tr><td><span dir="ltr">C</span></td><td>5 س: 82، 6 س: 80، 7 س: 78</td></tr>
</tbody>
</table>
</div>
<p>داخل كل مدرسة تقترن كل ساعة إضافية بنقطتين <em>أقل</em>. فربما يدرس الطلاب الأضعف وقتًا أطول. ولا يمكن لمتوسطات المجموعات أن تُظهر ذلك. ويسمى استخلاص استنتاجات عن الأفراد من بيانات المجموعات <strong>المغالطة البيئية</strong> (<span dir="ltr">ecological fallacy</span>). وقد بيّن Robinson (1950) ببيانات التعداد في الولايات المتحدة أن الارتباط قد يكون متعاكس الإشارة بين المستويين.</p>
<h2>3. من قيمة متطرفة إلى أثر</h2>
<p>متوسط ضغط الدم في مجتمع 130 وانحرافه المعياري 15. ومعامل الارتباط بين قياسين للشخص نفسه 0.6. اختير مرضى لبرنامج لأن قيمتهم الأولى كانت 160. فماذا نتوقع في القياس الثاني <em>من دون أي علاج</em>؟</p>
<p>الجواب هو <span dir="ltr" style="white-space:nowrap">130 + 0.6 × 30 = 148</span> في المتوسط (بافتراض علاقة خطية). والانخفاض بمقدار 12 نقطة هو <strong>الانحدار نحو المتوسط</strong>: فالقيم المتطرفة تعود جزئيًا إلى المصادفة، والمصادفة لا تعيد نفسها.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> قارن بمجموعة ضابطة اختيرت بالطريقة نفسها.</p>
</div>
<h2>4. خارج مدى البيانات</h2>
<p>يصف نموذج لُوئم على أطفال أعمارهم من 2 إلى 10 سنوات نموّهم جيدًا. وإذا استُخدم للعمر 30 تنبأ بأطوال غير معقولة. فالملاءمة الجيدة داخل المدى لا تقول شيئًا عن الشكل خارجه.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «كانت العلاقة خطية تقريبًا بين العمرين 2 و10.»</p>
</div>
<h2>5. من الارتباط إلى السبب</h2>
<p>الأشخاص الذين يتناولون الفيتامينات أفضل صحة. وربما يدخنون أقل أيضًا، ويكسبون أكثر، ويمارسون الرياضة أكثر. ويساعد التعديل وفق المتغيرات المقيسة، لكن غير المقيسة تبقى. والتصميم هو الذي يحدد مدى قوة الادعاء السببي الممكن:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">التصميم</th><th scope="col">الصياغة المناسبة</th></tr></thead>
<tbody>
<tr><td>دراسة رصدية</td><td>«يرتبط بـ»</td></tr>
<tr><td>دراسة رصدية مع نموذج سببي مصرَّح به</td><td>«يتوافق مع وجود أثر، بافتراض …»</td></tr>
<tr><td>تجربة عشوائية أُجريت جيدًا</td><td>«زاد»، «خفّض»</td></tr>
</tbody>
</table>
</div>
<h2>6. من الاستكشاف إلى التأكيد</h2>
<p>النمط الذي اكتُشف في البيانات لا يمكن تأكيده باختبار على البيانات نفسها. فالاختبار يفترض أن الفرضية اختيرت من دون النظر إليها. استخدم بيانات جديدة، أو اعزل جزءًا من البيانات قبل الاستكشاف.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> «تحتاج هذه النتيجة غير المخطط لها إلى تأكيد في دراسة جديدة.»</p>
</div>
<h2>خمسة أسئلة قبل كتابة الاستنتاج</h2>
<ul class="bullets">
<li>من الذين دُرسوا، وهل تتحدث جملتي عن غيرهم؟</li>
<li>هل تتحدث جملتي عن المتوسطات أم عن الأفراد؟</li>
<li>هل يدعم التصميم كلمة سببية؟</li>
<li>هل اختيرت هذه الفرضية قبل رؤية البيانات أم بعدها؟</li>
<li>هل يظهر عدم اليقين في الجملة نفسها؟</li>
</ul>
<p>المرجع:</p>
<ul class="bullets">
<li><span dir="ltr">Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. <em>American Sociological Review</em>, 15(3), 351–357.</span></li>
</ul>
<p>انظر أيضًا <a href="/ar/applied-statistics/study-design/design-and-conclusions/">التصميم والاستنتاجات</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>الأثر المتوسط ليس أثرًا على كل شخص</li>
<li>لا تحسم بيانات المجموعات الأسئلة المتعلقة بالأفراد</li>
<li>تعود القيم المتطرفة في المتوسط نحو المتوسط العام من دون أي علاج</li>
<li>لا تتنبأ خارج مدى البيانات</li>
<li>اذكر هل كانت النتيجة مخططًا لها أم استكشافية</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">→ السابق: سوء تفسير النتائج غير الدالّة</a>
<a class="btn" href="/ar/applied-statistics/reporting/">الوحدة التالية: إعداد تقارير النتائج ←</a>
</div>

</div>

</section>
