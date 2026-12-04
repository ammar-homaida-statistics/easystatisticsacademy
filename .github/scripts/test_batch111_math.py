"""Batch #111: Descriptive fixes (boxplot fences restored, class-width example), the new
train/test error explorer checked against frozen NumPy 2.5.3 least squares and SciPy 1.18.1
quad references plus closed forms and a frozen 1000-seed Monte Carlo, three Arabic Block 6
lessons, the first Arabic Modeling lesson (adjusted R-squared with the bilingual explorer),
their pairs, hreflang branches, home links and the Arabic chain."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/train-test-error-lab.js"
MFP="js/model-fit-penalty-lab.js"
B6="/inference/interpretation-reporting/"
ADJ="/modeling/model-fit-comparison/adjusted-r-squared/"
TT="/modeling/model-fit-comparison/train-vs-test/"
NEW_B6=("reporting-results-clear-language","tables-figures-and-visual-communication","reproducibility-and-analysis-checklist")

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

# Frozen references: NumPy 2.5.3 lstsq on the monomial design (training MSE, holdout MSE,
# 5-fold CV MSE) and sigma^2 + 0.5*quad((sin(pi x) - fit)^2, -1, 1) from SciPy 1.18.1,
# computed from the data and split the explorer generates. Columns: train, test, cv, truth.
REF={
 (30,0.3,111,1):[[0.527119255683,0.711285495623,0.603105154874,0.600935596281],[0.266702593747,0.34243165105,0.341217139651,0.305687685691],[0.26669979498,0.343247666835,0.343652277722,0.305741587859],[0.0980698065216,0.0411870691013,0.0984641645656,0.102057059175],[0.090743839404,0.0444047557158,0.105777705815,0.110260103167],[0.0888228123683,0.0391257218342,0.106238745064,0.101417985992],[0.0858310833284,0.0618739606853,0.116652433593,0.108148952219],[0.0781499380267,0.245112467144,0.128501781113,0.27151084377],[0.071643790787,1.08721422543,0.139500841094,1.17230393344]],
 (20,0.05,1,7):[[0.334345186053,0.424363195883,0.380976104688,0.527489420214],[0.223180249093,0.252886144894,0.281038973675,0.282427642542],[0.219679139302,0.241838060544,0.449085773266,0.276230889849],[0.00685960979902,0.0210121395691,0.032162686449,0.0106455791749],[0.00552194072587,0.0126160079132,0.110067085525,0.0110168102145],[0.000767792832148,0.00295393141853,0.00649421856195,0.00464272692392],[0.000708535958182,0.00304006446956,0.00270448215281,0.00533452547845],[0.000539188001465,0.00519036078072,0.555650537442,0.00599003924719],[0.000218495084421,0.00623980416162,0.651914244141,0.0127638680338]],
}

class TrainTestLab(unittest.TestCase):
    def test_matches_numpy_and_scipy(self):
        for (n,s,seed,sp),ref in REF.items():
            r=js("window.esaTrainTest.curves(window.esaTrainTest.simulate(%d,%r,%d),%r,%d).rows"%(n,s,seed,s,sp))
            for d,(q,e) in enumerate(zip(r,ref)):
                for k,v in zip(("train","test","cv"),e[:3]):
                    with self.subTest(case=(n,s,seed,sp),deg=d,col=k):
                        self.assertLess(abs(q[k]-v)/v,1e-9)
                with self.subTest(case=(n,s,seed,sp),deg=d,col="truth"):
                    self.assertLess(abs(q["truth"]-e[3])/e[3],1e-7)  # Simpson (2000 intervals) vs quad

    def test_defaults_choices_and_split_variability(self):
        a=js("window.esaTrainTest.analyze(30,0.3,111,1)")
        self.assertEqual((a["nTrain"],a["nTest"]),(22,8))
        self.assertEqual([a["rows"][a["best"][k]]["deg"] for k in ("train","test","cv","truth")],[8,5,3,5])
        self.assertEqual(a["hold"],[0,4,1,28,23,35,8,1,0]);self.assertEqual(a["cvc"],[0,0,0,19,55,25,1,0,0])
        self.assertEqual(sum(a["hold"]),100);self.assertEqual(sum(a["cvc"]),100)
        tr=[q["train"] for q in a["rows"]]
        self.assertTrue(all(x>=y-1e-15 for x,y in zip(tr,tr[1:])))  # nested fits: training MSE never rises
        self.assertTrue(all(q["truth"]>0.09 for q in a["rows"]))   # true error >= sigma^2

    def test_closed_forms_and_helpers(self):
        # Zero curve: sigma^2 + (1/2) * integral of sin^2(pi x) over [-1,1] = sigma^2 + 1/2.
        self.assertAlmostEqual(js("window.esaTrainTest.trueError([0],0.3)"),0.09+0.5,places=12)
        # Legendre recurrence vs explicit P2, P3, P8 at x = 0.37.
        x=0.37;v=js("window.esaTrainTest.legendre(0.37,8)")
        self.assertAlmostEqual(v[2],(3*x*x-1)/2,places=14);self.assertAlmostEqual(v[3],(5*x**3-3*x)/2,places=14)
        p8=(6435*x**8-12012*x**6+6930*x**4-1260*x**2+35)/128
        self.assertAlmostEqual(v[8],p8,places=13)
        # Exact fit of a polynomial through noise-free points recovers it (degree 3).
        b=js("window.esaTrainTest.fit([-0.9,-0.5,-0.1,0.2,0.6,0.95],[-0.9,-0.5,-0.1,0.2,0.6,0.95].map(x=>1-2*x+0.5*x*x*x),3)")
        self.assertAlmostEqual(js("window.esaTrainTest.predict(%s,0.3)"%json.dumps(b)),1-0.6+0.5*0.027,places=12)
        perm=js("window.esaTrainTest.permutation(57,13)");self.assertEqual(sorted(perm),list(range(57)))
        for bad in ((19,0.3,1,1),(201,0.3,1,1),(30,0.04,1,1),(30,2.01,1,1),(30,0.3,0,1),(30,0.3,1,1000000),(30.5,0.3,1,1)):
            with self.subTest(bad=bad):self.assertFalse(js("window.esaTrainTest.valid(%r,%r,%r,%r)"%bad))
        self.assertIsNotNone(js("window.esaTrainTest.analyze(20,2,999999,999999)"))
        self.assertIsNotNone(js("window.esaTrainTest.analyze(200,0.05,1,1)"))

    def test_monte_carlo_summary(self):
        # Seeds 1..1000, n=30, sigma=0.3, split seed 1 (the figures quoted on the page).
        mc=js("""(()=>{const T=window.esaTrainTest,D=9,R=1000,tru=Array(D).fill(0),pH=Array(D).fill(0),pC=Array(D).fill(0),t3=[],c3=[];let rH=0,rC=0;
for(let s=1;s<=R;s++){const c=T.curves(T.simulate(30,0.3,s),0.3,1);c.rows.forEach((q,i)=>tru[i]+=q.truth/R);pH[c.best.test]++;pC[c.best.cv]++;
const b=c.rows[c.best.truth].truth;rH+=(c.rows[c.best.test].truth-b)/R;rC+=(c.rows[c.best.cv].truth-b)/R;t3.push(c.rows[3].test);c3.push(c.rows[3].cv);}
const sd=a=>{const m=a.reduce((x,y)=>x+y,0)/a.length;return Math.sqrt(a.reduce((x,y)=>x+(y-m)**2,0)/(a.length-1));};
return {tru,pH,pC,rH,rC,s3:[sd(t3),sd(c3)]};})()""")
        tru=mc["tru"];self.assertEqual(tru.index(min(tru)),3);self.assertAlmostEqual(tru[3],0.122,delta=5e-4)
        self.assertGreater(tru[0],tru[1]);self.assertGreater(tru[5],tru[3])  # U-shape
        self.assertEqual(mc["pH"][3],320);self.assertEqual(mc["pC"][3],572)
        self.assertAlmostEqual(mc["rH"],0.32,delta=5e-3);self.assertAlmostEqual(mc["rC"],0.12,delta=5e-3)
        self.assertAlmostEqual(mc["s3"][0],0.105,delta=5e-4);self.assertAlmostEqual(mc["s3"][1],0.042,delta=5e-4)
        self.assertAlmostEqual(mc["s3"][0]/mc["s3"][1],2.5,delta=0.05)

    def test_train_vs_test_page(self):
        t=page(TT)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        self.assertLess(t.index("</h1>"),t.index("{% include lab-noscript.html %}"))
        self.assertEqual(t.count('<script src="/js/train-test-error-lab.js" defer></script>'),1)
        for i in ("n","sigma","seed","split","run","new","reset","status","chart","table","var"):self.assertIn('id="esa-tt-%s"'%i,t)
        for s in ("test MSE of 0.039","true expected error of that fit is 0.101","CV MSE 0.099","true error of 0.102",
                  "from degree 1 to degree 7","between degrees 3 and 6","minimum at degree 3 (0.122)","32% of the datasets",
                  "for 57%","0.32 above","0.12 for cross-validation","SD 0.105 against 0.042","The Generalization Gap"):
            self.assertIn(s,t)
        self.assertNotIn("<h2>Generalization Error</h2>",t)
        lab=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',lab)

class DescriptiveFixes(unittest.TestCase):
    def test_boxplot_fences_restored(self):
        t=page("/descriptive/visualization/boxplots/")
        self.assertIn("\\[\n    \\text{Lower fence} = Q_1 - 1.5 \\times \\text{IQR}\n    \\]",t)
        self.assertIn("\\[\n    \\text{Upper fence} = Q_3 + 1.5 \\times \\text{IQR}\n    \\]",t)
        q1,q3=7.5,16;iqr=q3-q1
        self.assertEqual((q1-1.5*iqr,q3+1.5*iqr),(-5.25,28.75))
        self.assertIn("7.5 − 1.5 × 8.5 = −5.25 and 16 + 1.5 × 8.5 = 28.75",t)
        self.assertEqual(re.findall(r'lie beyond:\s*</p>\s*<p>',t),[])
        self.assertNotIn("min-width:300px",t)  # the SPSS figure no longer widens a 320 px screen

    def test_class_width_example(self):
        t=page("/descriptive/tabular-summaries/grouped-frequency-tables/")
        self.assertEqual(t.count("Formula:"),1)
        self.assertIn("width = 79.5 − 69.5 = 10",t);self.assertNotIn("width ≈ 10",t)

class ArabicPages(unittest.TestCase):
    def test_pairs_hreflang_and_home(self):
        P=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        items=[(s,B6+s+"/") for s in NEW_B6]+[("adjusted-r-squared",ADJ)]
        for pid,en in items:
            with self.subTest(pid=pid):
                self.assertEqual(P[pid],{"en":en,"ar":"/ar"+en})
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%pid,layout)
                self.assertIn('href="/ar%s"'%en,home)
                ar=page("/ar"+en);eng=page(en)
                for t in (ar,eng):
                    self.assertIn("learning_resource: true",t);self.assertIn("translation_pair: "+pid,t)
                self.assertIn("lang: ar",ar);self.assertIn("permalink: /ar"+en,ar)
                self.assertIn('<a href="/ar%s" lang="ar" dir="rtl" hreflang="ar">'%en,eng)
                self.assertIn('href="%s" lang="en" dir="ltr">English version</a>'%en,ar)
        i=[home.index('href="/ar'+B6+s+'/"') for s in ("multiple-testing-and-false-positives",)+NEW_B6]
        self.assertEqual(i,sorted(i))

    def test_arabic_chain(self):
        mt=page("/ar"+B6+"multiple-testing-and-false-positives/")
        self.assertIn('href="/ar'+B6+'reporting-results-clear-language/"',mt)
        self.assertNotIn('href="'+B6+'reporting-results-clear-language/"',mt)
        chain=("multiple-testing-and-false-positives",)+NEW_B6
        for prev,cur,nxt in zip(chain,chain[1:],chain[2:]+("",)):
            t=page("/ar"+B6+cur+"/")
            with self.subTest(cur=cur):
                self.assertIn('href="/ar'+B6+prev+'/">→ السابق:',t)
                if nxt:self.assertIn('<a class="btn" href="/ar'+B6+nxt+'/">التالي:',t)
        self.assertIn('href="/inference/assumptions-robustness/" hreflang="en"',page("/ar"+B6+"reproducibility-and-analysis-checklist/"))

    def test_arabic_content_parity(self):
        rep=page("/ar"+B6+"reporting-results-clear-language/")
        for s in ("t = 2.73, df = 118, p = 0.007","(1.3, 7.1)","42.387164","Mean ≈ 42.4"):self.assertIn(s,rep)
        self.assertAlmostEqual(4.2-1.3,7.1-4.2,places=12)
        tab=page("/ar"+B6+"tables-figures-and-visual-communication/")
        for s in ("A = 7.2","B = 6.5","C = 8.1","يبدأ من الصفر"):self.assertIn(s,tab)
        rp=page("/ar"+B6+"reproducibility-and-analysis-checklist/")
        self.assertIn("قابلية إعادة الإنتاج",rp);self.assertIn("التكرار",rp)
        for s in NEW_B6:
            ar=page("/ar"+B6+s+"/");en=page(B6+s+"/")
            with self.subTest(s=s):
                self.assertEqual(ar.count("<h2>"),en.count("<h2>"))
                self.assertEqual(ar.count("<li>"),en.count("<li>"))

    def test_arabic_adjusted_r_squared(self):
        t=page("/ar"+ADJ);en=page(ADJ)
        self.assertIn("math: true",t)
        self.assertIn('<div class="esa-math-ltr">\n\\[\nR^2_{\\text{adj}} = 1 - (1 - R^2)\\,\\frac{n - 1}{n - p - 1}\n\\]\n</div>',t)
        self.assertIn('<div class="concept-box" id="esa-mfp-lab" aria-labelledby="esa-mfp-title" data-locale="ar"',t)
        for i in ("n","k","seed","run","new","reset","status","chart","table"):self.assertIn('id="esa-mfp-%s"'%i,t)
        self.assertEqual(t.count('<script src="/js/model-fit-penalty-lab.js" defer></script>'),1)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertLess(t.index("</h1>"),t.index("{% include lab-noscript.html %}"))
        for s in ("n = 49, p = 3","1 − 0.30 × 48/45 = 0.68","0.659","0.833","p = 9","23%","57%","86%","|t| &gt; 1"):self.assertIn(s,t)
        # Model comparison table (A: p=3, R2 .72, adj .70; B: p=8, R2 .74, adj .68) is consistent with n = 46.
        adj=lambda r2,n,p:1-(1-r2)*(n-1)/(n-p-1)
        self.assertEqual((round(adj(.72,46,3),2),round(adj(.74,46,8),2)),(0.70,0.68))
        self.assertIn("never decreases when additional predictors are added",en)
        self.assertNotIn("R-squared increases whenever additional predictors are added",en)
        lab=(ROOT/MFP).read_text(encoding="utf-8");self.assertIn("المعدَّل",lab);self.assertNotIn("المعدّل",lab)
        self.assertIn('href="/ar'+ADJ+'"',(ROOT/"ar/index.md").read_text(encoding="utf-8"))

if __name__=="__main__":unittest.main()
