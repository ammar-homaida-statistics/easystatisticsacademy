"""Batch #110: restored Modeling formula slots and their worked numbers; the new model-fit
penalty explorer checked against frozen NumPy 2.5.3 least-squares references and an independent
pure-Python normal-equations solve, plus a frozen 1000-seed Monte Carlo; the now-bilingual
effect-size explorer; two new Arabic Block 6 lessons, their pairs, hreflang branches, home links
and the Arabic chain."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/model-fit-penalty-lab.js"
ES_LAB="js/effect-size-sample-size-lab.js"
B6="/inference/interpretation-reporting/"
M="/modeling/"
NEW=("statistical-vs-practical-significance","interpreting-effect-sizes")

def js(expression,f=LAB):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
console.log(JSON.stringify(%s));'''%expression
    p=subprocess.run(["node","-e",runner,str(ROOT/f)],text=True,capture_output=True,check=True)
    return json.loads(p.stdout)

def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")

def pairs():
    out={};cur=None
    for line in (ROOT/"_data/translations.yml").read_text(encoding="utf-8").splitlines():
        m=re.match(r'^- id:\s*(\S+)\s*$',line)
        if m:cur=m.group(1);out[cur]={};continue
        m=re.match(r'^\s+(en|ar):\s*(\S+)\s*$',line)
        if m and cur:out[cur][m.group(1)]=m.group(2)
    return out

# Restored display formulas, page by page (exact TeX as written in the source).
FORMULAS={
 "foundations/what-is-a-model":(r"\text{House price} = \beta_0 + \beta_1 \times \text{House size} + \varepsilon",),
 "foundations/parameters":(r"Y = \beta_0 + \beta_1 X + \varepsilon",),
 "simple-linear-regression/least-squares":(r"e_i = y_i - \hat{y}_i, \qquad \hat{y}_i = b_0 + b_1 x_i",),
 "diagnostics/residuals":(r"e = y - \hat{y}",),
 "assumptions/linearity":(r"Y = \beta_0 + \beta_1 X + \varepsilon",),
 "assumptions/homoscedasticity":(r"e_i = y_i - \hat{y}_i",),
 "model-fit-comparison/r-squared":(r"R^2 = 1 - \frac{\text{SS}_{\text{res}}}{\text{SS}_{\text{tot}}} = 1 - \frac{\sum_{i}(y_i - \hat{y}_i)^2}{\sum_{i}(y_i - \bar{y})^2}",),
 "model-fit-comparison/adjusted-r-squared":(r"R^2_{\text{adj}} = 1 - (1 - R^2)\,\frac{n - 1}{n - p - 1}",),
 "model-fit-comparison/aic-bic":(r"\text{AIC} = 2k - 2\ln(\hat{L})",r"\text{BIC} = k\ln(n) - 2\ln(\hat{L})"),
 "extensions/glm":(r"\eta = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \cdots + \beta_p x_p",r"g(\mu) = \eta"),
 "extensions/interpreting-logistic-coefficients":(r"\ln\!\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x_1 + \cdots + \beta_k x_k",r"\text{OR}_j = e^{\beta_j}"),
}
SLOT=re.compile(r'<p>\s*([^<]{0,200}?):\s*</p>\s*(?=<(?:p|h2|h3)\b)')

class RestoredModelingSlots(unittest.TestCase):
    def test_formulas_present_and_no_empty_slots(self):
        for slug,fs in FORMULAS.items():
            t=page(M+slug+"/")
            with self.subTest(slug=slug):
                for f in fs:self.assertIn("\\[\n    "+f+"\n    \\]",t)
                self.assertEqual(SLOT.findall(t),[])
                self.assertNotIn("\\\\[",t)

    def test_adjusted_r_squared_example(self):
        t=page(M+"model-fit-comparison/adjusted-r-squared/")
        self.assertAlmostEqual(1-(1-0.70)*(49-1)/(49-3-1),0.68,places=12)
        for s in ("n = 49 students, p = 3 predictors","1 − 0.30 × 48/45 = 0.68","(not counting the intercept)","strictly smaller","|t| &gt; 1"):
            self.assertIn(s,t)
        self.assertNotIn("somewhat lower than ordinary R-squared",t)

    def test_aic_bic_table_is_consistent(self):
        t=page(M+"model-fit-comparison/aic-bic/")
        c=math.log(330)-2
        for aic,bic,k in ((420,435,4),(405,428,6),(399,445,12)):
            self.assertEqual(round(aic+k*c),bic)
        self.assertGreater(math.log(8),2);self.assertLess(math.log(7),2)
        for s in ("n ≥ 8","k = 4, 6 and 12","maximized likelihood","error variance σ²","Hirotugu Akaike"):self.assertIn(s,t)

    def test_other_text_fixes(self):
        self.assertIn("Without an intercept, or on new data",page(M+"model-fit-comparison/r-squared/"))
        ls=page(M+"simple-linear-regression/least-squares/")
        self.assertIn("at least two different values",ls);self.assertNotIn("(SSR)",ls)
        self.assertLess(ls.index("This quantity is called the Residual Sum of Squares"),ls.index(r"\hat b_1=\frac"))
        self.assertIn("not the individual observations",page(M+"extensions/glm/"))
        self.assertEqual(round(math.exp(0.69),1),2.0)  # page: "e^0.69 ≈ 2.0"
        self.assertIn("Var(ε<sub>i</sub> | X) = σ²",page(M+"assumptions/homoscedasticity/"))

# Frozen from numpy.linalg.lstsq (NumPy 2.5.3) on the explorer's own simulated data:
# rows are [p, RSS, R2, AIC, BIC] for n = 30, K = 10, seed = 110.
DEFAULT_REF=[[1,29.84516612396837,0.6589587379665434,90.98107717730251,95.18466932228898],
 [2,29.790186140001257,0.6595869952542006,92.9257609957522,98.53055052240082],
 [3,29.31511649407084,0.6650156248329042,94.44348967083765,101.44947657914842],
 [4,26.962789692168986,0.6918957064482469,93.9341232200077,102.34130750998064],
 [5,25.215960641654803,0.7118567541257678,93.92470512720081,103.7330867988359],
 [6,19.543006230237545,0.7766817084882853,88.2789150877436,99.48849414104085],
 [7,19.478698730608006,0.7774165514689133,90.18003541360635,102.79081184856574],
 [8,18.012509144988154,0.794170726821234,89.83238461325084,103.84435842987239],
 [9,15.607021539656092,0.8216582779147912,87.53201789303654,102.94518909132026],
 [10,15.074791372784873,0.8277400818172418,88.49110763940268,105.30547621934855],
 [11,14.657588737620623,0.8325074639999743,89.6491366598363,107.86470262144432]]

def solve(A,b):
    """Gauss-Jordan elimination with partial pivoting (independent of the explorer's Gram-Schmidt)."""
    n=len(A);M_=[row[:]+[v] for row,v in zip(A,b)]
    for c in range(n):
        piv=max(range(c,n),key=lambda r:abs(M_[r][c]));M_[c],M_[piv]=M_[piv],M_[c]
        for r in range(n):
            if r!=c:
                f=M_[r][c]/M_[c][c]
                for k in range(c,n+1):M_[r][k]-=f*M_[c][k]
    return [M_[i][n]/M_[i][i] for i in range(n)]

def rss_normal_equations(y,cols):
    X=[[1.0]+[c[i] for c in cols] for i in range(len(y))];q=len(X[0])
    XtX=[[sum(r[a]*r[b] for r in X) for b in range(q)] for a in range(q)]
    Xty=[sum(r[a]*v for r,v in zip(X,y)) for a in range(q)]
    beta=solve(XtX,Xty)
    return sum((v-sum(b*x for b,x in zip(beta,r)))**2 for r,v in zip(X,y))

class ModelFitPenaltyLab(unittest.TestCase):
    def test_default_path_matches_numpy(self):
        a=js("window.esaModelFitPenalty.analyze(30,10,110)")
        self.assertEqual(len(a["rows"]),11)
        for row,ref in zip(a["rows"],DEFAULT_REF):
            with self.subTest(p=ref[0]):
                self.assertEqual(row["p"],ref[0]);self.assertEqual(row["k"],ref[0]+2)
                for key,v in zip(("rss","r2","aic","bic"),ref[1:]):self.assertAlmostEqual(row[key],v,places=10)
                self.assertAlmostEqual(row["adj"],1-(1-ref[2])*29/(30-ref[0]-1),places=12)
        best=a["best"];ps=[a["rows"][best[k]]["p"] for k in ("adj","aic","bic")]
        self.assertEqual(ps,[9,9,1])
        self.assertEqual(round(a["rows"][0]["r2"],3),0.659);self.assertEqual(round(a["rows"][-1]["r2"],3),0.833)
        t=page(M+"model-fit-comparison/adjusted-r-squared/")
        for s in ("0.659 to 0.833","eight noise predictors (p = 9)","23% of the time by adjusted R², 57% by AIC and 86% by BIC"):self.assertIn(s,t)

    def test_independent_normal_equations(self):
        for n,K,seed in ((30,10,110),(10,6,1),(50,20,7),(200,5,31415)):
            d=js("window.esaModelFitPenalty.simulate(%d,%d,%d)"%(n,K,seed))
            a=js("window.esaModelFitPenalty.analyze(%d,%d,%d)"%(n,K,seed))
            ybar=sum(d["y"])/n;tss=sum((v-ybar)**2 for v in d["y"])
            for row in a["rows"]:
                p=row["p"];rss=rss_normal_equations(d["y"],d["cols"][:p])
                with self.subTest(n=n,K=K,p=p):
                    self.assertTrue(math.isclose(row["rss"],rss,rel_tol=1e-8),(row["rss"],rss))
                    lnL=-n/2*(math.log(2*math.pi)+math.log(rss/n)+1)
                    self.assertAlmostEqual(row["aic"],2*(p+2)-2*lnL,places=6)
                    self.assertAlmostEqual(row["bic"],(p+2)*math.log(n)-2*lnL,places=6)
                    self.assertAlmostEqual(row["r2"],1-rss/tss,places=9)

    def test_r2_monotone_and_adjusted_rule(self):
        out=js("""(()=>{const M=window.esaModelFitPenalty;let mono=true,agree=0,tot=0;
          for(let s=1;s<=200;s++){const a=M.analyze(30,10,s);
            for(let i=1;i<a.rows.length;i++){const o=a.rows[i-1],q=a.rows[i];if(q.r2<o.r2-1e-15)mono=false;
              const F=(o.rss-q.rss)/(q.rss/(30-q.p-1));tot++;if((q.adj>o.adj)===(F>1))agree++;}}
          return [mono,agree,tot];})()""")
        self.assertTrue(out[0]);self.assertEqual(out[1],out[2])

    def test_monte_carlo_selection_frequencies(self):
        # Seeds 1..1000, n = 30, K = 10: how often each criterion picks the true model (p = 1).
        got=js("""(()=>{const M=window.esaModelFitPenalty,c={adj:0,aic:0,bic:0};
          for(let s=1;s<=1000;s++){const a=M.analyze(30,10,s);for(const k in c)if(a.rows[a.best[k]].p===1)c[k]++;}return c;})()""")
        self.assertEqual(got,{"adj":228,"aic":569,"bic":863})

    def test_random_stream(self):
        m=js("""(()=>{const z=window.esaModelFitPenalty.normalStream(12345);let s1=0,s2=0,N=200000;
          for(let i=0;i<N;i++){const v=z();s1+=v;s2+=v*v;}return [s1/N,s2/N];})()""")
        self.assertLess(abs(m[0]),0.01);self.assertLess(abs(m[1]-1),0.015)
        a=js("[window.esaModelFitPenalty.simulate(12,2,9),window.esaModelFitPenalty.simulate(12,2,9)]")
        self.assertEqual(a[0],a[1])

    def test_invalid_inputs(self):
        bad=js("[[9,1,1],[501,1,1],[30,0,1],[30,21,1],[10,7,1],[30,2.5,1],[30,2,0],[30,2,1000000],[30,2,1.5]].map(a=>window.esaModelFitPenalty.analyze(...a))")
        self.assertEqual(bad,[None]*9)
        self.assertIsNotNone(js("window.esaModelFitPenalty.analyze(10,6,1)"))

    def test_page_wiring(self):
        t=page(M+"model-fit-comparison/adjusted-r-squared/")
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        self.assertEqual(t.count('<script src="/js/model-fit-penalty-lab.js" defer></script>'),1)
        for i in ("n","k","seed","run","new","reset","status","chart","table"):self.assertIn('id="esa-mfp-%s"'%i,t)
        self.assertLess(t.index("</h1>"),t.index("{% include lab-noscript.html %}"))
        lab=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',lab)
        for slug in ("r-squared","aic-bic"):
            self.assertIn('href="/modeling/model-fit-comparison/adjusted-r-squared/#esa-mfp-lab"',page(M+"model-fit-comparison/"+slug+"/"))

class BilingualEffectSizeLab(unittest.TestCase):
    def test_lab_strings_and_ids(self):
        lab=(ROOT/ES_LAB).read_text(encoding="utf-8")
        self.assertIn('root.dataset.locale==="ar"',lab);self.assertIn("تم التحديث",lab)
        self.assertIn("Enter d between −3 and 3 and a whole number n from 2 to 5000 per group.",lab)
        en=page(B6+"interpreting-effect-sizes/");ar=page("/ar"+B6+"interpreting-effect-sizes/")
        self.assertIn('class="concept-box" id="esa-es-lab" aria-labelledby="esa-es-title" data-locale="ar"',ar)
        self.assertIn('class="concept-box" id="esa-es-lab" aria-labelledby="esa-es-title" style=',en)
        ids=re.findall(r'id="(esa-es-[a-z-]+)"',en);self.assertGreaterEqual(len(ids),12)
        for i in ids:self.assertIn('id="%s"'%i,ar)
        self.assertEqual(ar.count("{% include lab-noscript.html %}"),1)
        self.assertEqual(ar.count('<script src="/js/effect-size-sample-size-lab.js" defer></script>'),1)
        # pure math unchanged by the translation
        r=js("window.esaEffectSize.analyze(0.6,40,0.95)",ES_LAB)
        self.assertAlmostEqual(r["lower"],0.14993167922240028,places=8);self.assertAlmostEqual(r["upper"],1.0463896850108274,places=8)

    def test_arabic_formulas_and_numbers(self):
        ar=page("/ar"+B6+"interpreting-effect-sizes/")
        for f in (r"d=\frac{\bar{x}_1-\bar{x}_2}{s_p}",r"s_p=\sqrt{\frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2}}",
                  r"g=J\,d,\qquad J\approx 1-\frac{3}{4(n_1+n_2)-9}"):
            self.assertIn('<div class="esa-math-ltr">\n\\[\n'+f+'\n\\]\n</div>',ar)
        for s in ("J ≈ 0.958","J ≈ 0.990","(0.15, 1.05)","0.60"):self.assertIn(s,ar)
        sp=page("/ar"+B6+"statistical-vs-practical-significance/")
        for s in ("20,000","0.5 mmHg","(0.30, 0.70) mmHg","≈ 0.09","(−1.4, 17.4) mmHg","0.80","10.02%"):self.assertIn(s,sp)
        self.assertIn("data at least as extreme as those observed",page(B6+"statistical-vs-practical-significance/"))

class ArabicPairs110(unittest.TestCase):
    def test_pairs_front_matter_and_hreflang(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for slug in NEW:
            with self.subTest(slug=slug):
                en=B6+slug+"/";ar="/ar"+en
                self.assertEqual(p[slug],{"en":en,"ar":ar})
                e=page(en);a=page(ar)
                self.assertIn("translation_pair: %s\n"%slug,e);self.assertIn("translation_pair: %s\n"%slug,a)
                self.assertIn("learning_resource: true",e);self.assertIn("lang: ar",a)
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%slug,layout)
                self.assertIn('href="%s" lang="ar" dir="rtl" hreflang="ar"'%ar,e)
                self.assertIn('href="%s" lang="en" dir="ltr"'%en,a)
                self.assertEqual(home.count('href="%s"'%ar),1)
                for bad in ("القدرة الإحصائية","القدرة الكافية"):self.assertNotIn(bad,a)

    def test_arabic_chain(self):
        A="/ar"+B6
        chain=[("p-values-what-they-mean","statistical-vs-practical-significance"),
               ("statistical-vs-practical-significance","interpreting-confidence-intervals"),
               ("interpreting-confidence-intervals","interpreting-effect-sizes"),
               ("interpreting-effect-sizes","multiple-testing-and-false-positives")]
        for a,b in chain:
            with self.subTest(a=a,b=b):
                self.assertIn('href="%s%s/"'%(A,b),page(A+a+"/"))
                self.assertIn('href="%s%s/"'%(A,a),page(A+b+"/"))
        for slug in ("p-values-what-they-mean","interpreting-confidence-intervals","multiple-testing-and-false-positives"):
            t=page(A+slug+"/")
            for done in NEW:self.assertNotIn('href="%s%s/" hreflang="en"'%(B6,done),t)

if __name__=="__main__":unittest.main()
