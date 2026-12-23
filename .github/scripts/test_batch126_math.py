"""Batch #126: corrected asymptotic, likelihood, MLE and estimator-property lessons (Mathematical Statistics), variance
divisor explorer (js/variance-divisor-lab.js), random and systematic error explorer (js/error-types-lab.js), corrected
table lessons, finished Foundations lessons, and the Arabic Descriptive unit 2 (Tabular Summaries).
Reference values come from closed forms, SciPy 1.18 and independent NumPy simulations, frozen here."""
import html
import itertools
import json
import math
import re
import statistics
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
MS="/mathematical-statistics/";AT=MS+"asymptotic-theory/";LL=MS+"likelihood-and-log-likelihood/";ML=MS+"maximum-likelihood-estimation/";EP=MS+"estimator-properties/"
TS="/descriptive/tabular-summaries/";FN="/foundations/"
SLUGS=("why-tables-come-first","frequency-tables","relative-frequency-and-percent","cumulative-frequency","grouped-frequency-tables",
       "contingency-tables","choosing-the-right-percentage","handling-missing-values","standard-table-layout-and-reporting","common-table-mistakes")
FOUND={"fnd-parameters":FN+"parameters/","fnd-statistics":FN+"statistics/","fnd-random-vs-systematic-error":FN+"random-error-vs-systematic-error/"}
PAIRS={"tabular-summaries-hub":TS,**{"ts-"+s:TS+s+"/" for s in SLUGS},**FOUND}
FINISHED=[AT+"slutsky-theorem-and-continuous-mapping/",AT+"asymptotic-normality-of-mle/",AT+"consistency-of-mle-idea/",
          MS+"fisher-information-and-efficiency/information-and-mle-connection-preview/",LL+"regularity-conditions-preview/",
          ML+"existence-and-uniqueness/",ML+"invariance-property-of-mle/",EP+"bias-variance-and-mse/",EP+"unbiasedness-and-bias-correction/",
          EP+"consistency-basic-idea/",EP+"efficiency-and-comparing-estimators/",EP+"sufficiency-preview/",*FOUND.values()]

def js(file,name,expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.%s;console.log(JSON.stringify(%s));'''%(name,expression)
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js"/file)],text=True,capture_output=True,check=True).stdout)
def divisor(e):return js("variance-divisor-lab.js","esaDivisor",e)
def error(e):return js("error-types-lab.js","esaError",e)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->|<script.*?</script>"," ",t,flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]
def tex(rel):return re.sub(r"\s+","",page(rel))
def cdf(z):return .5*math.erfc(-z/math.sqrt(2))

class Asymptotics(unittest.TestCase):
    def test_squared_error_needs_n(self):
        t=page(AT+"slutsky-theorem-and-continuous-mapping/");c=tex(AT+"slutsky-theorem-and-continuous-mapping/")
        self.assertIn(r"n(\hat{\theta}-\theta)^2\xrightarrow{d}\sigma^2Z^2",c);self.assertIn(r"(\hat{\theta}-\theta)^2\xrightarrow{p}0",c)
        self.assertNotIn(r"(\hat{\theta}-\theta)^2\]convergesindistribution",c)
        self.assertEqual(rows(t,"Average squared error of the sample mean with and without the factor n"),[[f"{n:,}","%g"%(1/n),"1"] for n in (10,100,1000)])
    def test_quadratic_has_the_score_term(self):
        for rel in (AT+"asymptotic-normality-of-mle/",MS+"fisher-information-and-efficiency/information-and-mle-connection-preview/"):
            c=tex(rel);self.assertIn(r"\ell(\theta_0)+U(\theta_0)\,\delta-\frac{nI_1(\theta_0)}{2}\,\delta^2",c);self.assertNotIn(r"\ell(\theta_0)-\frac{nI_1",c)
    def test_exponential_rate_moments(self):
        """1/mean of n Exponential(1) values is inverse gamma: mean n/(n-1), variance n^2/((n-1)^2 (n-2))."""
        def inverse_gamma_moment(n,k):return n**k*math.exp(math.lgamma(n-k)-math.lgamma(n))
        want=[]
        for n in (10,50,200):
            m=inverse_gamma_moment(n,1);v=inverse_gamma_moment(n,2)-m*m
            self.assertAlmostEqual(m,n/(n-1),places=9);self.assertAlmostEqual(v,n*n/((n-1)**2*(n-2)),places=9)
            want.append([str(n),"%.3f"%m,"%.3f"%(n*v)])
        self.assertEqual(rows(page(AT+"asymptotic-normality-of-mle/"),"Exact mean and scaled variance of the exponential rate estimator"),want)
    def test_neyman_scott(self):
        """E (X1 - X2)^2 = 2 sigma^2, so the MLE sum/(4m) tends to sigma^2 / 2."""
        import random
        r=random.Random(126);m=20000;s=0
        for _ in range(m):
            a=r.uniform(-50,50);s+=(r.gauss(a,3)-r.gauss(a,3))**2
        self.assertAlmostEqual(s/(4*m)/9,.5,delta=.02);self.assertIn(r"\frac{1}{4m}",page(AT+"consistency-of-mle-idea/"))
        p=text(page(AT+"consistency-of-mle-idea/"));self.assertIn("20, 595–601",p);self.assertIn("16(1), 1–32",p);self.assertIn("Uniform convergence",p)

class Likelihood(unittest.TestCase):
    def test_information_per_observation(self):
        rel=LL+"regularity-conditions-preview/";c=tex(rel);self.assertIn(r"I_1(\theta)^{-1}",c);self.assertNotIn(r",I(\theta)^{-1}",c);self.assertNotIn("<li>Heavy-tailed distributions</li>",page(rel))
    def test_uniform_counterexample(self):
        """P(n(theta - max)/theta > 1) = (1 - 1/n)^n."""
        t=page(LL+"regularity-conditions-preview/")
        self.assertEqual([r[1] for r in rows(t,"Probability that the scaled error is above 1")],["%.3f"%((1-1/n)**n) for n in (5,20,100)]+["%.3f"%math.exp(-1)])
    def test_cauchy_information(self):
        """Location information at scale 1: integral of (2x/(1+x^2))^2 / (pi (1+x^2)) = 1/2, with x = tan(u)."""
        n=20000;h=math.pi/n;s=sum((2*math.sin(u)*math.cos(u))**2 for u in (-math.pi/2+h*(i+.5) for i in range(n)))*h/math.pi
        self.assertAlmostEqual(s,.5,places=9)
    def test_existence(self):
        t=page(ML+"existence-and-uniqueness/");p=text(t);self.assertEqual("%.1f"%(100*.9**10),"34.9");self.assertIn("in 34.9% of samples",p)
        self.assertEqual([r[1] for r in rows(t,"Likelihood of one observation at its own value for three standard deviations")],["%.3f"%(1/(s*math.sqrt(2*math.pi))) for s in (1,.1,.01)])
        x=(2.1,2.4,2.6);self.assertAlmostEqual(max(x)-.5,2.1);self.assertAlmostEqual(min(x)+.5,2.6)
        for old in ("inside the parameter space","heavy-tailed models","Strict concavity implies"):self.assertNotIn(old,p)
    def test_invariance(self):
        p=text(page(ML+"invariance-property-of-mle/"))
        for q,v in ((.7,"0.002224"),(.3,"0.000075")):self.assertEqual("%.6f"%(q**7*(1-q)**3),v);self.assertIn(v,p)
        mean=sum(math.comb(10,k)*.7**k*.3**(10-k)*(k/10)*(1-k/10) for k in range(11));self.assertAlmostEqual(mean,.189,places=12)
        x=(1,2,6);self.assertEqual("%.3f"%math.sqrt(2/(sum(v*v for v in x)/3)),"0.383");self.assertIn("37, 744",p);self.assertIn(r"\sup_{\theta:",page(ML+"invariance-property-of-mle/"))

class Properties(unittest.TestCase):
    def test_mse_table(self):
        got=rows(page(EP+"bias-variance-and-mse/"),"Bias, variance and mean squared error of two variance estimators for n = 10")
        self.assertEqual([r[3] for r in got],["%.3f"%(2/9),"%.3f"%(18/100+.01)]);self.assertEqual("%.3f"%math.sqrt(.19),"0.436")
    def test_consistency(self):
        p=text(page(EP+"consistency-basic-idea/"));self.assertEqual("%.4f"%(2*cdf(-.1*math.sqrt(1000))),"0.0016");self.assertIn("The exact probability is 0.0016",p)
        for n in (2,10,1000):self.assertAlmostEqual(n*n/n-1,n-1)  # variance of the value n with probability 1/n
        self.assertIn("sufficient",p);self.assertNotIn("Shrinking variability is essential",p)
    def test_efficiency(self):
        t=page(EP+"efficiency-and-comparing-estimators/")
        self.assertEqual([r[2] for r in rows(t,"Mean squared error of the sample mean and a shrunken mean for four true means")],["%.3f"%(.064+.04*m*m) for m in (0,.5,1,2)])
        self.assertAlmostEqual(math.sqrt(.036/.04),.95,delta=.002)
        normal=1/(4*(1/math.sqrt(2*math.pi))**2);laplace=1/(4*(1/math.sqrt(2))**2)  # Laplace with variance 1 has density 1/sqrt(2) at 0
        self.assertEqual([r[2:] for r in rows(t,"Asymptotic variance of mean and median for two distributions with variance 1")],[["%.3f"%normal,"%.3f"%(1/normal)],["%g"%laplace,"%g"%round(1/laplace,9)]])
        self.assertNotIn("Compare limiting variances",t)
    def test_sufficiency(self):
        for q in (.2,.7):
            w=[q**2*(1-q)]*3;self.assertTrue(all(abs(v/sum(w)-1/3)<1e-12 for v in w))
        t=page(EP+"sufficiency-preview/");self.assertNotIn("Likelihood often depends",t);self.assertIn(r"f(x;\theta) = g(T(x);\theta)\,h(x)",t)
    def test_expected_sd(self):
        c4=math.sqrt(2/9)*math.exp(math.lgamma(5)-math.lgamma(4.5));self.assertEqual("%.3f"%c4,"0.973");self.assertIn(r"0.973\,\sigma",page(EP+"unbiasedness-and-bias-correction/"))

class DivisorLab(unittest.TestCase):
    KURT={"normal":0,"uniform":-1.2,"laplace":3,"exponential":6}
    def test_theory(self):
        for dist,k in self.KURT.items():
            for n in (2,10,57,100):
                v=2/(n-1)+k/n
                for r in divisor('Q.analyze("%s",%d,1,10).rows'%(dist,n)):
                    a=(n-1)/r["divisor"];self.assertAlmostEqual(r["bias"],a-1,places=12);self.assertAlmostEqual(r["mse"],a*a*v+(a-1)**2,places=12);self.assertAlmostEqual(r["variance"]+r["bias"]**2,r["mse"],places=12)
                b=divisor('Q.best("%s",%d)'%(dist,n));f=lambda d:((n-1)/d)**2*v+((n-1)/d-1)**2
                self.assertLessEqual(f(b),min(f(b*.99),f(b*1.01)))
        self.assertEqual(["%.1f"%divisor('Q.best("%s",10)'%d) for d in ("normal","uniform","exponential")],["11.0","9.9","16.4"])
    def test_simulation_against_theory(self):
        """200,000 samples: standard errors of the averages are below 1% of the values."""
        for dist in self.KURT:
            for r in divisor('Q.analyze("%s",10,7,200000).rows'%dist):self.assertAlmostEqual(r["simBias"],r["bias"],delta=.01);self.assertAlmostEqual(r["simMse"],r["mse"],delta=.04*r["mse"])
    def test_generators(self):
        for dist,k in self.KURT.items():
            m,v,q=divisor('(()=>{const x=Q.sampler("%s",5),N=400000;let a=0,b=0,c=0;const y=Array.from({length:N},x);for(const u of y)a+=u/N;for(const u of y){b+=(u-a)**2/N;c+=(u-a)**4/N;}return [a,b,c/b/b-3];})()'%dist)
            self.assertAlmostEqual(v,1,delta=.02);self.assertAlmostEqual(q,k,delta=.05+.08*abs(k));self.assertAlmostEqual(m,1 if dist=="exponential" else 0,delta=.01)
    def test_limits(self):
        for a in ('"other",10,1','"normal",1,1','"normal",101,1','"normal",10.5,1','"normal",10,0','"normal",10,1e6','"toString",10,1'):self.assertIsNone(divisor("Q.analyze(%s)"%a),a)

class ErrorLab(unittest.TestCase):
    def test_theory_and_simulation(self):
        for b,s,n in ((1,2,4),(-3,5,25),(0,2,1),(2,0,9)):
            r=error("Q.analyze(%r,%r,%d,3,20000)"%(b,s,n));t=r["theory"];self.assertAlmostEqual(t["rmse"],math.sqrt(b*b+s*s/n),places=12)
            self.assertAlmostEqual(r["mean"],b,delta=.03);self.assertAlmostEqual(r["sd"],s/math.sqrt(n),delta=.03);self.assertAlmostEqual(r["rmse"],t["rmse"],delta=.04)
        self.assertEqual(["%.2f"%error("Q.theory(1,2,%d).%s"%(n,k)) for n,k in ((4,"rmse"),(400,"rmse"),(1000,"sd"),(1000,"rmse"))],["1.41","1.00","0.06","1.00"])
    def test_limits(self):
        for a in ("6,1,4,1","1,-1,4,1","1,6,4,1","1,1,0,1","1,1,1001,1","1,1,2.5,1","1,1,4,0","NaN,1,4,1"):self.assertIsNone(error("Q.analyze(%s)"%a),a)
        self.assertEqual(len(error("Q.analyze(1,2,4,126).errors")),40)

class Pages(unittest.TestCase):
    def test_finished_pages(self):
        for rel in FINISHED:
            t=page(rel)
            for bad in ("Under Construction","UNDER CONSTRUCTION","🚧","Version 0"):self.assertNotIn(bad,t,rel)
        for file,root,rels in (("variance-divisor-lab.js","esa-divisor-lab",[EP+"unbiasedness-and-bias-correction/"]),("error-types-lab.js","esa-error-lab",[FOUND["fnd-random-vs-systematic-error"],"/ar"+FOUND["fnd-random-vs-systematic-error"]])):
            src=(ROOT/"js"/file).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src)
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
            for rel in rels:
                t=page(rel);self.assertEqual((t.count("/js/"+file),t.count("{% include lab-noscript.html %}")),(1,1))
                for i in set(re.findall(r'"(esa-(?:divisor|error)-[a-z]+)"',src))-{"esa-error-"}|{root}:self.assertEqual(t.count('id="%s"'%i),1,i)
                if "error" in file:
                    for k in ("bias","sigma","n","seed"):self.assertEqual(t.count('id="esa-error-%s"'%k),1)
    def test_repeated_sampling_example(self):
        want=[["%d, %d"%s,"%g"%statistics.mean(s),"%g"%statistics.variance(s)] for s in itertools.combinations((2,4,6,8),2)]
        self.assertEqual(rows(page(FN+"statistics/"),"All six samples of size two with their means and variances"),want)
        m=[float(r[1]) for r in want];self.assertEqual(sum(m)/6,5);self.assertEqual("%.2f"%statistics.pstdev(m),"1.29");self.assertAlmostEqual(statistics.pvariance(m),10/6)
        self.assertEqual((6600/12000,212/400),(.55,.53))
    def test_table_corrections(self):
        scores=[52,58,61,64,67,70,72,75,78,79,83,85,88,94];counts=[sum(a<=s<a+10 for s in scores) for a in range(50,100,10)];self.assertEqual(counts,[2,3,5,3,1]);self.assertEqual(len(scores),14)
        t=page(TS+"grouped-frequency-tables/");self.assertEqual(t.count(str(scores)),1);self.assertIn(", ".join(map(str,scores))+")",t);self.assertIn("the counts 2, 3, 5, 3 and 1",text(t))
        nav=t[t.index('class="lesson-nav"'):];self.assertIn('href="%scumulative-frequency/"'%TS,nav)
        c=list(itertools.accumulate((2,5,4,3)));self.assertLess(c[1]/14,.75);self.assertGreaterEqual(c[2]/14,.75);self.assertIn("80 is the 75th percentile",text(page(TS+"cumulative-frequency/")))
        self.assertNotIn("value below which 75%",page(TS+"cumulative-frequency/"));self.assertAlmostEqual((50-40)/40,.25)
        self.assertNotIn("Row percentages are common",page(TS+"choosing-the-right-percentage/"))
        for a in ("","/ar"):
            for s in SLUGS:
                for img in re.findall(r"<img[^>]*>",page(a+TS+s+"/")):self.assertRegex(img,r'alt="[^"]{8,}"',(a,s))

class Arabic(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8");unit=[u for i,u in PAIRS.items() if i[0]=="t"]
        o=[home.index('<p><a href="/ar%s">'%u) for u in ["/descriptive/data-variables/valid-vs-invalid-operations/",*unit,"/descriptive/spread/"]];self.assertEqual(o,sorted(o))
        for u in FOUND.values():self.assertEqual(home.count('<p><a href="/ar%s">'%u),1)
    def test_structure_numbers_and_code(self):
        def body(rel):
            t=page(rel);t=t[t.index("content-narrow"):] if TS in rel else t[t.index("</section>",t.index('<section class="hero')):]
            return re.sub(r"<!--.*?-->|<script>.*?</script>","",t[:t.index('<div class="lesson-nav"')] if 'class="lesson-nav"' in t else t,flags=re.S)
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(re.sub(r"<h2>\d+\. ","<h2>",t))))
        code=lambda t:[html.unescape(c) for c in re.findall(r"<pre[^>]*>(.*?)</pre>",t,re.S)]
        for u in [*(TS+s+"/" for s in SLUGS),*FOUND.values()]:
            en,ar=body(u),body("/ar"+u)
            for item in ("<h2>","<h3","<li>","<td","<tr","<th ","<th>","concept-box","example-box","<img","<table","<svg","<input","<button"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u);self.assertEqual(code(en),code(ar),u)
            for tag in ("span","p","div","strong","code"):self.assertEqual(len(re.findall("<%s[ >]"%tag,ar)),ar.count("</%s>"%tag),(u,tag))
    def test_hub(self):
        en,ar=page(TS),page("/ar"+TS);self.assertEqual(tuple(re.findall(r'<h3>\s*<a href="%s([a-z-]+)/"'%TS,en)),SLUGS)
        self.assertEqual(tuple(re.findall(r'<h3><a href="/ar%s([a-z-]+)/"'%TS,ar)),SLUGS)
        for item in ("<li>",'class="pill"','class="badge"'):self.assertEqual(en.count(item),ar.count(item),item)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in PAIRS.values():
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
