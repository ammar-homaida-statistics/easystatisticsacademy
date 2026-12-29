---
layout: default
title: "الرسوم المضللة"
description: "درس عربي في الرسوم المضللة: المحاور المقطوعة والمقاييس غير المتساوية والأبعاد الثلاثية وانتقاء البيانات، مع مستكشف تفاعلي."
permalink: /ar/descriptive/visualization/misleading-graphs/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-misleading-graphs
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">التفكير النقدي</span></div>
<h1>الرسوم المضللة</h1>
{% include lab-noscript.html %}
<p class="lead">الرسوم أدوات قوية لإيصال المعلومات، لكنها قد تعطي أيضًا انطباعات خاطئة.</p>
<p class="lead">ينتج بعض الرسوم المضللة من أخطاء غير مقصودة، ويُصمَّم بعضها للتأثير في الآراء. وعلى الإحصائي الجيد أن يتعلم التعرف على النوعين.</p>
<p><a href="/descriptive/visualization/misleading-graphs/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/time-series-line-charts/">الدرس السابق: السلاسل الزمنية والمخططات الخطية</a></p>
</div></section>
<section><div class="content-narrow">
<h2>لماذا تهمّ الرسوم المضللة؟</h2>
<p>يفهم معظم الناس المعلومات بصريًا.</p>
<p>ولأن الرسوم تُقرأ بسرعة، كثيرًا ما يقبل القراء الانطباع البصري دون تحليل متأنٍّ.</p>
<p>لذلك قد يؤثر رسم سيئ التصميم في الاستنتاجات حتى عندما تكون البيانات صحيحة.</p>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>قد يكون الرسم صحيحًا من الناحية التقنية ويعطي مع ذلك انطباعًا مضللًا.</p>
</div>
<h2>ينبغي أن تُعلِم الرسوم لا أن تتلاعب</h2>
<p>غرض الرسم الإحصائي إيصال المعلومات بدقة.</p>
<p>ينبغي للرسم أن:</p>
<ul class="bullets">
<li>يمثّل البيانات بأمانة</li>
<li>يحافظ على العلاقات المهمة</li>
<li>يدعم الفهم</li>
<li>يتجنب المبالغة</li>
</ul>
<p>عندما تُهمل هذه المبادئ تصبح الرسوم مضللة.</p>
<h2>أسلوب مضلل رقم 1: المحاور المقطوعة</h2>
<p>من أكثر المشكلات شيوعًا ألا يبدأ محور مخطط الأعمدة من الصفر.</p>
<p>انظر إلى القيمتين:</p>
<ul class="bullets">
<li>95</li>
<li>100</li>
</ul>
<p>الفرق صغير نسبيًا.</p>
<p>لكن إذا بدأ مخطط الأعمدة من 90 بدل 0، فقد يبدو الفرق المرئي هائلًا.</p>
<img src="{{ 'descriptive/images/truncated-axis-comparison.png' | relative_url }}" width="1000" height="500"
alt="أثر قطع محور الرسم"
style="margin-top:15px; max-width:100%; height:auto;">
<p>قد تبدو البيانات نفسها مختلفة جدًا بحسب نقطة بداية المحور.</p>
<section class="concept-box" id="esa-truncated-axis-lab" aria-labelledby="esa-axis-heading" style="max-width:100%;min-width:0;overflow-wrap:anywhere" data-locale="ar">
<h3 id="esa-axis-heading">مستكشف تفاعلي للرسوم المضللة</h3>
<p>يعرض الرسمان <strong>القيم نفسها تمامًا</strong>، ولا تتغير إلا نقطة بداية المحور الرأسي. البدء من الصفر هو المعيار عند مقارنة أطوال الأعمدة. وقد يضخّم قطع المحور الفرق الظاهر بينها.</p>
<div class="esa-axis-inputs">
<label for="esa-axis-a">القيمة A
<input dir="ltr" id="esa-axis-a" type="number" min="0" max="1000" step="any" value="95">
</label>
<label for="esa-axis-b">القيمة B
<input dir="ltr" id="esa-axis-b" type="number" min="0" max="1000" step="any" value="100">
</label>
<label for="esa-axis-baseline">بداية المحور المقطوع
<input dir="ltr" id="esa-axis-baseline" type="number" min="0" max="1000" step="any" value="90">
</label>
<button id="esa-axis-reset" class="btn btn-outline" type="button">إعادة ضبط المثال</button>
</div>
<p role="alert" id="esa-axis-error" hidden></p>
<div id="esa-axis-result" role="status" aria-live="polite">
<p><strong>الفرق المطلق الفعلي:</strong> <output id="esa-axis-difference" dir="ltr">5</output>. <strong>الفرق نسبةً إلى القيمة الأصغر:</strong> <output id="esa-axis-relative">5.26%</output>. <strong>نسبة ارتفاعي العمودين الظاهرين في الرسم المقطوع:</strong> <output id="esa-axis-apparent">2.00×</output>.</p>
<div class="esa-axis-charts">
<figure><figcaption>بداية من الصفر (0)</figcaption><svg dir="ltr" id="esa-axis-zero-chart"></svg></figure>
<figure><figcaption>البداية المعدَّلة</figcaption><svg dir="ltr" id="esa-axis-truncated-chart"></svg></figure>
</div>
</div>
<p class="muted-mini"><strong>مهم:</strong> تقيس نسبة الارتفاعين الجزأين الظاهرين من العمودين فقط، و<em>ليست</em> نسبة القيمتين الأصليتين. ويجب أن يبيّن مخطط الأعمدة المقطوع بوضوح أن محوره لا يبدأ من الصفر. ولمقارنة المقادير يكون مخطط الأعمدة الذي يبدأ من الصفر أكثر أمانة عمومًا. يستعمل هذا الدرس قيمًا غير سالبة من 0 إلى 1,000.</p>
</section>
<style>
#esa-truncated-axis-lab .esa-axis-inputs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr));gap:12px;align-items:end;margin:16px 0}
#esa-truncated-axis-lab label{display:block;font-weight:600}
#esa-truncated-axis-lab input{display:block;box-sizing:border-box;width:100%;min-width:0;padding:10px;background:var(--surface);color:var(--text);border:1px solid var(--border-strong);border-radius:8px;font:inherit}
#esa-truncated-axis-lab input:focus-visible,#esa-truncated-axis-lab button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#esa-truncated-axis-lab .esa-axis-charts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,245px),1fr));gap:12px}
#esa-truncated-axis-lab figure{min-width:0;margin:0;padding:10px;border:1px solid var(--border-strong);border-radius:8px}
#esa-truncated-axis-lab figcaption{text-align:center;font-weight:600}
#esa-truncated-axis-lab svg{display:block;width:100%;height:auto;max-width:340px;margin:auto}
#esa-axis-error{color:#b42318;font-weight:650}
</style>
<script src="{{ '/js/misleading-graphs-explorer.js' | relative_url }}" defer></script>
<div class="example-box">
<strong>تحذير:</strong>
<p>قد تضخّم المحاور المقطوعة الفروق الصغيرة كثيرًا.</p>
</div>
<p>تخص هذه القاعدة الأعمدة، لأن القراء يقارنون أطوالها. أما المخططات الخطية ومخططات الانتشار فتُظهر المواضع والميول، ولذلك يجوز أن يبدأ محورها من قيمة أخرى، بشرط أن يكون المحور معنونًا بوضوح.</p>
<h2>أسلوب مضلل رقم 2: مقاييس غير متساوية</h2>
<img src="{{ 'descriptive/images/unequal-scale-example.png' | relative_url }}" width="1000" height="500"
alt="مثال على مقاييس غير متساوية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>ينبغي أن يكون للمسافات المتساوية على المحور المعنى نفسه على امتداده كله.</p>
<p>تحدث المشكلات عندما:</p>
<ul class="bullets">
<li>تكون الفترات غير منتظمة</li>
<li>يكون التباعد غير متسق</li>
<li>تُضغط القيم أو تُمدَّد من دون أي تنبيه</li>
</ul>
<p>ولا يُعدّ المحور اللوغاريتمي خطأ من هذا النوع. فالمسافات المتساوية عليه تُظهر نسبًا متساوية، كما في <span dir="ltr" style="white-space:nowrap">1, 10, 100</span>. وهو يناسب معدلات النمو والبيانات التي تمتد عبر عدة رتب مقدارية، بشرط أن يُذكر بوضوح أن المحور لوغاريتمي.</p>
<p>قد تشوّه المقاييس غير المتساوية الاتجاهات الظاهرة.</p>
<h2>أسلوب مضلل رقم 3: محاور زمنية مشوّهة</h2>
<img src="{{ 'descriptive/images/distorted-time-axis.png' | relative_url }}" width="1000" height="500"
alt="مثال على محور زمني مشوّه"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تتطلب رسوم السلاسل الزمنية تباعدًا دقيقًا.</p>
<p>مثال:</p>
<ul class="bullets">
<li>يناير</li>
<li>فبراير</li>
<li>مارس</li>
<li>ديسمبر</li>
</ul>
<p>إذا عُرضت هذه الأشهر بتباعد متساوٍ، فقد يفترض القراء خطأً أن الفترات الزمنية متساوية.</p>
<h2>أسلوب مضلل رقم 4: التأثيرات الثلاثية الأبعاد</h2>
<img src="{{ 'descriptive/images/3d-vs-2d-chart.png' | relative_url }}" width="1000" height="500"
alt="رسم ثلاثي الأبعاد مقابل رسم ثنائي الأبعاد"
style="margin-top:15px; max-width:100%; height:auto;">
<p>كثيرًا ما تبدو الرسوم الثلاثية الأبعاد مبهرة، لكنها قد تشوّه الإدراك.</p>
<p>من المشكلات:</p>
<ul class="bullets">
<li>قيم مخفية</li>
<li>نسب مشوّهة</li>
<li>مقارنات صعبة</li>
</ul>
<p>في التواصل الإحصائي تكون الرسوم البسيطة الثنائية الأبعاد أفضل عادةً.</p>
<h2>أسلوب مضلل رقم 5: الرسوم الزخرفية</h2>
<img src="{{ 'descriptive/images/pictograph-example.png' | relative_url }}" width="1000" height="500"
alt="مثال على رسم تصويري زخرفي"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تُستبدل الأعمدة أحيانًا بصور أو أيقونات.</p>
<p>فقد يستعمل الرسم مثلًا صور نقود أو بيوت أو أشخاص.</p>
<p>كثيرًا ما تشوّه هذه التصاميم الفروق الظاهرة لأن الارتفاع والمساحة يتغيران معًا.</p>
<p>تسمى هذه الرسوم أحيانًا <strong>رسومًا تصويرية</strong> (pictographs).</p>
<h2>أسلوب مضلل رقم 6: الدقة المفرطة</h2>
<p>قد يوحي عرض منازل عشرية كثيرة بدقة غير واقعية.</p>
<p>مثال:</p>
<div class="example-box">
<p>27.843917%</p>
</div>
<p>في حالات كثيرة يكون عرض:</p>
<div class="example-box">
<p>27.8%</p>
</div>
<p>أكثر فعالية في إيصال المعلومة.</p>
<h2>أسلوب مضلل رقم 7: غياب السياق</h2>
<img src="{{ 'descriptive/images/missing-context-graph.png' | relative_url }}" width="1000" height="500"
alt="رسم دون تسميات أو سياق"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تحتاج الرسوم إلى سياق.</p>
<p>دون عناوين أو تسميات أو وحدات أو أحجام عيّنات يصعب التفسير.</p>
<p>ينبغي أن يعرف القراء دائمًا:</p>
<ul class="bullets">
<li>ما الذي يُقاس</li>
<li>كيف قيس</li>
<li>ما المجتمع الممثَّل</li>
</ul>
<h2>أسلوب مضلل رقم 8: انتقاء البيانات</h2>
<img src="{{ 'descriptive/images/cherry-picking-example.png' | relative_url }}" width="1000" height="500"
alt="مثال على انتقاء البيانات"
style="margin-top:15px; max-width:100%; height:auto;">
<p>لا تُعرض أحيانًا إلا مشاهدات مختارة.</p>
<p>قد يعطي حذف البيانات غير المريحة انطباعًا خاطئًا.</p>
<p>مثال:</p>
<ul class="bullets">
<li>عرض السنوات المواتية فقط</li>
<li>استبعاد الفترات غير المعتادة</li>
<li>حذف المشاهدات المخالفة</li>
</ul>
<p>تُعرف هذه الممارسة باسم <strong>الانتقاء المتحيز</strong> (cherry-picking).</p>
<h2>أسلوب مضلل رقم 9: نوع رسم خاطئ</h2>
<img src="{{ 'descriptive/images/wrong-graph-type-example.png' | relative_url }}" width="1000" height="500"
alt="نوع رسم خاطئ مقابل نوع مناسب"
style="margin-top:15px; max-width:100%; height:auto;">
<p>حتى الرسم المبني بإتقان قد يضلل إذا كان نوعه خاطئًا.</p>
<p>أمثلة:</p>
<ul class="bullets">
<li>مخطط دائري بفئات كثيرة</li>
<li>مخطط أعمدة لتوزيعات متصلة</li>
<li>مخطط خطي لفئات غير مرتبة</li>
<li>مخطط انتشار لمتغيرات فئوية</li>
</ul>
<p>مطابقة نوع الرسم لنوع البيانات أمر أساسي.</p>
<h2>أسلوب مضلل رقم 10: تجاهل حجم العيّنة</h2>
<img src="{{ 'descriptive/images/sample-size-matters.png' | relative_url }}" width="900" height="400"
alt="نسب مئوية متطابقة بأحجام عيّنات مختلفة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>قد تخدع النسب المئوية وحدها.</p>
<p>مثال:</p>
<ul class="bullets">
<li>90% من 10 أشخاص</li>
<li>90% من 10,000 شخص</li>
</ul>
<p>النسبتان متطابقتان، لكن موثوقية المعلومات تختلف كثيرًا.</p>
<h2>سؤال مفيد</h2>
<p>كلما رأيت رسمًا، اسأل:</p>
<div class="example-box">
<p>«ما الانطباع الذي يحاول هذا الرسم أن يعطيه؟»</p>
</div>
<p>ثم افحص هل تدعم البيانات فعلًا ذلك الانطباع.</p>
<div class="concept-box">
<strong>قائمة فحص نقدية للرسم:</strong>
<ul class="bullets">
<li>هل يبدأ المحور من قيمة مناسبة؟</li>
<li>هل تباعد المقاييس متسق، وهل ذُكر أن المحور لوغاريتمي إن كان كذلك؟</li>
<li>هل التسميات والوحدات موجودة؟</li>
<li>هل نوع الرسم مناسب؟</li>
<li>هل حُذفت معلومات مهمة؟</li>
<li>هل يحاول الرسم الإقناع بدل الإعلام؟</li>
</ul>
</div>
<h2>كيف يقرأ الإحصائيون الرسوم؟</h2>
<p>نادرًا ما يقبل الإحصائيون ذوو الخبرة رسمًا كما يبدو.</p>
<p>بل يفحصون:</p>
<ul class="bullets">
<li>المحاور</li>
<li>المقاييس</li>
<li>التسميات</li>
<li>الوحدات</li>
<li>حجم العيّنة</li>
<li>نوع الرسم</li>
<li>المعلومات الناقصة</li>
</ul>
<p>يمنع الفحص المتأني كثيرًا من أخطاء التفسير.</p>
<h2>ممارسة إحصائية جيدة</h2>
<p>عند إنشاء الرسوم:</p>
<ul class="bullets">
<li>استعمل مقاييس مناسبة</li>
<li>ضع تسميات واضحة</li>
<li>تجنب الزخرفة غير الضرورية</li>
<li>اختر نوع الرسم الصحيح</li>
<li>قدّم السياق</li>
<li>مثّل البيانات بأمانة</li>
</ul>
<p>ينبغي أن يكون الهدف دائمًا الوضوح لا الإقناع.</p>
<h2>التمثيل البياني والأخلاقيات الإحصائية</h2>
<p>يتطلب التواصل الإحصائي الأخلاقي الأمانة.</p>
<p>ينبغي أن يساعد الرسم القراء على فهم الواقع، لا أن يتلاعب بإدراكهم.</p>
<p>ينطبق هذا المبدأ على البحث والصحافة والأعمال والحكومة واتخاذ القرارات اليومية.</p>
<h2>التطبيق في SPSS</h2>
<div class="example-box">
<p>يتيح SPSS تعديلًا واسعًا للرسوم. وعند تحرير رسوم SPSS تحقق دائمًا من أن:</p>
<ul class="bullets">
<li>مقاييس المحاور مناسبة</li>
<li>التسميات كاملة</li>
<li>التأثيرات البصرية لا تشوّه التفسير</li>
</ul>
</div>
<div class="example-box">
<strong>المبدأ الختامي:</strong>
<p>ينبغي أن يساعد الرسم القراء على فهم البيانات، لا أن يقنعهم باستنتاج محدد مسبقًا.</p>
</div>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يمكن للرسوم أن تؤثر في التفسير تأثيرًا قويًا</li>
<li>قد تنتج الرسوم المضللة من تصميم سيئ أو من تلاعب مقصود</li>
<li>المحاور المقطوعة مصدر شائع للتشويه في مخططات الأعمدة</li>
<li>قد تعطي المقاييس غير المتسقة والمحاور الزمنية المشوّهة انطباعات خاطئة</li>
<li>كثيرًا ما تقلّل التأثيرات الثلاثية الأبعاد والرسوم الزخرفية الدقة</li>
<li>قد يضلل اختيار نوع رسم خاطئ القراء</li>
<li>يعطي التمثيل البياني الجيد الأولوية للوضوح والدقة والأمانة</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/time-series-line-charts/">→ السابق: السلاسل الزمنية والمخططات الخطية</a>
<a class="btn" href="/ar/descriptive/visualization/choosing-the-right-graph/">التالي: اختيار الرسم الصحيح ←</a>
</div>
</div></section>
