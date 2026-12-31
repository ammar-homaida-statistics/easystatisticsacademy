"""Batch #160: corrections in six Mathematical Statistics lessons (EN + AR), Arabic regression Lessons 2.10 to 2.12 with two labs that are
now bilingual, Module 5 with Lesson 5.1 Ridge Regression (EN) and js/ridge-choice-lab.js, twelve glossary terms, related lessons for Modeling
and Mathematical Statistics. The output blocks of Lesson 5.1 come from Python 3.13 (NumPy, scikit-learn 1.9.1); R 4.3.3 gives the same numbers."""
import html
import json
import math
import random
import re
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
MS="/mathematical-statistics/";M2="/courses/regression/module-2/";L51="/courses/regression/module-5/ridge-regression/"
LESSONS=(("interaction-terms","course-interaction-terms"),("polynomial-terms-model-specification","course-polynomial-terms-model-specification"),("case-study","course-multiple-regression-case-study"))
TERMS=("weighted-mean","range","coefficient-of-variation","permutation-test","design-effect","extrapolation","nested-models","likelihood-ratio","invariance","relative-efficiency","posterior-distribution","breakdown-point")
N=NormalDist()

class Corrections(unittest.TestCase):
    CASES=[(MS+"alternative-estimation-methods/estimating-equations-preview/",(r"\frac{\partial\psi}{\partial\theta}",),("Take the expectation first","A = 2f(θ₀)","1.571"),(r"\frac{\partial\psi}{\partial\theta}",),("خذ التوقع أولًا","A = 2f(θ₀)","1.571")),
        (MS+"asymptotic-theory/asymptotic-normality-of-mle/",("exactly these two points",),("needed for both points","its mean 0 and its variance I₁ in step 3"),("النقطتين تحديدًا",),("للنقطتين معًا","في الخطوة 4")),
        (MS+"fisher-information-and-efficiency/information-and-mle-connection-preview/",("tighter normal approximation",),("does not make the normal approximation more accurate","63.3%","94.3%"),(),("63.3%","94.3%")),
        (MS+"likelihood-and-log-likelihood/probability-vs-likelihood/",(),("or infinite","its total has no limit"),(),("أو ما لا نهاية","ولا حد لمجموعه")),
        (MS+"estimator-properties/efficiency-and-comparing-estimators/",("(or MSE) implies",),("Smaller variance means greater precision","bias included"),("(أو متوسط مربع الخطأ الأصغر)",),("بما فيه التحيز",)),
        (MS+"asymptotic-theory/delta-method/",("Nonlinear transformations change",),("also a linear one: 2θ̂ has four times",),("تغيّر التحويلات غير الخطية",),("حتى لو كان خطيًا",))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,page(v),v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
        for p in ("","/ar"):self.assertIn(r"A = -\frac{d}{d\theta}\,\mathbb{E}[\psi(X,\theta)]",page(p+self.CASES[0][0]))
    def test_median(self):
        """E sign(X - t) = 1 - 2F(t): its slope at the centre is -2f, so the variance is 1/(4 f^2) = pi/2; checked by the exact density of the median of 201 values."""
        h=1e-5;A=((1-2*N.cdf(-h))-(1-2*N.cdf(h)))/(2*h);self.assertAlmostEqual(A,2*N.pdf(0),places=8);self.assertEqual(f"{1/A**2:.3f}","1.571")
        c=math.lgamma(202)-2*math.lgamma(101);d=.001;v=sum((i*d)**2*math.exp(c+100*math.log(N.cdf(i*d))+100*math.log(1-N.cdf(i*d)))*N.pdf(i*d)*d for i in range(-1200,1201));self.assertAlmostEqual(201*v,math.pi/2,delta=.03)
    def test_information_and_coverage(self):
        z=N.inv_cdf(.975)
        def cover(p,n=100):return sum(math.comb(n,x)*p**x*(1-p)**(n-x) for x in range(n+1) if abs(x/n-p)<=z*math.sqrt(x/n*(1-x/n)/n))
        self.assertEqual([f"{100*cover(p):.1f}" for p in (.01,.5)],["63.3","94.3"]);self.assertEqual([f"{1/(p*(1-p)):.0f}" for p in (.01,.5)],["101","4"])

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l,i in LESSONS:yield l,i,raw(M2[1:]+l+"/index.html"),raw("ar"+M2+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M2);chain=["categorical-predictors",*(l for l,_ in LESSONS)]
        for a,b in zip(chain,chain[1:]):self.assertRegex(raw("ar"+M2+a+"/index.html"),'<a class="btn" href="/ar%s%s/">'%(M2,b));self.assertIn('<a class="btn btn-outline" href="/ar%s%s/">→'%(M2,a),raw("ar"+M2+b+"/index.html"))
        for l,i,e,a in self.both():
            u=M2+l+"/";self.assertIn((i,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),(i,i));self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u),hub.count('href="/ar%s"'%u)),(1,1,1),l);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for l,_,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);rx=r'<span class="math (?:inline|display)">(.*?)</span>';self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption","input","select","option","button","caption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"(?:&lt; )?[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_numbers_in_prose(self):
        """The same numbers appear in both languages, apart from exercise labels and written-out numbers."""
        strip=lambda t:re.sub(r'<pre.*?</pre>|<style.*?</style>|<script.*?</script>|<span class="math.*?</span>',"",re.sub(r"^---.*?\n---","",t,count=1,flags=re.S),flags=re.S)
        num=lambda t:{x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub("<[^>]+>"," ",strip(t)))}
        for l,_,e,a in self.both():self.assertEqual(num(e),num(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)};english={r[1] for r in pairs(ROOT)}
        for l,_,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG",)],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|⟪|⟫|\{\d+\}|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:
                    self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
                    if h!=M2+l+"/":self.assertNotIn(h,english,l)
    def test_less_than_signs(self):
        """In right-to-left text "< 0.001" without a left-to-right span is shown with the sign on the wrong side."""
        for f in (ROOT/"ar/courses").rglob("index.html"):self.assertFalse(re.findall(r"<td>(?:&lt;|<) [\d.]+</td>",f.read_text(encoding="utf-8")),f)
    def test_labs_are_bilingual(self):
        for l,i,f in ((LESSONS[0][0],"esa-refc-lab","reference-centering-lab.js"),(LESSONS[1][0],"esa-poly-lab","polynomial-degree-lab.js")):
            self.assertIn('root.dataset.locale==="ar"',raw("js/"+f));self.assertIn('id="%s" data-locale="ar"'%i,raw("ar"+M2+l+"/index.html"));self.assertNotIn("data-locale",raw(M2[1:]+l+"/index.html"))

class Ridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        js='const fs=require("fs"),vm=require("vm"),w={};vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window:w,document:{getElementById:()=>null}});const V=w.esaRidgeChoice,o={d:V.DEFAULTS,r:[]};for(const a of [[5,.9,4,"mixed",30,.1,160],[5,.9,20,"weak",30,.1,160],[2,.9,20,"weak",30,.1,160],[5,0,4,"mixed",30,.1,160],[4,.5,3,"strong",40,.3,7]])o.r.push([a,V.analyze(...a)]);o.bad=[[1,.9,4,"mixed",30,.1,1],[5,1,4,"mixed",30,.1,1],[5,.9,0,"mixed",30,.1,1],[5,.9,4,"other",30,.1,1],[5,.9,4,"mixed",14,.1,1],[5,.9,4,"mixed",30,-1,1],[5,.9,4,"mixed",30,.1,1.5],[NaN,.9,4,"mixed",30,.1,1]].map(a=>V.analyze(...a));o.curve=[0,.001,.05,.2,.6,.625,3].map(k=>V.exact(V.setting(5,.9,4,"mixed"),k).total);console.log(JSON.stringify(o))'
        cls.v=json.loads(subprocess.run(["node","-e",js,str(ROOT/"js/ridge-choice-lab.js")],capture_output=True,text=True,check=True).stdout)
    @staticmethod
    def solve(M,b):
        n=len(b);A=[r[:]+[v] for r,v in zip(M,b)]
        for i in range(n):
            j=max(range(i,n),key=lambda r:abs(A[r][i]));A[i],A[j]=A[j],A[i]
            for r in range(n):
                if r!=i:q=A[r][i]/A[i][i];A[r]=[x-q*y for x,y in zip(A[r],A[i])]
        return [A[i][n]/A[i][i] for i in range(n)]
    def test_exact_mse_from_matrices(self):
        """Variance and bias of (R + kI)^-1 Z'y from the matrices, without eigenvalues: W = (R + kI)^-1, trace(W R W) and |k W g|^2."""
        for (p,rho,g,w,n,k,_),q in self.v["r"]:
            if w=="strong":t=[g/math.sqrt(p)]*p
            elif w=="weak":t=[g/math.sqrt(2),-g/math.sqrt(2)]+[0]*(p-2)
            else:                                                   # same share in the strong and in p - 1 weak directions (Helmert basis)
                t=[g/math.sqrt(p)/math.sqrt(p)]*p
                for m in range(1,p):
                    s=g/math.sqrt(p)/math.sqrt(m*(m+1));t=[v+(s if i<m else -m*s if i==m else 0) for i,v in enumerate(t)]
            R=[[1 if i==j else rho for j in range(p)] for i in range(p)]
            for kk,want in ((k,q["yours"]["total"]),(0,q["ls"]),(q["bestK"],q["best"])):
                M=[[R[i][j]+(kk if i==j else 0) for j in range(p)] for i in range(p)];W=[self.solve(M,[float(i==j) for i in range(p)]) for j in range(p)];WR=[[sum(W[i][a]*R[a][j] for a in range(p)) for j in range(p)] for i in range(p)]
                self.assertAlmostEqual(sum(WR[i][j]*W[j][i] for i in range(p) for j in range(p))+sum((kk*sum(W[i][j]*t[j] for j in range(p)))**2 for i in range(p)),want,places=7)
            for f in (.9,1.1):self.assertGreater(self.mse(p,rho,g,w,q["bestK"]*f),q["best"])
    @staticmethod
    def mse(p,rho,g,w,k):
        l=[1+(p-1)*rho]+[1-rho]*(p-1);a=[g*g/p]*p if w=="mixed" else [g*g]+[0]*(p-1) if w=="strong" else [0,g*g]+[0]*(p-2);return sum((x+k*k*y)/(x+k)**2 for x,y in zip(l,a))
    def test_theorem(self):
        """Part (i): falling up to sigma^2/a. Part (ii): below least squares in every direction up to 2 sigma^2/a."""
        r=random.Random(160)
        for _ in range(400):
            l=[10**r.uniform(-3,1) for _ in range(4)];a=[r.gauss(0,5)**2 for _ in range(4)];top=max(a);f=lambda k:[(x+k*k*y)/(x+k)**2 for x,y in zip(l,a)]
            ks=[i/20/top for i in range(21)];s=[sum(f(k)) for k in ks];self.assertTrue(all(u>v for u,v in zip(s,s[1:])))
            for m in (.01,.5,1,1.5,2):self.assertTrue(all(v<1/x for v,x in zip(f(m/top),l)))
        c=self.v["curve"];self.assertTrue(c[0]>c[1]>c[2]>c[3]);self.assertLess(c[5],c[0])
    def test_lab(self):
        self.assertEqual(self.v["d"],dict(p=5,rho=.9,g=4,where="mixed",n=30,k=.1,seed=160));self.assertEqual(self.v["bad"],[None]*8);r=[q for _,q in self.v["r"]]
        self.assertAlmostEqual(r[0]["bestK"],5/16,places=5);self.assertAlmostEqual(r[0]["limit"],10/16)
        # Independent reference: NumPy, 500,000 samples: 17.64, 40.37, 12.43 for the formula.
        for q,ref in zip(r,(17.64,40.37,12.43)):self.assertLess(abs(q["estimated"]/ref-1),.06);self.assertLess(abs(q["simLS"]/q["ls"]-1),.06)
        self.assertEqual((f'{r[0]["ls"]:.2f}',f'{r[0]["best"]:.2f}',f'{r[0]["estimated"]:.0f}',f'{r[1]["yours"]["total"]:.1f}',f'{r[2]["ls"]:.2f}',f'{r[2]["estimated"]:.0f}',f'{r[3]["ls"]:.0f}',f'{r[3]["best"]:.2f}'),("40.22","9.90","18","110.2","10.53","13","5","3.81"))
        t=text(page(L51));[self.assertIn(x,t) for x in ("40.22","9.90","about 18","110.2","about 13 against 10.53","from 5 to 3.81")]
    def test_example(self):
        """The output blocks agree with each other, and the text quotes them correctly."""
        t=page(L51);o=[html.unescape(x) for x in re.findall(r'<pre class="esa-output"><code>(.*?)</code></pre>',t,re.S)];self.assertEqual(len(o),5);s=text(t)
        first={r.split()[0]:[float(v) for v in r.split()[1:]] for r in o[0].splitlines()[1:7]};trace={re.split(r"  +",r)[0].split(" 0")[0].split(" 7")[0].strip():[float(v) for v in re.findall(r"-?\d+\.\d+",r)] for r in o[1].splitlines()[1:]}
        for n in ("weight","horsepower","displacement","cylinders","acceleration","year"):self.assertEqual(trace[n][0],first[n][2])
        lam=[float(v) for v in re.search(r"eigenvalues: \[(.*?)\]",o[0])[1].split()];self.assertAlmostEqual(sum(lam),6,places=2);self.assertAlmostEqual(sum(1/v for v in lam),sum(v[3] for v in first.values()),delta=2)
        for k,e in zip((0,.01,.03,.1,.3,1,3),trace["effective number"]):self.assertAlmostEqual(1+sum(v/(v+k) for v in lam),e,delta=.004)
        g2=sum(v[2]**2 for v in first.values());self.assertAlmostEqual(6*.51**2/g2,.0728,delta=.0003);self.assertAlmostEqual(1+sum(v/(v+.0728) for v in lam),5.28,delta=.01)
        lengths=[sum(trace[n][j]**2 for n in first) for j in range(7)];self.assertEqual(lengths,sorted(lengths,reverse=True))
        self.assertEqual((f"{100*(1-.613/.678):.0f}",f"{100*(1-.602/.678):.0f}",f"{3.688/3.7608:.3f}",f"{.0201/.0929:.3f}",f"{25*.0728:.2f}"),("10","11","0.981","0.216","1.82"))
        for x in ("−0.811 to 0.074","0.486 to 0.982","from 0.678 to 0.613 and 0.602","from 0.716 to 0.661","better in 12 and worse in 2"):self.assertIn(x,s)
    def test_code_blocks_are_the_scripts(self):
        t=page(L51);norm=lambda s:re.sub(r"\s+"," ",s).strip()
        for f,cl in (("py","python"),("R","r")):
            s=norm(re.sub(r"(?m)^# ---.*$|\A#.*$","",raw("courses/regression/code/lesson-5-1."+f)));b=[html.unescape(x) for x in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%cl,t,re.S)];self.assertEqual(len(b),6);self.assertEqual(sorted(norm(" ".join(b))),sorted(s));[self.assertIn(norm(x),s) for x in b]
    def test_page(self):
        t=page(L51);hub=page("/courses/regression/module-5/");balanced(self,t,L51);balanced(self,hub,"module-5");self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual([int(x) for x in re.findall(r'data-number="(\d)"',t)],list(range(1,10)))
        self.assertEqual(hub.count('href="%s"'%L51),2);self.assertIn('href="%s">Next: Lesson 5.1'%L51,page("/courses/regression/module-4/validation-on-new-data/"));self.assertIn('href="%s"'%L51,raw("index.html"));self.assertIn('href="/courses/regression/module-5/"',page("/courses/regression/"));self.assertIn('href="/courses/regression/module-5/" hreflang="en"',page("/ar/courses/regression/"))
        self.assertEqual(len(re.findall(r"<table",t)),len(re.findall(r"<caption",t)));self.assertEqual(t.count('src="/js/ridge-choice-lab.js"'),1);self.assertNotRegex(raw("js/ridge-choice-lab.js"),r"fetch\(|XMLHttp|innerHTML|localStorage|eval\(")

class Glossary(unittest.TestCase):
    def test_terms(self):
        known={x for r in pairs(ROOT) for x in r[1:]};e,a=page("/glossary/"),page("/ar/glossary/");ids=lambda t:re.findall(r'<div id="([^"]+)"><dt>',t);self.assertEqual(ids(e),ids(a));self.assertEqual(len(set(ids(e))),139)
        for i in TERMS:
            for p,t in (("",e),("/ar",a)):
                r=re.search(r'<div id="%s"><dt>.*?</dd></div>'%i,t)[0];h=re.search(r'href="([^"]+)"',r)[1];self.assertIn(h,known,i);self.assertEqual(h.startswith("/ar/"),bool(p));self.assertRegex(r,"[\u0600-\u06ff]");self.assertRegex(re.search("<dt>.*?</dt>",r)[0],"[A-Za-z]{4}")

class RelatedNames(unittest.TestCase):
    def test_the_two_links_have_different_names(self):
        """In both languages: two targets with the same title could be told apart by the section only."""
        k=None;m={}
        for l in raw("_data/related_lessons.yml").splitlines():
            if l.startswith("  - "):m[k].append(l[4:])
            elif not l.startswith("#"):k=l.rstrip(":");m[k]=[]
        name=lambda u:re.sub(r"^\d+\. ","",front(page(u),"title").strip('"'))
        for k,v in m.items():
            for p in ("","/ar"):self.assertNotEqual(name(p+v[0]),name(p+v[1]),k)

if __name__=="__main__":unittest.main()
