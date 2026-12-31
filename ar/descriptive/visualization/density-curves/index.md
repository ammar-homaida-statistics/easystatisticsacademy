---
layout: default
title: "منحنيات الكثافة"
seo_title: "منحنيات الكثافة في الإحصاء الوصفي"
description: "درس عربي في منحنيات الكثافة: الفرق بين النموذج والتقدير، ودور عرض النطاق، ومعنى المساحة تحت المنحنى، مع مستكشف تفاعلي."
permalink: /ar/descriptive/visualization/density-curves/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-density-curves
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">التوزيعات</span></div>
<h1>منحنيات الكثافة</h1>
{% include lab-noscript.html %}
<p class="lead">تُظهر المدرّجات التكرارية توزيع البيانات بالأعمدة.</p>
<p class="lead">تخطو منحنيات الكثافة خطوة أبعد، فتمثّل التوزيعات بأشكال ملساء متصلة. وهي تساعد الإحصائيين على التركيز على البنية العامة للتوزيع لا على المشاهدات المفردة.</p>
<p><a href="/descriptive/visualization/density-curves/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/histograms/">الدرس السابق: المدرّجات التكرارية</a></p>
</div></section>
<section><div class="content-narrow">
<h2>لماذا نتجاوز المدرّجات التكرارية؟</h2>
<p>المدرّجات التكرارية أدوات ممتازة لاستكشاف البيانات العددية، لكنها تعتمد على اختيارات مثل:</p>
<ul class="bullets">
<li>طول الفترة</li>
<li>عدد الفترات</li>
<li>حدود الفترات</li>
</ul>
<p>قد تجعل الاختيارات المختلفة مجموعة البيانات نفسها تبدو مختلفة بعض الشيء.</p>
<p>تقدّم منحنيات الكثافة تمثيلًا أكثر سلاسة للتوزيع الكامن.</p>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>تصف منحنيات الكثافة الشكل العام للتوزيع بمنحنى أملس متصل.</p>
</div>
<h2>ما منحنى الكثافة؟</h2>
<p><strong>منحنى الكثافة</strong> منحنى أملس يمثّل كيف تتوزع المشاهدات على القيم.</p>
<p>تمثّل المساحات تحت المنحنى نسب المشاهدات.</p>
<p>يُحسب احتمال الفترة من المساحة تحت المنحنى فوق تلك الفترة، لا من الارتفاع عند نقطة واحدة.</p>
<p>على خلاف المدرّجات التكرارية، لا تعرض منحنيات الكثافة التكرارات مباشرة.</p>
<p>بل تبرز شكل التوزيع.</p>
<h2>مثال مفاهيمي</h2>
<p>تخيّل قياس أطوال آلاف البالغين.</p>
<p>قد يُظهر المدرّج التكراري أعمدة كثيرة.</p>
<p>يحوّل منحنى الكثافة هذه الأعمدة إلى شكل واحد متصل وأملس، فيظهر النمط العام بوضوح أكبر.</p>
<div class="example-box">
<p>يمكنك التفكير في منحنى الكثافة على أنه مدرّج تكراري مُنعَّم.</p>
</div>
<img src="{{ 'descriptive/images/histogram-vs-density-curve.png' | relative_url }}" width="900" height="500"
alt="مدرّج تكراري مقارنًا بمنحنى كثافة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يُظهر المدرّج التكراري البيانات المشاهدة مجمّعةً، بينما يُظهر منحنى الكثافة النمط العام للتوزيع.</p>
<div class="concept-box">
<strong>ملاحظة مهمة:</strong>
<p>منحنى الكثافة ليس صورة للمشاهدات المفردة، بل نموذج لكيفية توزع المشاهدات على القيم.</p>
</div>
<h2>نوعان من منحنيات الكثافة</h2>
<p>يُستعمل الاسم نفسه لشيئين مختلفين:</p>
<ul class="bullets">
<li><strong>نموذج</strong>، مثل المنحنى الطبيعي. وهو صيغة تصف مجتمعًا ولا تتغير من عيّنة إلى أخرى.</li>
<li><strong>تقدير للكثافة</strong> يُحسب من البيانات. وهو يتغير بتغير العيّنة وبتغير درجة التنعيم.</li>
</ul>
<p>المساحات تحت النموذج احتمالات مضبوطة إذا كان النموذج صحيحًا. أما المساحات تحت التقدير فتقرّبها فقط.</p>
<h2>يؤدي عرض النطاق دور طول الفترة</h2>
<p>يضع التقدير المعتاد منحنى جرسيًا صغيرًا، يسمى النواة (kernel)، فوق كل مشاهدة ثم يأخذ متوسط هذه المنحنيات. و<strong>عرض النطاق</strong> <span dir="ltr">h</span> هو الانحراف المعياري لكل جرس صغير:</p>
<div class="esa-math-ltr">\[
\hat f(x) = \frac{1}{nh}\sum_{i=1}^{n} K\!\left(\frac{x-x_i}{h}\right)
\]</div>
<p>هنا <span dir="ltr">K</span> هو المنحنى الطبيعي المعياري. وتتبع قيمة <span dir="ltr">h</span> الصغيرة كل مصادفة في العيّنة فتُظهر قممًا زائفة، وتطمس القيمة الكبيرة سمات حقيقية. لا فترات في تقدير الكثافة، لكنه لا يخلو من الاختيارات.</p>
<p>تختار البرامج <span dir="ltr">h</span> بقاعدة تقريبية. تستعمل الدالة <code dir="ltr">density()</code> في R افتراضيًا <span dir="ltr">0.9 × min(SD, IQR/1.34) × n<sup>−1/5</sup></span> (قاعدة سيلفرمان). وتستعمل <code dir="ltr">gaussian_kde</code> في SciPy القيمة <span dir="ltr">SD × n<sup>−1/5</sup></span>، وهي أكبر دائمًا، ولذلك يرسم البرنامجان منحنيين مختلفين للبيانات نفسها.</p>
<p>يعرض الجدول عيّنات من 200 قيمة من مجتمع فيه مجموعتان متساويتان مركزاهما 55 و80، والانحراف المعياري لكل منهما 6. ويُطبَّق المضاعِف على قاعدة سيلفرمان. أما <strong>المساحة في غير موضعها</strong> فهي نصف المساحة الكلية بين التقدير والمنحنى الحقيقي، فتعني 0% تطابقًا تامًا.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="متوسط عدد القمم والمساحة في غير موضعها لخمسة مضاعِفات لعرض النطاق">
<table style="display:table;min-width:0;white-space:normal">
<caption>متوسطات على 4,000 عيّنة مُحاكاة</caption>
<thead><tr><th scope="col">المضاعِف</th><th scope="col">القمم</th><th scope="col">المساحة في غير موضعها</th></tr></thead>
<tbody>
<tr><th scope="row">0.2</th><td>11.6</td><td>11%</td></tr>
<tr><th scope="row">0.5</th><td>2.5</td><td>7%</td></tr>
<tr><th scope="row">1</th><td>2.0</td><td>10%</td></tr>
<tr><th scope="row">2</th><td>1.9</td><td>23%</td></tr>
<tr><th scope="row">4</th><td>1.0</td><td>34%</td></tr>
</tbody>
</table>
</div>
<p>للمجتمع قمتان. عند 0.2 يُظهر المنحنى نحو 12 قمة، وعند 4 تختفي المجموعتان. وهنا يعطي نصف القاعدة التقريبية أصغر خطأ، لأن القاعدة مضبوطة على منحنى طبيعي واحد فتُنعّم المجموعتين أكثر من اللازم. جرّب عدة قيم لعرض النطاق قبل أن تثق بقمة أو تستبعدها.</p>
<div class="concept-box" id="esa-kde-lab" aria-labelledby="esa-kde-title" style="min-width:0;overflow-wrap:anywhere" data-locale="ar">
<h3 id="esa-kde-title">مستكشف تفاعلي: اختر عرض النطاق</h3>
<p>يسحب المستكشف عيّنة من مجتمع معلوم، فيمكنك مقارنة التقدير بالحقيقة.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 200px">المجتمع
<select id="esa-kde-shape" style="width:100%;max-width:240px">
<option value="normal">درجات طبيعية</option>
<option value="groups" selected>مجموعتان</option>
<option value="waiting">أزمنة انتظار</option>
</select></label>
<label style="flex:1 1 130px">مضاعِف عرض النطاق
<input dir="ltr" id="esa-kde-mult" type="number" min="0.1" max="5" step="0.1" value="1" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 130px">حجم العيّنة n
<input dir="ltr" id="esa-kde-n" type="number" min="20" max="1000" step="1" value="200" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 130px">البذرة
<input dir="ltr" id="esa-kde-seed" type="number" min="1" max="999999" step="1" value="125" style="width:100%;max-width:130px"></label>
<button type="button" class="btn" id="esa-kde-new">بذرة جديدة</button>
<button type="button" class="btn btn-outline" id="esa-kde-reset">إعادة ضبط</button>
</div>
<p id="esa-kde-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نتائج تقدير الكثافة">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>نتائج هذه العيّنة</caption>
<thead><tr><th scope="col">النتيجة</th><th scope="col">القيمة</th></tr></thead>
<tbody id="esa-kde-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:420px">
<svg dir="ltr" id="esa-kde-chart" viewBox="0 0 360 230" role="img" aria-label="تقدير الكثافة والكثافة الحقيقية" style="width:100%;height:auto"></svg>
<figcaption>المنحنى الأزرق المتصل: التقدير. المنحنى البرتقالي المتقطع: الكثافة الحقيقية. العلامات الصغيرة هي المشاهدات.</figcaption>
</figure>
<p><strong>جرّب ما يلي:</strong></p>
<ul class="bullets">
<li>اضبط المضاعِف على 0.2 ثم على 4. الأول يختلق قممًا، والثاني يخفي مجموعة. وتبقى المساحة الكلية 1.</li>
<li>اختر أزمنة الانتظار. لا يمكن أن تكون سالبة، ومع ذلك يضع التقدير جزءًا من مساحته تحت الصفر. ويزيد عرض النطاق الأكبر هذه المشكلة.</li>
<li>اختر الدرجات الطبيعية وقارن <span dir="ltr">n = 20</span> مع <span dir="ltr">n = 1000</span> لعدة بذور. تكون المساحة في غير موضعها عادةً أصغر بكثير في العيّنات الكبيرة.</li>
</ul>
</div>
<script src="/js/density-bandwidth-lab.js" defer></script>
<h2>المساحة تحت منحنى الكثافة</h2>
<p>من أهم خصائص منحنى الكثافة أن المساحة الكلية تحته تساوي 1.</p>
<div class="formula-box">المساحة الكلية تحت منحنى الكثافة = 1</div>
<img src="{{ 'descriptive/images/area-under-density-curve.png' | relative_url }}" width="900" height="500"
alt="المساحة تحت منحنى الكثافة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يمثّل ذلك 100% من التوزيع. أما الارتفاع فليس نسبة، وقد يكون أكبر من 1، مثلًا عندما تقع القيم كلها في فترة طولها أقل من 1.</p>
<h2>المساحة تمثّل النسبة</h2>
<p>في منحنى الكثافة تقابل الاحتمالات والنسب مساحات.</p>
<p>مثال:</p>
<ul class="bullets">
<li>المساحة = 0.25 تعني 25% من المشاهدات</li>
<li>المساحة = 0.50 تعني 50% من المشاهدات</li>
<li>المساحة = 0.75 تعني 75% من المشاهدات</li>
</ul>
<p>تصبح هذه الفكرة بالغة الأهمية في الاحتمالات والاستدلال.</p>
<h2>الكثافة لا تعني التكرار</h2>
<p>كثيرًا ما يفسّر المبتدئون ارتفاع المنحنى على أنه التكرار.</p>
<p>وهذا ليس صحيحًا تمامًا.</p>
<p>الكمية المهمة هي المساحة، لا الارتفاع وحده.</p>
<p>تشير الأجزاء الأعلى إلى تركّز أكبر للمشاهدات، لكن النسب تحددها المساحة.</p>
<h2>أشكال شائعة لمنحنيات الكثافة</h2>
<p>تأخذ منحنيات الكثافة أشكالًا كثيرة.</p>
<div class="grid grid-2">
<div class="card">
<h3>متماثل</h3>
<p>الجانبان الأيسر والأيمن صورتان متعاكستان.</p>
</div>
<div class="card">
<h3>ملتوٍ نحو اليمين</h3>
<p>يمتد ذيل طويل نحو القيم الأكبر.</p>
</div>
<div class="card">
<h3>ملتوٍ نحو اليسار</h3>
<p>يمتد ذيل طويل نحو القيم الأصغر.</p>
</div>
<div class="card">
<h3>متعدد المنوال</h3>
<p>تظهر عدة قمم.</p>
</div>
</div>
<img src="{{ 'descriptive/images/common-density-shapes.png' | relative_url }}" width="1200" height="500"
alt="أشكال شائعة لمنحنيات الكثافة"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>منحنيات الكثافة المتماثلة</h2>
<p>لمنحنى الكثافة المتماثل شكلان متشابهان على جانبي مركزه.</p>
<p>تتبع ظواهر طبيعية كثيرة توزيعات متماثلة تقريبًا.</p>
<p>من الأمثلة:</p>
<ul class="bullets">
<li>بعض أخطاء القياس</li>
<li>بعض الخصائص الحيوية</li>
<li>درجات الاختبارات المعيارية</li>
</ul>
<h2>منحنيات الكثافة الملتوية</h2>
<p>كثير من البيانات الواقعية غير متماثل.</p>
<p>الدخل مثال معروف.</p>
<p>يكسب معظم الناس دخولًا متوسطة، بينما يكسب عدد قليل دخولًا كبيرة جدًا.</p>
<p>وهذا يعطي ذيلًا طويلًا إلى اليمين.</p>
<h2>قمم متعددة</h2>
<p>تُظهر بعض منحنيات الكثافة عدة قمم.</p>
<p>قد يشير ذلك إلى:</p>
<ul class="bullets">
<li>عدة مجموعات في البيانات</li>
<li>مجتمعات مختلفة جُمعت معًا</li>
<li>بنية كامنة مهمة</li>
</ul>
<p>تستحق القمم المتعددة غالبًا مزيدًا من البحث.</p>
<h2>منحنيات الكثافة والمدرّجات التكرارية</h2>
<p>المدرّجات التكرارية ومنحنيات الكثافة مترابطة ترابطًا وثيقًا.</p>
<div class="table-wrap">
<table>
<caption>مقارنة المدرّجات التكرارية ومنحنيات الكثافة</caption>
<thead>
<tr>
<th scope="col">المدرّج التكراري</th>
<th scope="col">منحنى الكثافة</th>
</tr>
</thead>
<tbody>
<tr>
<td>يستعمل الأعمدة</td>
<td>يستعمل منحنى أملس</td>
</tr>
<tr>
<td>يعتمد على الفترات</td>
<td>يعتمد على عرض النطاق</td>
</tr>
<tr>
<td>يُظهر التكرارات أو الكثافة</td>
<td>يُظهر الكثافة</td>
</tr>
<tr>
<td>أعداد مشاهدة</td>
<td>الشكل الكامن</td>
</tr>
</tbody>
</table>
</div>
<p>تساعدنا الأداتان على فهم التوزيعات، لكن من منظورين مختلفين قليلًا.</p>
<p>ولأن منحنيات الكثافة تُنعّم البيانات، قد تخفي فجوات صغيرة أو قممًا حادة أو مشاهدات غير معتادة تظهر في المدرّج التكراري.</p>
<h2>منحنيات الكثافة والاحتمال</h2>
<p>تشكّل منحنيات الكثافة جسرًا بين الإحصاء الوصفي ونظرية الاحتمالات.</p>
<p>تستعمل الدروس اللاحقة منحنيات الكثافة لحساب:</p>
<ul class="bullets">
<li>الاحتمالات</li>
<li>المئينات</li>
<li>فترات الثقة</li>
<li>الدلالة الإحصائية</li>
</ul>
<p>يجعل فهم الفكرة الأساسية الآن تلك الموضوعات أسهل بكثير لاحقًا.</p>
<h2>المنحنى الطبيعي</h2>
<p>أشهر منحنيات الكثافة في الإحصاء هو المنحنى الطبيعي.</p>
<p>وهو:</p>
<ul class="bullets">
<li>متماثل</li>
<li>جرسي الشكل</li>
<li>متمركز حول المتوسط</li>
</ul>
<img src="{{ 'descriptive/images/normal-density-curve.png' | relative_url }}" width="900" height="500"
alt="مدرّج تكراري مع منحنى طبيعي"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تعتمد مجالات كاملة من الإحصاء على خصائص هذا التوزيع.</p>
<p>ستدرسه بالتفصيل لاحقًا.</p>
<h2>لماذا تهمّ منحنيات الكثافة؟</h2>
<p>تشجع منحنيات الكثافة التفكير الإحصائي.</p>
<p>بدل التركيز على المشاهدات المفردة، تبرز هذه المنحنيات:</p>
<ul class="bullets">
<li>الأنماط</li>
<li>الأشكال</li>
<li>مواضع التركّز</li>
<li>التشتت</li>
<li>السلوك الاحتمالي</li>
</ul>
<p>هذا المنظور محوري في الإحصاء الحديث.</p>
<div class="concept-box">
<strong>الخلاصة الأساسية:</strong>
<p>تربط منحنيات الكثافة الوصف المرئي للبيانات بالاحتمال، حيث تمثّل المساحات النسب والاحتمالات.</p>
</div>
<h2>منحنيات الكثافة في البرامج</h2>
<p>تستطيع بعض البرامج الإحصائية رسم منحنى أملس فوق المدرّج التكراري. تحقق من نوع هذا المنحنى. فالمنحنى الطبيعي الملائَم نموذج: لا يستعمل إلا المتوسط والانحراف المعياري، ويبقى جرسي الشكل حتى عندما لا تكون البيانات كذلك. أما تقدير الكثافة فيتبع البيانات.</p>
<p>في SPSS يمكن غالبًا عرض المدرّجات التكرارية مع منحنى طبيعي فوقها.</p>
<div style="display:flex; gap:20px; align-items:flex-start; flex-wrap:wrap; margin-bottom: 20px;">
<div style="flex:1; min-width:min(300px, 100%);">
<img src="{{ 'descriptive/images/spss_histogram_normal_curve.png' | relative_url }}" width="1085" height="637"
alt="مدرّج تكراري مع منحنى طبيعي"
style="width:100%; height:auto;">
<p style="text-align:center;">مدرّج تكراري مع منحنى طبيعي</p>
</div>
</div>
<h3>مثال في Python</h3>
<p>ينشئ هذا المثال مدرّجًا تكراريًا ويرسم فوقه منحنى كثافة.</p>
<pre dir="ltr" style="text-align:left"><code>import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

x = np.random.normal(size=500)

plt.hist(x, density=True)

density = gaussian_kde(x)

xs = np.linspace(min(x), max(x), 200)

plt.plot(xs, density(xs))

plt.show()
</code></pre>
<h3>مثال في R</h3>
<p>ينشئ هذا المثال مدرّجًا تكراريًا ويرسم فوقه منحنى كثافة.</p>
<pre dir="ltr" style="text-align:left"><code>x <- rnorm(500)

hist(x,
     probability = TRUE)

lines(density(x),
      lwd = 2)
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>منحنيات الكثافة تمثيلات ملساء للتوزيعات</li>
<li>تساعد على كشف الشكل العام للبيانات</li>
<li>المساحة الكلية تحت منحنى الكثافة تساوي 1</li>
<li>يعتمد تقدير الكثافة على عرض النطاق كما يعتمد المدرّج التكراري على فتراته</li>
<li>تقابل المساحات النسب والاحتمالات</li>
<li>قد تكون منحنيات الكثافة متماثلة أو ملتوية أو متعددة المنوال</li>
<li>تكمّل المدرّجات التكرارية ولا تحلّ محلّها</li>
<li>تشكّل منحنيات الكثافة جسرًا بين الإحصاء الوصفي والاحتمال</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/histograms/">→ السابق: المدرّجات التكرارية</a>
<a class="btn" href="/ar/descriptive/visualization/boxplots/">التالي: المخططات الصندوقية ←</a>
</div>
</div></section>
