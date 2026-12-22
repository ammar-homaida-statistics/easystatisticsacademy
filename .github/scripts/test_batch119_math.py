"""Batch #119: ridge explorer (js/ridge-lab.js) against pure-Python matrix algebra and frozen NumPy simulations
(200,000 full data sets of n = 30, default_rng(1)); worked numbers on Interactions, Cook's Distance (masking),
Multicollinearity and Homoscedasticity; wording fixes; four Arabic Diagnostics lessons."""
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
PAIRS={"diagnosing-outliers":DG+"outliers/","leverage":DG+"leverage/","influence":DG+"influence/","cooks-distance":DG+"cooks-distance/"}

def js(expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.esaRidge;console.log(JSON.stringify(%s));'''%expression
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js/ridge-lab.js")],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
def inverse(M):
    n=len(M);A=[list(map(float,r))+[float(i==j) for j in range(n)] for i,r in enumerate(M)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(A[r][c]));A[c],A[p]=A[p],A[c];d=A[c][c];A[c]=[v/d for v in A[c]]
        for r in range(n):
            if r!=c:f=A[r][c];A[r]=[u-f*v for u,v in zip(A[r],A[c])]
    return [r[n:] for r in A]
def mul(A,B):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]

def ridge(rho,b1,b2,s,k):
    """E, covariance and MSE from W = (R + kI)^-1: E = W R b, Cov = s^2 W R W, without eigenvectors."""
    R=[[1,rho],[rho,1]];W=inverse([[1+k,rho],[rho,1+k]]);WR=mul(W,R);C=mul(WR,W);b=[[b1],[b2]]
    m=[r[0] for r in mul(WR,b)];v=s*s*(C[0][0]+C[1][1]);q=(m[0]-b1)**2+(m[1]-b2)**2
    return m,s*math.sqrt(C[0][0]),v,q,v+q

class RidgeLab(unittest.TestCase):
    CASES=[(.95,3,2,1,.1),(.95,3,-3,.5,.1),(0,3,2,1,.4),(-.8,1.5,4,2,.73),(.99,0,-7,.1,1),(.6,2,1,1,0)]
    def test_theory_against_matrix_algebra(self):
        for c in self.CASES:
            t=js("Q.theory(%s)"%",".join(map(repr,c)));m,sd,v,q,e=ridge(*c)
            for a,b in ((t["mean"][0],m[0]),(t["mean"][1],m[1]),(t["sd"],sd),(t["variance"],v),(t["bias2"],q),(t["mse"],e)):
                self.assertLess(abs(a-b),1e-9*max(1,abs(b)),c)
    def test_best_k(self):
        for c in self.CASES:
            k=js("Q.bestK(%s)"%",".join(map(repr,c[:4])));e=ridge(*c[:4],k)[4]
            self.assertLess(e,ridge(*c[:4],0)[4])   # Hoerl and Kennard: some k > 0 beats least squares
            for i in range(1,4001):self.assertGreaterEqual(ridge(*c[:4],i/1000)[4],e-1e-9,(c,i))
        self.assertIsNone(js("Q.bestK(0.5,0,0,1)"))
    def test_simulation(self):
        """NumPy on complete data sets: MSE 20.559 / 2.945 with ridge closer in 91.5%, and 5.108 / 8.665 with 20.0%."""
        for c,share in (((.95,3,2,1,.1),.9151),((.95,3,-3,.5,.1),.1999)):
            s=js("Q.simulate(%s,7,100000)"%",".join(map(repr,c)))
            self.assertLess(abs(s["ols"]/ridge(*c[:4],0)[4]-1),.02);self.assertLess(abs(s["ridge"]/ridge(*c)[4]-1),.02)
            self.assertLess(abs(s["closer"]-share),.008)
        self.assertEqual(js("Q.simulate(.95,3,2,1,.1,5)"),js("Q.simulate(.95,3,2,1,.1,5)"))
    def test_validation_and_wiring(self):
        for a in ("1,3,2,1,.1,1",".5,11,2,1,.1,1",".5,3,2,0,.1,1",".5,3,2,1,1.1,1",".5,3,2,1,.1,0",".5,3,2,1,.1,1.5","NaN,3,2,1,.1,1"):self.assertIsNone(js("Q.simulate(%s)"%a),a)
        self.assertEqual(js("Q.DEFAULTS"),{"rho":.95,"b1":3,"b2":2,"sigma":1,"k":.1,"seed":119})
        src=(ROOT/"js/ridge-lab.js").read_text(encoding="utf-8");t=page(MR+"multicollinearity/")
        for i in set(re.findall(r'\$\("(esa-ridge-[a-z0-9]+)"\)',src)):self.assertEqual(t.count('id="%s"'%i),1,i)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/ridge-lab.js"'),1)
        self.assertIn('root.dataset.locale==="ar"',src);self.assertNotIn("innerHTML",src);self.assertNotIn("fetch(",src)
    def test_page_numbers(self):
        t=text(page(MR+"multicollinearity/"));o=ridge(.95,3,2,1,0);r=ridge(.95,3,2,1,.1);k=js("Q.bestK(.95,3,2,1)")
        self.assertIn("the MSE falls from %.3f to %.3f. Variance drops from %.3f to %.3f, at the price of a squared bias of %.3f. The best possible k is %.3f, with an MSE of %.3f."%(o[4],r[4],o[2],r[2],r[3],k,ridge(.95,3,2,1,k)[4]),t)
        self.assertIn("The MSE rises from %.3f to %.3f"%(ridge(.95,3,-3,.5,0)[4],ridge(.95,3,-3,.5,.1)[4]),t)
        z=js("Q.bestK(.95,3,-3,.5)");self.assertIn("The best k here is only about %.3f, with an MSE of %.3f."%(z,ridge(.95,3,-3,.5,z)[4]),t)

class Multicollinearity(unittest.TestCase):
    def test_vif_example_and_prediction_ratio(self):
        V=[[1,0,0,1],[0,1,0,1],[0,0,1,1],[1,1,1,3.1]];R=[[V[i][j]/math.sqrt(V[i][i]*V[j][j]) for j in range(4)] for i in range(4)]
        vif=[r[i] for i,r in enumerate(inverse(R))]
        for a,b in zip(vif,(11,11,11,31)):self.assertAlmostEqual(a,b,places=8)
        self.assertLess(max(R[i][3] for i in range(3)),.57);t=text(page(MR+"multicollinearity/"))
        self.assertIn("No correlation between two predictors exceeds 0.57. Yet the VIF, defined below, is 11 for X₁, X₂ and X₃ and 31 for X₄.",t)
        P=inverse([[1,.95],[.95,1]]);q=lambda a,b:a*a*P[0][0]+2*a*b*P[0][1]+b*b*P[1][1]
        self.assertIn("is %.1f times as large at the point (1, −1) as at (1, 1)"%math.sqrt(q(1,-1)/q(1,1)),t)
        self.assertNotIn("linear combination of another predictor",t);self.assertNotIn("rather than a prediction",t)

class Interactions(unittest.TestCase):
    def test_example_centering_and_wording(self):
        t=page(MR+"interactions/");f=lambda h,a:40+2*h+.1*a+.03*h*a;g=lambda h,a:48+4.4*h+.1*(a-80)+.03*h*(a-80)
        for h in (0,3,10):
            for a in (0,50,90,100):self.assertAlmostEqual(f(h,a),g(h,a),places=9)
        for a in (0,50,90):self.assertIn('<tr><th scope="row">%d%%</th><td>2 + 0.03 × %d</td><td>%.1f</td></tr>'%(a,a,f(1,a)-f(0,a)),t)
        for s in ("Average predictor-outcome relationship","describes the average relationship","Main effects describe average"):self.assertNotIn(s,t)
        self.assertIn("β₃(X₁X₂) + ε",t)

def cook(x,y,drop=None):
    """Largest single-deletion values, slope and leverage from refits; drop = indexes removed together."""
    def fit(u,v):
        n=len(u);a=sum(u)/n;b=sum(v)/n;s=sum((p-a)**2 for p in u);k=sum((p-a)*(q-b) for p,q in zip(u,v))/s;return b-k*a,k,a,s
    n=len(x);b0,b1,mx,sx=fit(x,y);s2=sum((v-b0-b1*u)**2 for u,v in zip(x,y))/(n-2)
    def without(d):
        c0,c1,_,_=fit([u for i,u in enumerate(x) if i not in d],[v for i,v in enumerate(y) if i not in d]);return sum((b0-c0+(b1-c1)*u)**2 for u in x)/2/s2
    h=[1/n+(u-mx)**2/sx for u in x];e=[v-b0-b1*u for u,v in zip(x,y)];D=[without({i}) for i in range(n)]
    for i in range(n):
        r2=e[i]**2/s2/(1-h[i]);assert abs(D[i]-r2/2*h[i]/(1-h[i]))<1e-8   # the formula in the lesson
    return b1,h,D,(without(set(drop)) if drop else None),[v/math.sqrt(s2*(1-g)) for v,g in zip(e,h)]

class CooksDistance(unittest.TestCase):
    X=[1,2,3,4,5,6,7];Y=[2.1,3.9,6.2,7.8,10.1,12.0,13.9]
    def test_masking_example(self):
        a=cook(self.X,self.Y);b=cook(self.X+[15],self.Y+[12.0]);c=cook(self.X+[15,15],self.Y+[12.0,12.0],(7,8))
        for rel in (DG+"cooks-distance/","/ar"+DG+"cooks-distance/"):
            t=page(rel);self.assertIn('<tr><th scope="row">0</th><td>%.3f</td><td>–</td><td>–</td></tr>'%a[0],t)
            for i,q in ((1,b),(2,c)):self.assertIn('<tr><th scope="row">%d</th><td>%.3f</td><td>%.3f</td><td>%.2f</td></tr>'%(i,q[0],q[1][7],q[2][7]),t)
            for s in ("%.2f"%max(c[2]),"%.2f"%c[3],"4/n = %.2f"%(4/9),("r = %.3f"%b[4][7]).replace("-","−"),"h = %.3f"%b[1][7],"D = %.2f"%b[2][7]):self.assertIn(s,t)
        self.assertEqual(c[2].index(max(c[2])),0);self.assertLess(max(c[2]),4/9);self.assertAlmostEqual(c[2][7],c[2][8])

class Assumptions(unittest.TestCase):
    def test_homoscedasticity(self):
        x=list(range(20,41,2))+[95];m=sum(x)/12;s=sum((v-m)**2 for v in x);q=[math.sqrt(1-1/12-(v-m)**2/s) for v in x];t=page(AS+"homoscedasticity/")
        self.assertIn("= %.2fσ, while the other eleven lie between %.2fσ and %.2fσ"%(q[-1],min(q[:-1]),max(q[:-1])),t)
        self.assertEqual(blocks(t)[1],r"\operatorname{Var}(e_i)=\sigma^2(1-h_{ii})");self.assertNotIn("means that residuals have",t)
    def test_violations(self):
        t=page(AS+"violations/");self.assertNotIn("Dependent observations provide less information",t);self.assertIn("Negative dependence can do the opposite",t)
    def test_formula_lengths(self):
        for u in (MR+"interactions/",MR+"multicollinearity/",AS+"homoscedasticity/"):
            for b in blocks(page(u)):self.assertLessEqual(len(b),70,(u,b))
        self.assertLessEqual(len(blocks(page(DG+"cooks-distance/"))[0]),70)

class ArabicDiagnostics(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%i,layout)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        o=[home.index('<p><a href="/ar%s">'%u) for u in [DG+"heteroscedasticity/",*PAIRS.values(),"/modeling/model-fit-comparison/what-is-model-fit/"]];self.assertEqual(o,sorted(o))
    def test_structure_formulas_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+\.\d+",text(t.split("---",2)[2])))
        for u in PAIRS.values():
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            for b in re.findall(r"\\\[.*?\\\]",ar,re.S):self.assertIn('<div class="esa-math-ltr">\n'+b,ar)
            for item in ("<li>","<td>","<tr>","concept-box","example-box","{% include lab-noscript.html %}"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            self.assertEqual(set(re.findall(r'id="(esa-[a-z-]+)"',en)),set(re.findall(r'id="(esa-[a-z-]+)"',ar)),u)
    def test_localized_cook_lab(self):
        src=(ROOT/"js/cooks-distance-lab.js").read_text(encoding="utf-8");ar=page("/ar"+DG+"cooks-distance/")
        self.assertIn('root.dataset.locale === "ar"',src);self.assertEqual(ar.count('data-locale="ar"'),1);self.assertEqual(ar.count('src="/js/cooks-distance-lab.js"'),1)
        self.assertEqual(src.count("AR ? {"),1)
        for k in ("few","check","range","updated"):self.assertEqual(len(re.findall(r"\b%s: "%k,src)),2,k)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            for u in PAIRS.values():
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),p.read_text(encoding="utf-8")):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
