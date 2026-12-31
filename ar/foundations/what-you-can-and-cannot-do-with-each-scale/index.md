---
layout: default
title: "ما الذي يمكنك فعله بكل مقياس قياس؟"
description: "درس عربي في العمليات الصالحة لكل مقياس قياس، مع دراسة حالة ومستكشف تفاعلي يبيّن كيف يغيّر ترميز الإجابات الرتبية المتوسط."
permalink: /ar/foundations/what-you-can-and-cannot-do-with-each-scale/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-scale-operations
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">أساسيات الإحصاء</span><span class="badge">مقاييس القياس</span><span class="badge">البيانات الرتبية</span></div>
<h1>ما الذي يمكنك فعله وما لا يمكنك فعله بكل مقياس</h1>
{% include lab-noscript.html %}
<p><a href="/foundations/what-you-can-and-cannot-do-with-each-scale/" lang="en" dir="ltr">English version</a></p>
<p class="lead">تحدد مقاييس القياس العمليات الإحصائية ذات المعنى. وكثير من أخطاء التحليل لا ينشأ من صيغ غير صحيحة، بل من تطبيق رياضيات صحيحة على مقاييس لا تسمح بها.</p>
<p class="muted-mini">القسم: <strong>أساسيات الإحصاء</strong> • الدرس 13</p>
<div class="hero-actions"><a class="btn btn-outline" href="/ar/foundations/measurement-scales/">→ السابق: مقاييس القياس</a><a class="btn btn-outline" href="/ar/">الدروس العربية</a></div>
</div></section>

<section class="section">
<div class="content-narrow">
<h2>ماذا ستتعلم؟</h2>
<ul class="bullets">
<li>ما المقارنات الصالحة لكل مقياس.</li>
<li>ما العمليات غير الصالحة ولماذا.</li>
<li>لماذا لا تحمي البرمجيات من سوء الاستعمال.</li>
<li>أخطاء تحليلية شائعة في الواقع.</li>
</ul>
</div>
</section>

<section class="section">
<div class="content-narrow">
<h2>العمليات المسموحة وغير المسموحة</h2>
<div style="margin:24px 0;">
<div style="max-width:1100px; margin:auto; overflow-x:auto;">
<table style="width:100%; border-collapse:collapse; background:#ffffff; border-radius:10px; overflow:hidden; box-shadow:0 4px 10px rgba(0,0,0,0.05); font-size:14px;">
<caption>العمليات الصالحة وغير الصالحة لكل مقياس</caption>
<thead style="background:#f1f3f5;">
<tr>
<th scope="col" style="padding:14px 16px; text-align:right; font-weight:600;">المقياس</th>
<th scope="col" style="padding:14px 16px; text-align:right; font-weight:600;">عمليات صالحة</th>
<th scope="col" style="padding:14px 16px; text-align:right; font-weight:600;">عمليات غير صالحة</th>
</tr>
</thead>
<tbody>
<tr style="border-top:1px solid #e9ecef;">
<td style="padding:12px 16px;"><strong>الاسمي</strong></td>
<td style="padding:12px 16px;">المساواة، التكرار، النسب المئوية، المنوال</td>
<td style="padding:12px 16px;">المتوسط، الترتيب، نسبة قيمة إلى أخرى</td>
</tr>
<tr style="border-top:1px solid #e9ecef;">
<td style="padding:12px 16px;"><strong>الرتبي</strong></td>
<td style="padding:12px 16px;">الترتيب، الوسيط، المئينات</td>
<td style="padding:12px 16px;">فروق ذات معنى، نسبة قيمة إلى أخرى</td>
</tr>
<tr style="border-top:1px solid #e9ecef;">
<td style="padding:12px 16px;"><strong>الفتري</strong></td>
<td style="padding:12px 16px;">الجمع، الطرح، المتوسط</td>
<td style="padding:12px 16px;">نسبة ذات معنى بين القيم</td>
</tr>
<tr style="border-top:1px solid #e9ecef;">
<td style="padding:12px 16px;"><strong>النسبي</strong></td>
<td style="padding:12px 16px;">الجمع، الطرح، المتوسط، نسبة قيمة إلى أخرى</td>
<td style="padding:12px 16px;">لا شيء من هذه العمليات</td>
</tr>
</tbody>
</table>
</div>
</div>
</div>
</section>

<section class="section">
<div class="content-narrow">
<h2>أمثلة شائعة غير صالحة</h2>
<h3>1. حساب متوسط رموز الفئات</h3>
<p>لنفترض أن فئات المهن مرمّزة هكذا: 1 = معلم، 2 = مهندس، 3 = طبيب.</p>
<p>ليس لمتوسط هذه الرموز تفسير ذو معنى.</p>
<h3>2. حساب متوسط درجات الرضا الرتبية</h3>
<p>مستويات الرضا (من 1 إلى 5) رتبية. وقد لا يساوي الفرق بين 1 و2 الفرق بين 4 و5.</p>
<p>كثيرًا ما تُستعمل المتوسطات هنا، لكن يجب الحذر في تفسيرها.</p>
<h3>3. تفسير درجة الحرارة بالنسبة</h3>
<p>ليست <span dir="ltr" style="white-space:nowrap">20°C</span> «أسخن بمرتين» من <span dir="ltr" style="white-space:nowrap">10°C</span>، لأن مقياس سيلسيوس فتري وصفره اصطلاحي.</p>
<p>درجتا الحرارة نفسهما هما <span dir="ltr" style="white-space:nowrap">50°F</span> و<span dir="ltr" style="white-space:nowrap">68°F</span>، والنسبة بينهما 1.36 لا 2. وبالكلفن، وهو مقياس نسبي، هما <span dir="ltr" style="white-space:nowrap">283.15 K</span> و<span dir="ltr" style="white-space:nowrap">293.15 K</span>، والنسبة 1.04.</p>
</div>
</section>

<section class="section">
<div class="content-narrow">
<h2>لماذا تسمح البرمجيات بسوء الاستعمال؟</h2>
<p>تنفّذ البرمجيات الإحصائية عمليات عددية من دون فهم معنى المقياس.</p>
<p>إذا خُزّنت القيم الرتبية أعدادًا فستحسب البرمجيات المتوسطات والارتباطات تلقائيًا.</p>
<p>يعتمد التفسير الصالح على المحلل، لا على الأداة.</p>
</div>
</section>

<section class="section">
<div class="content-narrow">
<h2>المبدأ المفاهيمي</h2>
<p>القاعدة بسيطة:</p>
<p style="font-weight:600;">إمكان الحساب رياضيًا لا يضمن تفسيرًا ذا معنى.</p>
<p>يتطلب التفكير الإحصائي فهم ما تمثّله الأعداد قبل إجراء العمليات عليها.</p>
</div>
</section>

<section class="section">
<div class="content-narrow">
<h2>دراسة حالة: في أي عيادة المرضى أكثر رضا؟</h2>
<p>تطلب كل واحدة من عيادتين من 11 مريضًا تقييم زيارتهم.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="عدد المرضى الذين أعطوا كل إجابة في العيادتين">
<table style="display:table;min-width:0;white-space:normal">
<caption>الإجابات في العيادتين</caption>
<thead><tr><th scope="col">الإجابة</th><th scope="col">العيادة أ</th><th scope="col">العيادة ب</th></tr></thead>
<tbody>
<tr><td>سيئة جدًا</td><td>2</td><td>0</td></tr>
<tr><td>سيئة</td><td>1</td><td>2</td></tr>
<tr><td>مقبولة</td><td>1</td><td>6</td></tr>
<tr><td>جيدة</td><td>3</td><td>3</td></tr>
<tr><td>جيدة جدًا</td><td>4</td><td>0</td></tr>
</tbody>
</table>
</div>
<p>مع الرموز 1 و2 و3 و4 و5 يكون المتوسطان <span dir="ltr" style="white-space:nowrap">39/11 = 3.55</span> للعيادة أ و<span dir="ltr" style="white-space:nowrap">34/11 = 3.09</span> للعيادة ب. تبدو العيادة أ أفضل.</p>
<p>لنفترض الآن أن «سيئة جدًا» أسوأ بكثير من «سيئة»، ولنستعمل الرموز 1 و6 و7 و8 و9. ترتيب الإجابات لم يتغير. يصبح المتوسطان <span dir="ltr" style="white-space:nowrap">75/11 = 6.82</span> و<span dir="ltr" style="white-space:nowrap">78/11 = 7.09</span>. تبدو العيادة ب أفضل.</p>
<p>لا تتغير الإجابة الوسيطة: «جيدة» في العيادة أ و«مقبولة» في العيادة ب. فهي تستعمل الترتيب فقط.</p>
<div class="concept-box" id="esa-scale-lab" data-locale="ar" aria-labelledby="esa-scale-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-scale-title">مستكشف تفاعلي: غيّر الرموز يتغيّر الفائز</h3>
<p>أدخل رمزًا لكل إجابة. يجب أن تتزايد الرموز، لأن الترتيب هو المعلومة الوحيدة التي يقدمها المقياس الرتبي.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 110px">سيئة جدًا<input id="esa-scale-c1" type="number" min="0" max="100" step="1" value="1" style="display:block;width:100%;max-width:110px"></label>
<label style="flex:1 1 110px">سيئة<input id="esa-scale-c2" type="number" min="0" max="100" step="1" value="2" style="display:block;width:100%;max-width:110px"></label>
<label style="flex:1 1 110px">مقبولة<input id="esa-scale-c3" type="number" min="0" max="100" step="1" value="3" style="display:block;width:100%;max-width:110px"></label>
<label style="flex:1 1 110px">جيدة<input id="esa-scale-c4" type="number" min="0" max="100" step="1" value="4" style="display:block;width:100%;max-width:110px"></label>
<label style="flex:1 1 110px">جيدة جدًا<input id="esa-scale-c5" type="number" min="0" max="100" step="1" value="5" style="display:block;width:100%;max-width:110px"></label>
<button type="button" class="btn" id="esa-scale-stretch">الرموز 1، 6، 7، 8، 9</button>
<button type="button" class="btn btn-outline" id="esa-scale-reset">الرموز 1، 2، 3، 4، 5</button>
</div>
<p id="esa-scale-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="متوسط الرموز والإجابة الوسيطة في العيادتين">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>النتائج مع الرموز المختارة</caption>
<thead><tr><th scope="col">العيادة</th><th scope="col">متوسط الرموز</th><th scope="col">الإجابة الوسيطة</th></tr></thead>
<tbody id="esa-scale-table"></tbody>
</table>
</div>
</div>
<script src="/js/scale-coding-lab.js" defer></script>
</div>
</section>

<section class="section">
<div class="content-narrow">
<h2>متى يمكن أن يتغير الفائز؟</h2>
<p>قارن عدد المرضى الذين أعطوا كل إجابة أو إجابة أدنى منها. الأعداد التراكمية في العيادة أ هي 2 و3 و4 و7 و11، وفي العيادة ب هي 0 و2 و8 و11 و11.</p>
<p>لدى العيادة أ مرضى أكثر في أدنى المقياس (2 مقابل 0)، ومرضى أقل عند «مقبولة» أو ما دونها (4 مقابل 8). تتقاطع الأعداد التراكمية، لذلك يحدد اختيار الرموز أي المتوسطين أكبر.</p>
<p>إذا لم تتقاطع الأعداد التراكمية أبدًا كانت إحدى المجموعتين مساوية للأخرى أو أعلى منها عند كل مستوى، ولا تستطيع أي رموز متزايدة أن تعكس ترتيب المتوسطين. لا يحتاج هذا الفحص إلا إلى ترتيب الإجابات.</p>
</div>
</section>

<section class="section section-soft">
<div class="content-narrow">
<h2>الفكرة التي ينبغي تذكّرها</h2>
<p>ليس لكل حساب عددي معنى. فمقياس القياس يحدد المقارنات والعمليات الصالحة.</p>
</div>
</section>

<section class="section section-next">
<div class="content-narrow">
<h2>ملخص بسيط</h2>
<p>يسمح المقياس الاسمي بالتصنيف، والرتبي بالترتيب، والفتري بفروق ذات معنى، والنسبي بنسب ذات معنى. وتجاوز هذه الحدود يؤدي إلى تحليل غير صالح.</p>
</div>
</section>

<section class="section section-next">
<div class="content-narrow">
<h2>ما الذي يأتي بعد ذلك؟</h2>
<p>يقدّم الدرس التالي <strong>المجتمعات</strong>، ويشرح لماذا يكون المجتمع في الغالب مفهومًا نظريًا، ونادرًا ما يُشاهَد كاملًا، ويحتل مكانًا مركزيًا في الاستدلال الإحصائي.</p>
<a class="btn btn-primary" href="/ar/foundations/populations/">التالي: المجتمعات ←</a>
</div>
</section>
