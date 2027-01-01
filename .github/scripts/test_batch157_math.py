"""Batch #157: corrections in five Probability lessons (EN) and one in EN + AR, Arabic regression Module 2 page and Lessons 2.1 to 2.3,
regression Lesson 4.4 (EN) with js/validation-lab.js, Probability case study (EN + AR), links between sections (_data/related_lessons.yml).
Published numbers are recomputed with the standard library. The output blocks come from R 4.3.3 and Python (NumPy, pandas, SciPy)."""
import csv
import html
import json
import math
import re
import subprocess
import unittest
from collections import Counter
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
M2="/courses/regression/module-2/";L44="/courses/regression/module-4/validation-on-new-data/";CS="/probability/case-study/";RV="/probability/random-variables/";DI="/probability/distributions/";MC="/probability/basics/modeling-randomness-mini-cases/"
LESSONS=("from-one-to-many-predictors","matrix-formulation","least-squares-matrix-form")
def upper_gamma(a,x):
    """Regularized upper incomplete gamma function: series for x < a + 1, continued fraction otherwise."""
    k=math.exp(-x+a*math.log(x)-math.lgamma(a))
    if x<a+1:
        t=s=1/a;n=a
        while abs(t)>1e-16*abs(s):n+=1;t*=x/n;s+=t
        return 1-s*k
    b=x+1-a;c=1e300;d=h=1/b
    for i in range(1,10000):
        an=-i*(i-a);b+=2;d=1/(an*d+b);c=b+an/c;h*=d*c
        if abs(d*c-1)<1e-15:break
    return h*k
chi2_sf=lambda x,df:upper_gamma(df/2,x/2)
pois=lambda k,m:math.exp(k*math.log(m)-m-math.lgamma(k+1))

class Corrections(unittest.TestCase):
    CASES=[(RV+"continuous-random-variables/",("infinite divisibility is a defining","can take any value within an interval"),("if no single value has a positive probability","all fractions can be written as an infinite list")),
        (DI+"exponential-distribution/",("uses the same rate parameter","Machine lifetimes"),("the expected count for the whole period, rate × time","only 0.09","0.0025")),
        (DI+"poisson-distribution/",("λ is the average event rate","λ is the average rate"),("overdispersed","is 0.8%","it is 4.6%")),
        (DI+"lognormal-distribution/",(),("you estimate the median","1.13 times the median","1.65 times the median")),
        (MC,(),("Compare the model with data","rains on about 70% of the days")),("/ar"+MC,(),("قارن النموذج بالبيانات إن وُجدت","في نحو 70% من الأيام"))]
    def test_statements(self):
        for u,bad,good in self.CASES:
            t=text(page(u));[self.assertNotIn(x,t,u) for x in bad];[self.assertIn(x,t,u) for x in good];balanced(self,page(u),u)
    def test_numbers(self):
        self.assertEqual((f"{math.exp(-6):.4f}",f"{math.exp(-18)*1e9:.0f}",f"{math.exp(-1):.2f}"),("0.0025","15","0.37"))
        s=10/math.gamma(1.5);self.assertEqual(f"{math.exp(-(20/s)**2+(10/s)**2):.2f}","0.09")
        nb=lambda k:math.exp(math.lgamma(k+4)-math.lgamma(4)-math.lgamma(k+1))*.5**(4+k);self.assertAlmostEqual(sum(k*nb(k) for k in range(300)),4);self.assertAlmostEqual(sum((k-4)**2*nb(k) for k in range(300)),8)
        self.assertEqual((f"{100*(1-sum(pois(k,4) for k in range(10))):.1f}",f"{100*(1-sum(map(nb,range(10)))):.1f}"),("0.8","4.6"));self.assertEqual((f"{math.exp(.125):.2f}",f"{math.exp(.5):.2f}"),("1.13","1.65"))

class CaseStudy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT/CS[1:]/"horse-kicks.csv").open(encoding="utf-8") as f:cls.rows=[(r["corps"],int(r["year"]),int(r["deaths"]),r["standard"]) for r in csv.DictReader(f)]
    def part(self,rows,k):
        t=Counter()
        for r in rows:t[r[k]]+=r[2]
        m=sum(t.values())/len(t);return sum((v-m)**2 for v in t.values())/m,len(t)-1
    def test_data(self):
        """14 corps by 20 years; the ten standard corps give the 200 corps-years of the second table of Bortkiewicz: 109, 65, 22, 3, 1."""
        r=self.rows;self.assertEqual((len(r),len({x[:2] for x in r}),sum(x[2] for x in r)),(280,280,196));self.assertEqual({x[1] for x in r},set(range(1875,1895)));self.assertEqual({x[0] for x in r if x[3]=="no"},{"G","I","VI","XI"})
        count=lambda q:[Counter(x[2] for x in q)[k] for k in range(5)];self.assertEqual(count(r),[144,91,32,11,2]);self.assertEqual(count([x for x in r if x[3]=="yes"]),[109,65,22,3,1])
    def test_results(self):
        r=self.rows;m=.7;D=sum((x[2]-m)**2 for x in r)/m;self.assertEqual((f"{D:.1f}",f"{D*m/279:.3f}",f"{D/279:.3f}",f"{chi2_sf(D,279):.3f}"),("304.0","0.763","1.090","0.145"))
        c,y=self.part(r,0),self.part(r,1);self.assertEqual([(f"{x:.1f}",d,f"{chi2_sf(x,d):.3f}") for x,d in (c,y)],[("27.3",13,"0.011"),("37.5",19,"0.007")]);rest=D-c[0]-y[0];self.assertEqual((f"{rest:.1f}",279-13-19,f"{chi2_sf(rest,247):.2f}"),("239.2",247,"0.63"))
        cell=sum((x[2]-sum(q[2] for q in r if q[0]==x[0])/20-sum(q[2] for q in r if q[1]==x[1])/14+m)**2 for x in r)/m;self.assertAlmostEqual(cell,rest,places=8)
        e=[280*pois(k,m) for k in range(4)];self.assertEqual([f"{v:.1f}" for v in e+[280-sum(e)]],["139.0","97.3","34.1","7.9","1.6"])
        t=[x for x in r if x[3]=="yes"];a=sum(x[2] for x in t)/200;self.assertEqual((a,f"{sum((x[2]-a)**2 for x in t)/199:.3f}",f"{chi2_sf(*self.part(t,0)):.3f}",f"{chi2_sf(*self.part(t,1)):.3f}"),(.61,"0.611","0.044","0.154"))
        p=1-sum(pois(k,m) for k in range(4));self.assertEqual((f"{100*p:.2f}",f"{100*(1-(1-p)**280):.0f}",f"{math.exp(-m):.4f}"),("0.58","80","0.4966"))
        self.assertAlmostEqual(chi2_sf(2*280*.60543,392),.975,places=3);self.assertAlmostEqual(chi2_sf(2*280*.80516,394),.025,places=3)
    def test_pages(self):
        e,a=page(CS),page("/ar"+CS);self.assertIn(("probability-case-study",CS,"/ar"+CS),pairs(ROOT));pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),28)
        for ext,cl in (("R","r"),("py","python")):
            parts=[p.strip() for p in re.split(r"(?m)^## Step \d+\n",raw(CS[1:]+"case-study."+ext))[1:]];self.assertEqual([html.unescape(p) for p in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cl,e,re.S)],parts)
        for tag in ("h1","h2","p","li","ul","details","table","th","td","code","strong","circle","rect"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual([x for x in no_english(a) if x not in ("VI","XI","XIV")],[]);known={x for r in pairs(ROOT) for x in r[1:]}
        for p,t in (("",e),("/ar",a)):
            balanced(self,t,p+CS);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(page(p+"/probability/").count('href="%s%s"'%(p,CS)),1);self.assertIn('href="%s%s"'%(p,CS),page(p+DI+"poisson-distribution/"));self.assertIn('href="%s%s"'%(p,CS),page(p+MC))
            [self.assertIn(h,known) for h in re.findall(r'<a [^>]*href="(/[^"#]+/)"',t)]

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M2[1:]+l+"/index.html"),raw("ar"+M2+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M2);self.assertIn(("regression-module-2-hub",M2,"/ar"+M2),rows);self.assertEqual(hub.count("(بالإنجليزية)"),0);self.assertEqual(hub.count('hreflang="en"'),0);self.assertEqual(re.findall(r"<h3>(2\.\d+) ",hub),re.findall(r"<h3>(2\.\d+) ",page(M2)))
        self.assertIn('href="/ar%s"'%M2,page("/ar/courses/regression/"));self.assertIn('href="/ar%sfrom-one-to-many-predictors/">التالي'%M2,raw("ar/courses/regression/module-1/case-study/index.html"));self.assertIn('href="/ar%s" lang="ar"'%M2,page(M2))
        for l,e,a in self.both():
            u=M2+l+"/";self.assertIn(("course-"+l,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),("course-"+l,)*2);self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u)),(1,1),l);self.assertIn('href="/ar%s"'%u,hub);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);rx=r'<span class="math (?:inline|display)">(.*?)</span>';self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l);self.assertGreater(len(re.findall(rx,a,re.S)),150)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l);self.assertEqual(e.count('class="esa-long-math"'),a.count('class="esa-long-math"'),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)};english={r[1] for r in pairs(ROOT)}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG","model year")],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|⟦|⟧|\{\d+\}|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:
                    self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
                    if h!=M2+l+"/":self.assertNotIn(h,english,l)

class Lesson44(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        js='const fs=require("fs"),vm=require("vm"),w={};vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window:w,document:{getElementById:()=>null}});const V=w.esaValid,o={d:V.DEFAULTS,r:{}};for(const a of [[50,50,0,.5,0,157],[50,10,0,.5,0,157],[50,50,0,0,-1,157],[50,50,2,0,0,157],[10,50,2,0,0,157],[50,50,2,0,-1,157]]){const q=V.analyze(...a);o.r[a.slice(0,5).join(",")]={e:q.exact,mse:q.mse,low:q.low,high:q.high,clear:q.clear,first:q.first};}o.bad=[[9,50,0,0,0,1],[50,9,0,0,0,1],[50,50,2.1,0,0,1],[50,50,0,3.1,0,1],[50,50,0,0,-3.1,1],[50,50,0,0,0,0],[50.5,50,0,0,0,1],[50,50,NaN,0,0,1]].map(a=>V.analyze(...a));console.log(JSON.stringify(o));'
        cls.v=json.loads(subprocess.run(["node","-e",js,str(ROOT/"js/validation-lab.js")],capture_output=True,text=True,check=True).stdout)
    def test_lab_exact_parts(self):
        """The change and estimation parts by direct integration over the normal distribution of x0 and by the trace formula."""
        self.assertEqual(self.v["d"],dict(n=50,m=50,d=0,a=.5,c=0,seed=157));self.assertEqual(self.v["bad"],[None]*8)
        for k,q in self.v["r"].items():
            n,m,d,a,c=map(float,k.split(","));x=[-1+2*i/(n-1) for i in range(int(n))];sxx=sum(v*v for v in x);h=.001;f=lambda g:sum(g(d+.6*z)*math.exp(-z*z/2) for z in (i*h for i in range(-9000,9001)))*h/math.sqrt(2*math.pi)
            e=q["e"];self.assertAlmostEqual(e["change"],f(lambda t:(a+c*t)**2),places=9);self.assertAlmostEqual(e["estimation"],f(lambda t:1/n+t*t/sxx),places=9);self.assertAlmostEqual(e["total"],1+e["change"]+e["estimation"]);self.assertAlmostEqual(e["bias"],a+c*d);self.assertAlmostEqual(e["slope"],(2+c)/2);self.assertAlmostEqual(e["intercept"],2+a-(2+c))
            self.assertLess(abs(q["mse"]/e["total"]-1),.04,k)
    def test_lab_drawn_sample_obeys_theorem_443(self):
        for q in self.v["r"].values():
            p,y=zip(*q["first"]["points"]);m=len(p);a,b=sum(p)/m,sum(y)/m;sp=sum((v-a)**2 for v in p)/m;sy=sum((v-b)**2 for v in y)/m;s=sum((u-a)*(v-b) for u,v in zip(p,y))/m;c=s/sp;self.assertAlmostEqual(c,q["first"]["slope"]);self.assertAlmostEqual(b-c*a,q["first"]["intercept"])
            self.assertAlmostEqual((b-a)**2+(1-c)**2*sp+(1-s*s/sp/sy)*sy,q["first"]["rmse"]**2);self.assertAlmostEqual(b-a,q["first"]["mean"])
    def test_published_lab_numbers(self):
        t=text(page(L44));r=self.v["r"];q=r["50,50,0,0.5,0"];self.assertEqual((f'{q["e"]["total"]:.3f}',f'{q["e"]["estimation"]:.3f}',f'{100*q["clear"]:.1f}'),("1.291","0.041","86.7"));q=r["50,10,0,0.5,0"];self.assertEqual((f'{q["low"]:.2f}',f'{q["high"]:.2f}',f'{100*q["clear"]:.1f}'),("0.72","1.53","38.2"))
        self.assertEqual((f'{r["50,50,0,0,-1"]["e"]["change"]:.3f}',f'{100*r["50,50,0,0,-1"]["clear"]:.1f}'),("0.360","12.9"));self.assertEqual((f'{r["50,50,2,0,0"]["e"]["estimation"]:.3f}',f'{r["10,50,2,0,0"]["e"]["estimation"]:.3f}'),("0.271","1.170"))
        for x in ("1.291","86.7%","38.2%","0.360","0.271","1.170","12.9%"):self.assertIn(x,t)
    def test_example_numbers(self):
        """The output block is internally consistent and the text quotes it correctly."""
        t=page(L44);o=html.unescape("\n".join(re.findall(r'<pre class="esa-output"><code>(.*?)</code></pre>',t,re.S)));get=lambda k:[float(v) for v in re.search(r"(?m)^%s +(\S+) +(\S+)$"%k,o).groups()]
        for r,m,s in zip(get("RMSE"),get("mean error"),get("SD of errors")):self.assertAlmostEqual(math.hypot(m,s),r,delta=.0011)
        w=[(-.82,-.35,29),(-1.01,-.46,27),(-.80,-.15,28),(-.93,-.15,30)];self.assertEqual(sum(x[2] for x in w),114);[self.assertAlmostEqual(sum(x[k]*x[2] for x in w)/114,v,delta=.005) for k,v in ((0,-.887),(1,-.274))]
        self.assertEqual((f"{.887/.061:.1f}",f"{.274/.065:.1f}",f"{100*.887**2/1.003**2:.0f}"),("14.5","4.2","78"));self.assertEqual((math.ceil(1/(2*.03**2)),f"{1/math.sqrt(100):.2f}",f"{1/math.sqrt(400):.2f}"),(556,"0.10","0.05"))
        self.assertEqual(f"{math.sqrt(1.003**2-.887**2):.2f}","0.47")
    def test_code_blocks_are_the_scripts(self):
        t=page(L44);norm=lambda s:re.sub(r"\s+"," ",s).strip()
        for f,cl in (("py","python"),("R","r")):
            s=norm(re.sub(r"(?m)^# ---.*$|\A#.*$","",raw("courses/regression/code/lesson-4-4."+f)));b=[html.unescape(x) for x in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%cl,t,re.S)];self.assertEqual(len(b),5);self.assertEqual(sorted(norm(" ".join(b))),sorted(s));[self.assertIn(norm(x),s) for x in b]
    def test_page(self):
        t=page(L44);balanced(self,t,L44);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual([int(x) for x in re.findall(r'data-number="(\d)"',t)],list(range(1,10)));m=page("/courses/regression/module-4/");self.assertIn('href="%s"'%L44,m);self.assertNotIn("In preparation",m);self.assertIn('href="%s">Next: Lesson 4.4'%L44,page("/courses/regression/module-4/bias-variance-tradeoff/"));self.assertIn('href="%s"'%L44,raw("index.html"))
        self.assertEqual(len(re.findall(r"<table",t)),len(re.findall(r"<caption",t)));self.assertEqual(t.count('src="/js/validation-lab.js"'),1);js=raw("js/validation-lab.js");self.assertNotRegex(js,r"fetch\(|XMLHttp|innerHTML|localStorage|eval\(")

class Related(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.map={};k=None
        for l in raw("_data/related_lessons.yml").splitlines():
            if l.startswith("#"):continue
            if l.startswith("  - "):cls.map[k].append(l[4:])
            else:k=l.rstrip(":");assert k not in cls.map,k;cls.map[k]=[]
    def test_every_lesson_has_two_links_to_other_sections(self):
        en={r[1] for r in pairs(ROOT)};want={u for u in en if re.fullmatch(r"/(probability|inference|modeling|mathematical-statistics|descriptive|applied-statistics)/[^/]+/[^/]+/|/foundations/[^/]+/",u) and not u.endswith("/summary/")};self.assertEqual(set(self.map),want);self.assertEqual(len(want),357)
        for k,v in self.map.items():
            self.assertEqual(len(set(v)),2,k);s=page(k)
            for x in v:self.assertIn(x,en,k);self.assertNotEqual(x.split("/")[1],k.split("/")[1]);self.assertEqual(x.strip("/").count("/"),2);self.assertNotIn('href="%s"'%x,s,"the lesson already links to it")
    def test_layout(self):
        l=raw("_layouts/default.html");self.assertEqual(l.count("{% include related-lessons.html %}"),1);self.assertLess(l.index("{% include related-lessons.html %}"),l.index("</main>"));i=raw("_includes/related-lessons.html");self.assertIn('aria-labelledby="esa-related-title"',i);self.assertIn("name | escape",i)

if __name__=="__main__":unittest.main()
