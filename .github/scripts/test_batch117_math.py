"""Batch #117: robust standard error explorer (js/robust-se-lab.js) checked against an independent
matrix sandwich calculation and frozen SciPy 1.18.1 / NumPy references (100,000 samples per setting,
default_rng(20261222)); the restored figures, formula and comparison table; the residual, leverage and
influence worked examples; the location-and-scale wording; four new Arabic Shape lessons."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/robust-se-lab.js"
SH="/descriptive/shape/"
DG="/modeling/diagnostics/"
MD="/inference/assumptions-robustness/model-assumptions-vs-design-assumptions/"
LESSONS=("empirical-rule","z-scores","standardization-when-and-when-not","shape-in-reporting")

def js(expression,f=LAB):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
console.log(JSON.stringify(%s));'''%expression
    p=subprocess.run(["node","-e",runner,str(ROOT/f)],text=True,capture_output=True,check=True)
    return json.loads(p.stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(rel):
    return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]

def simple_fit(x,y):
    """Simple regression through the 2 x 2 normal equations and the full sandwich A X'WX A."""
    n=len(x);sx=sum(x);sxx=sum(v*v for v in x);det=n*sxx-sx*sx
    A=((sxx/det,-sx/det),(-sx/det,n/det))
    ty=(sum(y),sum(a*b for a,b in zip(x,y)))
    b=[A[i][0]*ty[0]+A[i][1]*ty[1] for i in (0,1)]
    e=[v-b[0]-b[1]*u for u,v in zip(x,y)]
    h=[A[0][0]+2*A[0][1]*u+A[1][1]*u*u for u in x]
    def var(w):return sum(k*(A[1][0]+A[1][1]*u)**2 for k,u in zip(w,x))
    s2=sum(v*v for v in e)/(n-2)
    return {"b":b,"e":e,"h":h,"s":math.sqrt(s2),"classical":math.sqrt(s2*A[1][1]),
            "hc0":math.sqrt(var([v*v for v in e])),"hc3":math.sqrt(var([(v/(1-k))**2 for v,k in zip(e,h)]))}

# Frozen independent NumPy simulation (100,000 samples each): coverage in % and average SE / true SD.
MC={("ends","even",50):((87.4,93.5,95.0),(0.770,0.949,1.011)),
    ("constant","even",50):((94.9,93.8,95.1),(0.994,0.962,1.019)),
    ("middle","even",50):((99.7,95.4,96.3),(1.543,0.992,1.038)),
    ("funnel","even",50):((93.1,93.1,94.5),(0.920,0.950,1.008)),
    ("funnel","skewed",20):((67.1,75.1,88.2),(0.479,0.618,0.985)),
    ("middle","skewed",200):((86.4,94.6,95.6),(0.755,0.983,1.018)),
    ("ends","even",200):((87.3,94.5,94.8),(0.778,0.987,1.003))}
KEYS=("classical","hc0","hc3")

class RobustSELab(unittest.TestCase):
    def test_standard_errors_against_matrix_sandwich(self):
        cases=[([1,2,3,4,5,6,7,15],[2.1,3.9,6.2,7.8,10.1,12.0,13.9,12.0]),([0,1,3,7],[1,-2,4,3]),
               ([10*(i+.5)/25 for i in range(25)],[math.sin(3*i)*(1+i/5) for i in range(25)])]
        for x,y in cases:
            r=js("window.esaRobustSE.fit(%s,%s)"%(json.dumps(x),json.dumps(y)));f=simple_fit(x,y)
            self.assertAlmostEqual(r["b0"],f["b"][0],places=9);self.assertAlmostEqual(r["b1"],f["b"][1],places=9);self.assertAlmostEqual(r["s"],f["s"],places=9)
            for k in KEYS:self.assertLess(abs(r["se"][k]/f[k]-1),1e-9,k)
        self.assertIsNone(js("window.esaRobustSE.fit([2,2,2],[1,2,3])"));self.assertIsNone(js("window.esaRobustSE.fit([1,2],[1,2])"))

    def test_t_critical_values(self):
        for df,v in ((8,2.306004135204166),(18,2.10092204024096),(48,2.010634757624232),(298,1.9679565134991087)):
            self.assertLess(abs(js("window.esaRobustSE.tcrit(%d)"%df)-v),1e-6,df)

    def test_simulation_against_numpy_and_exact_sd(self):
        for (p,d,n),(cov,ratio) in MC.items():
            with self.subTest(p=p,d=d,n=n):
                r=js("(()=>{const r=window.esaRobustSE.analyze('%s','%s',%d,117);return {x:r.x,t:r.trueSD,sd:r.sdB1,m:r.meanB1,sim:r.sim}})()"%(p,d,n))
                m=sum(r["x"])/n;sxx=sum((v-m)**2 for v in r["x"])
                sg={"constant":lambda v:1,"funnel":lambda v:.2+.25*v,"ends":lambda v:.4+.4*abs(v-5),"middle":lambda v:2.4-.4*abs(v-5)}[p]
                self.assertAlmostEqual(r["t"],math.sqrt(sum(((v-m)*sg(v))**2 for v in r["x"]))/sxx,places=12)
                self.assertLess(abs(r["sd"]/r["t"]-1),0.06);self.assertLess(abs(r["m"]-.5),4*r["t"]/math.sqrt(2000))
                for k,c,q in zip(KEYS,cov,ratio):
                    c/=100;self.assertLess(abs(r["sim"][k]["coverage"]-c),4*math.sqrt(c*(1-c)/2000)+0.001,k)
                    self.assertLess(abs(r["sim"][k]["avg"]/r["t"]-q),0.025,k)

    def test_page_quotes_match_the_lab(self):
        t=text(page(DG+"heteroscedasticity/"))
        def cov(p,d,n):
            s=js("window.esaRobustSE.analyze('%s','%s',%d,117).sim"%(p,d,n));return ["%.1f%%"%(100*s[k]["coverage"]) for k in KEYS]
        self.assertEqual(cov("ends","even",50),["87.1%","92.8%","94.3%"]);self.assertEqual(cov("ends","even",200)[0],"87.9%")
        self.assertEqual(cov("middle","even",50)[0],"99.7%");self.assertEqual(cov("funnel","skewed",20),["68.0%","75.6%","88.8%"])
        for s in ("cover 87.1% of the time","HC0 covers 92.8% and HC3 94.3%","still covers only 87.9%","1.55 times the true SD","cover 99.7%","68.0% (classical), 75.6% (HC0) and 88.8% (HC3)","54, 217–224"):self.assertIn(s,t)

    def test_validation_and_bilingual_labels(self):
        for a in ("'x','even',50,1","'ends','x',50,1","'ends','even',9,1","'ends','even',301,1","'ends','even',50.5,1","'ends','even',50,0"):
            self.assertIsNone(js("window.esaRobustSE.analyze(%s)"%a),a)
        a=js("window.esaRobustSE.analyze('ends','even',30,5,50)");self.assertEqual(a,js("window.esaRobustSE.analyze('ends','even',30,5,50)"))
        src=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src)
        ids=set(re.findall(r'\$\("(esa-rse-[a-z]+)"\)',src));t=page(DG+"heteroscedasticity/")
        for i in ids:self.assertEqual(t.count('id="%s"'%i),1,i)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/robust-se-lab.js"'),1)

class RestoredExamples(unittest.TestCase):
    def test_no_blank_example_slots(self):
        for rel in (DG+"heteroscedasticity/",DG+"nonlinearity/","/modeling/extensions/probability-vs-logit/",MD):
            self.assertNotRegex(page(rel),r"\n[ \t]*\n[ \t]+\n[ \t]*\n",rel)
        self.assertEqual(blocks(page(DG+"nonlinearity/")),[r"\hat{y}=b_0+b_1x+b_2x^2"])
    def test_residual_figures_are_the_explorer_data(self):
        for rel,scen,q in (("heteroscedasticity/","funnel",("0.44","3.41")),("nonlinearity/","curved",("+1.34","−0.94","+1.14"))):
            r=js("(()=>{const r=window.esaResidualPattern.analyze('%s',60,114);return {f:r.fit.fitted,e:r.fit.resid,b:r.bins}})()"%scen,"js/residual-pattern-lab.js")
            fig=re.search(r"<figure.*?</figure>",page(DG+rel),re.S).group(0)
            pts=[(float(a),float(b)) for a,b in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)"',fig)];self.assertEqual(len(pts),60)
            lo,hi=min(r["f"]),max(r["f"]);m=max(map(abs,r["e"]))*1.05
            for (cx,cy),f,e in zip(pts,r["f"],r["e"]):
                self.assertLess(abs(cx-(42+(f-lo)*308/(hi-lo))),0.06);self.assertLess(abs(cy-(10+(m-e)*182/(2*m))),0.06)
            b=r["b"];got=("%.2f"%b[0]["sd"],"%.2f"%b[4]["sd"]) if scen=="funnel" else tuple(("%+.2f"%b[i]["mean"]).replace("-","−") for i in (0,2,4))
            self.assertEqual(got,q)
            for s in q:self.assertIn(s,fig)
    def test_logistic_curve(self):
        p=lambda z:1/(1+math.exp(-z));t=page("/modeling/extensions/probability-vs-logit/")
        self.assertEqual(["%.3f"%p(z) for z in (0,1,3,4)],["0.500","0.731","0.953","0.982"])
        self.assertEqual(("%.3f"%(p(1)-p(0)),"%.3f"%(p(4)-p(3))),("0.231","0.029"))
        for s in ("0.500 to 0.731","0.231","0.953 to 0.982","0.029"):self.assertIn(s,t)
        pts=re.search(r'<polyline points="([^"]+)"',t).group(1).split();self.assertEqual(len(pts),61)
        for k,s in enumerate(pts):
            x,y=map(float,s.split(","));z=(k-30)/5
            self.assertLess(abs(x-(42+(z+6)*308/12)),0.06);self.assertLess(abs(y-(12+(1-p(z))*178)),0.06)
    def test_comparison_table_parity(self):
        for rel in (MD,"/ar"+MD):
            m=re.search(r"<h2>(?:A Comparison|8\. مقارنة)</h2>.*?<table>(.*?)</table>",page(rel),re.S)
            self.assertEqual(m.group(1).count('<th scope="row">'),6,rel);self.assertEqual(m.group(1).count("<td>"),12,rel)
        n=[int(v) for v in re.findall(r"<h2>(\d+)\. ",page("/ar"+MD))];self.assertEqual(n,list(range(1,16)))

class DiagnosticsNumbers(unittest.TestCase):
    X=[1,2,3,4,5,6,7,15];Y=[2.1,3.9,6.2,7.8,10.1,12.0,13.9,12.0]
    def test_outlier_and_influence_example(self):
        f=simple_fit(self.X,self.Y);n=8;r=[];t=[];D=[]
        for i in range(n):
            g=simple_fit(self.X[:i]+self.X[i+1:],self.Y[:i]+self.Y[i+1:]);q=math.sqrt(1-f["h"][i])
            r.append(f["e"][i]/f["s"]/q);t.append(f["e"][i]/g["s"]/q)
            D.append(sum((f["b"][0]+f["b"][1]*x-g["b"][0]-g["b"][1]*x)**2 for x in self.X)/2/f["s"]**2)
            self.assertAlmostEqual(t[i],r[i]*math.sqrt((n-3)/(n-2-r[i]**2)),places=6)
        w=simple_fit(self.X[:7],self.Y[:7]);m=lambda v:("%.2f"%v).replace("-","−")
        ot,it=page(DG+"outliers/"),page(DG+"influence/")
        for i in (0,6,7):
            row='<tr><th scope="row">%d</th><td>%s</td><td>%.3f</td><td>%s</td><td>%s</td></tr>'%(self.X[i],m(f["e"][i]),f["h"][i],m(r[i]),m(t[i]))
            self.assertIn(row,ot)
        self.assertEqual(sorted(range(n),key=lambda i:-abs(f["e"][i]))[2],7)
        for a,b in ((f["b"][0],w["b"][0]),(f["b"][1],w["b"][1]),(f["s"],w["s"])):self.assertIn("<td>%.3f</td><td>%.3f</td>"%(a,b),it)
        self.assertIn("ŷ = %.3f + %.3fx"%tuple(f["b"]),ot)
        self.assertEqual(("%.2f"%D[7],"%.2f"%max(D[:7]),"%.3f"%f["h"][7]),("13.37","0.29","0.817"))
        for s in ("13.37","0.29","0.817","−3.26"):self.assertIn(s,it)
    def test_leverage_example(self):
        x=list(range(20,41,2))+[95];h=simple_fit(x,[0.0]*11+[1.0])["h"];t=page(DG+"leverage/")
        self.assertEqual(len(x),12);self.assertAlmostEqual(sum(h),2,places=9)
        self.assertEqual(("%.2f"%(sum(x)/12),"%.3f"%h[-1],"%.3f"%min(h),"%.3f"%max(h[:-1])),("35.42","0.906","0.083","0.138"))
        for s in ("35.42","0.906","0.083","0.138","0.167","0.333","1/n"):self.assertIn(s,t)
    def test_formula_lengths_and_wording(self):
        for rel in (DG+"heteroscedasticity/",DG+"nonlinearity/",DG+"residuals/",DG+"outliers/",DG+"leverage/"):
            b=blocks(page(rel));self.assertTrue(b,rel)
            for v in b:self.assertLessEqual(len(v),70,(rel,v))
        self.assertNotIn("changes only the scale",page(SH+"standardization-when-and-when-not/"));self.assertNotIn("Only the scale changes",page(SH+"z-scores/"))

class ArabicShape(unittest.TestCase):
    def test_pairs_front_matter_hreflang_home(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for s in LESSONS:
            with self.subTest(slug=s):
                en,ar=SH+s+"/","/ar"+SH+s+"/";fe,fa=front(en),front(ar)
                self.assertIn("- id: %s\n  en: %s\n  ar: %s\n"%(s,en,ar),y)
                self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"],fe["permalink"]),(s,s,"ar",ar,en))
                self.assertEqual((fe["learning_resource"],fa["learning_resource"]),("true","true"))
                self.assertTrue(70<=len(fa["description"])<=200,len(fa["description"]))
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%s,layout);self.assertIn('hreflang="ar" href="{{ site.url }}%s"'%ar,layout)
                self.assertIn('href="%s" lang="ar" dir="rtl" hreflang="ar"'%ar,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page(ar))
        order=[home.index('<p><a href="/ar%s%s/">'%(SH,s)) for s in ("normal-distribution-concept",)+LESSONS];self.assertEqual(order,sorted(order))
    def test_formula_and_number_parity(self):
        for s in LESSONS:
            en,ar=page(SH+s+"/"),page("/ar"+SH+s+"/");self.assertEqual(blocks(en),blocks(ar),s)
            for b in re.findall(r"\\\[.*?\\\]",ar,re.S):self.assertIn('<div class="esa-math-ltr">\n'+b,ar)
        vals={"empirical-rule":("68.27%","95.45%","99.73%","1.96","57.7%","81.8%","95.9%","98.6%","95.4%","1.4%","0.27%","88.9%","75%","32%","0.3%","1 − 1/k²"),
              "z-scores":("1,200","2.1","1.3","$5,000","2.85","n = 11","2.26","33.1","10, 11, 12, 13, 14, 15, 100","42, 79–80"),
              "standardization-when-and-when-not":("85","760","3.2","180 mmHg"),"shape-in-reporting":("$52,000","$27,000","$44,000","$71,000")}
        for s,vs in vals.items():
            en,ar=text(page(SH+s+"/")),text(page("/ar"+SH+s+"/"))
            for v in vs:self.assertIn(v,en,(s,v));self.assertIn(v,ar,(s,v))
    def test_chain(self):
        a="/ar"+SH;c=("normal-distribution-concept",)+LESSONS
        for p,q in zip(c,c[1:]):self.assertIn('href="%s%s/"'%(a,q),page(a+p+"/"));self.assertIn('href="%s%s/"'%(a,p),page(a+q+"/"))
        self.assertIn('href="/ar/descriptive/reporting/"',page(a+"shape-in-reporting/"))  # Batch #130 translated the Reporting unit

if __name__=="__main__":unittest.main()
