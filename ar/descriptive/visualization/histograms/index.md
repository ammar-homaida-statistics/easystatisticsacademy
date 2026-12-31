---
layout: default
title: "المدرّجات التكرارية"
seo_title: "المدرّجات التكرارية: الفترات والشكل والتفسير"
description: "درس عربي في المدرّجات التكرارية: الفترات وأطوالها، والكثافة عند اختلاف الأطوال، والشكل والالتواء، مع مستكشف تفاعلي لعدد الفترات."
permalink: /ar/descriptive/visualization/histograms/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-histograms
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">بيانات عددية</span></div>
<h1>المدرّجات التكرارية</h1>
{% include lab-noscript.html %}
<p class="lead">المدرّجات التكرارية من أهم الأدوات لفهم البيانات العددية.</p>
<p class="lead">تقارن مخططات الأعمدة الفئات، أما المدرّجات التكرارية فتكشف شكل التوزيع، وتساعدنا على معرفة أين تقع المشاهدات، وما مدى تشتتها، وهل توجد أنماط غير معتادة.</p>
<p><a href="/descriptive/visualization/histograms/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/pie-charts/">الدرس السابق: المخططات الدائرية</a></p>
</div></section>
<section><div class="content-narrow">
<h2>ما المدرّج التكراري؟</h2>
<p><strong>المدرّج التكراري</strong> رسم يُستعمل لعرض توزيع بيانات عددية.</p>
<p>بدل عرض القيم المفردة، تُجمع المشاهدات في فترات تسمى <strong>bins</strong> أو <strong>فئات</strong>.</p>
<p>عندما تتساوى أطوال الفترات كلها، يمكن أن يُظهر ارتفاع كل عمود تكرار المشاهدات داخل تلك الفترة.</p>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>تُظهر المدرّجات التكرارية كيف تتوزع القيم العددية على الفترات.</p>
<p>تستعمل المدرّجات التكرارية أعمدة، لكنها تختلف جوهريًا عن مخططات الأعمدة. فهي تعرض توزيعات قيم عددية، بينما تقارن مخططات الأعمدة الفئات.</p>
</div>
<div class="concept-box">
<strong>ملاحظة مهمة:</strong>
<p>تظهر خصائص مهمة كثيرة للبيانات في المدرّج التكراري قبل حساب أي ملخص عددي.</p>
</div>
<h2>لماذا تهمّ المدرّجات التكرارية؟</h2>
<p>قد يكون النظر إلى القيم العددية الخام مرهقًا.</p>
<p>يلخّص المدرّج التكراري مئات المشاهدات أو آلافها في تمثيل مرئي للتوزيع.</p>
<p>وهذا يتيح لنا أن نرى:</p>
<ul class="bullets">
<li>أين تقع معظم المشاهدات</li>
<li>ما مدى تشتت القيم</li>
<li>هل توجد عدة قمم</li>
<li>هل توجد قيم شاذة</li>
<li>هل التوزيع متماثل أم ملتوٍ</li>
</ul>
<h2>مثال: درجات امتحان</h2>
<p>لنفترض أن درجات امتحان جُمعت في فترات:</p>
<div class="table-wrap">
<table>
<caption>درجات الامتحان حسب الفترة</caption>
<thead>
<tr>
<th scope="col">مدى الدرجات</th>
<th scope="col">التكرار</th>
</tr>
</thead>
<tbody>
<tr>
<td><span dir="ltr">40–49</span></td>
<td>2</td>
</tr>
<tr>
<td><span dir="ltr">50–59</span></td>
<td>5</td>
</tr>
<tr>
<td><span dir="ltr">60–69</span></td>
<td>10</td>
</tr>
<tr>
<td><span dir="ltr">70–79</span></td>
<td>15</td>
</tr>
<tr>
<td><span dir="ltr">80–89</span></td>
<td>12</td>
</tr>
<tr>
<td><span dir="ltr">90–99</span></td>
<td>6</td>
</tr>
</tbody>
</table>
</div>
<p>يحوّل المدرّج التكراري هذا الجدول إلى عرض مرئي لتوزيع الدرجات.</p>
<h2>مثال على مدرّج تكراري</h2>
<img src="{{ 'descriptive/images/exam-scores-histogram.png' | relative_url }}" width="900" height="500"
alt="مدرّج تكراري لدرجات الامتحان"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يحدد أطول عمود الفترة التي تحتوي على أكبر عدد من المشاهدات.</p>
<h2>المدرّجات التكرارية تختلف عن مخططات الأعمدة</h2>
<p>قد تتشابه المدرّجات التكرارية ومخططات الأعمدة في المظهر، لكن لكل منهما غرضًا مختلفًا.</p>
<div class="table-wrap">
<table>
<caption>مقارنة المدرّجات التكرارية ومخططات الأعمدة</caption>
<thead>
<tr>
<th scope="col">المدرّج التكراري</th>
<th scope="col">مخطط الأعمدة</th>
</tr>
</thead>
<tbody>
<tr>
<td>بيانات عددية</td>
<td>بيانات فئوية</td>
</tr>
<tr>
<td>شكل التوزيع</td>
<td>مقارنة الفئات</td>
</tr>
<tr>
<td>فترات (bins)</td>
<td>فئات</td>
</tr>
<tr>
<td>أعمدة متلاصقة</td>
<td>أعمدة متباعدة</td>
</tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/histogram-vs-bar-chart.png' | relative_url }}" width="1000" height="500"
alt="مدرّج تكراري مقارنًا بمخطط أعمدة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يستعمل كلاهما الأعمدة، لكن المدرّجات التكرارية تعرض توزيعات عددية بينما تقارن مخططات الأعمدة الفئات.</p>
<h2>فهم الفترات</h2>
<p>تجمع المدرّجات التكرارية القيم المتقاربة معًا.</p>
<p>تسمى هذه المجموعات فترات (bins).</p>
<p>مثال:</p>
<ul class="bullets">
<li><span dir="ltr">0–9</span></li>
<li><span dir="ltr">10–19</span></li>
<li><span dir="ltr">20–29</span></li>
<li><span dir="ltr">30–39</span></li>
</ul>
<p>اختيار أطوال الفترات جزء مهم من بناء المدرّج التكراري.</p>
<p>قد تعطي أطوال الفترات المختلفة مدرّجات تكرارية مختلفة المظهر جدًا، حتى عندما تبقى البيانات نفسها دون تغيير.</p>
<section id="esa-histogram-lab" class="example-box" aria-labelledby="esa-histogram-title" data-locale="ar">
<h2 id="esa-histogram-title">مستكشف تفاعلي: المدرّج التكراري وطول الفترة</h2>
<p>هذه الدرجات الخام مجموعة بيانات توضيحية مستقلة، <strong>لم يُعَد بناؤها</strong> من جدول التكرار المجمّع السابق. غيّر عدد الفترات لتقارن ملخصات مختلفة للبيانات نفسها.</p>
<label for="esa-histogram-data"><strong>المشاهدات العددية الخام</strong> (مفصولة بفواصل)</label>
<textarea dir="ltr" id="esa-histogram-data" spellcheck="false" rows="3">42, 48, 54, 56, 59, 61, 62, 63, 67, 69, 70, 72, 73, 75, 78, 79, 82, 84, 87, 93</textarea>
<div class="esa-histogram-controls">
<label>عدد الفترات <input dir="ltr" id="esa-histogram-bins" type="number" min="2" max="12" step="1" value="5"></label>
<button type="button" class="btn btn-outline" id="esa-histogram-reset">إعادة ضبط مثال المدرّج</button>
</div>
<p role="alert" id="esa-histogram-error" hidden></p>
<svg dir="ltr" id="esa-histogram-chart" viewBox="0 0 460 270" width="460" height="270"
role="img" aria-label="مدرّج تكراري بفترات متساوية الطول لعشرين مشاهدة عددية">
<line x1="45" y1="218" x2="425" y2="218" stroke="currentColor"></line>
<line x1="45" y1="218" x2="45" y2="22" stroke="currentColor"></line>
<text x="20" y="22" fill="currentColor" font-size="12">n</text>
<text x="425" y="261" text-anchor="end" fill="currentColor" font-size="12">الدرجة</text>
<g id="esa-histogram-bars"></g>
</svg>
<div role="status" aria-live="polite" aria-atomic="true">
<p>عدد المشاهدات: <output id="esa-histogram-n">20</output>. طول الفترة: <output id="esa-histogram-width">10.2000</output>. مجموع تكرارات الفترات: <output id="esa-histogram-sum">20</output>.</p>
</div>
<div class="table-wrap">
<table>
<caption>الفترات وتكراراتها</caption>
<thead><tr><th scope="col">الفترة العددية</th><th scope="col">التكرار</th></tr></thead>
<tbody id="esa-histogram-frequency-table"></tbody>
</table>
</div>
<p class="muted-mini">لكل الفترات الطول نفسه. تشمل كل فترة حدّها الأدنى ولا تشمل حدّها الأعلى، إلا الفترة الأخيرة فهي تشمل أيضًا أكبر قيمة في العيّنة. وتُعرض المشاهدات المتطابقة في فترة متمركزة حولها طولها واحد. وتتلاصق الأعمدة لأن الفترات متجاورة.</p>
</section>
<style>
#esa-histogram-lab{max-width:100%;min-width:0;box-sizing:border-box;overflow-wrap:anywhere}
#esa-histogram-lab label{display:flex;flex-direction:column;gap:6px;min-width:0}
#esa-histogram-lab textarea,#esa-histogram-lab input{width:100%;max-width:100%;min-width:0;box-sizing:border-box;font:inherit;padding:8px}
#esa-histogram-lab .esa-histogram-controls{display:flex;flex-wrap:wrap;align-items:end;gap:12px;margin:12px 0}
#esa-histogram-lab .esa-histogram-controls label{flex:0 1 180px}
#esa-histogram-lab svg{display:block;width:100%;height:auto;max-width:540px;margin:12px auto}
#esa-histogram-lab [hidden]{display:none!important}
#esa-histogram-lab p{margin:11px 0}
</style>
<script src="/js/histogram-bin-lab.js" defer></script>
<h2>عندما تختلف أطوال الفترات</h2>
<p>يحكم القراء على العمود بمساحته. ومع الفترات المتساوية يعطي الارتفاع والمساحة المعنى نفسه. أما مع الفترات غير المتساوية فاستعمال التكرارات ارتفاعاتٍ مضلّل، ولذلك ينبغي أن يكون الارتفاع هو الكثافة:</p>
<div class="formula-box">الكثافة = نسبة المشاهدات ÷ طول الفترة</div>
<p>خذ درجات الامتحان الخمسين (50) من الجدول أعلاه، وادمج الفترتين الأخيرتين في فترة واحدة طولها 20:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="التكرار والكثافة لثلاث فترات من درجات الامتحان">
<table style="display:table;min-width:0;white-space:normal">
<caption>ثلاث من الفترات بعد الدمج</caption>
<thead><tr><th scope="col">الدرجات</th><th scope="col">الطول</th><th scope="col">التكرار</th><th scope="col">الكثافة</th></tr></thead>
<tbody>
<tr><th scope="row"><span dir="ltr">60–69</span></th><td>10</td><td>10</td><td>0.020</td></tr>
<tr><th scope="row"><span dir="ltr">70–79</span></th><td>10</td><td>15</td><td>0.030</td></tr>
<tr><th scope="row"><span dir="ltr">80–99</span></th><td>20</td><td>18</td><td>0.018</td></tr>
</tbody>
</table>
</div>
<p>بحسب التكرار تكون الفترة <span dir="ltr">80–99</span> صاحبة أطول عمود. أما بحسب الكثافة فهي أدنى من <span dir="ltr">70–79</span>، لأن طلابها وعددهم 18 موزعون على ضعف الطول: <span dir="ltr">18 ÷ 50 ÷ 20 = 0.018</span>. وعلى مقياس الكثافة يكون مجموع مساحات الأعمدة كلها 1، وهذا ما يجعل المدرّج التكراري قابلًا للمقارنة مع <a href="/ar/descriptive/visualization/density-curves/">منحنى الكثافة</a>.</p>
<h2>فترات أقل من اللازم</h2>
<p>إذا كانت الفترات قليلة جدًا، فقد تختفي بنية مهمة.</p>
<p>يصبح المدرّج التكراري مبسّطًا أكثر من اللازم وقد يخفي أنماطًا ذات معنى.</p>
<h2>فترات أكثر من اللازم</h2>
<img src="{{ 'descriptive/images/bin-width-comparison.png' | relative_url }}" width="1000" height="500"
alt="فترات أقل من اللازم مقابل فترات أكثر من اللازم"
style="margin-top:15px; max-width:100%; height:auto;">
<p>إذا كانت الفترات كثيرة جدًا، يمتلئ الرسم بالضجيج.</p>
<p>وقد يبدو التباين العشوائي أهم مما هو عليه.</p>
<p>يوازن المدرّج التكراري الجيد بين التفصيل والبساطة.</p>
<h2>ما الذي تكشفه المدرّجات التكرارية؟</h2>
<p>تساعد المدرّجات التكرارية على تحديد عدة خصائص مهمة للتوزيع.</p>
<div class="grid grid-2">
<div class="card">
<h3>المركز</h3>
<p>أين تقع معظم المشاهدات.</p>
</div>
<div class="card">
<h3>التشتت</h3>
<p>ما مدى تباعد القيم.</p>
</div>
<div class="card">
<h3>الشكل</h3>
<p>متماثل أو ملتوٍ أو متعدد المنوال.</p>
</div>
<div class="card">
<h3>القيم الشاذة</h3>
<p>مشاهدات غير معتادة بعيدة عن معظم البيانات.</p>
</div>
</div>
<h2>التوزيعات المتماثلة</h2>
<p>تبدو بعض المدرّجات التكرارية متوازنة حول مركز.</p>
<p>في التوزيع المتماثل:</p>
<ul class="bullets">
<li>يتشابه الجانبان الأيسر والأيمن</li>
<li>يظهر المركز بوضوح</li>
<li>تقع القيم المتطرفة على الجانبين</li>
</ul>
<p>كثير من القياسات الطبيعية متماثلة تقريبًا.</p>
<h2>التوزيعات الملتوية</h2>
<img src="{{ 'descriptive/images/symmetric-vs-skewed-histograms.png' | relative_url }}" width="1000" height="500"
alt="مدرّجات تكرارية متماثلة وملتوية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>ليست كل التوزيعات متماثلة.</p>
<p>قد يكون للمدرّج التكراري:</p>
<ul class="bullets">
<li>ذيل طويل إلى اليمين (ملتوٍ نحو اليمين)</li>
<li>ذيل طويل إلى اليسار (ملتوٍ نحو اليسار)</li>
</ul>
<p>بيانات الدخل مثال معروف على توزيع ملتوٍ نحو اليمين.</p>
<h2>قمم متعددة</h2>
<img src="{{ 'descriptive/images/bimodal-histogram.png' | relative_url }}" width="900" height="500"
alt="مدرّج تكراري بعدة قمم"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تحتوي بعض المدرّجات التكرارية على أكثر من قمة.</p>
<p>قد يشير ذلك إلى:</p>
<ul class="bullets">
<li>عدة مجموعات في البيانات</li>
<li>مجتمعات مختلفة جُمعت معًا</li>
<li>بنية كامنة تستحق البحث</li>
</ul>
<p>كثيرًا ما تكشف المدرّجات التكرارية أنماطًا لا تكشفها الإحصاءات الملخّصة.</p>
<h2>المدرّجات التكرارية والقيم الشاذة</h2>
<p>قد تظهر القيم الشاذة أعمدةً معزولة منفصلة عن معظم التوزيع.</p>
<p>لكن المدرّجات التكرارية أداة فحص أولي فقط. وينبغي بحث المشاهدات غير المعتادة قبل تصنيفها قيمًا شاذة.</p>
<p>كشف المشاهدات غير المعتادة من أهم فوائد التمثيل البياني.</p>
<h2>المدرّجات التكرارية والتفكير الإحصائي</h2>
<p>تشجع المدرّجات التكرارية الإحصائيين على التفكير في التوزيعات لا في المشاهدات المفردة.</p>
<p>يقوم جزء كبير من الإحصاء الحديث على فهم سلوك التوزيعات.</p>
<h2>المدرّجات التكرارية والإحصاءات الملخّصة</h2>
<p>قد يتشابه المتوسط والانحراف المعياري لمجموعتي بيانات بينما يختلف شكلا مدرّجيهما كثيرًا.</p>
<p>لذلك تكون رؤية التوزيع غالبًا بأهمية حساب الملخصات العددية.</p>
<h2>تطبيقات المدرّجات التكرارية</h2>
<p>تُستعمل المدرّجات التكرارية على نطاق واسع في:</p>
<ul class="bullets">
<li>الدراسات البحثية</li>
<li>ضبط الجودة</li>
<li>تحليلات الأعمال</li>
<li>الطب</li>
<li>الهندسة</li>
<li>تعلّم الآلة</li>
</ul>
<p>وهي من أهم الرسوم في الإحصاء كله.</p>
<div class="concept-box">
<strong>الخلاصة الأساسية:</strong>
<p>تساعد المدرّجات التكرارية الإحصائيين على التفكير في التوزيعات، وفهم التوزيعات محور التفكير الإحصائي.</p>
</div>
<h2>اختياري: إنشاء المدرّجات التكرارية في SPSS</h2>
<ul class="bullets">
<li><span dir="ltr">Graphs → Chart Builder</span></li>
<li>اختر <span dir="ltr">Histogram</span></li>
<li>حدّد المتغير العددي</li>
<li>راجع بنية الفترات المختارة</li>
</ul>
<p>افحص التوزيع بصريًا دائمًا قبل متابعة التحليل.</p>
<h3>مثال في Python</h3>
<p>ينشئ هذا المثال مدرّجًا تكراريًا لبيانات عددية.</p>
<pre dir="ltr" style="text-align:left"><code>import matplotlib.pyplot as plt

scores = [55,58,60,62,65,67,68,70,
          72,74,75,77,80,82,85,
          88,90,92,95]

plt.hist(scores)
plt.show()
</code></pre>
<h3>مثال في R</h3>
<p>ينشئ هذا المثال مدرّجًا تكراريًا لبيانات عددية.</p>
<pre dir="ltr" style="text-align:left"><code>scores <- c(55,58,60,62,65,67,68,70,
            72,74,75,77,80,82,85,
            88,90,92,95)

hist(scores)
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تعرض المدرّجات التكرارية توزيعات المتغيرات العددية</li>
<li>تُجمع القيم في فترات تسمى bins</li>
<li>تكشف المدرّجات التكرارية المركز والتشتت والشكل والقيم الشاذة</li>
<li>تختلف المدرّجات التكرارية جوهريًا عن مخططات الأعمدة</li>
<li>يؤثر اختيار الفترات في التفسير</li>
<li>عندما تختلف أطوال الفترات، يجب أن يُظهر ارتفاع العمود الكثافة لا التكرار</li>
<li>تساعد المدرّجات التكرارية على تحديد الالتواء وتعدد القمم</li>
<li>فهم التوزيعات هدف رئيسي للإحصاء</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/pie-charts/">→ السابق: المخططات الدائرية</a>
<a class="btn" href="/ar/descriptive/visualization/density-curves/">التالي: منحنيات الكثافة ←</a>
</div>
</div></section>
