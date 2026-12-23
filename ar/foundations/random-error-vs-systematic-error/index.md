---
layout: default
title: "الخطأ العشوائي مقابل الخطأ المنهجي"
description: "درس عربي ومستكشف تفاعلي يبيّنان الفرق بين الضجيج والتحيز، ولماذا تقلّل زيادة حجم العيّنة الخطأ العشوائي ولا تقلّل المنهجي."
permalink: /ar/foundations/random-error-vs-systematic-error/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-random-vs-systematic-error
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">أساسيات الإحصاء</span><span class="badge">الخطأ</span><span class="badge">التحيز</span></div>
<h1>الخطأ العشوائي مقابل الخطأ المنهجي</h1>
{% include lab-noscript.html %}
<p><a href="/foundations/random-error-vs-systematic-error/" lang="en" dir="ltr">English version</a></p>
<p class="lead">لا تتصرف كل الأخطاء بالطريقة نفسها. فبعضها ينتج تشتتًا، وبعضها ينتج انحرافًا ثابتًا. وفهم هذا الفرق ضروري لتفسير البيانات تفسيرًا صحيحًا.</p>
<p class="muted-mini">القسم: <strong>أساسيات الإحصاء</strong> • الدرس 26</p>
<div class="hero-actions"><a class="btn btn-outline" href="/foundations/bias/" hreflang="en" lang="en" dir="ltr">Previous: Bias (English)</a><a class="btn btn-outline" href="/ar/">الدروس العربية</a></div>
</div></section>

<section class="section">
<div class="content-narrow">
<h2>ماذا ستتعلم؟</h2>
<ul class="bullets">
<li>الفرق بين الخطأ العشوائي والخطأ المنهجي.</li>
<li>كيف يختلف الضجيج عن التحيز.</li>
<li>لماذا تقلّل زيادة حجم العيّنة الخطأ العشوائي.</li>
<li>لماذا يبقى الخطأ المنهجي مهما كان حجم العيّنة.</li>
</ul>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>لماذا يهمّ هذا الموضوع؟</h2>
<p>توصف مشكلات كثيرة في البيانات ببساطة بأنها «خطأ»، لكن أنواع الخطأ المختلفة تتصرف بطرق مختلفة جوهريًا.</p>
<p>يؤدي الخلط بين هذه الأنواع إلى استنتاجات غير صحيحة، ولا سيما عند تفسير مجموعات بيانات كبيرة.</p>
<p>فهم هذا الفرق ضروري لتقييم الموثوقية والدقة.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>الخطأ العشوائي</h2>
<p>الخطأ العشوائي هو اختلاف لا يمكن التنبؤ به يتغير من مشاهدة إلى أخرى.</p>
<p>ينشأ من التباين الطبيعي وعدم ضبط القياس تمامًا والمصادفة.</p>
<p>ينتج الخطأ العشوائي <strong>ضجيجًا</strong>، أي اختلافًا من دون اتجاه ثابت.</p>
<p>عند أخذ متوسط مشاهدات مستقلة كثيرة تتلاشى الأخطاء العشوائية إلى حد كبير.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>الخطأ المنهجي</h2>
<p>يُزيح الخطأ المنهجي النتائج باستمرار في اتجاه معيّن.</p>
<p>ينشأ من التحيز في المعاينة أو القياس أو تصميم الدراسة.</p>
<p>ينتج الخطأ المنهجي <strong>تحيزًا</strong>، أي انحرافًا في اتجاه محدد عن الحقيقة.</p>
<p>وهو لا يتلاشى كما يتلاشى الخطأ العشوائي.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>الضجيج مقابل التحيز</h2>
<ul class="bullets">
<li><strong>الضجيج (الخطأ العشوائي):</strong> تشتت من دون اتجاه</li>
<li><strong>التحيز (الخطأ المنهجي):</strong> إزاحة ثابتة في اتجاه واحد</li>
</ul>
<p>يؤثر كلاهما في النتائج، لكن بطريقتين مختلفتين جوهريًا.</p>
<p style="font-weight:600;">الضجيج يجعل النتائج غير مستقرة.<br> والتحيز يجعل النتائج خاطئة.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>الدقة مقابل الإحكام</h2>
<p>يرتبط الخطأ العشوائي والخطأ المنهجي ارتباطًا وثيقًا بثلاث أفكار مهمة:</p>
<ul class="bullets">
<li><strong>الإحكام (precision):</strong> مدى تقارب النتائج فيما بينها</li>
<li><strong>الصدقية (trueness):</strong> مدى قرب متوسط النتائج على المدى الطويل من الحقيقة</li>
<li><strong>الدقة (accuracy):</strong> مدى قرب النتائج من الحقيقة إجمالًا</li>
</ul>
<p>يقلّل الخطأ العشوائي الإحكام، ويقلّل الخطأ المنهجي الصدقية. وتحتاج الدقة إلى الاثنين معًا، لذلك يقلّلها كل من نوعي الخطأ.</p>
<figure style="margin:1rem 0;max-width:420px"><svg viewBox="0 0 280 300" role="img" aria-labelledby="esa-target-title" style="width:100%;height:auto;display:block"><title id="esa-target-title">أربعة أهداف: تحيز صغير أو كبير مع ضجيج صغير أو كبير</title><g><circle cx="70" cy="66" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="66" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="66" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="66" r="3" fill="#15803d"/><circle cx="66" cy="60" r="3.6" fill="#2563eb"/><circle cx="75" cy="63" r="3.6" fill="#2563eb"/><circle cx="70" cy="72" r="3.6" fill="#2563eb"/><circle cx="63" cy="69" r="3.6" fill="#2563eb"/><circle cx="77" cy="71" r="3.6" fill="#2563eb"/><circle cx="72" cy="57" r="3.6" fill="#2563eb"/></g><g><circle cx="210" cy="66" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="66" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="66" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="66" r="3" fill="#15803d"/><circle cx="176" cy="46" r="3.6" fill="#2563eb"/><circle cx="240" cy="38" r="3.6" fill="#2563eb"/><circle cx="188" cy="98" r="3.6" fill="#2563eb"/><circle cx="248" cy="84" r="3.6" fill="#2563eb"/><circle cx="214" cy="24" r="3.6" fill="#2563eb"/><circle cx="194" cy="106" r="3.6" fill="#2563eb"/></g><g><circle cx="70" cy="214" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="214" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="214" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="214" r="3" fill="#15803d"/><circle cx="96" cy="182" r="3.6" fill="#2563eb"/><circle cx="105" cy="185" r="3.6" fill="#2563eb"/><circle cx="100" cy="194" r="3.6" fill="#2563eb"/><circle cx="93" cy="191" r="3.6" fill="#2563eb"/><circle cx="107" cy="193" r="3.6" fill="#2563eb"/><circle cx="102" cy="179" r="3.6" fill="#2563eb"/></g><g><circle cx="210" cy="214" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="214" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="214" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="214" r="3" fill="#15803d"/><circle cx="210" cy="166" r="3.6" fill="#2563eb"/><circle cx="254" cy="180" r="3.6" fill="#2563eb"/><circle cx="222" cy="216" r="3.6" fill="#2563eb"/><circle cx="260" cy="216" r="3.6" fill="#2563eb"/><circle cx="232" cy="194" r="3.6" fill="#2563eb"/><circle cx="244" cy="160" r="3.6" fill="#2563eb"/></g><g font-size="12" fill="currentColor" text-anchor="middle"><text x="70" y="142">A</text><text x="210" y="142">B</text><text x="70" y="290">C</text><text x="210" y="290">D</text></g></svg>
<figcaption>المركز الأخضر هو الحقيقة. A: محكمة وصادقة. B: صادقة في المتوسط لكنها غير محكمة. C: محكمة لكنها متحيزة. D: لا هذا ولا ذاك.</figcaption>
</figure>
<p>يمكن أن تكون النتيجة محكمة جدًا وتبقى غير دقيقة إذا كانت متحيزة.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>لماذا يفيد حجم العيّنة أحدهما فقط؟</h2>
<p>تقلّل زيادة حجم العيّنة الخطأ العشوائي لأن أخذ المتوسط يخفف التقلبات.</p>
<p>وهذا يجعل النتائج أكثر استقرارًا وإحكامًا.</p>
<p>لكن الخطأ المنهجي يبقى كما هو.</p>
<p style="font-weight:600;">يمكن لمزيد من البيانات أن يجعل نتيجة متحيزة خاطئة بثقة أكبر.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>شاهد بنفسك: بيانات أكثر في مواجهة التحيز والضجيج</h2>
<p>الوزن الحقيقي لجسم ما هو 70 كغ. تحسب كل دراسة متوسط n من قراءات الميزان نفسه. تحتوي كل قراءة على التحيز نفسه وعلى ضجيج عشوائي خاص بها. ويكرر المستكشف الدراسة 40 مرة.</p>
<div class="concept-box" id="esa-error-lab" data-locale="ar" aria-labelledby="esa-error-title" style="min-width:0;overflow-wrap:anywhere"><h3 id="esa-error-title">مستكشف تفاعلي: التحيز والضجيج وحجم العيّنة</h3>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end"><label style="flex:1 1 110px">التحيز (كغ)<input id="esa-error-bias" type="number" min="-5" max="5" step="0.5" value="1" style="display:block;width:100%;max-width:120px"></label>
<label style="flex:1 1 110px">الانحراف المعياري للضجيج (كغ)<input id="esa-error-sigma" type="number" min="0" max="5" step="0.5" value="2" style="display:block;width:100%;max-width:120px"></label>
<label style="flex:1 1 110px">عدد القراءات n<input id="esa-error-n" type="number" min="1" max="1000" step="1" value="4" style="display:block;width:100%;max-width:120px"></label>
<label style="flex:1 1 110px">البذرة العشوائية<input id="esa-error-seed" type="number" min="1" max="999999" step="1" value="126" style="display:block;width:100%;max-width:120px"></label>
<button type="button" class="btn" id="esa-error-more">قراءات أكثر بمقدار 4 أضعاف</button>
<button type="button" class="btn btn-outline" id="esa-error-new">دراسات جديدة</button>
<button type="button" class="btn btn-outline" id="esa-error-reset">إعادة الضبط</button>
</div>
<p id="esa-error-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الخطأ المنهجي والعشوائي والكلي نظريًا وفي 40 دراسة"><table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>خطأ المتوسط بالكيلوغرام</caption>
<thead>
<tr>
<th scope="col">الخطأ</th><th scope="col">النظري</th><th scope="col">40 دراسة</th></tr>
</thead>
<tbody id="esa-error-table" dir="ltr">
</tbody>
</table>
</div>
<figure style="margin:0;max-width:420px"><svg id="esa-error-chart" viewBox="0 0 360 150" role="img" aria-label="متوسطات 40 دراسة متكررة حول القيمة الحقيقية 70" style="width:100%;height:auto"></svg>
<figcaption>كل نقطة هي متوسط دراسة واحدة. الخط الأخضر المتصل: القيمة الحقيقية. الخط البرتقالي المتقطع: متوسط الدراسات كلها، وعددها 40.</figcaption>
</figure>
<p><strong>جرّب ما يلي:</strong></p>
<ul class="bullets">
<li>اضغط الزر الأول ثلاث مرات. تتقارب النقاط، لكن حول 71 لا حول 70.</li>
<li>اجعل التحيز 0 وكرر ذلك. تتجمع النقاط الآن حول الحقيقة.</li>
<li>اجعل التحيز 1 والضجيج 2 وعدد القراءات n يساوي 1000. الخطأ العشوائي 0.06 فقط، والخطأ الكلي ما زال 1.00.</li>
</ul>
</div>
<script src="/js/error-types-lab.js" defer></script><p>لمتوسط n من القراءات المستقلة تجتمع الأجزاء هكذا:</p>
<p>الخطأ الكلي (RMSE) = <span dir="ltr" style="white-space:nowrap">√(bias² + σ² / n)</span>، حيث bias هو التحيز</p>
<p>مع تحيز 1 و<span dir="ltr" style="white-space:nowrap">σ = 2</span> و<span dir="ltr" style="white-space:nowrap">n = 4</span> يكون الخطأ <span dir="ltr" style="white-space:nowrap">√(1 + 1) = 1.41</span>. ومع <span dir="ltr" style="white-space:nowrap">n = 400</span> يكون <span dir="ltr" style="white-space:nowrap">√(1 + 0.01) = 1.00</span>. يضع التحيز حدًا أدنى لا يستطيع أي حجم عيّنة أن ينزل تحته.</p>
</div>
</section>
<section class="section">
<div class="content-narrow">
<h2>مثال مفاهيمي</h2>
<p>تخيّل أننا نقيس الوزن بميزان:</p>
<ul class="bullets">
<li>الميزان غير المحكم قليلًا ينتج اختلافًا عشوائيًا.</li>
<li>الميزان غير المعايَر ينتج خطأ منهجيًا.</li>
</ul>
<p>يقلّل أخذ متوسط قياسات متكررة الاختلاف العشوائي، لكنه لا يصلح خلل المعايرة. ولاكتشاف الخطأ المنهجي قارن الميزان بوزن مرجعي معروف.</p>
</div>
</section>
<section class="section section-soft">
<div class="content-narrow">
<h2>الفكرة التي ينبغي تذكّرها</h2>
<p>البيانات الأكثر تقلّل الضجيج. لكنها لا تزيل التحيز.</p>
</div>
</section>
<section class="section section-next">
<div class="content-narrow">
<h2>ملخص بسيط</h2>
<p>ينتج الخطأ العشوائي تشتتًا ويقل مع العيّنات الأكبر. وينتج الخطأ المنهجي تحيزًا ويبقى مهما كان حجم العيّنة. ويجب فهم الاثنين لتفسير البيانات تفسيرًا صحيحًا.</p>
</div>
</section>
<section class="section section-next">
<div class="content-narrow">
<h2>ما الذي يأتي بعد ذلك؟</h2>
<p>يقدّم الدرس التالي <strong>البيانات المفقودة</strong>، ويشرح لماذا تُفقد البيانات، ولماذا يكون تجاهل الفقدان خطيرًا، ولماذا تفشل الحلول البسيطة غالبًا.</p>
<a class="btn btn-primary" href="/ar/foundations/missing-data/"> التالي: البيانات المفقودة ← </a></div>
</section>
