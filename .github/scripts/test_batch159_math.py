"""Batch #159: corrections in ten Descriptive lessons (EN + AR), Arabic regression Lessons 2.7 to 2.9 with the now bilingual partial F explorer,
signs and intervals in the tables of the Arabic course, software guide 7 (logistic regression, EN + AR), printable summary of Descriptive
Statistics (EN + AR), captions for every table in Descriptive and Foundations.
Published numbers are recomputed with the standard library. The output blocks of guide 7 come from R 4.3.3 and statsmodels 0.15.0; the profile
intervals come from R (MASS) and the scikit-learn figure from version 1.9.1."""
import csv
import html
import math
import random
import re
import unittest
from statistics import NormalDist,mean,median,stdev,variance
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
C="/descriptive/center/";S="/descriptive/spread/";V="/descriptive/data-variables/";M2="/courses/regression/module-2/";G7="/software/logistic-regression/";DS="/descriptive/summary/"
LESSONS=("hypothesis-tests-model-comparison","anova-sums-of-squares","categorical-predictors")
N=NormalDist();PHI=N.cdf;Z=N.inv_cdf(.975)
expit=lambda x:1/(1+math.exp(-x))

class Corrections(unittest.TestCase):
    CASES=[(C+"mode/",(),("about 88% of samples","about 29% when","more than 2 standard deviations apart","modal class"),(),("88% من العيّنات","29% منها","على انحرافين معياريين","الفئة المنوالية")),
        (C+"trimmed-mean/",("outliers are unlikely to have much influence",),("−100, 10, 11, 12, 13, 14, 124","the standard deviation is 64.7"),("فمن غير المرجح",),("−100, 10, 11, 12, 13, 14, 124","64.7")),
        (C+"what-is-center/",("tend to cluster",),("nobody waits 15 minutes","the mean and the median are equal"),("الموضع الذي تتجمّع حوله",),("لا ينتظر 15 دقيقة","يتساوى المتوسط الحسابي والوسيط")),
        (S+"coefficient-of-variation/",("Heights and weights","more consistent and reliable"),("the CV of height cubed is 14.1%","It says nothing about bias"),(),("14.1%","لا يقول شيئًا عن التحيز")),
        (S+"range/",(),("calculated from 20 parts in each process","2.33 standard deviations with 5 parts and 4.50 with 50 parts"),(),("من 20 قطعة","2.33 انحرافًا معياريًا مع 5 قطع و4.50 مع 50 قطعة")),
        (S+"reporting-spread-properly/",("relatively low variability","(IQR: $44,000"),("IQR = $27,000","The IQR is one number"),("تشتت منخفض نسبيًا",),("27,000","المدى الربيعي رقم واحد")),
        (S+"standard-deviation/",(),("The sign ± is ambiguous","mean 72.4 (SD 8.1)"),(),("العلامة ± ملتبسة",)),
        (V+"discrete-vs-continuous/",("Between any two continuous values",),("fractions have this property too",),("بين أي قيمتين متصلتين",),("فللكسور هذه الخاصية",)),
        (V+"data-structure-and-datasets/",("Repeated observations",),("Records entered twice by mistake","does not treat the rows as independent"),("مشاهدات مكررة",),("سجلات أُدخلت مرتين","بوصفها مستقلة")),
        (V+"units-observations-and-variables/",("complete set of recorded information","complete records for one unit"),("recorded for one unit on one occasion",),("مجموعة المعلومات الكاملة",),("في مناسبة قياس واحدة",))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
        self.assertEqual([int(x) for x in re.findall(r"<h2>(\d+)\. ",page("/ar"+C+"mode/"))],list(range(1,23)))
    def test_no_repeated_value(self):
        """Normal, SD 10, n = 30: share of samples without a repeated recorded value (200,000 NumPy samples: 88.3% and 28.6%)."""
        r=random.Random(159);runs=6000;hit=[0,0]
        for _ in range(runs):
            x=[r.gauss(50,10) for _ in range(30)]
            for k,d in enumerate((2,1)):hit[k]+=len({round(v*10**d) for v in x})==30
        self.assertLess(abs(hit[0]/runs-.88),.02);self.assertLess(abs(hit[1]/runs-.29),.025)
    def test_two_groups_one_peak(self):
        def peaks(d):
            g=[i/500 for i in range(-3000,3001)];f=[math.exp(-(x-d/2)**2/2)+math.exp(-(x+d/2)**2/2) for x in g];return sum(f[i]>f[i-1] and f[i]>=f[i+1] for i in range(1,len(g)-1))
        self.assertEqual([peaks(d) for d in (1,1.9,2.2,3)],[1,1,2,2])
    def test_other_numbers(self):
        x=[-100,10,11,12,13,14,124];self.assertEqual((mean(x),mean(x[1:-1]),f"{stdev(x):.1f}",f"{stdev(x[1:-1]):.1f}"),(12,12,"64.7","1.6"))
        m,s=170,8;a=m**3+3*m*s*s;b=sum(math.comb(6,k)*m**(6-k)*s**k*e for k,e in ((0,1),(2,1),(4,3),(6,15)));self.assertEqual((f"{100*s/m:.1f}",f"{100*math.sqrt(b-a*a)/a:.1f}"),("4.7","14.1"))
        w=lambda n:sum((1-PHI(-8+i/500)**n-(1-PHI(-8+i/500))**n)/500 for i in range(8001));self.assertEqual((f"{w(5):.2f}",f"{w(50):.2f}"),("2.33","4.50"));self.assertEqual((71000-44000,(5+25)/2),(27000,15))

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M2[1:]+l+"/index.html"),raw("ar"+M2+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M2);self.assertIn("الدروس من 2.1 إلى 2.12",hub);chain=["inference-coefficients",*LESSONS]
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="/ar%s%s/">التالي'%(M2,b),raw("ar"+M2+a+"/index.html"));self.assertIn('<a class="btn btn-outline" href="/ar%s%s/">→'%(M2,a),raw("ar"+M2+b+"/index.html"))
        for l,e,a in self.both():
            u=M2+l+"/";self.assertIn(("course-"+l,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),("course-"+l,)*2);self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u)),(1,1),l);self.assertIn('href="/ar%s"'%u,hub);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);rx=r'<span class="math (?:inline|display)">(.*?)</span>';self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l);self.assertGreater(len(re.findall(rx,a,re.S)),100)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption","input","button","caption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(e.count('class="esa-long-math"'),a.count('class="esa-long-math"'),l)
            self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"(?:&lt; )?[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)};english={r[1] for r in pairs(ROOT)}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG","all others")],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|⟪|⟫|\{\d+\}|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:
                    self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
                    if h!=M2+l+"/":self.assertNotIn(h,english,l)
    def test_signs_in_the_arabic_course(self):
        """In right-to-left text a leading sign or an interval needs a left-to-right span, or it is shown reversed."""
        for f in sorted((ROOT/"ar/courses/regression").rglob("index.html")):
            t=re.sub(r"^---.*?\n---","",f.read_text(encoding="utf-8"),count=1,flags=re.S);t=re.sub(r'<pre.*?</pre>|<style.*?</style>|<script.*?</script>|<svg.*?</svg>|<span class="math.*?</span>|<code.*?</code>|<span [^>]*dir="ltr".*?</span>',"",t,flags=re.S)
            self.assertNotRegex(re.sub("<[^>]+>","\n",t),r"(?:^|[\s(])[−+]\d",f);self.assertFalse(re.findall(r"<td>\([\d.−]+, [\d.−]+\)</td>",t),f)
    def test_explorer_is_bilingual(self):
        j=raw("js/partial-f-lab.js");self.assertIn('root.dataset.locale==="ar"',j);self.assertIn('id="esa-pf-lab" data-locale="ar"',raw("ar"+M2+LESSONS[0]+"/index.html"));self.assertNotIn("data-locale",raw(M2[1:]+LESSONS[0]+"/index.html"))

class Logit:
    """Newton-Raphson for logistic regression."""
    def __init__(s,X,y):
        s.X,s.y=X,y;k=len(X[0]);s.b=[0.]*k
        for _ in range(40):
            p=[expit(sum(a*c for a,c in zip(r,s.b))) for r in X];s.I=[[sum(q*(1-q)*r[i]*r[j] for q,r in zip(p,X)) for j in range(k)] for i in range(k)];g=[sum((v-q)*r[i] for v,q,r in zip(y,p,X)) for i in range(k)];s.b=[a+c for a,c in zip(s.b,s.solve(g))]
        s.p=p;s.ll=sum(math.log(q if v else 1-q) for v,q in zip(y,p))
    def solve(s,g):
        n=len(g);M=[r[:]+[v] for r,v in zip(s.I,g)]
        for i in range(n):
            j=max(range(i,n),key=lambda r:abs(M[r][i]));M[i],M[j]=M[j],M[i]
            for r in range(n):
                if r!=i:q=M[r][i]/M[i][i];M[r]=[a-q*c for a,c in zip(M[r],M[i])]
        return [M[i][n]/M[i][i] for i in range(n)]
    def se(s,x):return math.sqrt(sum(a*c for a,c in zip(x,s.solve(x))))

class Guide7(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT/G7[1:]/"exam.csv").open(encoding="utf-8") as f:cls.rows=list(csv.DictReader(f))
        cls.d=[(float(r["hours"]),float(r["course"]=="yes"),int(r["passed"]=="yes")) for r in cls.rows if r["hours"]];cls.y=[r[2] for r in cls.d];cls.fit=Logit([[1.,r[0],r[1]] for r in cls.d],cls.y)
    def test_model(self):
        f=self.fit;self.assertEqual((len(self.rows),len(self.y),sum(self.y)),(152,150,84));self.assertEqual([f"{b:.3f}" for b in f.b],["-3.208","0.330","1.327"]);e=[f.se([float(i==j) for i in range(3)]) for j in range(3)];self.assertEqual([f"{x:.3f}" for x in e],["0.607","0.060","0.419"])
        self.assertEqual([[f"{math.exp(f.b[j]+q*Z*e[j]):.2f}" for q in (0,-1,1)] for j in (1,2)],[["1.39","1.24","1.56"],["3.77","1.66","8.57"]]);self.assertEqual((f"{math.exp(5*f.b[1]):.2f}",f"{math.exp(2*f.b[1]):.2f}",f"{math.exp(-f.b[1]):.2f}",f"{math.exp(-f.b[2]):.2f}"),("5.21","1.94","0.72","0.27"))
        self.assertEqual((f"{-f.b[0]/f.b[1]:.1f}",f"{-(f.b[0]+f.b[2])/f.b[1]:.1f}"),("9.7","5.7"))
    def test_checks(self):
        f=self.fit;chi=lambda x:math.erfc(math.sqrt(x/2));lr=2*(f.ll-Logit([[1.,r[0]] for r in self.d],self.y).ll);self.assertEqual((f"{lr:.3f}",f"{chi(lr):.5f}"),("10.915","0.00095"));q=Logit([[1.,r[0],r[1],r[0]**2] for r in self.d],self.y);self.assertEqual(f"{chi(2*(q.ll-f.ll)):.2f}","0.08")
        out=[]
        for a,b in ((0,.25),(.25,.5),(.5,.75),(.75,1)):g=[(p,v) for p,v in zip(f.p,self.y) if a<p<=b];out.append((len(g),f"{mean(x[0] for x in g):.2f}",f"{mean(x[1] for x in g):.2f}"))
        self.assertEqual(out,[(24,"0.14","0.08"),(48,"0.38","0.44"),(30,"0.65","0.63"),(48,"0.89","0.88")])
        self.assertEqual([f"{mean(r[2] for r in self.d if a<r[0]<=b):.2f}" for a,b in ((0,5),(5,10),(10,15),(15,30))],["0.19","0.52","0.82","0.94"])
    def test_probabilities(self):
        f=self.fit;out=[]
        for h,c in ((5,0),(10,0),(10,1),(15,0)):x=[1.,h,c];m=sum(a*b for a,b in zip(x,f.b));s=f.se(x);out.append([f"{expit(m+q*Z*s):.2f}" for q in (0,-1,1)])
        self.assertEqual(out,[["0.17","0.09","0.30"],["0.52","0.39","0.66"],["0.81","0.68","0.89"],["0.85","0.70","0.93"]]);P=lambda h,c=0:expit(f.b[0]+h*f.b[1]+c*f.b[2]);self.assertEqual([f"{P(h+1)-P(h):.3f}" for h in (2,10,20)],["0.026","0.081","0.009"]);self.assertEqual(f"{P(10,1)/P(10):.2f}","1.54")
    def test_pages(self):
        e,a=page(G7),page("/ar"+G7);self.assertIn(("software-logistic-regression",G7,"/ar"+G7),pairs(ROOT));pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),24)
        for tag in ("h1","h2","p","li","ul","details","table","th","td","code","strong","polyline"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        for x in ("R","py"):
            s=raw(G7[1:]+"logistic-regression."+x);parts=[p.strip() for p in re.split(r"(?m)^## Step \d.*\n",s)[1:]];c={"R":"r","py":"python"}[x];self.assertEqual([html.unescape(p) for p in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%c,e,re.S)],parts);self.assertEqual(len(parts),6)
        self.assertEqual(no_english(a),[])
        for p,t in (("",e),("/ar",a)):
            balanced(self,t,p+G7);self.assertNotIn("[[",re.sub(r"<pre.*?</pre>","",t,flags=re.S));self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(page(p+"/software/").count('href="%s%s"'%(p,G7)),2);self.assertIn('href="%s%s"'%(p,G7),page(p+"/software/multiple-linear-regression/"));self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 id="([^"]+)"',t))
        self.assertEqual(page("/ar/").count('href="/ar%s"'%G7),1)

class Summary(unittest.TestCase):
    X=[2,4,4,5,6,7,8,9,27]
    def test_numbers(self):
        def row(x,trim):
            n=len(x);h=n//2;q=median(x[:h]),median(x[-h:]);return [f"{v:.4g}" if v==round(v,1) else f"{v:.1f}" for v in (mean(x),median(x),max(set(x),key=x.count),mean(x[1:-1]),x[-1]-x[0],q[1]-q[0],variance(x),stdev(x))]+[f"{100*stdev(x)/mean(x):.0f}%"]
        a,b=row(self.X,1),row(self.X[:-1],1);self.assertEqual(a,["8","6","4","6.1","25","4.5","55.5","7.4","93%"]);self.assertEqual(b,["5.6","5.5","4","5.7","7","3.5","5.4","2.3","41%"])
        for p in ("","/ar"):
            t=page(p+DS);t=t[t.index("72/9")-900:];self.assertEqual([re.sub("<[^>]+>","",x) for r in re.findall(r"<tr>(.*?)</tr>",t)[-9:] for x in re.findall(r"<td>(.*?)</td>",r)[1:]],[v for z in zip(a,b) for v in z],p)
        s=stdev(self.X);self.assertEqual((sum(self.X),sum(self.X[1:-1]),round(sum((v-8)**2 for v in self.X)),f"{s:.2f}",f"{s:.6f}",f"{19/s:.2f}",f"{8/3:.2f}",8.5+1.5*4.5,f"{43/7:.6f}"),(72,43,444,"7.45","7.449832","2.55","2.67",15.25,"6.142857"))
    def test_pages(self):
        e,a=page(DS),page("/ar"+DS);self.assertIn(("descriptive-summary",DS,"/ar"+DS),pairs(ROOT));known={x for r in pairs(ROOT) for x in r[1:]}
        for tag in ("h2","h3","li","tr","th","td","p","pre","a","strong"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        for p,t in (("",e),("/ar",a)):
            balanced(self,t,p+DS);self.assertIn("#esa-print-summary[hidden]{display:none}",t);self.assertIn('href="%s%s"'%(p,DS),page(p+"/descriptive/"));self.assertTrue(70<=len(front(t,"description"))<=200);[self.assertIn(h,known) for h in re.findall(r'href="(/[^"]+)"',t)];self.assertNotIn("[[",t)
        self.assertEqual(no_english(a),[]);self.assertEqual(page("/ar/").count('href="/ar%s"'%DS),1)

class Captions(unittest.TestCase):
    def test_every_table_has_a_name(self):
        """A caption as first child, or an aria-label on the table or on the scrolling box around it. Captions contain no digits, because parity tests compare numbers."""
        n=0
        for d in ("descriptive","foundations"):
            for p in ("","ar/"):
                for f in (ROOT/(p+d)).rglob("index.*"):
                    t=f.read_text(encoding="utf-8")
                    for m in re.finditer(r"<table\b.*?</table>",t,re.S):
                        n+=1;c=re.search(r"<caption[^>]*>(.*?)</caption>",m[0],re.S)
                        if not c:self.assertRegex(t[max(0,m.start()-200):m.start()]+re.match("<table[^>]*>",m[0])[0],r'aria-label="[^"]+"[^<]*(?:<table[^>]*)?>$',(f,m[0][:150]));continue
                        self.assertTrue(re.sub("<[^>]+>","",c[1]).strip(),f);self.assertRegex(m[0],r"^<table[^>]*>\s*<caption",f)
                        if p:self.assertRegex(c[1],"[\u0600-\u06ff]")
        self.assertGreater(n,330)

if __name__=="__main__":unittest.main()
