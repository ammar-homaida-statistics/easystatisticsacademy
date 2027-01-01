"""Batch #152: corrections in four Descriptive Visualization lessons (EN + AR), Arabic Code Lab groups 4 to 6 with the Beginner page, software
guide 5 (several groups, EN + AR), printable regression summary (EN + AR), versions for the five shared scripts.
The ANOVA, Welch and regression numbers are recomputed here from the published data; Tukey's p-values and limits were compared in R 4.3.3
(TukeyHSD) and SciPy 1.18.1 (tukey_hsd) and are fixed here. The share of samples with a flagged point used 100,000 NumPy samples."""
import csv
import hashlib
import html
import math
import random
import re
import unittest
from fractions import Fraction as F
from statistics import mean,median,stdev
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
V="/descriptive/visualization/";CL="/code-lab/beginner/";G5="/software/compare-several-groups/";G4="/software/simple-linear-regression/";SM="/modeling/summary/"
GROUPS={"describing-data":("standard-deviation-divisor","quantiles-and-quartiles","rounding-for-reports"),"first-plots":("histogram-bins","boxplot-outliers","bar-chart-order"),"functions-and-loops":("first-function","loops-and-empty-input","loop-or-vectorised")}
NEW=[CL+g+"/"+s+"/" for g,l in GROUPS.items() for s in l]
EN=lambda u:raw(u.strip("/")+"/index.html")
no_english=lambda t:re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---|\{%.*?%\}|<script.*?</script>|<style.*?</style>|<!--.*?-->|\\\[.*?\\\]","",re.sub(r'<a [^>]*lang="en".*?</a>|<pre.*?</pre>|<(\w+)[^>]* dir="ltr"[^>]*>(?:(?!<\1\b).)*?</\1>',"",t,flags=re.S),flags=re.S|re.M))))

class Corrections(unittest.TestCase):
    CASES=[("scatterplots",("little or no association",),("no linear association, but look for a curved pattern","Pearson's r is 0"),("ارتباط ضعيف أو معدوم",),("لا ارتباط خطيًا","مساويًا 0")),
        ("misleading-graphs",("when a graph axis does not begin","Graph axes should use consistent intervals","Are scales equally spaced?"),("when the axis of a bar chart does not begin at zero","A logarithmic axis is not such a mistake","equal distances show equal ratios"),("ألا يبدأ محور الرسم من الصفر","فترات منتظمة","هل المقاييس متساوية التباعد؟"),("ألا يبدأ محور مخطط الأعمدة من الصفر","المحور اللوغاريتمي","نسبًا متساوية")),
        ("boxplots",("two equal halves",),("About half of the observations lie on each side","37% of the samples with n = 50 and 52% of those with n = 100","about 90%"),("نصفين متساويين",),("يقع نحو نصف المشاهدات","37%","52%","90%")),
        ("choosing-the-right-graph",(),("One Numerical Variable in Several Groups","Side-by-side boxplots","Two Categorical Variables","Grouped bar chart"),(),("متغير عددي في عدة مجموعات","مخططات صندوقية متجاورة","متغيران فئويان"))]
    def test_statements(self):
        for s,bad,good,abad,agood in self.CASES:
            for v,b,g in ((V+s+"/",bad,good),("/ar"+V+s+"/",abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
            for tag in ("h2","h3","li"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(page(V+s+"/")))),len(re.findall("<%s[ >]"%tag,main(page("/ar"+V+s+"/")))),(s,tag))
    def test_curved_example(self):
        x=range(-5,6);self.assertEqual(sum(F(a)*(a*a-10) for a in x),0);self.assertEqual(mean(a*a for a in x),10)     # covariance of x and x squared
    def test_flagged_points(self):
        r=random.Random(152)
        def share(n,draw,R=4000):
            c=0
            for _ in range(R):
                x=sorted(draw() for _ in range(n));a,b=median(x[:n//2]),median(x[(n+1)//2:]);c+=x[0]<a-1.5*(b-a) or x[-1]>b+1.5*(b-a)
            return c/R
        for n,draw,want in ((50,lambda:r.gauss(0,1),.366),(100,lambda:r.gauss(0,1),.523),(50,lambda:r.expovariate(1),.903)):self.assertLess(abs(share(n,draw)-want),.035)

class ArabicCodeLab(unittest.TestCase):
    def test_same_content(self):
        for u in NEW:
            e,a=EN(u),page("/ar"+u);balanced(self,a,u);self.assertEqual(re.findall(r"<pre.*?</pre>",e,re.S),re.findall(r"<pre.*?</pre>",a,re.S),u)
            for tag in ("h1","h2","ol","ul","li","p","details","strong","em"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(e))),len(re.findall("<%s[ >]"%tag,main(a))),(u,tag))
            code=lambda t:sorted(re.findall(r"<code[^>]*>(.*?)</code>",re.sub(r"<pre.*?</pre>","",t,flags=re.S)));self.assertEqual(code(e),code(a),u)
            self.assertEqual(re.findall(r'\bid="([^"]+)"',main(e)),re.findall(r'\bid="([^"]+)"',main(a)));self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',a));self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
    def test_language(self):
        for u in ["/ar"+u for u in NEW]+["/ar"+CL,"/ar"+G5,"/ar"+SM]:t=page(u);self.assertEqual(no_english(t),[],u);self.assertNotRegex(re.sub(r"<pre.*?</pre>","",t,flags=re.S),r"\[\[(?!2, 4\))|عبارة عن");self.assertTrue(70<=len(front(t,"description"))<=200,u);self.assertEqual((front(t,"lang"),front(t,"permalink")),("ar",u))
    def test_pairs_links_and_order(self):
        rows=pairs(ROOT);index,home,level=page("/ar/"),page("/ar/code-lab/"),page("/ar"+CL);paired={r[1] for r in rows};chain=[CL+"data-frames/joining-tables/"]+NEW
        for u in NEW:
            e,a=EN(u),page("/ar"+u);k=front(e,"translation_pair");self.assertEqual(front(a,"translation_pair"),k);self.assertIn((k,u,"/ar"+u),rows);self.assertEqual(index.count('href="/ar%s"'%u),1);self.assertIn('href="/ar%s"'%u,home);self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,e)
            self.assertEqual((e.count("<noscript>"),a.count("<noscript>")),(1,1))
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',a):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="/ar%s">'%b,page("/ar"+a));self.assertIn('<a class="btn btn-outline" href="/ar%s">'%a,page("/ar"+b))
        self.assertIn(("code-lab-beginner-section",CL,"/ar"+CL),rows)
        ex=lambda t,p:re.findall(r'<li><a href="%s(/code-lab/[^"]+)">([\d.]+)'%p,t);self.assertEqual(ex(page(CL),""),ex(level,"/ar"));self.assertEqual(len(ex(level,"/ar")),18)
        for tag in ("h1","h2","h3","p","li","section"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(page(CL)))),len(re.findall("<%s[ >]"%tag,main(level))),tag)
        for f in (ROOT/"ar").rglob("*.md"):self.assertNotRegex(f.read_text(encoding="utf-8"),r'href="/code-lab/beginner/[^"]*"(?! lang="en" dir="ltr">English version)',f)

def scores():
    g={}
    with (ROOT/"software/compare-several-groups/study-methods.csv").open(encoding="utf-8") as f:
        rows=list(csv.DictReader(f))
    for r in rows:
        if r["score"]:g.setdefault(r["method"],[]).append(int(r["score"]))
    return rows,[g[m] for m in ("reread","notes","quiz")]
p2=lambda f,v:(1+2*f/v)**(-v/2)                                      # upper tail of F with 2 and v degrees of freedom

class Guide5(unittest.TestCase):
    def test_numbers(self):
        rows,g=scores();self.assertEqual(len(rows),60);self.assertEqual([len(x) for x in g],[19,20,19]);self.assertEqual(sorted(r["method"] for r in rows if not r["score"]),["quiz","reread"])
        self.assertEqual([f"{mean(x):.2f}" for x in g],["66.84","72.35","76.47"]);self.assertEqual([f"{stdev(x):.2f}" for x in g],["9.42","7.39","8.66"]);self.assertEqual(f"{9.42/7.39:.1f}","1.3")
        A=sum(g,[]);m=mean(A);b=sum(len(x)*(mean(x)-m)**2 for x in g);w=sum(sum((v-mean(x))**2 for v in x) for x in g);ms=w/55;f=b/2/ms
        self.assertEqual((f"{b:.1f}",f"{w:.1f}",f"{b/2:.1f}",f"{ms:.1f}",f"{f:.3f}",f"{p2(f,55):.5f}"),("887.6","3983.8","443.8","72.4","6.127","0.00396"));self.assertEqual((f"{b+w:.0f}",f"{b/(b+w):.2f}",f"{(b-2*ms)/(b+w+ms):.2f}"),("4871","0.18","0.15"))
        W=[len(x)/stdev(x)**2 for x in g];S=sum(W);c=sum(a*mean(x) for a,x in zip(W,g))/S;L=sum((1-a/S)**2/(len(x)-1) for a,x in zip(W,g));fw=sum(a*(mean(x)-c)**2 for a,x in zip(W,g))/2/(1+2*L/8);v=8/(3*L)
        self.assertEqual((f"{fw:.2f}",f"{v:.1f}",f"{p2(fw,v):.4f}"),("5.30","36.0","0.0096"))
        r=[(x-mean(q))/math.sqrt(ms*(1-1/len(q))) for q in g for x in q];self.assertEqual((f"{min(r):.2f}",f"{max(r):.2f}"),("-1.99","2.07"))
        for (i,j),want in {(1,0):"5.508 -1.060 12.075",(2,0):"9.632 2.980 16.283",(2,1):"4.124 -2.444 10.691"}.items():
            d=mean(g[i])-mean(g[j]);h=3.40680/2**.5*math.sqrt(ms*(1/len(g[i])+1/len(g[j])));self.assertLess(max(abs(x-float(y)) for x,y in zip((d,d-h,d+h),want.split())),.002)
        for u in (G5,"/ar"+G5):t=text(page(u));[self.assertIn(x,t,u) for x in ("66.84","76.47","443.8","72.4","6.13","0.0040","5.30","0.0096","9.6","16.3","12.1","10.7","0.117","0.049","12%","3.46","0.068","0.15")]
    def test_codes_and_single_t_test(self):
        _,g=scores();x=[3]*19+[1]*20+[2]*19;y=sum(g,[]);mx,my=mean(x),mean(y);b=sum((a-mx)*(c-my) for a,c in zip(x,y))/sum((a-mx)**2 for a in x);ss=b*b*sum((a-mx)**2 for a in x);T=sum((c-my)**2 for c in y);self.assertEqual(f"{ss/((T-ss)/56):.2f}","3.46")
        a,c=g[0],g[1];s2=(18*stdev(a)**2+19*stdev(c)**2)/37;t=(mean(c)-mean(a))/math.sqrt(s2*(1/19+1/20));self.assertGreater(t,2.0262);self.assertLess(t,2.05)      # p slightly below 0.05
        r=random.Random(152);hit=0
        for _ in range(4000):
            z=[[r.gauss(0,1) for _ in range(n)] for n in (19,20,19)];s=math.sqrt(sum(sum((v-mean(q))**2 for v in q) for q in z)/55);m=[mean(q) for q in z];hit+=any(abs(m[i]-m[j])>2.0040*s*math.sqrt(1/len(z[i])+1/len(z[j])) for i,j in ((0,1),(0,2),(1,2)))
        self.assertLess(abs(hit/4000-.121),.02)
    def test_code_matches_the_scripts(self):
        en,ar=page(G5),page("/ar"+G5);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(en),pre(ar));self.assertEqual(len(pre(en)),20)
        for cls,ext in (("r","R"),("python","py")):
            src=raw(G5.strip("/")+"/compare-several-groups."+ext);left=src
            for x in [html.unescape(b) for b in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,en,re.S)]:self.assertIn(x,src);left=left.replace(x,"")
            self.assertEqual([l for l in left.splitlines() if l.strip() and not l.startswith("#")],[])
            if ext=="py":compile(src,"guide5.py","exec")
    def test_parity_and_links(self):
        en,ar=main(page(G5)),main(page("/ar"+G5));rows=pairs(ROOT);self.assertIn(("software-compare-several-groups",G5,"/ar"+G5),rows)
        for tag in ("h2","p","li","tr","th","td","details","strong","em","svg","circle"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),tag)
        self.assertEqual(en.count("<circle"),58)
        for p in ("","/ar"):
            t=page(p+G5);balanced(self,t,p);ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)));[self.assertIn(a,ids) for a in re.findall(r'href="#([^"]+)"',t)];self.assertTrue(70<=len(front(t,"description"))<=200)
            self.assertEqual(page(p+"/software/").count('href="%s%s"'%(p,G5)),2);self.assertIn('href="%s%s"'%(p,G5),page(p+G4))
        self.assertIn("8 أدلة متاحة",page("/ar/software/"));self.assertEqual(page("/ar/").count('href="/ar%s"'%G5),1)

class RegressionSummary(unittest.TestCase):
    def test_numbers(self):
        with (ROOT/"software/simple-linear-regression/deliveries.csv").open(encoding="utf-8") as f:d=[(float(r["distance_km"]),float(r["minutes"])) for r in csv.DictReader(f) if r["minutes"]]
        x,y=zip(*d);n=len(d);mx,my=mean(x),mean(y);sxx=sum((a-mx)**2 for a in x);sxy=sum((a-mx)*(b-my) for a,b in d);b1=sxy/sxx;b0=my-b1*mx;e=[b-b0-b1*a for a,b in d];sse=sum(v*v for v in e);sst=sum((b-my)**2 for b in y);s=math.sqrt(sse/(n-2));t=2.003241
        got=[f"{sxx:.2f}",f"{sxy:.2f}",f"{b1:.3f}",f"{b0:.2f}",f"{sse:.1f}",f"{s:.3f}",f"{s/math.sqrt(sxx):.3f}",f"{b1-t*s/math.sqrt(sxx):.2f}",f"{b1+t*s/math.sqrt(sxx):.2f}",f"{sst:.1f}",f"{1-sse/sst:.3f}",f"{1-sse/sst*(n-1)/(n-2):.3f}"]
        self.assertEqual(got,["1647.17","4077.90","2.476","13.15","1513.1","5.198","0.128","2.22","2.73","11608.8","0.870","0.867"])
        h0=1/n+(10-mx)**2/sxx;m=b0+10*b1;iv=[f"{m+k*t*s*math.sqrt(a+h0):.1f}" for a in (0,1) for k in (-1,1)];self.assertEqual(iv,["36.5","39.3","27.4","48.4"])
        h=[1/n+(a-mx)**2/sxx for a in x];rs=[v/s/math.sqrt(1-q) for v,q in zip(e,h)];ext=max(abs(r)*math.sqrt((n-3)/(n-2-r*r)) for r in rs);cook=max(r*r*q/(1-q)/2 for r,q in zip(rs,h));self.assertEqual((f"{max(h):.3f}",f"{4/n:.3f}",f"{ext:.2f}",f"{cook:.2f}"),("0.078","0.069","2.45","0.16"))
        for u in (SM,"/ar"+SM):w=text(page(u));[self.assertIn(v,w,u) for v in got+iv+["0.078","0.069","2.45","0.16","2.23","0.14","1.97","0.34","0.58","−3.722"]]
        self.assertEqual((f"{math.exp(.677):.2f}",f"{-3.722+6*.677:.2f}",f"{1/(1+math.exp(-.34)):.2f}"),("1.97","0.34","0.58"));self.assertEqual(math.sqrt(1/(1-.75)),2)      # VIF 4 doubles the standard error
    def test_structure(self):
        en,ar=main(page(SM)),main(page("/ar"+SM))
        for tag in ("h2","h3","p","li","tr","th","td","strong"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),tag)
        F_=lambda t:re.findall(r"\\\[.*?\\\]",t,re.S);self.assertEqual(F_(en),F_(ar));self.assertEqual(len(F_(en)),7);self.assertEqual(nums(page(SM)),nums(page("/ar"+SM)));self.assertIn(("regression-summary",SM,"/ar"+SM),pairs(ROOT))
        for p in ("","/ar"):t=page(p+SM);balanced(self,t,p+SM);self.assertIn("#esa-print-summary[hidden]{display:none}",t);self.assertIn('href="%s%s"'%(p,SM),page(p+"/modeling/"));self.assertTrue(70<=len(front(t,"description"))<=200)
        self.assertEqual(page("/ar/").count('href="/ar%s"'%SM),1)

class ScriptVersions(unittest.TestCase):
    def test_version_is_the_hash_of_the_file(self):
        """Browsers and Cloudflare keep a script for hours. A new version makes them load the changed file at once."""
        l=raw("_layouts/default.html");found=dict(re.findall(r'<script src="/(js/[^"?]+)\?v=([0-9a-f]{8})"',l));self.assertEqual(set(found),{"js/search.js","js/js/site.js","js/back-to-top.js","js/lesson-toc.js","js/table-scroll.js"})
        for f,v in found.items():self.assertEqual(v,hashlib.sha256((ROOT/f).read_bytes()).hexdigest()[:8],"%s changed: write the new version in _layouts/default.html"%f)
        self.assertEqual(re.findall(r'<script src="/js/[^"?]+"',l),[])

if __name__=="__main__":unittest.main()
