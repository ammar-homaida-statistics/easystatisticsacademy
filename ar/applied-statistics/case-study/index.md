---
layout: default
title: "دراسة حالة: من السؤال إلى التقرير ببيانات حقيقية مزدوجة"
description: "تحليل كامل لبيانات حقيقية عن أزواج بطريق أديلي: السؤال والتصميم والطريقة والفحص والتقدير وتحليل الحساسية وكتابة التقرير، بلغتي R وPython."
permalink: /ar/applied-statistics/case-study/
lang: ar
sidebar: false
learning_resource: true
translation_pair: applied-case-study
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">دراسة حالة</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>دراسة حالة: من السؤال إلى التقرير</h1>
    <p><a href="/applied-statistics/case-study/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">سؤال واحد، ومجموعة بيانات حقيقية واحدة، وكل خطوات التحليل: التصميم والطريقة والفحص والتقدير وتحليل الحساسية والتقرير.</p>
    <p class="muted-mini">البيانات حقيقية: 76 عشًّا لبطريق أديلي قرب محطة بالمر في القارة القطبية الجنوبية، من 2007 إلى 2009.</p>
    <noscript><p class="muted-mini">دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#question">الخطوة 1: السؤال</a></li>
  <li><a href="#data">الخطوة 2: البيانات والتصميم</a></li>
  <li><a href="#pairs">الخطوة 3: صف واحد لكل زوج</a></li>
  <li><a href="#method">الخطوة 4: الطريقة</a></li>
  <li><a href="#look">الخطوة 5: انظر إلى الفروق</a></li>
  <li><a href="#estimate">الخطوة 6: التقدير</a></li>
  <li><a href="#sensitivity">الخطوة 7: هل تعتمد الإجابة على اختياراتنا؟</a></li>
  <li><a href="#report">الخطوة 8: التقرير</a></li>
  <li><a href="#limits">الخطوة 9: ما الذي لا تبيّنه النتيجة؟</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="question">الخطوة 1: السؤال</h2>
<p>ذكور بطريق أديلي أثقل من الإناث عادةً. ونسأل هنا عن مقدار الفرق:</p>
<p><strong>في الزوج المتكاثر، بكم يزيد وزن الذكر على وزن الأنثى في المتوسط؟</strong></p>
<p>يحدد السؤال متغير النتيجة (كتلة الجسم بالغرام)، والمقارنة (الذكر والأنثى في العش نفسه)، والمقدار المطلوب تقديره (متوسط الفرق داخل الأزواج). وهو يسأل «كم؟» ولا يكتفي بالسؤال «هل يوجد فرق؟». انظر <a href="/applied-statistics/method-selection/research-questions/" hreflang="en" lang="en" dir="ltr">Research Questions (English)</a>.</p>

<h2 id="data">الخطوة 2: البيانات والتصميم</h2>
<p>قبل وضع البيض في كل موسم وضع الباحثون علامات على أعشاش للدراسة يوجد في كل منها زوج. وعندما صار في العش بيضة واحدة أمسكوا بالطائرين البالغين ووزنوهما وأخذوا عيّنة دم لتحديد الجنس.</p>
<p>يحتوي الملف على صف لكل طائر، لجميع طيور أديلي في البيانات المنشورة وعددها 152:</p>
<ul>
  <li><a href="/applied-statistics/case-study/adelie-pairs.csv" download>البيانات: <span dir="ltr">adelie-pairs.csv</span></a></li>
  <li><a href="/applied-statistics/case-study/case-study.R" download>نص R البرمجي: <span dir="ltr">case-study.R</span></a></li>
  <li><a href="/applied-statistics/case-study/case-study.py" download>نص Python البرمجي: <span dir="ltr">case-study.py</span></a></li>
</ul>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/applied-statistics/case-study/adelie-pairs.csv"
d &lt;- read.csv(url, na.strings = "")
dim(d)
colSums(is.na(d))
table(table(paste(d$year, d$nest)))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] 152   6
  year island   nest   bird    sex mass_g 
     0      0      0      0      6      1 

 2 
76 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/applied-statistics/case-study/adelie-pairs.csv"
d = pd.read_csv(url)
print(d.shape)
print(d.isna().sum())
print(d.groupby(["year", "nest"]).size().value_counts())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>(152, 6)
year      0
island    0
nest      0
bird      0
sex       6
mass_g    1
dtype: int64
2    76
Name: count, dtype: int64</code></pre>
  </div>
</div>
<p>يوجد 76 عشًّا في كل منها طائران. الجنس مفقود لدى 6 طيور، والكتلة مفقودة لدى 1.</p>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">ما الذي يخبرنا به التصميم؟</p>
  <ul>
    <li><strong>الوحدة هي العش.</strong> طائرا العش الواحد مرتبطان، فلدينا 76 زوجًا وليس 152 طائرًا مستقلًا.</li>
    <li><strong>الدراسة رصدية.</strong> لا يستطيع أحد أن يحدد جنس الطائر بالتوزيع العشوائي.</li>
    <li><strong>الباحثون هم من اختاروا الأعشاش.</strong> لا يذكر وصف البيانات اختيارًا عشوائيًا.</li>
  </ul>
</div>

<h2 id="pairs">الخطوة 3: صف واحد لكل زوج</h2>
<p>لا يمكن حساب الفرق إلا إذا كان جنس الطائرين وكتلتاهما معلومة.</p>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>ok &lt;- d[!is.na(d$sex) &amp; !is.na(d$mass_g), ]
p &lt;- merge(ok[ok$sex == "male", ], ok[ok$sex == "female", ],
           by = c("year", "island", "nest"), suffixes = c("_m", "_f"))
p$diff &lt;- p$mass_g_m - p$mass_g_f
nrow(p)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] 72</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ok = d.dropna(subset=["sex", "mass_g"])
p = ok[ok["sex"] == "male"].merge(ok[ok["sex"] == "female"],
                                  on=["year", "island", "nest"], suffixes=("_m", "_f"))
p["diff"] = p["mass_g_m"] - p["mass_g_f"]
print(len(p))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>72</code></pre>
  </div>
</div>
<p>يبقى 72 من 76 عشًّا. أما الأربعة الباقية، وكلها من 2007، فاستُبعدت للأسباب الآتية: طائر لم يُمسَك به، وعشّان بلا عيّنة دم، وفحص جنس واحد لم ينجح. وسنعود إليها في الخطوة 7.</p>

<h2 id="method">الخطوة 4: الطريقة</h2>
<p>نمر بالأسئلة الخمسة في <a href="/applied-statistics/method-selection/decision-framework/" hreflang="en" lang="en" dir="ltr">Decision Framework (English)</a>:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الأسئلة الخمسة لاختيار الطريقة وإجاباتها في هذه الدراسة">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">السؤال</th><th scope="col">الإجابة هنا</th></tr></thead>
<tbody>
<tr><th scope="row">سؤال البحث</th><td>تقدير متوسط فرق</td></tr>
<tr><th scope="row">المتغيرات</th><td>الكتلة: عددي. الجنس: فئتان</td></tr>
<tr><th scope="row">الهدف</th><td>مقارنة</td></tr>
<tr><th scope="row">البنية</th><td>مزدوجة: طائران في كل عش</td></tr>
<tr><th scope="row">الافتراضات</th><td>الأعشاش مستقلة، وتوزيع متوسط الفروق قريب من الطبيعي</td></tr>
</tbody>
</table>
</div>
<p>يقودنا هذا إلى <a href="/ar/inference/classical-tests/paired-t-test/">اختبار t للعيّنات المزدوجة</a>، والأهم هنا <a href="/ar/inference/confidence-intervals/ci-for-paired-mean-difference/">فترة الثقة</a> المرافقة له. ولا يناسبنا اختبار t لعيّنتين، لأنه يفترض أن الطيور مستقلة بعضها عن بعض. فالطريقة تتبع التصميم، ويمكن اختيارها قبل النظر في أي نتيجة.</p>

<h2 id="look">الخطوة 5: انظر إلى الفروق</h2>
<p>لا تستخدم الطريقة إلا الفروق، فهي القيم التي ينبغي فحصها.</p>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>summary(p$diff)
sd(p$diff)
sum(p$diff &gt; 0)
cor(p$mass_g_m, p$mass_g_f)
hist(p$diff, breaks = seq(-190, 1610, 200))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>   Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
  -50.0   350.0   687.5   681.6   956.2  1600.0 
[1] 402.1289
[1] 69
[1] 0.1524221</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(p["diff"].describe())
print((p["diff"] &gt; 0).sum())
print(p["mass_g_m"].corr(p["mass_g_f"]))
# p["diff"].plot.hist(bins=range(-190, 1611, 200))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>count      72.000000
mean      681.597222
std       402.128865
min       -50.000000
25%       350.000000
50%       687.500000
75%       956.250000
max      1600.000000
Name: diff, dtype: float64
69
0.15242208699533383</code></pre>
  </div>
</div>
<svg viewBox="0 0 360 240" role="img" aria-labelledby="cs-fig-t cs-fig-d" direction="ltr" style="display:block;width:100%;max-width:560px;height:auto;margin:1rem auto" font-size="12" fill="#102a43"><title id="cs-fig-t">توزيع الفروق داخل 72 زوجًا</title><desc id="cs-fig-d">مدرّج تكراري للفروق بين كتلة الذكر وكتلة الأنثى بالغرام. تقع كل الفروق تقريبًا فوق الصفر، والمتوسط 682.</desc><line x1="40" x2="340" y1="190" y2="190" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">0</text><line x1="40" x2="340" y1="140" y2="140" stroke="#dce7ec"/><text x="34" y="144" text-anchor="end">5</text><line x1="40" x2="340" y1="90" y2="90" stroke="#dce7ec"/><text x="34" y="94" text-anchor="end">10</text><line x1="40" x2="340" y1="40" y2="40" stroke="#dce7ec"/><text x="34" y="44" text-anchor="end">15</text><rect x="40.5" y="160" width="32.3" height="30" fill="#7fb5b1"/><rect x="73.8" y="100" width="32.3" height="90" fill="#7fb5b1"/><rect x="107.2" y="90" width="32.3" height="100" fill="#7fb5b1"/><rect x="140.5" y="100" width="32.3" height="90" fill="#7fb5b1"/><rect x="173.8" y="30" width="32.3" height="160" fill="#7fb5b1"/><rect x="207.2" y="90" width="32.3" height="100" fill="#7fb5b1"/><rect x="240.5" y="110" width="32.3" height="80" fill="#7fb5b1"/><rect x="273.8" y="150" width="32.3" height="40" fill="#7fb5b1"/><rect x="307.2" y="160" width="32.3" height="30" fill="#7fb5b1"/><text x="71.7" y="206" text-anchor="middle">0</text><text x="155.0" y="206" text-anchor="middle">500</text><text x="238.3" y="206" text-anchor="middle">1000</text><text x="321.7" y="206" text-anchor="middle">1500</text><line x1="71.7" x2="71.7" y1="20" y2="190" stroke="#102a43" stroke-width="1.5"/><line x1="185.3" x2="185.3" y1="20" y2="190" stroke="#b42318" stroke-width="2" stroke-dasharray="5 3"/><text x="185.3" y="14" text-anchor="middle" fill="#b42318" font-weight="700">المتوسط 682</text><text x="190" y="228" text-anchor="middle">الفرق: الذكر − الأنثى (غرام)</text><text x="12" y="105" text-anchor="middle" transform="rotate(-90 12 105)">عدد الأزواج</text></svg>
<p>الذكر أثقل في 69 من 72 زوجًا، ومساوٍ في زوج واحد، وأخف في زوجين. والفروق واسعة الانتشار، من <span dir="ltr" style="white-space:nowrap">−50</span> إلى 1,600 غرام، ولها قمة واحدة، دون التواء قوي ولا قيمة معزولة. ومع 72 زوجًا يكون توزيع المتوسط قريبًا من الطبيعي، ففترة t معقولة.</p>
<p>العلاقة بين كتلتي الشريكين ضعيفة (الارتباط 0.15). ولذلك لا يحسّن الازدواج الدقة إلا قليلًا. ومع ذلك يبقى هو التحليل الصحيح، لأنه يتبع التصميم.</p>

<h2 id="estimate">الخطوة 6: التقدير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>t.test(p$mass_g_m, p$mass_g_f, paired = TRUE)
100 * mean(p$diff) / mean(p$mass_g_f)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>	Paired t-test

data:  p$mass_g_m and p$mass_g_f
t = 14.382, df = 71, p-value &lt; 2.2e-16
alternative hypothesis: true mean difference is not equal to 0
95 percent confidence interval:
 587.1016 776.0929
sample estimates:
mean difference 
       681.5972 

[1] 20.22252</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>result = stats.ttest_rel(p["mass_g_m"], p["mass_g_f"])
print(p["diff"].mean(), result.statistic, result.df, result.pvalue)
print(result.confidence_interval())
print(100 * p["diff"].mean() / p["mass_g_f"].mean())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>681.5972222222222 14.382315509105805 71 1.0027352874458333e-22
ConfidenceInterval(low=np.float64(587.1015716483253), high=np.float64(776.0928727961191))
20.222519831049755</code></pre>
  </div>
</div>
<p>الذكر أثقل من شريكته بمقدار 682 غرامًا في المتوسط، وفترة الثقة 95% من 587 إلى 776 غرامًا. وهذا يساوي 20% من متوسط كتلة الإناث البالغ 3,370 غرامًا.</p>
<p>القيمة الاحتمالية نحو <span dir="ltr" style="white-space:nowrap">10<sup>−22</sup></span>. وهي تدل على أن متوسط فرق يساوي الصفر لا يتفق مع هذه البيانات. لكنها لا تبيّن مقدار الفرق، بل يبيّنه التقدير وفترته. انظر <a href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/" hreflang="en" lang="en" dir="ltr">Statistical vs Practical Significance (English)</a>.</p>

<h2 id="sensitivity">الخطوة 7: هل تعتمد الإجابة على اختياراتنا؟</h2>
<p>يعيد تحليل الحساسية الحساب باختيارات معقولة أخرى، وهنا أيضًا باختيار غير مواتٍ.</p>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>ci &lt;- function(x) round(c(n = length(x), mean = mean(x), low = t.test(x)$conf.int[1],
                          high = t.test(x)$conf.int[2]))
t(sapply(split(p$diff, p$island), ci))
both &lt;- tapply(d$mass_g, paste(d$year, d$nest), function(m) abs(diff(m)))
left_out &lt;- both[!names(both) %in% paste(p$year, p$nest) &amp; !is.na(both)]
ci(c(p$diff, -left_out))
round(t.test(p$mass_g_m, p$mass_g_f)$conf.int[1:2])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>           n mean low high
Biscoe    22  681 492  870
Dream     27  724 577  871
Torgersen 23  633 449  817
   n mean  low high 
  75  633  526  739 
[1] 580 783</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>def ci(x):
    low, high = stats.ttest_1samp(x, 0).confidence_interval()
    return len(x), round(x.mean()), round(low), round(high)

for island, g in p.groupby("island"):
    print(island, ci(g["diff"]))
both = d.groupby(["year", "nest"])["mass_g"].agg(lambda m: abs(m.iloc[1] - m.iloc[0]))
used = pd.MultiIndex.from_frame(p[["year", "nest"]])
left_out = both[~both.index.isin(used)].dropna()
print(ci(pd.concat([p["diff"], -left_out])))
welch = stats.ttest_ind(p["mass_g_m"], p["mass_g_f"], equal_var=False).confidence_interval()
print(round(welch.low), round(welch.high))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>Biscoe (22, 681, 492, 870)
Dream (27, 724, 577, 871)
Torgersen (23, 633, 449, 817)
(75, 633, 526, 739)
580 783</code></pre>
  </div>
</div>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="متوسط الفرق وفترة الثقة 95% مع اختيارات مختلفة">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">التحليل</th><th scope="col">الأزواج</th><th scope="col">المتوسط (غ)</th><th scope="col">فترة 95%</th></tr></thead>
<tbody>
<tr><th scope="row">التحليل الأساسي</th><td>72</td><td>682</td><td>587 إلى 776</td></tr>
<tr><th scope="row">جزيرة بيسكو فقط</th><td>22</td><td>681</td><td>492 إلى 870</td></tr>
<tr><th scope="row">جزيرة دريم فقط</th><td>27</td><td>724</td><td>577 إلى 871</td></tr>
<tr><th scope="row">جزيرة تورغرسن فقط</th><td>23</td><td>633</td><td>449 إلى 817</td></tr>
<tr><th scope="row">حالة غير مواتية للأعشاش المستبعدة</th><td>75</td><td>633</td><td>526 إلى 739</td></tr>
<tr><th scope="row">تجاهل الأزواج (تصميم خاطئ)</th><td>72</td><td>682</td><td>580 إلى 783</td></tr>
</tbody>
</table>
</div>
<ul>
  <li><strong>الجزر.</strong> التقديرات الثلاثة متقاربة، وفتراتها متداخلة كثيرًا.</li>
  <li><strong>الأعشاش المستبعدة.</strong> وُزن الطائران معًا في ثلاثة من الأعشاش الأربعة. وتفترض الحالة غير المواتية أن الأنثى هي الأثقل في الثلاثة كلها. ونعلم أن هذا غير صحيح في أحدها، لأن الطائر المعلوم الجنس فيه ذكر وهو الأثقل. ومع ذلك يبقى الفرق فوق 500 غرام.</li>
  <li><strong>تجاهل الأزواج.</strong> الفترة أوسع قليلًا. فضرر الطريقة الخاطئة هنا صغير لأن العلاقة بين الشريكين ضعيفة. ولم يكن بإمكاننا معرفة ذلك مسبقًا.</li>
</ul>

<h2 id="report">الخطوة 8: التقرير</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">الطريقة والنتيجة في فقرة واحدة</p>
  <p>قارنّا كتلة الجسم بين ذكور بطريق أديلي وإناثه داخل 72 زوجًا متكاثرًا قرب محطة بالمر في القارة القطبية الجنوبية (<span dir="ltr" style="white-space:nowrap">2007–2009</span>) في مرحلة البيضة الواحدة. واستُبعد أربعة من 76 عشًّا لأن جنس أحد الطائرين أو كتلته مفقود. كان الذكور أثقل من شريكاتهم بمقدار 682 غ في المتوسط (الانحراف المعياري للفروق 402 غ؛ فترة الثقة 95% من 587 إلى 776 غ؛ اختبار t للعيّنات المزدوجة، <span dir="ltr" style="white-space:nowrap">t(71) = 14.38</span>، <span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span>)، أي 20% من متوسط كتلة الإناث. وكان الذكر هو الأثقل في 69 من 72 زوجًا. وتراوحت تقديرات الجزر الثلاث بين 633 و724 غ.</p>
</div>
<p>تذكر الفقرة التصميم وعدد الأزواج والحالات المستبعدة والتقدير مع وحدته وفترته والاختبار، ومقارنة يسهل على القارئ تصورها. انظر <a href="/applied-statistics/reporting/writing-statistical-statements/" hreflang="en" lang="en" dir="ltr">Writing Statistical Statements (English)</a>.</p>

<h2 id="limits">الخطوة 9: ما الذي لا تبيّنه النتيجة؟</h2>
<ul>
  <li><strong>أماكن وسنوات أخرى.</strong> الأعشاش من ثلاث جزر وثلاثة مواسم، ولم توصف بأنها عيّنة عشوائية. تعبّر الفترة عن التباين العشوائي بين الأعشاش، لا عن عدم اليقين هذا.</li>
  <li><strong>أوقات أخرى من السنة.</strong> تتغير كتلة جسم البطريق خلال موسم التكاثر. فالنتيجة خاصة بمرحلة البيضة الواحدة.</li>
  <li><strong>كل زوج على حدة.</strong> الفترة من 587 إلى 776 غرامًا خاصة بالمتوسط. أما الأزواج المفردة فاختلافها أكبر بكثير: من <span dir="ltr" style="white-space:nowrap">−50</span> إلى 1,600 غرام.</li>
  <li><strong>السبب.</strong> تبيّن البيانات أن الكتلتين مختلفتان، ولا تفسر لماذا.</li>
</ul>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. ذكر زميل أن <span dir="ltr" style="white-space:nowrap">n = 144</span> طائرًا واستخدم اختبار t لعيّنتين. ما الخطأ؟</summary>
  <p>طائرا العش الواحد غير مستقلين. في التحليل 72 وحدة مستقلة هي الأزواج. يبقى التقدير 682 غ، لكن الخطأ المعياري يأتي من صيغة تخص تصميمًا آخر.</p>
</details>
<details class="clab-answer">
  <summary>2. الخطأ المعياري هو <span dir="ltr" style="white-space:nowrap">402/√72 = 47.4</span> غ، وكان سيبلغ 51.4 غ دون ازدواج. لماذا المكسب صغير إلى هذا الحد؟</summary>
  <p>يفيد الازدواج بفضل الارتباط بين الشريكين، وهو هنا 0.15 فقط. ولو كان الارتباط 0 لما تحقق أي مكسب. وفي <a href="/ar/inference/classical-tests/paired-t-test/">درس اختبار t للعيّنات المزدوجة</a> مختبر لهذه الفكرة.</p>
</details>
<details class="clab-answer">
  <summary>3. هل يجوز أن نكتب «95% من الذكور أثقل من شريكاتهم بمقدار 587 إلى 776 غ»؟</summary>
  <p>لا. تتعلق الفترة بمتوسط الفرق. والانحراف المعياري للفروق المفردة 402 غ، فكثير من الأزواج يقع خارجها.</p>
</details>

<h2 id="references">المراجع</h2>
<ul lang="en" dir="ltr">
  <li>Gorman KB, Williams TD, Fraser WR (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus <em>Pygoscelis</em>). <em>PLoS ONE</em> 9(3), e90081. doi:10.1371/journal.pone.0090081</li>
  <li>Horst AM, Hill AP, Gorman KB (2022). Palmer Archipelago penguins data in the palmerpenguins R package: an alternative to Anderson’s irises. <em>The R Journal</em> 14(1), 244–254. doi:10.32614/RJ-2022-020</li>
  <li>Data: package palmerpenguins, file penguins_raw, licence CC0. Collected by Kristen Gorman with the Palmer Station Long Term Ecological Research program. We kept the Adélie rows and six columns, and split the bird label (N1A1) into nest and bird.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/">→ فهرس الدروس العربية</a>
    <a class="btn" href="/ar/inference/classical-tests/paired-t-test/">التالي: اختبار t للعيّنات المزدوجة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
