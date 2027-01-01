"""Batch #162: corrections in seven Applied Statistics lessons (EN + AR), Arabic regression Lessons 3.4 to 3.6 with three labs that are now
bilingual, software guide 8 (before and after with a control group, EN + AR), Applied Statistics summary (EN + AR), related lessons for
Foundations, Descriptive and Applied Statistics. Guide output: R 4.3.3 and Python (pandas 3.0.5, SciPy 1.18.1, statsmodels 0.15.0)."""
import csv
import html
import math
import random
import re
import unittest
from statistics import NormalDist,mean,stdev
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
M3="/courses/regression/module-3/";AP="/applied-statistics/";G8="/software/before-after-control/";SM=AP+"summary/"
LESSONS=("unequal-variances","correlated-errors","multicollinearity")
PHI=NormalDist().cdf

class Corrections(unittest.TestCase):
    CASES=[(AP+"common-mistakes/overinterpretation-of-results/",("The two groups overlap widely",),("66% is not the share of patients who benefit","toward the mean on average"),("متداخلتان إلى حد كبير",),("66% ليست نسبة المرضى المستفيدين",)),
        (AP+"practice/practical-vs-statistical-significance/",("more data are needed",),("64% is not the share of people who benefit","An interval from −8 to 2","if the interval also lies above −3"),("نحتاج إلى بيانات أكثر",),("وليست 64% نسبة الأشخاص المستفيدين","الفترة من −8 إلى 2")),
        (AP+"practice/understanding-limitations/",("at least 3.41",),("15 ÷ 7.5 = 2.0","both ratios are smaller than 3.41"),("لا تقل عن 3.41",),("15 ÷ 7.5 = 2.0",)),
        (AP+"practice/context-and-domain-knowledge/",("The test is the same. In",),("we assume that it has the same sensitivity and specificity",),("الفحص هو نفسه. وفي",),("ونفترض أن له الحساسية والنوعية نفسيهما",)),
        (AP+"assumptions/common-assumptions/",("Chi-square tests do not require normality",),("Chi-square tests for counts","27% of samples of 20 and 33% of samples of 1,000"),("لا تتطلب اختبارات كاي تربيع الطبيعية",),("27% من العيّنات بحجم 20 و33%",)),
        (AP+"assumptions/why-assumptions-matter/",("in most designs",),("only about 0.4% of studies","depending on the design"),("في معظم التصاميم",),("0.4% من الدراسات",)),
        (AP+"effect-sizes/statistical-vs-practical-significance/",("collect more data",),("plan a larger study","It is about 8%"),("اجمع مزيدًا",),("بل يصبح نحو 8%",))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
        for f in ("applied-statistics","ar/applied-statistics","courses/regression/module-1","ar/courses/regression/module-1"):
            for q in (ROOT/f).rglob("index.*"):self.assertNotIn("The ASA statement on",q.read_text(encoding="utf-8"),q)
    def test_same_gain_for_everyone(self):
        """If every person gains exactly d, the shares are PHI(d) and PHI(d / sqrt 2): they cannot show who benefits."""
        r=random.Random(162);c=[r.gauss(0,1) for _ in range(40000)];t=[r.gauss(0,1)+.4 for _ in range(40000)];self.assertAlmostEqual(mean(v>0 for v in t),.66,delta=.01);self.assertEqual((f"{PHI(.4):.0%}",f"{PHI(.5/math.sqrt(2)):.0%}"),("66%","64%"))
        self.assertAlmostEqual(mean(a+.1>b for a,b in zip(t,c)),.64,delta=.01)
    def test_bounding_factor(self):
        b=lambda x,y:x*y/(x+y-1);e=2+math.sqrt(2);self.assertEqual(b(2.5,6),2);self.assertAlmostEqual(b(e,e),2);self.assertLess(b(3.4,3.4),2);self.assertLess(b(1.99,1e9),2);self.assertGreater(b(2.01,1e9),2)
    def test_variance_test(self):
        """Chi-square test of the variance, n = 20, 5% level (quantiles 8.9065 and 32.8523). Published values: 20,000 NumPy samples."""
        r=random.Random(162)
        for f,v,want,tol in ((lambda:r.expovariate(1),1,.27,.02),(lambda:r.gauss(0,1),1,.05,.012)):
            k=0
            for _ in range(6000):x=[f() for _ in range(20)];k+=not 8.9065<19*stdev(x)**2/v<32.8523
            self.assertAlmostEqual(k/6000,want,delta=tol)
        k=0
        for _ in range(500):x=[r.expovariate(1) for _ in range(1000)];m=sum(x)/1000;k+=abs((sum((v-m)**2 for v in x)-999)/math.sqrt(2*999))>1.96
        self.assertAlmostEqual(k/500,.33,delta=.07)
    def test_second_look(self):
        r=random.Random(162);k=0;runs=12000
        def t(a,b):
            n=len(a);p,q=sum(a)/n,sum(b)/n;return abs(p-q)/math.sqrt((sum(v*v for v in a)-n*p*p+sum(v*v for v in b)-n*q*q)/(n-1)/n)
        for _ in range(runs):a=[r.gauss(0,1) for _ in range(40)];b=[r.gauss(0,1) for _ in range(40)];k+=t(a[:20],b[:20])>2.0244 or t(a,b)>1.9908
        self.assertAlmostEqual(k/runs,.084,delta=.009)
    def test_dependence_and_f(self):
        """Three groups of 20, F(2, 57) limit 3.1588. Published: 40,000 NumPy samples."""
        r=random.Random(162);n=5000;hit=[0,0]
        def F(y):
            m=[sum(g)/20 for g in y];a=sum(m)/3;return 10*sum((v-a)**2 for v in m)/(sum((v-w)**2 for g,w in zip(y,m) for v in g)/57)
        for _ in range(n):
            s=[r.gauss(0,1) for _ in range(20)];hit[0]+=F([[math.sqrt(.5)*(v+r.gauss(0,1)) for v in s] for _ in range(3)])>3.1588
            y=[]
            for _ in range(3):c=[r.gauss(0,1) for _ in range(4)];y.append([math.sqrt(.2)*c[i//5]+math.sqrt(.8)*r.gauss(0,1) for i in range(20)])
            hit[1]+=F(y)>3.1588
        self.assertAlmostEqual(hit[0]/n,.004,delta=.004);self.assertAlmostEqual(hit[1]/n,.20,delta=.02)

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M3[1:]+l+"/index.html"),raw("ar"+M3+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M3);chain=["/ar"+M3+"influential-cases/",*("/ar"+M3+l+"/" for l in LESSONS)]
        for a,b in zip(chain,chain[1:]):self.assertRegex(page(a),'<a class="btn" href="%s">'%b);self.assertIn('<a class="btn btn-outline" href="%s">→'%a,page(b))
        self.assertNotIn("بالإنجليزية)</a>",page(chain[0])[page(chain[0]).index('class="lesson-nav"'):])
        for l,e,a in self.both():
            u=M3+l+"/";i="course-"+l;self.assertIn((i,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),(i,i));self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u)),(1,1),l);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);self.assertIn('href="/ar%s"'%u,hub);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_module_page(self):
        e,a=page(M3),page("/ar"+M3);self.assertEqual(e.count('<div class="card">'),a.count('<div class="card">'));self.assertEqual((a.count("الحالة: متاح</p>"),a.count("بالإنجليزية</p>")),(6,0));self.assertNotIn('hreflang="en"',a);self.assertIn("مكتملة · 6 دروس متاحة من أصل 6",page("/ar/courses/regression/"));balanced(self,a,M3)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);rx=r'<span class="math (?:inline|display)">(.*?)</span>'
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption","input","select","option","button","caption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"(?:&lt; )?[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_numbers_in_prose(self):
        strip=lambda t:re.sub(r'<pre.*?</pre>|<style.*?</style>|<script.*?</script>|<span class="math.*?</span>',"",re.sub(r"^---.*?\n---","",t,count=1,flags=re.S),flags=re.S)
        num=lambda t:{x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub("<[^>]+>"," ",strip(t)))}
        for l,e,a in self.both():self.assertEqual(num(e),num(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)};english={r[1] for r in pairs(ROOT)}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG","DFBETAS","DFFITS","PRESS","RESET","GLS","OLS","WLS","VIF")],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|\{\d+\}|</s>|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:
                    self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
                    if h!=M3+l+"/":self.assertNotIn(h,english,l)
    def test_labs_are_bilingual(self):
        for l,i,f in zip(LESSONS,("esa-wls-lab","esa-corr-lab","esa-colle-lab"),("variance-weights","correlated-errors","collinear-estimates")):
            j=raw("js/%s-lab.js"%f);self.assertIn('root.dataset.locale==="ar"',j);self.assertNotRegex(j,"English page only|innerHTML|fetch[(]");self.assertIn('id="%s" data-locale="ar"'%i,raw("ar"+M3+l+"/index.html"));self.assertNotIn("data-locale",raw(M3[1:]+l+"/index.html"))

def ols(X,y):
    k=len(X[0]);A=[[sum(r[i]*r[j] for r in X) for j in range(k)]+[float(i==j) for j in range(k)] for i in range(k)]
    for i in range(k):
        p=max(range(i,k),key=lambda r:abs(A[r][i]));A[i],A[p]=A[p],A[i];A[i]=[v/A[i][i] for v in A[i]]
        for r in range(k):
            if r!=i:A[r]=[v-A[r][i]*w for v,w in zip(A[r],A[i])]
    C=[r[k:] for r in A];g=[sum(r[i]*v for r,v in zip(X,y)) for i in range(k)];b=[sum(c*v for c,v in zip(r,g)) for r in C];e=[v-sum(p*q for p,q in zip(r,b)) for r,v in zip(X,y)];s2=sum(v*v for v in e)/(len(y)-k)
    return b,[math.sqrt(s2*C[i][i]) for i in range(k)],e,C,s2

class Guide8(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=list(csv.DictReader(raw(G8[1:]+"reading.csv").splitlines()));cls.d=[(float(r["before"]),float(r["after"]),float(r["group"]=="course")) for r in cls.rows if r["after"]]
    def test_data_and_changes(self):
        d=self.d;self.assertEqual((len(self.rows),len(d),sum(r["group"]=="course" for r in self.rows),sum(int(x[2]) for x in d)),(84,81,42,40));out=[]
        for g,t in ((0,2.0211),(1,2.0227)):
            q=[x for x in d if x[2]==g];c=[a-b for b,a,_ in q];se=stdev(c)/math.sqrt(len(c));mb,ma=mean(x[0] for x in q),mean(x[1] for x in q);rho=sum((b-mb)*(a-ma) for b,a,_ in q)/(len(q)-1)/stdev([x[0] for x in q])/stdev([x[1] for x in q])
            out.append([f"{v:.1f}" for v in (mb,ma,mean(c),stdev(c),mean(c)-t*se,mean(c)+t*se)]+[f"{rho:.2f}"])
        self.assertEqual(out,[["177.8","187.3","9.5","19.2","3.4","15.6","0.57"],["174.4","196.6","22.1","20.8","15.5","28.8","0.67"]])
    def test_three_estimates(self):
        d=self.d;y=[x[1] for x in d];c=[x[1]-x[0] for x in d];P=[[1.,x[2]] for x in d];Q=[[1.,x[2],x[0]] for x in d];f=lambda m,t:[f"{v:.1f}" for v in (m[0][1],m[0][1]-t*m[1][1],m[0][1]+t*m[1][1])]
        a,b,k=ols(P,y),ols(P,c),ols(Q,y);self.assertEqual([f(a,1.9905),f(b,1.9905),f(k,1.9908)],[["9.3","-0.9","19.4"],["12.6","3.8","21.5"],["11.3","3.3","19.3"]]);self.assertEqual((f"{k[0][2]:.3f}",f"{k[1][1]:.3f}"),("0.617","4.015"))
        n=ols(Q,c);self.assertAlmostEqual(n[0][1],k[0][1],places=6);self.assertAlmostEqual(n[1][1],k[1][1],places=6);self.assertEqual(f"{n[0][2]:.3f}","-0.383")
        gap=mean(x[0] for x in d if not x[2])-mean(x[0] for x in d if x[2]);self.assertEqual((f"{gap:.2f}",f"{gap*k[0][2]:.2f}",f"{a[0][1]:.2f}"),("3.35","2.07","9.26"));self.assertAlmostEqual(a[0][1]+gap*k[0][2],k[0][1],places=6)
        m=mean(x[0] for x in d);self.assertEqual((f"{m:.1f}",f"{k[0][0]+k[0][2]*m:.1f}",f"{k[0][0]+k[0][1]+k[0][2]*m:.1f}"),("176.1","186.3","197.6"));s=ols([[1.,x[2],x[0],x[0]*x[2]] for x in d],y);self.assertEqual((f"{s[0][3]:.3f}",f"{s[1][3]:.3f}"),("-0.027","0.183"))
        self.assertEqual([f"{stdev([e for e,x in zip(k[2],d) if x[2]==g]):.1f}" for g in (0,1)],["17.9","18.0"])
    def test_relative_variances(self):
        """Table: 2(1 - rho) and 1 - rho^2, checked with simulated studies (40 per group)."""
        r=random.Random(162);self.assertEqual([(f"{2*(1-p):.2f}",f"{1-p*p:.2f}") for p in (.3,.5,.8)],[("1.40","0.91"),("1.00","0.75"),("0.40","0.36")]);o=[]
        for _ in range(4000):
            b=[r.gauss(0,1) for _ in range(80)];a=[.8*v+.6*r.gauss(0,1) for v in b];m=lambda x:sum(x[40:])/40-sum(x[:40])/40;dev=lambda x:[v-sum(x[:40])/40 for v in x[:40]]+[v-sum(x[40:])/40 for v in x[40:]];p,q=dev(b),dev(a);s=sum(u*v for u,v in zip(p,q))/sum(u*u for u in p);o.append((m(a),m(a)-m(b),m(a)-s*m(b)))
        v=[20*mean(x[i]**2 for x in o) for i in range(3)]
        for x,w in zip(v,(1,.4,.36)):self.assertLess(abs(x/w-1),.1)
    def test_pages(self):
        e,a=page(G8),page("/ar"+G8);self.assertIn(("software-before-after-control",G8,"/ar"+G8),pairs(ROOT));pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),20)
        for tag in ("h1","h2","p","li","ul","details","table","caption","th","td","code","strong","circle","path","line"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        self.assertEqual(e.count("<circle"),41);self.assertEqual(e.count("fh6m")+e.count("h6m-3 -3v6"),40)
        for x,c in (("R","r"),("py","python")):
            parts=[p.strip() for p in re.split(r"(?m)^## Step \d.*\n",raw(G8[1:]+"before-after-control."+x))[1:]];self.assertEqual([html.unescape(p) for p in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%c,e,re.S)],parts);self.assertEqual(len(parts),5)
        num=lambda t:{x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(re.sub(r"<(pre|svg).*?</\1>","",t,flags=re.S)))};self.assertEqual(num(e),num(a));self.assertEqual(no_english(a),[])
        for p,t in (("",e),("/ar",a)):
            balanced(self,t,p+G8);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(page(p+"/software/").count('href="%s%s"'%(p,G8)),2);self.assertIn('<a class="btn" href="%s%s">'%(p,G8),page(p+"/software/logistic-regression/"));self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 id="([^"]+)"',t))
        self.assertEqual(page("/ar/").count('href="/ar%s"'%G8),1)
    def test_guide_count(self):
        n=len([d for d in (ROOT/"software").iterdir() if d.is_dir()]);self.assertEqual(n,8);self.assertIn("ثمانية أدلة",page("/ar/learning-paths/"));self.assertIn("8 guides",page("/software/"));self.assertIn("8 أدلة",page("/ar/software/"))

class Summary(unittest.TestCase):
    def test_numbers(self):
        m,s,n=(74.2,69.1),(9.8,10.6),(50,48);v=[a*a/b for a,b in zip(s,n)];se=math.sqrt(sum(v));df=sum(v)**2/sum(a*a/(b-1) for a,b in zip(v,n));d=m[0]-m[1];self.assertEqual((f"{se:.6f}",f"{df:.2f}",f"{d/se:.2f}",f"{d-1.98532*se:.3f}",f"{d+1.98532*se:.3f}"),("2.064372","94.65","2.47","1.002","9.198"))
        p,q=41/50,30/48;self.assertEqual((f"{100*(p-q):.1f}",f"{p/q:.2f}",f"{p/(1-p)/(q/(1-q)):.2f}",f"{d/math.sqrt((49*s[0]**2+47*s[1]**2)/96):.2f}",30/10),("19.5","1.31","2.73","0.50",3))
        v=text(page(AP+"assumptions/violations/"))
        for r in ("Skewed data 92% 94% 95%","Unequal variances 81% 82% 82%","Clusters 70% 71% 71%","Selective sample 84% 49% 2%"):self.assertIn(r,v)
    def test_pages(self):
        e,a=page(SM),page("/ar"+SM);self.assertIn(("applied-statistics-summary",SM,"/ar"+SM),pairs(ROOT));known={x for r in pairs(ROOT) for x in r[1:]};num=lambda t:{x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(t))};self.assertEqual(num(e),num(a))
        for tag in ("h2","li","tr","th","td","p","pre","a","strong","caption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        for p,t in (("",e),("/ar",a)):
            balanced(self,t,p+SM);self.assertIn("#esa-print-summary[hidden]{display:none}",t);self.assertIn('href="%s%s"'%(p,SM),page(p+AP));self.assertTrue(70<=len(front(t,"description"))<=200);[self.assertIn(h,known,h) for h in re.findall(r'href="(/[^"]+)"',t)]
        self.assertEqual(no_english(a),[]);self.assertEqual(page("/ar/").count('href="/ar%s"'%SM),1)

class Related(unittest.TestCase):
    def test_three_more_sections(self):
        keys=re.findall(r"(?m)^(/\S+/):$",raw("_data/related_lessons.yml"));n=lambda s:sum(k.startswith("/%s/"%s) for k in keys);self.assertEqual((n("foundations"),n("descriptive"),n("applied-statistics"),len(keys)),(35,64,35,357))

if __name__=="__main__":unittest.main()
