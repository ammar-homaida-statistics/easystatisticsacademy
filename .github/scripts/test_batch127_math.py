"""Batch #127: score, information and delta-method corrections, five finished Alternative Estimation lessons, shrinkage
explorer (js/shrinkage-target-lab.js), variance interval and ANOVA assumptions, and the Arabic Sampling Distributions unit.
Reference values come from closed forms, SciPy 1.18 and independent NumPy simulations, frozen here."""
import html
import json
import math
import re
import statistics
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
MS="/mathematical-statistics/";LL=MS+"likelihood-and-log-likelihood/";FI=MS+"fisher-information-and-efficiency/";AE=MS+"alternative-estimation-methods/";DM=MS+"asymptotic-theory/delta-method/"
SD="/probability/sampling-distributions/"
PAIRS={"sampling-distributions-hub":SD,"sd-what-is-sampling-distribution":SD+"what-is-a-sampling-distribution/","sd-standard-error-and-estimators":SD+"standard-error-and-estimators/",
       "sd-z-statistic-and-ci":SD+"z-statistic-and-ci/","sd-t-distribution":SD+"t-distribution-and-t-test/","sd-chi-square-and-variance":SD+"chi-square-and-variance/",
       "sd-f-distribution":SD+"f-distribution-and-anova-preview/"}
LESSONS=[u for u in PAIRS.values() if u!=SD]
FINISHED=[LL+"score-function/",LL+"observed-vs-expected-information/",FI+"fisher-information-definition/",FI+"information-additivity-and-iid/",FI+"efficiency-and-achieving-the-bound/",DM,
          *(AE+s+"/" for s in ("method-of-moments","estimating-equations-preview","bayesian-point-estimation-preview","shrinkage-intuition-preview","robustness-preview"))]

def lab(expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.esaShrink;console.log(JSON.stringify(%s));'''%expression
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js/shrinkage-target-lab.js")],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>"," ",t,flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]
def cdf(z):return .5*math.erfc(-z/math.sqrt(2))
def f2(v,d=2):return ("%.*f"%(d,v)).replace("-","−")

class Information(unittest.TestCase):
    def test_score(self):
        t=page(LL+"score-function/");U=lambda p:7/p-3/(1-p)
        self.assertEqual([r[1] for r in rows(t,"Bernoulli score for seven successes in ten trials")],[f2(U(p),1).replace("−0.0","0.0") for p in (.5,.7,.9)])
        self.assertNotIn("Its zero defines",t);self.assertIn("necessary, not sufficient",t)
        for p in (.2,.6):  # exact mean and variance of the score over the binomial distribution
            w=[math.comb(10,s)*p**s*(1-p)**(10-s) for s in range(11)];u=[s/p-(10-s)/(1-p) for s in range(11)]
            self.assertAlmostEqual(sum(a*b for a,b in zip(w,u)),0,places=12);self.assertAlmostEqual(sum(a*b*b for a,b in zip(w,u)),10/(p*(1-p)),places=9)
    def test_observed_information(self):
        t=page(LL+"observed-vs-expected-information/")
        self.assertEqual(rows(t,"Observed curvature and expected information for seven successes in ten trials"),[["%g"%p,f2(7/p**2+3/(1-p)**2),f2(10/(p*(1-p)))] for p in (.6,.7,.8)])
        self.assertEqual(f2(1/math.sqrt(10/.21),3),"0.145");self.assertIn(r"J(\hat{\theta})",t)
    def test_fisher_information(self):
        t=page(FI+"fisher-information-definition/")
        self.assertEqual(rows(t,"Fisher information and its inverse square root for twenty Bernoulli observations"),[["%g"%p,f2(20/(p*(1-p)),1),f2(math.sqrt(p*(1-p)/20),3)] for p in (.5,.3,.1)])
        self.assertIn("must not depend on θ",t)
    def test_dependence(self):
        """I = 1'V^-1 1 for an equicorrelated normal sample, by solving V x = 1 with the common row sum."""
        got=rows(page(FI+"information-additivity-and-iid/"),"Information about the mean with and without correlation, in units of one over sigma squared")
        self.assertEqual(got,[[f"{n:,}",f"{n:,}",f2(n/(1+(n-1)*.1))] for n in (10,100,1000)])
    def test_efficiency_of_s2(self):
        self.assertEqual([(n-1)/n for n in (10,100)],[.9,.99]);self.assertIn("Lehmann–Scheffé",page(FI+"efficiency-and-achieving-the-bound/"))
    def test_delta(self):
        t=page(DM);p=text(t);self.assertEqual((f2(math.sqrt(.7/30),3),f2(100*.9**20,1)),("0.153","12.2"));self.assertIn("12.2%",p)
        self.assertNotIn(r"Var(\log(\hat{p}))",t);self.assertIn(r"g'(\theta)\neq 0",t)
        # Second order: g(x)=x^2 at 0 has variance 2v^2; the limit sigma^2 chi^2_1 has variance 2 sigma^4 on the scale n.
        self.assertAlmostEqual(2*(1/20)**2,.005)

class Estimation(unittest.TestCase):
    def test_moments(self):
        t=page(AE+"method-of-moments/");x=(2,4,6,8,10);m,v=statistics.mean(x),statistics.pvariance(x);self.assertEqual((m,v,f2(v/m,3),m*m/v),(6,8,"1.333",4.5))
        self.assertEqual(rows(t,"Variances of two unbiased estimators of the uniform endpoint"),[[str(n),f2(1/(3*n),5),f2(1/(n*(n+2)),5)] for n in (10,50)]);self.assertLess(2*statistics.mean((1,2,9)),9)
    def test_estimating_equations(self):
        x=(1,2,3,4,20);t=page(AE+"estimating-equations-preview/")
        self.assertEqual([r[1] for r in rows(t,"Mean, median and Huber estimates of the same five observations")],["%.1f"%statistics.mean(x),"%.1f"%statistics.median(x),"3.5"])
        self.assertEqual(sum(max(-4,min(4,a-3.5)) for a in x),0)
        c=(0,1,2,5,12);self.assertEqual((statistics.mean(c),statistics.pvariance(c)),(4,18.8));self.assertEqual((f2(math.sqrt(.8),3),f2(math.sqrt(18.8/5),3)),("0.894","1.939"))
        for s in ("0.894","1.939"):self.assertIn(s,t)
    def test_bayes(self):
        t=page(AE+"bayesian-point-estimation-preview/")
        F=lambda x:sum(math.comb(13,j)*x**j*(1-x)**(13-j) for j in range(9,14))  # Beta(9,5) distribution function
        self.assertAlmostEqual(F(.6498366),.5,places=6);self.assertAlmostEqual(F(.3857382),.025,places=6);self.assertAlmostEqual(F(.8614207),.975,places=6)
        self.assertEqual([r[2] for r in rows(t,"Point estimates of a proportion from the same data")],["0.700",f2(9/14,3),"0.650",f2(8/12,3)]);self.assertEqual(f2(702/1004,3),"0.699")
        want=[]
        for p in (.5,.3,.1):
            w=[math.comb(10,s)*p**s*(1-p)**(10-s) for s in range(11)];m=sum(a*((s+2)/14-p)**2 for s,a in enumerate(w))
            self.assertAlmostEqual(m,(10*p*(1-p)+(2-4*p)**2)/196,places=14);want.append([f2(p*(1-p)/10+1e-12,4),f2(m,4)])
        self.assertEqual([r[1:] for r in rows(t,"Mean squared error of the sample proportion and the posterior mean for n = 10")],want)
        for bad in ("most probable parameter value","treats parameters as random variables"):self.assertNotIn(bad,t)
    def test_james_stein(self):
        """Risk p - (p-2)^2 E[1/chi^2_p(nc)], a Poisson mixture of 1/(p + 2k - 2)."""
        def risk(p,nc):return p-(p-2)**2*sum(math.exp(-nc/2+k*math.log(nc/2)-math.lgamma(k+1) if nc else (0 if k==0 else -math.inf))/(p+2*k-2) for k in range(300))
        t=page(AE+"shrinkage-intuition-preview/")
        self.assertEqual(rows(t,"Total mean squared error of the James–Stein estimator for ten means"),[[str(v),f2(risk(10,v))] for v in (0,10,40)]);self.assertIn("361–379",t)
        self.assertAlmostEqual(9*.587+2.676,risk(10,25),delta=.03)  # simulated components, 800,000 runs, against the exact total
    def test_robustness(self):
        t=page(AE+"robustness-preview/");self.assertEqual((statistics.mean((10,11,12,13,140)),statistics.median((10,11,12,13,140))),(37.2,12))
        want=[]
        for sd in (1,3,5):f0=(.9+.1/sd)/math.sqrt(2*math.pi);want.append([f2(.9+.1*sd*sd),f2(1/(4*f0*f0))])
        self.assertEqual([r[1:] for r in rows(t,"Large-sample variance of mean and median when ten percent of the data have a larger spread")],want);self.assertIn("35(1), 73–101",t)
        self.assertEqual(round(100*(math.pi/2-1)),57)

class ShrinkageLab(unittest.TestCase):
    def test_theory(self):
        for th,t0,s,n,w in ((1,0,2,10,.8),(3,0,2,10,.8),(-2,1,5,7,.35),(0,0,2,10,.4),(4,-4,.1,1000,0)):
            r=lab("Q.theory(%r,%r,%r,%r,%r)"%(th,t0,s,n,w));v=s*s/n;d=th-t0;m=lambda x:x*x*v+(1-x)**2*d*d
            self.assertAlmostEqual(r["mse"],m(w),places=12);self.assertAlmostEqual(r["bias"],w*th+(1-w)*t0-th,places=12);self.assertAlmostEqual(r["bestMse"],m(r["best"]),places=12)
            self.assertLessEqual(m(r["best"]),min(m(max(0,r["best"]-.01)),m(min(1,r["best"]+.01))))
            if d*d>v:self.assertAlmostEqual(m(r["limit"]),v,places=10)
        r=lab("Q.theory(1,0,2,10,.8)");self.assertEqual([f2(r[k],3) for k in ("v","mse","best","bestMse","limit")],["0.400","0.296","0.714","0.286","0.429"])
        self.assertEqual([f2(lab("Q.theory(%s,.8).mse"%a),3) for a in ("3,0,2,10","1,0,2,100")],["0.616","0.066"])
    def test_simulation(self):
        r=lab("Q.analyze(1,0,2,10,.8,9,200000)");self.assertAlmostEqual(r["shrunk"]["bias"],-.2,delta=.006);self.assertAlmostEqual(r["shrunk"]["mse"],.296,delta=.006);self.assertAlmostEqual(r["mean"]["mse"],.4,delta=.007)
    def test_limits(self):
        for a in ("11,0,2,10,.5,1","0,-11,2,10,.5,1","0,0,0,10,.5,1","0,0,2,0,.5,1","0,0,2,2.5,.5,1","0,0,2,10,1.1,1","0,0,2,10,.5,0","0,0,2,10,.5,1.5","NaN,0,2,10,.5,1"):self.assertIsNone(lab("Q.analyze(%s)"%a),a)
    def test_page(self):
        t=page(AE+"shrinkage-intuition-preview/");src=(ROOT/"js/shrinkage-target-lab.js").read_text(encoding="utf-8")
        self.assertEqual((t.count("/js/shrinkage-target-lab.js"),t.count("{% include lab-noscript.html %}")),(1,1));self.assertIn('root.dataset.locale==="ar"',src)
        for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
        for i in set(re.findall(r'"(esa-shrink-[a-z]+)"',src)):self.assertEqual(t.count('id="%s"'%i),1,i)

class SamplingDistributions(unittest.TestCase):
    def test_variance_interval(self):
        """Chi-square(19) quantiles checked with the series for the regularized incomplete gamma function."""
        def P(a,x):
            s=t=1/a
            for k in range(1,400):t*=x/(a+k);s+=t
            return s*math.exp(-x+a*math.log(x)-math.lgamma(a))
        self.assertAlmostEqual(P(9.5,8.906516/2),.025,places=7);self.assertAlmostEqual(P(9.5,32.852327/2),.975,places=7)
        p=text(page(SD+"chi-square-and-variance/"));lo,hi=475/32.852327,475/8.906516
        for s in (f2(lo),f2(hi),f2(math.sqrt(lo)),f2(math.sqrt(hi)),"40(3–4), 318–335"):self.assertIn(s,p)
        got=rows(page(SD+"chi-square-and-variance/"),"Actual coverage of the 95% chi-square interval for the variance")
        self.assertEqual([r[3] for r in got],["%.1f%%"%(100*(2*cdf(1.959964/math.sqrt(1+k/2))-1)) for k in (0,-1.2,3,6)])
        self.assertEqual([r[1:3] for r in got],[["95.0%","95.0%"],["99.6%","99.8%"],["81.8%","79.3%"],["73.1%","69.1%"]])
    def test_anova_example(self):
        """With 2 numerator degrees of freedom the F tail is (1 + 2F/27)^(-27/2)."""
        v=statistics.variance((75,82,78));F=10*v/64;tail=lambda f:(1+2*f/27)**-13.5
        self.assertEqual((f2(v,3),f2(10*v),f2(F),f2(tail(F),3)),("12.333","123.33","1.93","0.165"));self.assertAlmostEqual(tail(3.35413),.05,places=6)
        p=text(page(SD+"f-distribution-and-anova-preview/"))
        for s in ("12.333","123.33","1.93","0.165","3.35","same variance","as high as 30%"):self.assertIn(s,p)
        self.assertNotIn("Groups appear similar",p)

class Pages(unittest.TestCase):
    def test_finished(self):
        for rel in FINISHED:
            t=page(rel)
            for bad in ("Under Construction","UNDER CONSTRUCTION","🚧","Version 0"):self.assertNotIn(bad,t,rel)
            for tag in ("div","section","p","ul"):self.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(rel,tag))
            n=[int(x) for x in re.findall(r"<h2>(\d+)\) ",t)];self.assertEqual(n,list(range(1,len(n)+1)),rel)

class Arabic(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
            self.assertEqual(home.count('<p><a href="/ar%s">'%en),1)
        o=[home.index('<p><a href="/ar%s">'%u) for u in PAIRS.values()];self.assertEqual(o,sorted(o))
    def test_structure_and_numbers(self):
        def body(rel):t=page(rel);return re.sub(r"<!--.*?-->|<script.*?</script>|<style>.*?</style>|\\\[.*?\\\]","",t[t.index('<div class="content-narrow"'):],flags=re.S)
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(t)))
        for u in LESSONS:
            en,ar=body(u),body("/ar"+u)
            for item in ("<h2","<li>","<td>","<tr>","<th","concept-box","example-box","<table","<input","<output","<button"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            extra=["1"] if "t-distribution" in u else []  # the Arabic text states t with n - 1 degrees of freedom outside the formula
            self.assertEqual(sorted(num(en)+extra),num(ar),u);self.assertEqual(page(u).count(r"\["),page("/ar"+u).count(r"\["),u)
            for tag in ("span","p","div","strong"):self.assertEqual(len(re.findall("<%s[ >]"%tag,ar)),ar.count("</%s>"%tag),(u,tag))
    def test_formulas_hold_no_words(self):
        """MathJax draws Arabic letters unjoined, so words stay outside the formulas."""
        for u in LESSONS:self.assertNotIn(r"\text{",page("/ar"+u),u)
    def test_hub(self):
        en,ar=page(SD),page("/ar"+SD);f=lambda t,p:re.findall(r'<h3>\s*<a href="%s([a-z-]+)/"'%re.escape(p),t);self.assertEqual(f(en,SD),f(ar,"/ar"+SD));self.assertEqual(len(f(ar,"/ar"+SD)),6)
        for item in ("<li>",'class="pill"','class="badge"',"<td>"):self.assertEqual(en.count(item),ar.count(item),item)
    def test_shared_lab_is_bilingual(self):
        src=(ROOT/"js/student-t-normal-explorer.js").read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src);self.assertIn('data-locale="ar"',page("/ar"+SD+"t-distribution-and-t-test/"))
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in PAIRS.values():
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
