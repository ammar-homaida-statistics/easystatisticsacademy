"""Batch #129: likelihood, MLE and Statistical Models lessons, likelihood explorer (js/likelihood-explorer.js), long formulas
in regression lessons 2.2-2.6, Arabic Visualization unit with shared bilingual labs, words removed from Arabic formulas and
the Foundations lesson order. Reference values come from closed forms, enumeration and numerical integration."""
import html
import json
import math
import re
import statistics
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
MS="/mathematical-statistics/";LL=MS+"likelihood-and-log-likelihood/";ML=MS+"maximum-likelihood-estimation/";SM=MS+"statistical-models/"
PVL=LL+"probability-vs-likelihood/";LOG=LL+"likelihood-and-log-likelihood/";DEF=ML+"definition-of-mle/";OPT=ML+"finding-mle-by-optimization/";EX=ML+"mle-examples-bernoulli-poisson-normal/"
MODEL=SM+"what-is-a-statistical-model/";IDENT=SM+"parameter-space-and-identifiability/";IID=SM+"iid-and-modeling-assumptions/";PARAM=SM+"examples-of-parametric-models/";WHY=SM+"likelihood-preview-why-models-matter/"
FINISHED=[PVL,LOG,DEF,OPT,EX,MODEL,IDENT,IID,PARAM,WHY]
CR="/courses/regression/module-2/"
WRAPPED={"matrix-formulation":14,"least-squares-matrix-form":23,"ols-estimator-properties":17,"interpreting-coefficients-multiple":16,"inference-coefficients":12}
VIS="/descriptive/visualization/"
UNIT=["why-visualization-matters","matching-graph-to-variable-type","bar-charts","pie-charts","histograms","density-curves","boxplots","scatterplots","time-series-line-charts","misleading-graphs","choosing-the-right-graph"]
PAIRS={"visualization-hub":VIS,**{"vis-"+s:VIS+s+"/" for s in UNIT}}
CHAIN=["binary-data","measurement-scales","what-you-can-and-cannot-do-with-each-scale","populations","samples","sampling-variability","parameters","statistics","parameters-vs-statistics","data-collection-vs-data-analysis",
       "surveys","observational-studies","experiments","ethical-considerations-in-data-collection","bias","random-error-vs-systematic-error","missing-data","outliers-conceptual-introduction"]
CHAIN2=["why-probability-is-needed","common-statistical-misconceptions","why-statistical-literacy-matters","how-all-of-this-fits-together","what-comes-next-descriptive-statistics"]

def lab(expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.esaLik;console.log(JSON.stringify(%s,(k,v)=>v===-Infinity?"-inf":v));'''%expression
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js/likelihood-explorer.js")],text=True,capture_output=True,check=True).stdout)
def page(rel):
    d=ROOT/rel.strip("/");return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>"," ",t,flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]
def f(v,d=2):return ("%.*f"%(d,v)).replace("-","−")
def binom(n,s,p):return math.comb(n,s)*p**s*(1-p)**(n-s)
def cdf(z):return .5*math.erfc(-z/math.sqrt(2))

class Likelihood(unittest.TestCase):
    def test_probability_and_likelihood(self):
        t=page(PVL);top=binom(10,7,.7)
        self.assertEqual(rows(t,"Likelihood of four values of p for seven heads in ten tosses"),[["%g"%p,f(binom(10,7,p),3),f(binom(10,7,p)/top,3)] for p in (.3,.5,.7,.9)])
        self.assertAlmostEqual(sum(binom(10,s,.7) for s in range(11)),1);m=100000
        self.assertAlmostEqual(sum(binom(10,7,(i+.5)/m) for i in range(m))/m,1/11,places=9)  # midpoint rule
        self.assertEqual((math.comb(10,7),f(top/binom(10,7,.5)),f(1/11,3)),(120,"2.28","0.091"))
    def test_log_likelihood(self):
        l=lambda p:7*math.log(p)+3*math.log(1-p);t=page(LOG)
        self.assertEqual(rows(t,"Log-likelihood of three values of p for seven successes in ten trials"),[["%g"%p,f(l(p),3),f(l(p)-l(.7),3)] for p in (.5,.7,.9)])
        self.assertEqual(.5**2000,0.0);self.assertEqual((f(2000*math.log(.5),1),round(2000*math.log10(.5)),f(math.exp(.823))),("−1386.3",-602,"2.28"))
    def test_definition(self):
        """Grid search for each model on 1, 2, 9; for the uniform model the likelihood falls beyond the maximum."""
        x=(1,2,9);g=[i/100 for i in range(1101)]
        self.assertEqual(max(g,key=lambda m:-sum((a-m)**2 for a in x)),4);self.assertEqual(max(g,key=lambda m:-sum(abs(a-m) for a in x)),2)
        self.assertEqual(max(g[1:],key=lambda e:e**-3 if e>=9 else 0),9);self.assertGreater(binom(10,7,.5),binom(10,7,.3))
        self.assertEqual([r[2].rsplit("= ",1)[1] for r in rows(page(DEF),"Maximum likelihood estimates of the same three observations under three models")],["4","2","9"])
    def test_optimization(self):
        t=page(OPT);lam=2.;got=[]
        for k in range(4):
            e=math.exp(lam);s=5*(2/lam-1-1/(e-1));got.append([str(k),f(lam,4),f(s,4)]);lam-=s/(5*(-2/lam**2+e/(e-1)**2))
        self.assertEqual(rows(t,"Newton iterations for a zero-truncated Poisson sample with mean two"),got);self.assertAlmostEqual(lam/(1-math.exp(-lam)),2,places=9)
        self.assertNotIn("Log-likelihood concavity guarantees uniqueness",t);self.assertIn("necessary for an interior maximum, but not sufficient",t)
    def test_examples(self):
        t=text(page(EX));x=(4,6,8,10,12)
        self.assertEqual((statistics.mean((2,0,3,1,4)),statistics.pvariance(x),statistics.variance(x),f(1/statistics.mean((1,2,3,6)),3),f(100*math.exp(-1),1)),(2,8,10,"0.333","36.8"));self.assertIn("36.8%",t)
        # E[1/mean] = n lambda / (n - 1): the sum is Gamma(n, 1), integrated numerically for n = 5.
        h=.001;self.assertAlmostEqual(sum(5/u*u**4*math.exp(-u)/24*h for u in ((i+.5)*h for i in range(60000))),5/4,places=6)

class Models(unittest.TestCase):
    def test_misspecification(self):
        self.assertEqual(rows(page(MODEL),"Probabilities under the true exponential distribution and a fitted normal model"),[["negative time","0%","%.1f%%"%(100*cdf(-1))],["longer than 3","%.2f%%"%(100*math.exp(-3)),"%.2f%%"%(100*cdf(-2))]])
    def test_identifiability(self):
        num=lambda s:float(s.replace("−","-"))
        for a,b,s,l in rows(page(IDENT),"Log-likelihood of four parameter pairs for one observation equal to three"):self.assertEqual((num(a)+num(b),-(3-num(s))**2/2),(num(s),num(l)))
        self.assertNotIn("estimation is meaningless",page(IDENT))
    def test_design_effect(self):
        d=1+19*.05;self.assertAlmostEqual(d,1.95);self.assertEqual((f(math.sqrt(d)),round(1000/d)),("1.40",513))
        # variance of the mean of one cluster of 20, summed over the covariance matrix, relative to independence
        self.assertAlmostEqual(sum(1 if i==j else .05 for i in range(20) for j in range(20))/20,d)
    def test_parametric(self):
        self.assertEqual((f(math.exp(-2),3),f(math.exp(-2.5),3)),("0.135","0.082"));self.assertNotIn("explicitly computable",page(PARAM))
    def test_two_models(self):
        x=(0,0,1,2,7);po=lambda m:sum(-m+a*math.log(m)-math.lgamma(a+1) for a in x);ge=lambda p:sum(math.log(p)+a*math.log(1-p) for a in x)
        self.assertEqual(rows(page(WHY),"Fitted Poisson and geometric models for five counts"),[["Poisson","2",f(po(2))],["Geometric","6",f(ge(1/3))]])
        g=[i/1000 for i in range(1,1000)];self.assertAlmostEqual(max(g,key=ge),1/3,delta=.001);self.assertEqual(max((10*v for v in g),key=po),2);self.assertEqual(statistics.pvariance(x),6.8)
        self.assertNotIn("No principled estimator",page(WHY))
    def test_finished(self):
        for rel in FINISHED:
            t=page(rel)
            for bad in ("Under Construction","UNDER CONSTRUCTION","🚧","Version 0"):self.assertNotIn(bad,t,rel)
            for tag in ("div","section","p","ul","table"):self.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(rel,tag))
            n=[int(x) for x in re.findall(r"<h2>(\d+)\) ",t)];self.assertEqual(n,list(range(1,len(n)+1)),rel);self.assertIn("try {",t,rel)

class Explorer(unittest.TestCase):
    def test_values(self):
        for n,x,p in ((10,7,.5),(10,7,.7),(1,0,.3),(37,11,.02),(200,140,.65)):
            r=lab("Q.analyze(%d,%d,%r)"%(n,x,p));self.assertAlmostEqual(r["prob"],binom(n,x,p),places=12);self.assertAlmostEqual(r["relative"],binom(n,x,p)/binom(n,x,x/n),places=10)
            self.assertAlmostEqual(sum(r["probs"]),1,places=10);self.assertAlmostEqual(r["area"],1/(n+1))
            h=1e-6;num=(math.log(binom(n,x,p+h))-math.log(binom(n,x,p-h)))/(2*h);self.assertAlmostEqual(r["score"],num,delta=1e-3*max(1,abs(num)))
        r=lab("Q.analyze(10,7,.5)");self.assertEqual([f(r[k],4) for k in ("prob","relative","loglik","score")],["0.1172","0.4392","−6.9315","8.0000"])
        self.assertEqual(f(lab("Q.relative(100,70,.5)"),4),"0.0003")
    def test_boundaries(self):
        self.assertEqual(lab("[Q.score(10,0,0),Q.score(10,10,1),Q.score(10,3,0),Q.score(10,3,1)]"),[-10,10,None,None])
        self.assertEqual(lab("[Q.loglik(10,3,0),Q.loglik(10,0,0),Q.relative(10,0,0),Q.pmf(10,0,0),Q.pmf(10,3,1)]"),["-inf",0,1,1,0])
        for a in ("0,0,.5","201,1,.5","10,11,.5","10,-1,.5","10,2.5,.5","2.5,1,.5","10,3,1.1","10,3,NaN"):self.assertIsNone(lab("Q.analyze(%s)"%a),a)
    def test_page(self):
        t=page(PVL);src=(ROOT/"js/likelihood-explorer.js").read_text(encoding="utf-8")
        self.assertEqual((t.count("/js/likelihood-explorer.js"),t.count("{% include lab-noscript.html %}")),(1,1));self.assertIn('root.dataset.locale==="ar"',src)
        for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
        for i in set(re.findall(r'"(esa-lik-[a-z]+)"',src)):self.assertEqual(t.count('id="%s"'%i),1,i)

class Regression(unittest.TestCase):
    def test_long_formulas(self):
        for s,n in WRAPPED.items():
            t=page(CR+s+"/");w=re.findall(r'<span class="esa-long-math">(?:<span class="math inline">)?\\\((?:(?!\\\)).)*\\\)(?:</span>)?[.,;:)]*</span>',t,re.S)
            self.assertEqual((len(w),t.count('class="esa-long-math"')),(n,n),s);self.assertIn("mjx-assistive-mml{width:1px!important",t);self.assertIn(".esa-long-math{display:block;max-width:100%;overflow-x:auto",t);self.assertNotIn("doi.org/10.",t)

class ArabicFormulas(unittest.TestCase):
    def test_no_arabic_words_inside_formulas(self):
        """MathJax draws Arabic letters unjoined, so words stay outside the formulas on every Arabic page."""
        for p in (ROOT/"ar").rglob("*.md"):self.assertIsNone(re.search(r"\\(?:text|mathrm|operatorname)\{[^}]*[\u0600-\u06FF]",p.read_text(encoding="utf-8")),p)

class Foundations(unittest.TestCase):
    def test_lesson_order(self):
        for chain in (CHAIN,CHAIN2):
            for a,b in zip(chain,chain[1:]):
                nxt=re.findall(r'href="/foundations/([a-z-]+)/">\s*Next: ',page("/foundations/"+a));self.assertEqual(nxt,[b],a)
                self.assertIn(a,re.findall(r'href="/foundations/([a-z-]+)/">[^<]*Previous: ',page("/foundations/"+b)),b)
        self.assertIn('href="/ar/foundations/parameters/"',page("/ar/foundations/sampling-variability/"));self.assertIn('href="/ar/foundations/random-error-vs-systematic-error/"',page("/ar/foundations/missing-data/"))

class ArabicVisualization(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en));self.assertEqual(home.count('<p><a href="/ar%s">'%en),1)
        o=[home.index('<p><a href="/ar%s">'%u) for u in PAIRS.values()];self.assertEqual(o,sorted(o))
    def test_structure_and_numbers(self):
        def body(rel):
            t=page(rel);t=t[t.index('<div class="content-narrow"'):t.index('<div class="lesson-nav">')]+"</div>";return re.sub(r"<!--.*?-->|<script.*?</script>|<style>.*?</style>|<pre.*?</pre>|\\\[.*?\\\]","",t,flags=re.S)
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(t).replace("3D","")))  # "3D" is a word in Arabic
        for s in UNIT:
            en,ar=body(VIS+s),body("/ar"+VIS+s)
            for item in ("<h2","<h3","<li>","<td>","<tr>","<th","concept-box","example-box","summary-box","<table","<img","<svg","<input","<output","<button","<option"):self.assertEqual(en.count(item),ar.count(item),(s,item))
            self.assertEqual(num(en),num(ar),s)
            self.assertEqual(re.findall(r"<pre[^>]*><code>(.*?)</code></pre>",page(VIS+s),re.S),re.findall(r'<pre dir="ltr" style="text-align:left"><code>(.*?)</code></pre>',page("/ar"+VIS+s),re.S),s)
            for tag in ("span","p","div","strong","ul","table"):self.assertEqual(len(re.findall("<%s[ >]"%tag,ar)),ar.count("</%s>"%tag),(s,tag))
    def test_hub_and_chain(self):
        g=lambda t,p:re.findall(r'<h3>\s*<a href="%s([a-z-]+)/"'%re.escape(p),t);self.assertEqual(g(page(VIS),VIS),UNIT);self.assertEqual(g(page("/ar"+VIS),"/ar"+VIS),UNIT)
        for a,b in zip(UNIT,UNIT[1:]):
            self.assertIn('<a class="btn" href="/ar%s%s/">التالي: '%(VIS,b),page("/ar"+VIS+a));self.assertIn('<a class="btn btn-outline" href="/ar%s%s/">→ السابق: '%(VIS,a),page("/ar"+VIS+b))
    def test_shared_labs(self):
        for slug,js,rid in (("histograms","histogram-bin-lab","esa-histogram-lab"),("boxplots","boxplot-quartile-lab","esa-boxplot-lab"),("scatterplots","scatterplot-correlation-explorer","esa-scatter-correlation-lab"),
                            ("misleading-graphs","misleading-graphs-explorer","esa-truncated-axis-lab"),("density-curves","density-bandwidth-lab","esa-kde-lab")):
            en,ar=page(VIS+slug),page("/ar"+VIS+slug);src=(ROOT/"js"/(js+".js")).read_text(encoding="utf-8")
            for t in (en,ar):self.assertEqual((t.count("/js/%s.js"%js),t.count("{% include lab-noscript.html %}")),(1,1),slug)
            self.assertIn('root.dataset.locale==="ar"',src);self.assertRegex(ar,r'id="%s"[^>]*data-locale="ar"'%rid);self.assertNotIn("innerHTML",src)
            ids=lambda t:sorted(re.findall(r' id="(esa-[a-z0-9-]+)"',t));self.assertEqual(ids(en),ids(ar),slug)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in PAIRS.values():
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
