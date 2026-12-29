---
layout: default
title: "الدليل 4: الانحدار الخطي البسيط في R وPython"
description: "ملاءمة خط مستقيم في R وPython: الرسم والميل مع فترة الثقة وفحص البواقي والتنبؤ لحالة جديدة واحدة، ثم جملة للتقرير."
permalink: /ar/software/simple-linear-regression/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-simple-linear-regression
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 4</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>الانحدار الخطي البسيط في R وPython</h1>
    <p><a href="/software/simple-linear-regression/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ابدأ بعمودين عدديين وانتهِ بجملة واحدة للتقرير. تتبع اللغتان الخطوات الخمس نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة: 60 عملية توصيل لساعٍ واحد، مع المسافة بالكيلومتر والزمن بالدقيقة.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/software/">نظرة عامة على البرمجيات</a>
      <a class="btn btn-outline" href="/ar/software/two-categorical-variables/">الدليل 3: متغيران فئويان</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والنظر إلى البيانات</a></li>
  <li><a href="#fit">الخطوة 2: ملاءمة الخط</a></li>
  <li><a href="#residuals">الخطوة 3: فحص البواقي</a></li>
  <li><a href="#predict">الخطوة 4: التنبؤ</a></li>
  <li><a href="#report">الخطوة 5: التقرير</a></li>
  <li><a href="#differences">أين قد تفاجئك البرامج</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: كم يزيد زمن التوصيل مع كل كيلومتر إضافي؟ الزمن هو متغير الاستجابة والمسافة هي المتنبئ. والترتيب مهم، لأن خط انحدار الزمن على المسافة ليس خط انحدار المسافة على الزمن.</p>
<p>تفترض الطريقة أن متوسط الزمن يتغير وفق خط مستقيم، وأن عمليات التوصيل مستقلة، وأن التشتت حول الخط ثابت. وتفترض الفترات الدقيقة أيضًا أن الأخطاء تتبع التوزيع الطبيعي. راجع درس <a href="/ar/modeling/assumptions/why-assumptions/">لماذا تهمّ الافتراضات</a>.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas وMatplotlib و<span dir="ltr" style="white-space:nowrap">SciPy 1.7</span> أو أحدث. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">SciPy 1.18.1</span>.</p>
<ul>
  <li><a href="/software/simple-linear-regression/deliveries.csv" download>البيانات: deliveries.csv</a></li>
  <li><a href="/software/simple-linear-regression/simple-linear-regression.R" download>نص R: simple-linear-regression.R</a></li>
  <li><a href="/software/simple-linear-regression/simple-linear-regression.py" download>نص Python: simple-linear-regression.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والنظر إلى البيانات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/simple-linear-regression/deliveries.csv"
d &lt;- read.csv(url)
summary(d[, c("distance_km", "minutes")])
d &lt;- d[!is.na(d$minutes), ]
nrow(d)
plot(minutes ~ distance_km, data = d)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>  distance_km       minutes
 Min.   : 1.60   Min.   :14.00
 1st Qu.: 5.55   1st Qu.:26.00
 Median : 9.95   Median :37.00
 Mean   :10.04   Mean   :37.67
 3rd Qu.:15.05   3rd Qu.:48.75
 Max.   :19.90   Max.   :71.00
                 NA's   :2
[1] 58</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/simple-linear-regression/deliveries.csv"
d = pd.read_csv(url)
print(d[["distance_km", "minutes"]].describe().round(2))
d = d.dropna(subset=["minutes"])
print(len(d))
plt.scatter(d["distance_km"], d["minutes"])
plt.show()</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>       distance_km  minutes
count        60.00    58.00
mean         10.04    37.67
std           5.38    14.27
min           1.60    14.00
25%           5.55    26.00
50%           9.95    37.00
75%          15.05    48.75
max          19.90    71.00
58</code></pre>
  </div>
</div>
<p>لا يوجد زمن مسجل لعمليتين، فتبقى 58 عملية. تمتد المسافات من 1.6 إلى 19.9 كم. تذكّر هذا المدى، لأن البيانات لا تدعم الخط إلا داخله.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="slr-fit-t slr-fit-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="slr-fit-t">زمن التوصيل مقابل المسافة</title><desc id="slr-fit-d">مخطط انتشار لـ 58 عملية توصيل مع الخط الملائم الذي يرتفع من 17 دقيقة عند 1.6 كم إلى 62 دقيقة عند 19.9 كم. تقع النقاط على جانبي الخط.</desc><text x="40" y="207" text-anchor="middle">0</text><text x="112" y="207" text-anchor="middle">5</text><text x="184" y="207" text-anchor="middle">10</text><text x="256" y="207" text-anchor="middle">15</text><text x="328" y="207" text-anchor="middle">20</text><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">0</text><line x1="40" x2="328" y1="145.5" y2="145.5" stroke="#dce7ec"/><text x="34" y="150" text-anchor="end">20</text><line x1="40" x2="328" y1="101.0" y2="101.0" stroke="#dce7ec"/><text x="34" y="105" text-anchor="end">40</text><line x1="40" x2="328" y1="56.5" y2="56.5" stroke="#dce7ec"/><text x="34" y="60" text-anchor="end">60</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">80</text><text x="184" y="225" text-anchor="middle">المسافة (كم)؛ رأسيًا: الزمن (دقيقة)</text><circle cx="83.2" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.7" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="120.6" cy="132.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="258.9" cy="81.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184.0" cy="85.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="114.9" cy="158.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="192.6" cy="98.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="326.6" cy="65.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="245.9" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184.0" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="289.1" cy="47.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="99.0" cy="152.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="315.0" cy="67.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="258.9" cy="81.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90.4" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="117.8" cy="132.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="276.2" cy="76.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="220.0" cy="72.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="63.0" cy="156.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="256.0" cy="85.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="155.2" cy="129.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="117.8" cy="121.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.8" cy="116.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="106.2" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="306.4" cy="63.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="202.7" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="135.0" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="233.0" cy="87.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="215.7" cy="85.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="83.2" cy="138.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="99.0" cy="143.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="142.2" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="303.5" cy="58.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="114.9" cy="123.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="266.1" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="148.0" cy="116.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="267.5" cy="94.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="86.1" cy="156.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.8" cy="134.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="156.6" cy="112.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="270.4" cy="74.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="78.9" cy="156.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="126.4" cy="125.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="284.8" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="93.3" cy="136.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="244.5" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="132.2" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="182.6" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="68.8" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="207.0" cy="112.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="207.0" cy="98.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.7" cy="129.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.7" cy="123.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="215.7" cy="74.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="222.9" cy="78.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="310.7" cy="63.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="148.0" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="316.5" cy="32.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="63.0" y1="151.9" x2="326.6" y2="51.1" stroke="#9a3412" stroke-width="2.5"/></svg>
<p>انظر إلى الرسم قبل أي ملاءمة. الخط المستقيم ملخص معقول هنا: لا يظهر انحناء واضح ولا نقطة بعيدة عن البقية. ويتضمن الشكل خط الخطوة 2 أيضًا.</p>

<h2 id="fit">الخطوة 2: ملاءمة الخط</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- lm(minutes ~ distance_km, data = d)
signif(coef(summary(fit)), 4)
round(confint(fit), 2)
round(c(residual_sd = sigma(fit), r_squared = summary(fit)$r.squared), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error t value  Pr(&gt;|t|)
(Intercept)   13.150     1.4410   9.128 1.119e-12
distance_km    2.476     0.1281  19.330 1.895e-26
            2.5 % 97.5 %
(Intercept) 10.26  16.04
distance_km  2.22   2.73
residual_sd   r_squared
      5.198       0.870</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x, y = d["distance_km"], d["minutes"]
n = len(d)
fit = stats.linregress(x, y)
t = stats.t.ppf(0.975, n - 2)
print(f"intercept {fit.intercept:.3f}, SE {fit.intercept_stderr:.3f}")
print(f"slope {fit.slope:.3f}, SE {fit.stderr:.3f}, p = {fit.pvalue:.1e}")
low, high = fit.slope - t * fit.stderr, fit.slope + t * fit.stderr
print(f"95% CI for the slope: {low:.2f} to {high:.2f}")
fitted = fit.intercept + fit.slope * x
resid = y - fitted
s = (sum(resid**2) / (n - 2)) ** 0.5
print(f"residual SD {s:.3f}, R-squared {fit.rvalue**2:.3f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>intercept 13.150, SE 1.441
slope 2.476, SE 0.128, p = 1.9e-26
95% CI for the slope: 2.22 to 2.73
residual SD 5.198, R-squared 0.870</code></pre>
  </div>
</div>
<p>الخط الملائم هو: الزمن يساوي 13.15 زائد 2.476 مضروبًا في المسافة. ويقابل كل كيلومتر إضافي 2.48 دقيقة إضافية في المتوسط (فترة الثقة 95% من 2.22 إلى 2.73).</p>
<p>الحد الثابت، 13.15 دقيقة، هو المتوسط الملائم عند المسافة 0. لا توجد عملية بهذه المسافة، لكن أقصرها، 1.6 كم، قريبة منها. ويمكنك قراءته على أنه زمن التحميل والتسليم، إذا بقي الخط صالحًا تحت 1.6 كم.</p>
<p>يصف الانحراف المعياري للبواقي، 5.198 دقيقة، التشتت حول الخط. وتعني <span dir="ltr" style="white-space:nowrap">R² = 0.870</span> أن الخط يفسّر 87% من التباين في الزمن في هذه البيانات. وهي لا تعني أن الخط المستقيم هو الشكل الصحيح.</p>

<h2 id="residuals">الخطوة 3: فحص البواقي</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>plot(fitted(fit), resid(fit)); abline(h = 0)
third &lt;- cut(rank(fitted(fit)), 3, labels = c("low", "middle", "high"))
round(tapply(resid(fit), third, mean), 1)
round(tapply(resid(fit), third, sd), 1)
round(range(rstandard(fit)), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>   low middle   high
  -1.1    2.2   -1.2
   low middle   high
   4.3    5.1    5.5
[1] -2.35  2.06</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>plt.scatter(fitted, resid)
plt.axhline(0)
plt.show()
third = pd.cut(fitted.rank(), 3, labels=["low", "middle", "high"]).rename("fitted")
print(resid.groupby(third, observed=True).agg(["mean", "std"]).round(1))
sxx = sum((x - x.mean()) ** 2)
standardized = resid / (s * (1 - 1 / n - (x - x.mean()) ** 2 / sxx) ** 0.5)
print(round(standardized.min(), 2), round(standardized.max(), 2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>        mean  std
fitted
low     -1.1  4.3
middle   2.2  5.1
high    -1.2  5.5
-2.35 2.06</code></pre>
  </div>
</div>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="slr-res-t slr-res-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="slr-res-t">البواقي مقابل الأزمنة الملائمة</title><desc id="slr-res-d">مخطط انتشار للبواقي وعددها 58 مقابل الأزمنة الملائمة، مع خط أفقي عند الصفر. تشكل النقاط شريطًا عرضه ثابت تقريبًا. وتقع في الوسط فوق الصفر أكثر بقليل.</desc><text x="40" y="207" text-anchor="middle">10</text><text x="112" y="207" text-anchor="middle">25</text><text x="184" y="207" text-anchor="middle">40</text><text x="256" y="207" text-anchor="middle">55</text><text x="328" y="207" text-anchor="middle">70</text><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">−15</text><line x1="40" x2="328" y1="101.0" y2="101.0" stroke="#dce7ec"/><text x="34" y="105" text-anchor="end">0</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">15</text><text x="184" y="225" text-anchor="middle">الزمن الملائم؛ رأسيًا: البقية (دقيقة)</text><circle cx="90.8" cy="92.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.0" cy="141.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="121.7" cy="107.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="235.7" cy="111.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="174.0" cy="47.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="116.9" cy="172.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="181.1" cy="91.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="291.6" cy="139.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="225.1" cy="169.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="174.0" cy="64.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="260.7" cy="53.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="103.8" cy="138.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="282.1" cy="133.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="235.7" cy="111.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="96.7" cy="99.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="119.3" cy="104.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="250.0" cy="117.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="203.7" cy="48.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="74.1" cy="113.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="233.4" cy="120.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="150.2" cy="136.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="119.3" cy="74.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.6" cy="72.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="109.8" cy="127.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="275.0" cy="112.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="189.4" cy="83.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="133.6" cy="56.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="214.4" cy="102.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="200.1" cy="79.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90.8" cy="86.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="103.8" cy="114.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="139.5" cy="93.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="272.6" cy="97.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="116.9" cy="77.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="241.7" cy="124.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="144.2" cy="93.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="242.9" cy="156.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="93.1" cy="137.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.6" cy="120.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="151.4" cy="90.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="245.3" cy="105.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="87.2" cy="129.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="126.4" cy="95.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="257.1" cy="72.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="99.1" cy="91.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="223.9" cy="102.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="131.2" cy="53.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="172.8" cy="104.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="78.9" cy="89.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="193.0" cy="141.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="193.0" cy="106.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.0" cy="111.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.0" cy="93.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="200.1" cy="49.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="206.0" cy="68.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278.5" cy="117.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="144.2" cy="69.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="283.3" cy="39.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="40.0" y1="101.0" x2="328.0" y2="101.0" stroke="#9a3412" stroke-width="2.5"/></svg>
<p>تقسم الشيفرة أيضًا عمليات التوصيل إلى ثلاث مجموعات بحسب الزمن الملائم. والمهم سؤالان:</p>
<ul>
  <li><strong>هل الشكل صحيح؟</strong> متوسطات البواقي هي <span dir="ltr" style="white-space:nowrap">−1.1</span> و2.2 و<span dir="ltr" style="white-space:nowrap">−1.2</span> دقيقة، وهذا يلمّح إلى انحناء طفيف. وتختبر إضافةُ حد تربيعي ذلك وتعطي <span dir="ltr" style="white-space:nowrap">p = 0.14</span>، فالدليل على وجود منحنى ضعيف.</li>
  <li><strong>هل التشتت ثابت؟</strong> الانحرافات المعيارية هي 4.3 و5.1 و5.5 دقيقة. وهي متقاربة بما يكفي لاستخدام الفترات المعتادة.</li>
</ul>
<p>تمتد البواقي المعيارية من <span dir="ltr" style="white-space:nowrap">−2.35</span> إلى 2.06، فلا توجد عملية شاذة بشدة. أما الاستقلال فلا يُقرأ من هذا الرسم، بل يعتمد على طريقة جمع البيانات: فقد تتأثر عمليات اليوم الواحد بحركة المرور نفسها. ويعرض درس <a href="/ar/modeling/diagnostics/residual-plots/">رسوم البواقي</a> أنماطًا أخرى.</p>

<h2 id="predict">الخطوة 4: التنبؤ</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- data.frame(distance_km = 10)
round(predict(fit, new, interval = "confidence"), 1)
round(predict(fit, new, interval = "prediction"), 1)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>   fit  lwr  upr
1 37.9 36.5 39.3
   fit  lwr  upr
1 37.9 27.4 48.4</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x0 = 10
mean = fit.intercept + fit.slope * x0
h = 1 / n + (x0 - x.mean()) ** 2 / sxx
half_mean = t * s * h**0.5
half_new = t * s * (1 + h) ** 0.5
print(f"mean time {mean:.1f}, 95% CI {mean - half_mean:.1f} to {mean + half_mean:.1f}")
print(f"one delivery: {mean - half_new:.1f} to {mean + half_new:.1f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>mean time 37.9, 95% CI 36.5 to 39.3
one delivery: 27.4 to 48.4</code></pre>
  </div>
</div>
<p>الزمن الملائم لمسافة 10 كم هو 37.9 دقيقة، وله فترتان مختلفتان:</p>
<ul>
  <li><strong>من 36.5 إلى 39.3 دقيقة</strong> هي فترة الثقة 95% <em>لمتوسط</em> زمن جميع عمليات التوصيل بمسافة 10 كم.</li>
  <li><strong>من 27.4 إلى 48.4 دقيقة</strong> هي فترة التنبؤ 95% لعملية توصيل جديدة <em>واحدة</em>. وهي تضيف تشتت العمليات المفردة حول المتوسط.</li>
</ul>
<p>إذا أردت إخبار زبون بموعد وصول الساعي فاستخدم الفترة الثانية. مع زيادة البيانات تضيق الفترة الأولى كثيرًا. أما الثانية فلا، لأن العمليات المفردة تبقى متفاوتة. ويقارن درس <a href="/ar/modeling/simple-linear-regression/prediction/">التنبؤ</a> بين الفترتين.</p>

<h2 id="report">الخطوة 5: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>b &lt;- coef(fit)[["distance_km"]]
ci &lt;- confint(fit)["distance_km", ]
sprintf("slope %.2f min per km, 95%% CI %.2f to %.2f, n = %d, R-squared = %.2f",
        b, ci[1], ci[2], nobs(fit), summary(fit)$r.squared)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] "slope 2.48 min per km, 95% CI 2.22 to 2.73, n = 58, R-squared = 0.87"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(f"slope {fit.slope:.2f} min per km, 95% CI {low:.2f} to {high:.2f}, "
      f"n = {n}, R-squared = {fit.rvalue**2:.2f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>slope 2.48 min per km, 95% CI 2.22 to 2.73, n = 58, R-squared = 0.87</code></pre>
  </div>
</div>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>سُجل الزمن لـ 58 من 60 عملية توصيل (المسافات من 1.6 إلى 19.9 كم). وفي انحدار خطي بسيط ارتبط كل كيلومتر إضافي بزيادة قدرها 2.48 دقيقة (فترة الثقة 95% من 2.22 إلى 2.73؛ <span dir="ltr" style="white-space:nowrap">R² = 0.87</span>). ولم تُظهر البواقي خروجًا واضحًا عن الخط المستقيم ولا عن ثبات التشتت. ولعملية توصيل واحدة بمسافة 10 كم كانت فترة التنبؤ 95% من 27.4 إلى 48.4 دقيقة.</p></div>

<h2 id="differences">أين قد تفاجئك البرامج</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الفروق والفخاخ في اللغتين</caption>
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">ترتيب المتغيرين</th><td><code dir="ltr">lm(y ~ x)</code></td><td><code dir="ltr">linregress(x, y)</code></td></tr>
<tr><th scope="row">القيم المفقودة</th><td>تحذف <code dir="ltr">lm()</code> الصفوف من دون رسالة</td><td>تعيد <code dir="ltr">linregress()</code> القيمة <code dir="ltr">nan</code></td></tr>
<tr><th scope="row">فترة التنبؤ</th><td><code dir="ltr">predict()</code></td><td>غير موجودة في <code dir="ltr">linregress()</code>؛ انظر الخطوة 4</td></tr>
<tr><th scope="row">الانحراف المعياري للبواقي</th><td><code dir="ltr">sigma()</code></td><td>احسبه بنفسك؛ فالقيمة <code dir="ltr">stderr</code> تخص الميل</td></tr>
<tr><th scope="row">التنبؤ عند 60 كم</th><td>161.7 دقيقة، من دون تحذير</td><td>161.7 دقيقة، من دون تحذير</td></tr>
</tbody>
</table>
</div>
<p>تحقق من الصف الأول في كل نص برمجي. فالمتغيران يأتيان بترتيبين متعاكسين، والترتيب الخاطئ لا يعطي رسالة خطأ بل خطًا آخر. ويبيّن الصف الأخير أن اللغتين لا تعرفان أين تنتهي بياناتك.</p>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. بدّلت المتغيرين ولاءمت انحدار المسافة على الزمن، فكان الميل 0.351 كم لكل دقيقة. لماذا لا يساوي <span dir="ltr" style="white-space:nowrap">1/2.476 = 0.404</span>؟</summary>
  <p>تصغّر الملاءمتان أخطاء مختلفة: الأولى أخطاء الزمن، والثانية أخطاء المسافة. وحاصل ضرب الميلين هو R²: <span dir="ltr" style="white-space:nowrap">2.476 × 0.351 = 0.87</span>. ولا يكون أحدهما مقلوب الآخر إلا إذا وقعت جميع النقاط على خط واحد تمامًا.</p>
</details>
<details class="clab-answer">
  <summary>2. سجّل زميل المسافة بالمتر. أي الأعداد تتغير؟</summary>
  <p>يُقسم الميل وخطؤه المعياري وفترته على 1,000، فيصبح الميل 0.002476 دقيقة لكل متر. ويبقى الحد الثابت وR² والبواقي والقيمة الاحتمالية والتنبؤات كما هي. فالميل الصغير لا يعني علاقة ضعيفة. انظر إلى الوحدة.</p>
</details>
<details class="clab-answer">
  <summary>3. يتنبأ النموذج بزمن 161.7 دقيقة لمسافة 60 كم. هل تستخدم هذا العدد؟</summary>
  <p>لا. أطول عملية في البيانات 19.9 كم. وقد تمر رحلة طولها 60 كم بطرق أسرع، فيختلف الزمن لكل كيلومتر. والفترة المطبوعة لا تشمل هذا الخطر، لأنها تفترض أن الخط يستمر.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li>وثائق R: ‏<code dir="ltr">?lm</code> و<code dir="ltr">?predict.lm</code> و<code dir="ltr">?rstandard</code>.</li>
  <li>وثائق SciPy: ‏<code dir="ltr">scipy.stats.linregress</code>.</li>
  <li>الدروس التي يعتمد عليها الدليل: <a href="/ar/modeling/simple-linear-regression/slope/">الميل</a>، <a href="/ar/modeling/simple-linear-regression/r-squared/">معامل التحديد</a>، <a href="/ar/modeling/simple-linear-regression/residuals/">البواقي</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/two-categorical-variables/">→ الدليل 3: متغيران فئويان</a>
    <a class="btn btn-outline" href="/ar/modeling/simple-linear-regression/">دروس الانحدار الخطي البسيط</a>
    <a class="btn" href="/ar/software/compare-several-groups/">الدليل 5: مقارنة عدة مجموعات ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
