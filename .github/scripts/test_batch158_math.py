"""Batch #158: corrections in Foundations, Shape and Beta, Arabic regression Lessons 2.4 to 2.6, Code Lab group 11 (resampling, EN + AR),
self-checks on four Applied Statistics hubs (EN + AR), browser-4 split into two jobs.
Published numbers are recomputed with the standard library. The output blocks come from R 4.3.3 and Python (NumPy, SciPy, pandas)."""
import html
import itertools
import math
import random
import re
import unittest
from fractions import Fraction as F
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
FO="/foundations/";SH="/descriptive/shape/";M2="/courses/regression/module-2/";AD="/code-lab/advanced/";G11=[AD+"resampling/"+s+"/" for s in ("bootstrap-interval","permutation-test","cluster-bootstrap")];AP="/applied-statistics/"
LESSONS=("ols-estimator-properties","interpreting-coefficients-multiple","inference-coefficients")
PHI=lambda z:.5*math.erfc(-z/math.sqrt(2))

class Corrections(unittest.TestCase):
    CASES=[(FO+"statistical-questions/",("4 out of 5","single fixed answer"),("3 out of 5 students scored above 70",)),("/ar"+FO+"statistical-questions/",("حصل 4 من 5",),("حصل 3 من 5 طلاب",)),
        (FO+"datasets-as-structures/",("Having both student-level and class-level",),("is not a mistake","in about 42% of the studies","in about 5%")),("/ar"+FO+"datasets-as-structures/",("وضع بيانات على مستوى الطالب",),("فليس خطأ","في نحو 42% من الدراسات","في نحو 5% منها")),
        (FO+"observational-units/",("leads to invalid analysis",),("must take the classes into account",)),("/ar"+FO+"observational-units/",("إلى تحليل غير صالح",),("يراعي التحليل الصفوف",)),
        (FO+"sampling-variability/",("cannot rely on a single sample","cannot trust a single sample"),("One random sample is enough to estimate both",)),(FO+"missing-data/",("Missingness depends on observed data",),("it does not depend on the missing value",)),
        (FO+"common-statistical-misconceptions/",("0.07 percentage",),("0.06 percentage points",)),("/ar"+FO+"common-statistical-misconceptions/",("0.07 نقطة",),("0.06 نقطة مئوية",)),
        (SH+"symmetry-and-skewness/",("suggests real skewness",),("31% of simulated samples with n = 50","47% with n = 200")),("/ar"+SH+"symmetry-and-skewness/",("على التواء حقيقي",),("31% من العيّنات المحاكاة","47% منها")),
        (SH+"z-scores/",("universal way","three important limits"),("four important limits","96.4%","95.5%","24% of samples with n = 100","93% of samples with n = 1000")),("/ar"+SH+"z-scores/",("ثلاثة حدود",),("أربعة حدود مهمة","96.4%","95.5%")),
        (SH+"empirical-rule/",(),("24% of samples with n = 100","93% of samples with n = 1000")),("/ar"+SH+"empirical-rule/",(),("في 24% من العيّنات","وفي 93% منها")),
        (SH+"standardization-when-and-when-not/",("numerical stability and interpretability in these",),("not the predictions, R² or the t-tests of the slopes",)),("/ar"+SH+"standardization-when-and-when-not/",("الاستقرار العددي وسهولة التفسير فيها",),("ولا يغيّر التنبؤات",)),
        (SH+"skewness-and-center-choice/",(),("Mean, also for skewed data","100 × 7 = 700 bed days")),("/ar"+SH+"skewness-and-center-choice/",(),("السؤال عن المجموع الكلي","100 × 7 = 700")),
        ("/probability/distributions/beta-distribution/",("can take any real value",),("Beta(α + s, β + f)","10/14 = 0.714","exactly 0 or 1"))]
    def test_statements(self):
        for u,bad,good in self.CASES:
            t=text(page(u));[self.assertNotIn(x,t,u) for x in bad];[self.assertIn(x,t,u) for x in good];balanced(self,page(u),u)
    def test_numbers(self):
        self.assertEqual(sum(x>70 for x in (60,70,75,80,90)),3);p=2*PHI(-3);self.assertEqual([f"{100*(1-(1-p)**n):.0f}" for n in (100,1000)],["24","93"])
        self.assertEqual((f"{100*PHI(1.8):.1f}",f"{100*(1-math.exp(-3.1)):.1f}"),("96.4","95.5"));self.assertEqual(f"{10/14:.3f}","0.714")
        for n in (2_400_000,1293669+972897):self.assertEqual(f"{196*math.sqrt(.57*.43/n):.2f}","0.06")
    def test_clustered_example(self):
        """20 classes of 25, intraclass correlation 0.2: student-level t-test 42%, class means 5% (100,000 NumPy runs: 42.1 and 5.0)."""
        r=random.Random(158);hit=[0,0];runs=1500
        for _ in range(runs):
            c=[[math.sqrt(.2)*u+math.sqrt(.8)*r.gauss(0,1) for _ in range(25)] for u in (r.gauss(0,1) for _ in range(20))]
            for k,(a,b,crit) in enumerate(((sum(c[:10],[]),sum(c[10:],[]),1.9647),([sum(q)/25 for q in c[:10]],[sum(q)/25 for q in c[10:]],2.1009))):
                n=len(a);ma,mb=sum(a)/n,sum(b)/n;s=(sum((v-ma)**2 for v in a)+sum((v-mb)**2 for v in b))/(2*n-2);hit[k]+=abs(ma-mb)/math.sqrt(2*s/n)>crit
        self.assertLess(abs(hit[0]/runs-.421),.045);self.assertLess(abs(hit[1]/runs-.05),.02)
    def test_skewness_rule(self):
        """Share of samples with abs(G1) above two standard errors (40,000 NumPy runs: normal 4.8%, t with 5 df 31.3%, n = 50)."""
        r=random.Random(158);n=50;se=math.sqrt(6*n*(n-1)/((n-2)*(n+1)*(n+3)));out=[]
        for heavy in (0,1):
            h=0
            for _ in range(3000):
                x=[r.gauss(0,1)/(math.sqrt(r.gammavariate(2.5,2)/5) if heavy else 1) for _ in range(n)];m=sum(x)/n;d=[v-m for v in x];m2=sum(v*v for v in d)/n;h+=abs(sum(v**3 for v in d)/n/m2**1.5*math.sqrt(n*(n-1))/(n-2))>2*se
            out.append(h/3000)
        self.assertLess(abs(out[0]-.048),.015);self.assertLess(abs(out[1]-.313),.035)

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M2[1:]+l+"/index.html"),raw("ar"+M2+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M2);self.assertIn("الدروس من 2.1 إلى 2.12",hub);self.assertIn("12 درسًا متاحة من أصل 12",page("/ar/courses/regression/"))
        chain=["least-squares-matrix-form",*LESSONS]
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="/ar%s%s/">التالي'%(M2,b),raw("ar"+M2+a+"/index.html"))
        for l,e,a in self.both():
            u=M2+l+"/";self.assertIn(("course-"+l,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),("course-"+l,)*2);self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u)),(1,1),l);self.assertIn('href="/ar%s"'%u,hub);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);rx=r'<span class="math (?:inline|display)">(.*?)</span>';self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l);self.assertGreater(len(re.findall(rx,a,re.S)),150)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(e.count('class="esa-long-math"'),a.count('class="esa-long-math"'),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)};english={r[1] for r in pairs(ROOT)}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG","model year","some interval","all cover")],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|⟪|⟫|@|~\{|\{\d+\}|عبار(?:ة|ات) عن")
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertIn('@counter-style esa-abjad{system:fixed;symbols:"أ" "ب" "ج"',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            loose=re.sub(r'<span dir="ltr".*?</span>|<[^>]+>',"",body,flags=re.S);self.assertNotRegex(loose,r"−\d","a minus sign in right-to-left text stands on the wrong side");self.assertFalse(re.findall(r"<td>\([\d.]+, [\d.]+\)</td>",a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:
                    self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
                    if h!=M2+l+"/":self.assertNotIn(h,english,l)

class Resampling(unittest.TestCase):
    X=(3,4,4,5,6,7,8,9,12,15,21,38);C=(52,55,57,60,61,63,65,66,68,71,73,77)
    @staticmethod
    def root(x):m=sum(x)/len(x);return math.sqrt(sum((v-m)**2 for v in x))/len(x)
    def test_bootstrap_interval(self):
        self.assertEqual(f"{self.root(self.X):.3f}","2.761");self.assertEqual((f"{2.761*.97:.2f}",f"{2.761*1.03:.2f}"),("2.68","2.84"));r=random.Random(158);n=12;v=sorted(sum(r.choices(self.X,k=n))/n for _ in range(20000));self.assertLess(abs(v[500]-6.4),.25);self.assertLess(abs(v[19500]-17.1),.35)
        s=self.root(self.X)*math.sqrt(n/(n-1));self.assertEqual((f"{11-2.201*s:.1f}",f"{11+2.201*s:.1f}"),("4.7","17.3"))
    def test_permutation_test(self):
        """Exact with fractions: 12 of 252 splits."""
        v=[F(x,10) for x in (11,15,17,18,21,9,10,12,13,14)];gap=lambda i:abs(sum(v[k] for k in i)/5-sum(v[k] for k in range(10) if k not in i)/5);null=[gap(i) for i in itertools.combinations(range(10),5)];self.assertEqual((len(null),sum(x>=gap(range(5)) for x in null),gap(range(5))),(252,12,F(48,100)))
        w=[float(x) for x in v];g=lambda i:abs(sum(w[k] for k in i)/5-sum(w[k] for k in range(10) if k not in i)/5);self.assertEqual(sum(g(i)>=g(range(5))-1e-9 for i in itertools.combinations(range(10),5)),12)
        self.assertEqual((f"{12/252:.4f}",f"{10/252:.4f}",math.comb(12,6),f"{2/924:.4f}"),("0.0476","0.0397",924,"0.0022"))
    def test_cluster_bootstrap(self):
        s=[c+d for c in self.C for d in (-6,-2,2,6)];a,b=self.root(s),self.root(self.C);self.assertEqual((f"{a:.2f}",f"{b:.2f}",f"{b/a:.1f}"),("1.22","2.07","1.7"));self.assertEqual((f"{(2*4*52.5+4*72.5)/12:.1f}",f"{100*(1-math.sqrt(11/12)):.0f}"),("59.2","4"))
        r=random.Random(158);m=[(lambda q:sum(q)/len(q))([self.C[k] for k in {r.randrange(12) for _ in range(12)}]) for _ in range(20000)];u=sum(m)/len(m);self.assertEqual(f"{math.sqrt(sum((v-u)**2 for v in m)/len(m)):.1f}","1.6")
    def test_pages(self):
        chain=["/code-lab/intermediate/debugging/minimal-example/"]+G11+[AD+"reproducibility/one-clean-run/"];rows=pairs(ROOT);pre=lambda t:[x.replace(' dir="ltr"',"") for x in re.findall(r"<pre.*?</pre>",t,re.S)]
        for a,b in zip(chain,chain[1:]):
            for p in ("","/ar"):self.assertIn('<a class="btn" href="%s%s">'%(p,b),page(p+a))
        for a,b in zip(chain,chain[1:-1]):
            for p in ("","/ar"):self.assertIn('<a class="btn btn-outline" href="%s%s">'%(p,a),page(p+b))
        for u in G11:
            e,a=page(u),page("/ar"+u);self.assertIn(("codelab-"+u.split("/")[-2],u,"/ar"+u),rows);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),10);self.assertEqual([x for x in no_english(a) if x not in ("NumPy","Python")],[],u)
            for tag in ("h1","h2","p","li","ol","ul","details","summary","strong","code","div"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(u,tag))
            for t,p in ((e,""),(a,"/ar")):
                balanced(self,t,p+u);self.assertEqual((t.count("{% raw %}"),t.count("<noscript>")),(1,1));self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 id="([^"]+)"',t));self.assertIn('href="%s%s"'%(p,u),page(p+AD))
            self.assertIn('href="%s"'%u,raw("index.html"));self.assertIn('href="/ar%s"'%u,page("/ar/"));self.assertIn('href="/ar%s"'%u,page("/ar/code-lab/"));self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            for c in re.findall(r'<pre class="python"><code>(.*?)</code></pre>',e,re.S):compile(html.unescape(c),u,"exec")
        for u,p in (("/code-lab/",""),("/ar/code-lab/","/ar")):self.assertIn('href="%s%s"'%(p,AD),page(u))
        self.assertIn("Status: Available · 6 exercises",page("/code-lab/"));self.assertIn("متاح · 6 تمارين (كلها بالعربية)",page("/ar/code-lab/"));self.assertIn(("code-lab-advanced-section",AD,"/ar"+AD),rows)

class SelfChecks(unittest.TestCase):
    CASES=((AP+"method-selection/","esa-ms-check","acbcab"),(AP+"study-design/","esa-sd-check","bacbca"),(AP+"assumptions/","esa-asm-check","cbaacb"),(AP+"effect-sizes/","esa-es-check","bcacba"))
    def test_questions(self):
        for u,pid,ans in self.CASES:
            nums=[]
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);q=t[t.index('id="%s" data-self-check'%pid):];q=q[:q.index("</section>")];f=re.findall(r'<fieldset data-answer="(\w)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S)
                self.assertEqual("".join(x[0] for x in f),ans);self.assertEqual(t.count('src="/js/self-check.js"'),1);self.assertEqual({x[1] for x in f},{p+x for x in re.findall(r'<h3>\s*<a href="(?:/ar)?(%s[a-z-]+/)"'%u,t)},u)
                for _,l,title,body in f:
                    self.assertEqual(" ".join(re.sub(r"<[^>]+>","",re.search(r"<h1[^>]*>(.*?)</h1>",page(l),re.S)[1]).split()),title);self.assertEqual(len(re.findall(r'data-why="[^"]{8,}"',body)),3);self.assertEqual(re.findall(r'value="(\w)"',body),list("abc"))
                w={"":("first","second","third"),"/ar":("الأول","الثاني","الثالث")}[p];self.assertEqual([w.index(x) for x in re.findall("|".join(w),re.search(r'<p class="esa-noscript".*?</p>',q)[0])],["abc".index(x) for x in ans]);self.assertNotIn("[[",q)
            en,ar=(page(p+u)[page(p+u).index('id="%s" data-self-check'%pid):] for p in ("","/ar"))
            dec=lambda s:sorted(re.findall(r"\d+\.\d+",s.split("</section>")[0]));self.assertEqual(dec(en),dec(ar),u)
    def test_answers(self):
        two=lambda z:2*PHI(-abs(z));self.assertEqual((f"{(50/50)/(25/75):.0f}",f"{100*50/75:.0f}"),("3","67"));self.assertEqual(((52-46)/12,1/1.25,math.sqrt(100)),(.5,.8,10));se=math.sqrt(50);self.assertEqual((f"{two(12/5):.3f}",f"{two(6/5):.2f}",f"{se:.1f}",f"{two(6/se):.2f}"),("0.016","0.23","7.1","0.40"));self.assertLess(two(1/(10*math.sqrt(2/5000))),.001)

class Workflow(unittest.TestCase):
    def test_every_browser_test_runs_once(self):
        y=raw(".github/workflows/jekyll-check.yml");files={f.name for f in (ROOT/".github/scripts").glob("test_batch*_browser.py")};runs=re.findall(r"run: python \.github/scripts/(test_batch\d+_browser\.py) --site _site",y);self.assertEqual(sorted(runs),sorted(files));self.assertEqual(y.count("timeout-minutes: 50"),8)
        self.assertLess(y.index("  browser-5:\n"),y.index("test_batch149_browser.py"));self.assertGreater(y.index("  browser-5:\n"),y.index("test_batch148_browser.py"))

if __name__=="__main__":unittest.main()
