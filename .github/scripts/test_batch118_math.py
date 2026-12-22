"""Batch #118: normal Q-Q plot explorer (js/qq-plot-lab.js) against frozen SciPy 1.18.1 / NumPy 2.5.3 references
(100,000 null samples and 40,000 samples per cell, default_rng(20261223)); the autocorrelation table and Durbin-Watson
example, the refitting simulation, the wording fixes, four Arabic Diagnostics lessons and the Arabic Shape hub."""
import html
import json
import math
import random
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/qq-plot-lab.js"
SH="/descriptive/shape/"
DG="/modeling/diagnostics/"
AS="/modeling/assumptions/"
PAIRS={"diagnostics-residuals":DG+"residuals/","residual-plots":DG+"residual-plots/","diagnosing-nonlinearity":DG+"nonlinearity/",
       "diagnosing-heteroscedasticity":DG+"heteroscedasticity/","shape-hub":SH}
LESSONS=[u for u in PAIRS.values() if u!=SH]

def js(expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document,Float64Array});
const Q=window.esaQQ;console.log(JSON.stringify(%s));'''%expression
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/LAB)],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]

# Independent simulation: % of samples flagged at 5%, and % with at least one point outside the pointwise band.
REF={15:{"normal":(5.06,42.37),"skewed":(50.77,82.28),"heavy":(25.64,59.48),"light":(5.82,55.78)},
     30:{"normal":(4.88,56.53),"skewed":(89.84,98.77),"heavy":(47.33,82.29),"light":(16.41,85.04)},
     100:{"normal":(4.83,74.77),"skewed":(100.0,100.0),"heavy":(89.12,99.08),"light":(95.40,99.98)}}

class QQLab(unittest.TestCase):
    def test_normal_functions_and_plotting_positions(self):
        for p,v in ((.001,-3.090232306167813),(.3,-0.5244005127080409),(.9,1.2815515655446004),(.99999,4.264890793922602)):
            self.assertLess(abs(js("Q.normalQuantile(%r)"%p)-v),1e-9)
        for z in (-8,-3.1,-2.9,-.4,0,.7,2.99,3.01,5):
            self.assertLess(abs(js("Q.normalCDF(%r)"%z)/(.5*math.erfc(-z/math.sqrt(2)))-1),1e-10,z)
        # R: qnorm(ppoints(10)) uses a = 3/8, qnorm(ppoints(11)) uses a = 1/2.
        self.assertAlmostEqual(js("Q.normalScores(10)[0]"),js("Q.normalQuantile((1-3/8)/10.25)"),places=12)
        self.assertAlmostEqual(js("Q.normalScores(11)[0]"),js("Q.normalQuantile(.5/11)"),places=12)
    def test_studentized_residuals_and_correlation(self):
        rnd=random.Random(118);n=17;y=[rnd.gauss(0,2)+3*i for i in range(n)]
        # Reference: normal equations and the 2 x 2 inverse, with x = 1..n.
        x=list(range(1,n+1));sx=sum(x);sxx=sum(v*v for v in x);det=n*sxx-sx*sx
        A=((sxx/det,-sx/det),(-sx/det,n/det));ty=(sum(y),sum(a*b for a,b in zip(x,y)))
        b=[A[i][0]*ty[0]+A[i][1]*ty[1] for i in (0,1)];e=[v-b[0]-b[1]*u for u,v in zip(x,y)]
        s=math.sqrt(sum(v*v for v in e)/(n-2));r=sorted(v/s/math.sqrt(1-A[0][0]-2*A[0][1]*u-A[1][1]*u*u) for u,v in zip(x,e))
        for a,c in zip(js("Q.studentized(%s)"%json.dumps(y)),r):self.assertAlmostEqual(a,c,places=9)
        q=js("Q.normalScores(%d)"%n);mr,mq=sum(r)/n,sum(q)/n
        c=sum((a-mr)*(d-mq) for a,d in zip(r,q))/math.sqrt(sum((a-mr)**2 for a in r)*sum((d-mq)**2 for d in q))
        self.assertAlmostEqual(js("Q.correlation(Q.studentized(%s),Q.normalScores(%d))"%(json.dumps(y),n)),c,places=9)
    def test_band_against_scipy(self):
        r=js("(()=>{const r=Q.reference(30,118,20000);return [r.lo[0],r.hi[0],r.lo[15],r.hi[15],r.lo[29],r.hi[29]]})()")
        for a,b in zip(r,(-2.952,-1.476,-.227,.311,1.480,2.955)):self.assertLess(abs(a-b),.03)
    def test_detection_rates_against_numpy(self):
        got=js("(()=>{const o={};for(const n of [15,30,100]){const ref=Q.reference(n,7,6000);o[n]={};for(const s of Q.SHAPES){let j=0,a=0;for(let k=1;k<=1500;k++){const c=Q.compare(s,n,k,ref);if(c.p<=.05)j++;if(c.outside)a++;}o[n][s]=[j/15,a/15];}}return o})()")
        for n,row in REF.items():
            for s,(rej,out) in row.items():
                for g,w in zip(got[str(n)][s],(rej,out)):
                    se=100*math.sqrt(max(w/100*(1-w/100),.002)/1500);self.assertLess(abs(g-w),4*se+1.5,(n,s,g,w))
    def test_validation_defaults_and_page_table(self):
        for a in ("'x',30,1","'normal',9,1","'normal',301,1","'normal',30.5,1","'normal',30,0","'normal',30,1000000"):self.assertIsNone(js("Q.analyze(%s)"%a),a)
        self.assertEqual(js("Q.DEFAULTS"),{"shape":"normal","n":30,"seed":118});self.assertEqual(js("Q.B"),1000)
        self.assertEqual(js("Q.analyze('heavy',20,5)"),js("Q.analyze('heavy',20,5)"))
        t=page(AS+"normality/");tb=re.search(r'id="esa-qq-power">.*?</table>',t,re.S).group(0)
        for s,name in (("normal","Normal"),("skewed","Right-skewed"),("heavy","Heavy-tailed"),("light","Light-tailed")):
            self.assertIn('<th scope="row">%s</th>'%name+"".join("<td>%.0f%%</td>"%REF[n][s][0] for n in (15,30,100)),tb)
        self.assertIn("57% had at least one point outside",t)
    def test_wiring(self):
        src=(ROOT/LAB).read_text(encoding="utf-8");t=page(AS+"normality/")
        for i in set(re.findall(r'\$\("(esa-qq-[a-z]+)"\)',src)):self.assertEqual(t.count('id="%s"'%i),1,i)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/qq-plot-lab.js"'),1)
        self.assertIn('root.dataset.locale==="ar"',src);self.assertNotIn("innerHTML",src);self.assertNotIn("fetch(",src)

def ar1(rho,n=50):
    """Exact true variance of the trend slope and expected classical variance estimate under AR(1) errors."""
    x=[i-(n-1)/2 for i in range(n)];S=sum(v*v for v in x);V=lambda i,j:rho**abs(i-j) if i!=j else 1.0
    q=sum(x[i]*V(i,j)*x[j] for i in range(n) for j in range(n));one=sum(V(i,j) for i in range(n) for j in range(n))
    return math.sqrt((n-one/n-q/S)/(n-2)/S)/(math.sqrt(q)/S)

class TextNumbers(unittest.TestCase):
    def test_autocorrelation_table(self):
        t=page(AS+"independence/")
        for rho,label,cov in ((-.5,"−0.5","99.8%"),(0,"0","95.0%"),(.5,"0.5","74.5%")):
            self.assertIn('<tr><th scope="row">%s</th><td>%.2f</td><td>%s</td></tr>'%(label,ar1(rho),cov),t)
    def test_durbin_watson(self):
        t=page(AS+"independence/");e=[1.2,.9,1.1,.4,-.3,-.8,-1.0,-.9,-.6,0.0]
        a=sum((v-u)**2 for u,v in zip(e,e[1:]));b=sum(v*v for v in e);self.assertAlmostEqual(sum(e),0)
        self.assertIn("d = %.2f / %.2f = %.2f"%(a,b,a/b),t);self.assertIn(", ".join(("%.1f"%v).replace("-","−") for v in e),t)
        self.assertEqual(blocks(t),[r"d=\frac{\sum_{t=2}^{n}(e_t-e_{t-1})^2}{\sum_{t=1}^{n}e_t^2}"]);self.assertLessEqual(len(blocks(t)[0]),70)
        rnd=random.Random(3)
        for _ in range(500):
            v=[rnd.gauss(0,1)*(-1)**i for i in range(12)];d=sum((q-p)**2 for p,q in zip(v,v[1:]))/sum(p*p for p in v);self.assertTrue(0<=d<=4)
    def test_refitting_after_deleting_outliers(self):
        """NumPy, 200,000 samples of n = 50: 4.96% before and 11.43% after deletion; smaller seeded check here."""
        rnd=random.Random(20261222);n=50;x=list(range(n));R=6000;rej=0;T=lambda df:1.959964+2.3722712/df+2.8224986/df**2+2.5558497/df**3
        def fit(u,v):
            m=len(u);a=sum(u)/m;b=sum(v)/m;s=sum((p-a)**2 for p in u);k=sum((p-a)*(q-b) for p,q in zip(u,v))/s
            e=[q-b-k*(p-a) for p,q in zip(u,v)];return a,s,k,e,sum(w*w for w in e)/(m-2)
        for _ in range(R):
            y=[rnd.gauss(0,1) for _ in x];a,s,k,e,s2=fit(x,y);keep=[]
            for p,q,w in zip(x,y,e):
                r2=w*w/s2/(1-1/n-(p-a)**2/s)
                if r2*(n-3)/(n-2-r2)<=4:keep.append((p,q))
            a,s,k,e,s2=fit(*zip(*keep));rej+=abs(k)/math.sqrt(s2/s)>T(len(keep)-2)
        self.assertLess(abs(rej/R-.1143),4*math.sqrt(.1143*.8857/R));self.assertIn("rejected 11.4% of the time",page(DG+"diagnostic-workflow/"))
    def test_wording(self):
        w=page(DG+"diagnostic-workflow/");self.assertEqual([int(k) for k in re.findall(r"<h2>Step (\d+):",w)],list(range(1,12)))
        self.assertIn("<h2>Step 5: Check Independence</h2>",w);self.assertIn("<td>Independence</td>",w)
        rp=page(DG+"residual-plots/");self.assertNotIn("<li>Influential observations</li>",rp);self.assertNotIn("<td>Assumptions appear reasonable</td>",rp)
        n=page(AS+"normality/");self.assertNotIn("The assumption focuses on residuals",n);self.assertNotIn("applies to residuals, not",n);self.assertIn("applies to the errors, not to the predictors",n)

class ArabicDiagnostics(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%i,layout)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        o=[home.index('<p><a href="/ar%s">'%u) for u in LESSONS+["/modeling/model-fit-comparison/what-is-model-fit/"]];self.assertEqual(o,sorted(o))
        self.assertLess(home.index('<p><a href="/ar%s">'%SH),home.index('<p><a href="/ar%swhy-shape-matters/">'%SH))
    def test_sections_formulas_figures_and_labs(self):
        for u in LESSONS:
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            for b in re.findall(r"\\\[.*?\\\]",ar,re.S):self.assertIn('<div class="esa-math-ltr">\n'+b,ar)
            self.assertEqual(re.findall(r"<circle [^>]*>",en),re.findall(r"<circle [^>]*>",ar),u)
            self.assertEqual(set(re.findall(r'id="(esa-[a-z-]+)"',en)),set(re.findall(r'id="(esa-[a-z-]+)"',ar)),u)
            self.assertEqual(re.findall(r'<option value="\w+"',en),re.findall(r'<option value="\w+"',ar),u)
            self.assertEqual(en.count("{% include lab-noscript.html %}"),ar.count("{% include lab-noscript.html %}"),u)
            for item in ('<li>','<td>'):self.assertEqual(en.count(item),ar.count(item),(u,item))
        for u,lab in ((DG+"residual-plots/","residual-pattern-lab"),(DG+"heteroscedasticity/","robust-se-lab")):
            self.assertEqual(page("/ar"+u).count('data-locale="ar"'),1);self.assertEqual(page("/ar"+u).count('src="/js/%s.js"'%lab),1)
    def test_lab_text_numbers(self):
        num=lambda t:sorted(set(re.findall(r"\d+\.\d+%?",text(t))))
        for u in LESSONS:self.assertEqual(num(page(u)),num(page("/ar"+u)),u)
    def test_hub(self):
        hub=page("/ar"+SH);s=[x[0] for x in re.findall(r'<h3><a href="/ar/descriptive/shape/([a-z-]+)/">(.*?)</a>',hub)]
        en=re.findall(r'<h3>\s*<a href="/descriptive/shape/([a-z-]+)/">',page(SH));self.assertEqual(s,en);self.assertEqual(len(s),9)
        for r in ("reporting-spread-properly/",""):self.assertIn('href="/ar/descriptive/shape/"',page("/ar/descriptive/spread/"+r))

if __name__=="__main__":unittest.main()
