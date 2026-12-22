"""Batch #120: adjustment explorer (js/adjustment-lab.js) against population covariance algebra and least squares on
complete data; prediction interval explorer (js/prediction-interval-lab.js) against textbook formulas, SciPy t quantiles
and frozen NumPy coverages (400,000 samples, default_rng(1)); numbers on Confounding, Prediction, Logistic Coefficients
and Linearity; four Arabic Assumptions lessons, the Arabic Diagnostic Workflow and the Arabic Diagnostics hub."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DG="/modeling/diagnostics/"
MR="/modeling/multiple-regression/"
AS="/modeling/assumptions/"
PR="/modeling/simple-linear-regression/prediction/"
LC="/modeling/extensions/interpreting-logistic-coefficients/"
PAIRS={"diagnostic-workflow":DG+"diagnostic-workflow/","assumption-linearity":AS+"linearity/","assumption-independence":AS+"independence/",
       "assumption-homoscedasticity":AS+"homoscedasticity/","assumption-normality":AS+"normality/"}
HUB={"diagnostics-hub":DG}

def js(name,api,expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.%s;console.log(JSON.stringify(%s));'''%(api,expression)
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js"/name)],text=True,capture_output=True,check=True).stdout)
def adj(e):return js("adjustment-lab.js","esaAdjust",e)
def pi(e):return js("prediction-interval-lab.js","esaPI",e)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
def solve(M,v):
    n=len(M);A=[list(map(float,r))+[float(b)] for r,b in zip(M,v)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(A[r][c]));A[c],A[p]=A[p],A[c];d=A[c][c];A[c]=[u/d for u in A[c]]
        for r in range(n):
            if r!=c:f=A[r][c];A[r]=[u-f*w for u,w in zip(A[r],A[c])]
    return [r[n] for r in A]

def population(role,t,a,b):
    """Total effect and both slopes from the covariance matrix of (X, Y, Z) written as loadings on the three noises."""
    if role=="confounder":Z=(1,0,0);X=(a,1,0);total=t
    elif role=="mediator":X=(0,1,0);Z=(1,a,0);total=t+a*b
    else:X=(0,1,0);total=t
    Y=tuple(t*x+(0 if role=="collider" else b*z)+w for x,z,w in zip(X,X if role=="collider" else Z,(0,0,1)))
    if role=="collider":Z=tuple(a*x+b*y+u for x,y,u in zip(X,Y,(1,0,0)))
    c=lambda p,q:sum(i*j for i,j in zip(p,q))
    return total,c(X,Y)/c(X,X),solve([[c(X,X),c(X,Z)],[c(X,Z),c(Z,Z)]],[c(X,Y),c(Z,Y)])[0]

class AdjustmentLab(unittest.TestCase):
    CASES=[(.5,1,1),(-1.2,2,.7),(0,-3,3),(3,.4,-2.5),(1,0,2),(1,2,0)]
    def test_theory_against_covariances(self):
        for role in ("confounder","mediator","collider"):
            for c in self.CASES:
                r=adj("Q.theory('%s',%s)"%(role,",".join(map(repr,c))))
                for a,b in zip((r["total"],r["without"],r["with"]),population(role,*c)):self.assertAlmostEqual(a,b,places=10,msg=(role,c))
    def test_slopes_against_normal_equations(self):
        for role in ("confounder","mediator","collider"):
            d=adj("(()=>{const d=Q.sample('%s',.5,1,-2,40,Q.normalStream(9));return {d,s:Q.slopes(d.x,d.y,d.z)}})()"%role);x,y,z=(d["d"][k] for k in "xyz")
            for key,cols in (("without",[[1]*40,x]),("with",[[1]*40,x,z])):
                g=[[sum(p*q for p,q in zip(u,v)) for v in cols] for u in cols]
                self.assertAlmostEqual(d["s"][key],solve(g,[sum(p*q for p,q in zip(u,y)) for u in cols])[1],places=9)
    def test_simulation_reaches_theory(self):
        for role in ("confounder","mediator","collider"):
            m=adj("Q.simulate('%s',.5,1,1,100,7,20000).mean"%role);_,o,w=population(role,.5,1,1)
            self.assertLess(abs(m["without"]-o),.006);self.assertLess(abs(m["with"]-w),.006)
        self.assertEqual(adj("Q.simulate('collider',.5,1,1,50,3).mean"),adj("Q.simulate('collider',.5,1,1,50,3).mean"))
    def test_validation_wiring_and_page(self):
        for a in ("'x',.5,1,1,100,1","'collider',3.1,1,1,100,1","'collider',NaN,1,1,100,1","'collider',1,1,1,19,1","'collider',1,1,1,50.5,1","'collider',1,1,1,501,1","'collider',1,1,1,50,0"):self.assertIsNone(adj("Q.simulate(%s)"%a),a)
        t=page(MR+"confounding/");p=text(t)
        for role,name in (("confounder","Confounder"),("mediator","Mediator"),("collider","Collider")):
            total,o,w=population(role,.5,1,1);self.assertIn(("%s: %.3f without Z and %.3f with Z. The total effect is %.3f,"%(name,o,w,total)).replace("-","−"),p)
        self.assertIn("a slope of 4 + 2 × (−0.5) = 3 points per hour",p);self.assertEqual(blocks(t),[r"\beta_1+\beta_2\,\delta"])
        self.assertNotIn("A variable is a potential confounder when it satisfies two conditions",p)

class PredictionLab(unittest.TestCase):
    T={3:3.182446305284263,10:2.2281388519649385,48:2.0106347546964454,198:1.9720174778338955,498:1.9647389829672648}  # scipy.stats.t.ppf(.975, df)
    def test_t_quantiles(self):
        for d,v in self.T.items():self.assertAlmostEqual(pi("Q.tcrit(%d)"%d),v,places=6)
    def test_intervals_against_formulas(self):
        for n,x0 in ((12,10),(12,20),(50,0),(5,6.5)):
            r=pi("Q.analyze(%d,4,%r,'normal',120)"%(n,x0));x,y=r["x"],r["y"];self.assertEqual((x[0],x[-1]),(1,12))
            g=[[n,sum(x)],[sum(x),sum(v*v for v in x)]];b0,b1=solve(g,[sum(y),sum(u*v for u,v in zip(x,y))]);f=b0+b1*x0
            s=math.sqrt(sum((v-b0-b1*u)**2 for u,v in zip(x,y))/(n-2));h=sum(p*q for p,q in zip((1,x0),solve(g,[1,x0])))  # x0'(X'X)^-1 x0
            t=pi("Q.tcrit(%d)"%(n-2));self.assertAlmostEqual(r["at"]["h"],h,places=9)
            for got,half in ((r["at"]["ci"],t*s*math.sqrt(h)),(r["at"]["pi"],t*s*math.sqrt(1+h))):
                self.assertAlmostEqual(got[0],f-half,places=7);self.assertAlmostEqual(got[1],f+half,places=7)
    def test_coverage(self):
        """NumPy: (CI, above, below) = .9502, .0251, .0251 | .9239, .0635, .0015 | .9481, .0531, 0."""
        for n,shape,ref in ((12,"normal",(.95,.025,.025)),(12,"skewed",(.9239,.0635,.0015)),(200,"skewed",(.9481,.0531,0))):
            c=pi("Q.analyze(%d,4,10,'%s',5,%d).coverage"%(n,shape,40000 if n==12 else 20000))
            for k,v in zip(("ci","above","below"),ref):self.assertLess(abs(c[k]-v),.0075,(n,shape,k))
    def test_page_numbers(self):
        t=page(PR);p=text(t);a=pi("Q.analyze(12,4,10,'normal',120).at")
        self.assertIn("gives %.2f points for 10 hours. The confidence interval for the mean runs from %.2f to %.2f, and the prediction interval from %.2f to %.2f."%(a["fit"],*a["ci"],*a["pi"]),p)
        for n in (12,50,500):self.assertIn('<tr><th scope="row">%d</th><td>%.2f</td><td>%.2f</td></tr>'%(n,4*self.T[n-2]/math.sqrt(n),4*self.T[n-2]*math.sqrt(1+1/n)),t)
        self.assertNotIn("1 to 15",p);self.assertNotIn("Smaller residuals generally imply",p);self.assertNotIn("Residuals measure prediction errors",p)
        self.assertEqual(blocks(t),[r"h_0=\frac{1}{n}+\frac{(x_0-\bar{x})^2}{\sum(x_i-\bar{x})^2}",r"\hat{y}_0\pmt\,s\sqrt{h_0}",r"\hat{y}_0\pmt\,s\sqrt{1+h_0}"])
    def test_validation(self):
        for a in ("4,4,10,'normal',1","201,4,10,'normal',1","12,0,10,'normal',1","12,4,21,'normal',1","12,4,10,'t',1","12,4,10,'normal',1.5","12,NaN,10,'normal',1"):self.assertIsNone(pi("Q.analyze(%s)"%a),a)

class Wiring(unittest.TestCase):
    def test_ids_and_safety(self):
        for file,prefix,rel in (("adjustment-lab.js","esa-adj",MR+"confounding/"),("prediction-interval-lab.js","esa-pi",PR)):
            src=(ROOT/"js"/file).read_text(encoding="utf-8");t=page(rel);ids=set(re.findall(r'\$\("(%s-[a-z0-9]+)"\)'%prefix,src));self.assertGreater(len(ids),9)
            for i in ids:self.assertEqual(t.count('id="%s"'%i),1,i)
            self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/%s"'%file),1)
            self.assertIn('root.dataset.locale==="ar"',src)
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
        for rel in (MR+"confounding/",PR,LC,AS+"linearity/"):
            for b in blocks(page(rel)):self.assertLessEqual(len(b),70,(rel,b))

class LogisticAndLinearity(unittest.TestCase):
    def test_odds_ratio_numbers(self):
        t=page(LC);p=text(t);f=lambda q,r:(q/(1-q)*r)/(1+q/(1-q)*r)
        for q in (.1,.5,.8):
            n=f(q,2);self.assertIn('<tr><th scope="row">%.0f%%</th><td>%.1f%%</td><td>+%.1f</td><td>%.2f</td></tr>'%(100*q,100*n,100*(n-q),n/q),t)
        self.assertIn("%.1f%%. That is %.2f times"%(100*f(.5,1.8),f(.5,1.8)/.5),p);self.assertIn("= %.2f, not by"%1.25**4,p)
        self.assertIn("runs from %.3f to %.3f, so the interval for the odds ratio runs from %.2f to %.2f. It is not symmetric around the estimate of %.2f."%(.69-1.96*.3,.69+1.96*.3,math.exp(.69-1.96*.3),math.exp(.69+1.96*.3),math.exp(.69)),p)
        o=lambda a,b:b/(1-b)/(a/(1-a))
        for name,a,b in (("High risk",.1,.5),("Low risk",.5,.9),("All",(.1+.5)/2,(.5+.9)/2)):
            self.assertIn('<tr><th scope="row">%s</th><td>%.0f%%</td><td>%.0f%%</td><td>%.2f</td></tr>'%(name,100*a,100*b,o(a,b)),t);self.assertAlmostEqual(b-a,.4)
    def test_linearity(self):
        p=text(page(AS+"linearity/"));self.assertNotIn("approximately proportional changes",p)
        for u in (AS+"linearity/","/ar"+AS+"linearity/"):
            q=text(page(u));self.assertIn("15 ln(2) = %.1f"%(15*math.log(2)),q);self.assertIn("15 ln(1.1) = %.1f"%(15*math.log(1.1)),q)

class ArabicPages(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in {**PAIRS,**HUB}.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        order=[AS+s+"/" for s in ("linearity","independence","homoscedasticity","normality")]+[DG,DG+"residuals/",DG+"cooks-distance/",DG+"diagnostic-workflow/","/modeling/model-fit-comparison/what-is-model-fit/"]
        o=[home.index('<p><a href="/ar%s">'%u) for u in order];self.assertEqual(o,sorted(o))
    def test_structure_formulas_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+\.\d+",text(t.split("---",2)[2])))
        for u in PAIRS.values():
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            for b in re.findall(r"\\\[.*?\\\]",ar,re.S):self.assertIn('<div class="esa-math-ltr">\n'+b,ar)
            for item in ("<li>","<td>","<tr>","concept-box","example-box","{% include lab-noscript.html %}","<option","<input"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            self.assertEqual(set(re.findall(r'id="(esa-[a-z-]+)"',en)),set(re.findall(r'id="(esa-[a-z-]+)"',ar)),u)
    def test_hub(self):
        en,ar=page(DG),page("/ar"+DG);slugs=re.findall(r'<h3>\s*<a href="/modeling/diagnostics/([a-z-]+)/"',en);self.assertEqual(len(slugs),9)
        self.assertEqual(re.findall(r'<h3><a href="/ar/modeling/diagnostics/([a-z-]+)/"',ar),slugs)
        for s in slugs:self.assertTrue((ROOT/"ar/modeling/diagnostics"/s/"index.md").is_file(),s)
        for item in ("<td>","<li>",'class="pill"'):self.assertEqual(en.count(item),ar.count(item),item)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            for u in [*PAIRS.values(),*HUB.values()]:
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),p.read_text(encoding="utf-8")):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
