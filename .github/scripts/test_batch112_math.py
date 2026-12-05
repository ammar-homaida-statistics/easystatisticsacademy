"""Batch #112: uncertainty-reporting fixes (error-bar types, overlap rules, a fuller reporting
example) in English and Arabic, the corrected IQR resistance example, five new Arabic lessons
(train vs test, R-squared, overfitting, variance, IQR) with their pairs, hreflang branches,
home links and chains, and the new residual-plot pattern explorer checked against frozen
statsmodels 0.15.0 / NumPy 2.5.3 / SciPy 1.18.1 references and a frozen 1000-seed Monte Carlo."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/residual-pattern-lab.js"
B6="/inference/interpretation-reporting/"
RR=B6+"reporting-results-clear-language/"
TF=B6+"tables-figures-and-visual-communication/"
MF="/modeling/model-fit-comparison/"
RP="/modeling/diagnostics/residual-plots/"
NEW={"train-vs-test":MF+"train-vs-test/","model-fit-r-squared":MF+"r-squared/","overfitting":MF+"overfitting/",
     "descriptive-variance":"/descriptive/spread/variance/","interquartile-range":"/descriptive/spread/interquartile-range/"}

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

# Frozen references (SciPy 1.18.1).
T975_24=2.0638985616280245
T975_118=1.980272249272974
P_T273_118=0.00730418853828158
Z975=1.959963984540054
CHI2_SF1={0.01:0.920344325445942,0.5:0.47950012218695337,1:0.31731050786291115,2:0.15729920705028105,
          3.841458820694124:0.04999999999999989,6.634896601021214:0.010000000000000005,10:0.001565402258002549,
          30:4.3204630578274955e-08,80:3.744097384202887e-19}
# statsmodels 0.15.0 OLS and het_breuschpagan(robust=True) on the data the explorer generates.
# Columns: b0, b1, R^2, residual SD sqrt(SSE/(n-2)), LM, p.
REF={
 ("linear",60,112):[2.29609219139667,0.44883414396788524,0.5619398574680311,1.0610870607931258,4.83593560110569,0.0278725131282119],
 ("linear",20,7):[1.800688307033933,0.5429664756638855,0.6812157317510867,1.0557471938859795,3.568696884539746,0.05887849873295711],
 ("linear",500,3):[2.179530062963554,0.47240976816714453,0.645225207357647,0.9951787577990855,0.019011348695530117,0.8903339550954369],
 ("curved",60,112):[3.236075727537541,0.4700753650380794,0.42999557877702865,1.4491648405494724,6.5327135429930845,0.010590826853035475],
 ("curved",20,7):[2.8898918626636547,0.551115908851149,0.4806700138963398,1.6282532225515194,0.06703561598260466,0.7957028527112856],
 ("curved",500,3):[3.4625540913517923,0.4570006783072649,0.42350440846859105,1.5147724090264425,0.10522544849023152,0.7456467842932942],
 ("funnel",60,112):[2.311706695593257,0.43141182597257643,0.27581897495981167,1.871745191728097,12.4202339890264,0.0004247070229820827],
 ("funnel",20,7):[1.8016967621646365,0.5596549232950685,0.4216687663602394,1.8629609411125394,6.5853611824314235,0.010282075202924795],
 ("funnel",500,3):[2.106610593280879,0.47962633272661964,0.4148440067840541,1.6182959653428675,75.41200215855159,3.820605096518131e-18],
 ("heavy",60,112):[2.1510666624326364,0.49193908597808134,0.5358222555426753,1.2259882062562768,0.20229297002379187,0.6528763579986039],
 ("heavy",20,7):[1.6963636915406388,0.5886024093912982,0.8521736243099994,0.6968106341008806,3.7705022634154783,0.0521639668797782],
 ("heavy",500,3):[2.030505766645477,0.5024632908936661,0.6468701230830636,1.054689293361835,1.4546446807094382,0.22778413396177757],
 ("linear",60,114):[2.00566035045554,0.5353435802176838,0.6936422307805968,1.1275936399671966,0.19807621478356907,0.656278171569624],
 ("curved",60,114):[3.5256163710153974,0.5226071981971232,0.5445487858367009,1.5147859029584645,0.015151523224545826,0.9020346232870503],
 ("funnel",60,114):[2.095235913640464,0.5507433405893496,0.4601795344165265,1.8905301573388438,15.031829494353207,0.00010571311455385579],
 ("heavy",60,114):[1.5293687196276498,0.5743211205937544,0.6516821665796897,1.3307548481919318,0.020944337270212277,0.8849306959205112],
}
# Frozen Monte Carlo, seeds 1..1000, n = 60: Breusch-Pagan rejections at 5%, and datasets whose
# outer-fifth mean residual exceeds the middle-fifth mean residual.
MC={"linear":(44,486),"curved":(35,1000),"funnel":(979,491),"heavy":(45,505)}

class ReportingFixes(unittest.TestCase):
    def test_error_bar_numbers(self):
        sd,n=10,25;se=sd/math.sqrt(n)
        self.assertEqual(se,2.0)
        self.assertAlmostEqual(T975_24*se,4.127797123256049,12)
        self.assertEqual(f"{T975_24:.3f}","2.064");self.assertEqual(f"{T975_24*se:.2f}","4.13")
        self.assertGreater(sd/se,4)   # the longest (SD) bar is more than four times the shortest (SE)
        self.assertEqual(f"{Z975*math.sqrt(2):.2f}","2.77");self.assertEqual(f"{2*Z975:.2f}","3.92")
        overlap=(2*Z975-Z975*math.sqrt(2))/Z975
        self.assertAlmostEqual(overlap,2-math.sqrt(2),12);self.assertGreater(overlap,0.5)
        # p when 95% CIs just touch (difference 3.92 SE) and when SE bars just touch (2 SE).
        p_ci=math.erfc(2*Z975/math.sqrt(2)/math.sqrt(2));p_se=math.erfc(2/math.sqrt(2)/math.sqrt(2))
        self.assertEqual(f"{p_ci:.3f}","0.006");self.assertEqual(f"{p_se:.2f}","0.16")
        for rel in (TF,"/ar"+TF):
            t=page(rel)
            for s in ("2.064","4.13","2.77","3.92","0.006","0.16"):
                with self.subTest(page=rel,s=s):self.assertIn(s,t)
        self.assertIn("Always Say What the Error Bars Show",page(TF))
        self.assertIn("Overlap Is Not a Significance Test",page(TF))
        self.assertIn("صرِّح دائمًا بما تمثّله أشرطة الخطأ",page("/ar"+TF))
        self.assertIn("التداخل ليس اختبار دلالة",page("/ar"+TF))

    def test_better_reporting_example(self):
        t=2.73;n=60;se=4.0/t;sp=se/math.sqrt(2/n)
        lo,hi=4.0-T975_118*se,4.0+T975_118*se
        self.assertEqual((f"{lo:.1f}",f"{hi:.1f}"),("1.1","6.9"))
        self.assertEqual(f"{4.0/sp:.2f}","0.50");self.assertEqual(f"{sp:.1f}","8.0")
        self.assertEqual(f"{P_T273_118:.3f}","0.007")
        en=page(RR);ar=page("/ar"+RR)
        self.assertIn("95% CI 1.1 to 6.9, Cohen's d = 0.50 (pooled SD ≈ 8.0), t(118) = 2.73, p = 0.007",en)
        for s in ("من 1.1 إلى 6.9","لكوهين = 0.50","t(118) = 2.73, p = 0.007","n = 60"):
            with self.subTest(s=s):self.assertIn(s,ar)
        self.assertNotIn("scored higher on average than those receiving",en)

class IqrResistance(unittest.TestCase):
    @staticmethod
    def halves(d):
        d=sorted(d);n=len(d);h=n//2;lo,hi=d[:h],d[h+n%2:]
        med=lambda a:(a[(len(a)-1)//2]+a[len(a)//2])/2
        return med(lo),med(hi)
    def test_example_matches_convention(self):
        a=[10,11,12,13,14,15,16,17,18];b=a[:-1]+[100]
        self.assertEqual(self.halves(a),(11.5,16.5));self.assertEqual(self.halves(b),(11.5,16.5))
        self.assertEqual((max(a)-min(a),max(b)-min(b)),(8,90))
        self.assertEqual(self.halves([10,11,12,13,14])[1],13.5);self.assertEqual(self.halves([10,11,12,13,100])[1],56.5)
        self.assertEqual(self.halves([2,4,6,8,10,12,14,16,18]),(5,15))
        for rel in ("/descriptive/spread/interquartile-range/","/ar/descriptive/spread/interquartile-range/"):
            t=page(rel)
            for s in ("10, 11, 12, 13, 14, 15, 16, 17, 100","11.5","16.5","56.5"):
                with self.subTest(page=rel,s=s):self.assertIn(s,t)
            self.assertEqual(len(re.findall(r"\\\[",t)),2)
        self.assertNotIn("the IQR changes very little",page("/descriptive/spread/interquartile-range/"))

class NewArabicLessons(unittest.TestCase):
    def test_pairs_hreflang_home_and_links(self):
        P=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        ids=[m.group(1) for m in re.finditer(r'^- id:\s*(\S+)\s*$',(ROOT/"_data/translations.yml").read_text(encoding="utf-8"),re.M)]
        self.assertEqual(len(ids),len(set(ids)))
        for pid,en in NEW.items():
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
                self.assertEqual(ar.count("<h1>"),1)
                # Every display formula on an Arabic page sits inside an LTR wrapper.
                for m in re.finditer(r"\\\[",ar):
                    self.assertGreater(ar.rfind('esa-math-ltr',0,m.start()),ar.rfind('</div>',0,m.start()))
        i=[home.index('href="/ar'+MF+s+'/"') for s in ("r-squared","adjusted-r-squared","overfitting","train-vs-test")]
        self.assertEqual(i,sorted(i))

    def test_arabic_chains(self):
        adj=page("/ar"+MF+"adjusted-r-squared/")
        self.assertIn('<a class="btn btn-outline" href="/ar'+MF+'r-squared/">→ السابق: معامل التحديد R²</a>',adj)
        self.assertIn('<a class="btn" href="/ar'+MF+'overfitting/">التالي: فرط الملاءمة ←</a>',adj)
        self.assertNotIn("(English)",adj.split('<div class="lesson-nav">')[1])
        self.assertIn('href="/ar'+MF+'adjusted-r-squared/">التالي: معامل التحديد المعدَّل ←</a>',page("/ar"+MF+"r-squared/"))
        self.assertIn('href="/ar'+MF+'adjusted-r-squared/">→ السابق: معامل التحديد المعدَّل</a>',page("/ar"+MF+"overfitting/"))
        self.assertIn('href="/ar/descriptive/spread/variance/">التالي: التباين ←</a>',page("/ar/descriptive/spread/interquartile-range/"))
        v=page("/ar/descriptive/spread/variance/")
        self.assertIn('href="/ar/descriptive/spread/interquartile-range/">→ السابق: المدى الربيعي</a>',v)
        self.assertIn('href="/ar/descriptive/spread/standard-deviation/">التالي: الانحراف المعياري ←</a>',v)
        sd=page("/ar/descriptive/spread/standard-deviation/")
        self.assertEqual(sd.count('href="/ar/descriptive/spread/variance/">→ السابق: التباين</a>'),2)
        self.assertNotIn("Previous: Variance (English)",sd)

    def test_arabic_labs_reuse_ids(self):
        tt=page("/ar"+MF+"train-vs-test/")
        self.assertIn('id="esa-tt-lab" aria-labelledby="esa-tt-title" data-locale="ar"',tt)
        self.assertEqual(tt.count('<script src="/js/train-test-error-lab.js" defer></script>'),1)
        for i in ("n","sigma","seed","split","run","new","reset","status","chart","table","var"):self.assertIn('id="esa-tt-%s"'%i,tt)
        ov=page("/ar"+MF+"overfitting/");en=page(MF+"overfitting/")
        for i in ("lab","degree","reset","status","plot","title"):self.assertIn('id="esa-overfit-%s"'%i,ov)
        for t in (tt,ov,en,page(RP)):self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        for s in ("0.22750","0.00185","0.04688","0.10251"):
            with self.subTest(s=s):self.assertIn(s,ov);self.assertIn(s,en)
        self.assertIn('"الدرجة "+d+" · متوسط مربعات خطأ التدريب: "',ov)
        # The Arabic inline copy keeps the English fitting code byte for byte apart from strings.
        strip=lambda t:re.sub(r'"[^"\n]*"',"",t.split("<script>\n(function(){",1)[1].split("</script>",1)[0])
        self.assertEqual(strip(ov),strip(en))

    def test_overfitting_numbers_closed_form(self):
        train=[(-1,.8),(-.7,.4),(-.45,.1),(-.15,-.4),(.15,.2),(.45,.7),(.7,.5),(1,1.3)]
        test=[(-.9,.2),(-.6,.1),(-.3,-.1),(.3,.4),(.6,.8),(.9,.9)]
        def fit(d):
            A=[[sum(x**(i+j) for x,_ in train) for j in range(d+1)] for i in range(d+1)];b=[sum(y*x**i for x,y in train) for i in range(d+1)]
            n=d+1
            for k in range(n):
                p=max(range(k,n),key=lambda r:abs(A[r][k]));A[k],A[p]=A[p],A[k];b[k],b[p]=b[p],b[k]
                for r in range(n):
                    if r!=k:
                        f=A[r][k]/A[k][k];A[r]=[a-f*c for a,c in zip(A[r],A[k])];b[r]-=f*b[k]
            return [b[i]/A[i][i] for i in range(n)]
        mse=lambda c,pts:sum((sum(v*x**i for i,v in enumerate(c))-y)**2 for x,y in pts)/len(pts)
        tr=[mse(fit(d),train) for d in range(7)];te=[mse(fit(d),test) for d in range(7)]
        self.assertEqual([f"{v:.5f}" for v in (tr[0],tr[6],te[3],te[5])],["0.22750","0.00185","0.04688","0.10251"])
        self.assertTrue(all(a>b for a,b in zip(tr,tr[1:])))
        self.assertEqual(min(range(7),key=lambda d:te[d]),3)

    def test_r_squared_qualifiers(self):
        en=page(MF+"r-squared/")
        self.assertIn("In least-squares fitting, adding predictors",en)
        self.assertIn("(for a least-squares model with an intercept, on the data used to fit it)",en)
        self.assertIn("Without an intercept, or on new data",en)

class ResidualPatternLab(unittest.TestCase):
    def test_matches_statsmodels(self):
        for (sc,n,seed),ref in REF.items():
            r=js('(a=>[a.fit.b0,a.fit.b1,a.fit.r2,a.fit.s,a.bp.lm,a.bp.p])(window.esaResidualPattern.analyze(%s,%d,%d))'%(json.dumps(sc),n,seed))
            for k,(v,e) in enumerate(zip(r,ref)):
                with self.subTest(case=(sc,n,seed),col=k):
                    self.assertLess(abs(v-e),1e-9*max(1,abs(e)) if k<5 else 1e-8*e)

    def test_chi_square_tail(self):
        got=js("[%s].map(q=>window.esaResidualPattern.chi2sf1(q))"%",".join(repr(q) for q in CHI2_SF1))
        for (q,e),v in zip(CHI2_SF1.items(),got):
            with self.subTest(q=q):self.assertLess(abs(v-e)/e,1e-12)
        self.assertEqual(js("window.esaResidualPattern.chi2sf1(0)"),1)

    def test_bins_validation_and_edges(self):
        R="window.esaResidualPattern"
        b=js("%s.analyze('funnel',63,5).bins.map(g=>g.count)"%R)
        self.assertEqual(b,[12,13,12,13,13]);self.assertEqual(sum(b),63)
        for args in ("'linear',19,1","'linear',501,1","'linear',60,0","'linear',60,1000000","'linear',60.5,1","'quadratic',60,1","'linear',NaN,1"):
            with self.subTest(args=args):self.assertIsNone(js("%s.analyze(%s)"%(R,args)))
        self.assertIsNone(js("%s.ols([1,1,1],[1,2,3])"%R))
        z=js("(f=>[f.r2,f.sse])(%s.ols([1,2,3,4],[3,5,7,9]))"%R)
        self.assertAlmostEqual(z[0],1,12);self.assertAlmostEqual(z[1],0,12)
        self.assertEqual(js("%s.breuschPagan([1,2,3,4],[0,0,0,0])"%R),{"lm":0,"p":1})
        d=js("%s.DEFAULTS"%R);self.assertEqual(d,{"scen":"linear","n":60,"seed":114})
        # x is shared across scenarios for a seed; only the errors differ.
        xs=js("%s.SCENARIOS.map(s=>%s.simulate(s,30,9).x[29])"%(R,R));self.assertEqual(len(set(xs)),1)

    def test_monte_carlo_frozen(self):
        got=js('''Object.fromEntries(window.esaResidualPattern.SCENARIOS.map(sc=>{let r=0,u=0;for(let s=1;s<=1000;s++){const a=window.esaResidualPattern.analyze(sc,60,s);if(a.bp.p<0.05)r++;const b=a.bins;if((b[0].mean+b[4].mean)/2-b[2].mean>0)u++;}return [sc,[r,u]];}))''')
        self.assertEqual({k:tuple(v) for k,v in got.items()},MC)

    def test_page_prose_matches_lab(self):
        t=page(RP)
        L=REF[("linear",60,114)];C=REF[("curved",60,114)];F=REF[("funnel",60,114)];H=REF[("heavy",60,114)]
        self.assertIn("ŷ = %.3f + %.3fx with a Breusch–Pagan p-value of %.3f"%(L[0],L[1],L[5]),t)
        self.assertIn("p-value is %.3f"%C[5],t);self.assertIn("LM = %.2f, p &lt; 0.001"%F[4],t);self.assertIn("p = %.3f"%H[5],t)
        bins=js("Object.fromEntries(['curved','funnel'].map(s=>[s,window.esaResidualPattern.analyze(s,60,114).bins]))")
        self.assertIn("+%.2f and +%.2f in the outer fifths against −%.2f in the middle"%(bins["curved"][0]["mean"],bins["curved"][4]["mean"],-bins["curved"][2]["mean"]),t)
        self.assertIn("from %.2f in the lowest fifth to %.2f in the highest"%(bins["funnel"][0]["sd"],bins["funnel"][4]["sd"]),t)
        z=js("(a=>a.fit.resid.map(r=>Math.abs(r/a.fit.s)).sort((p,q)=>q-p).slice(0,3))(window.esaResidualPattern.analyze('heavy',60,114))")
        self.assertGreater(z[1],3);self.assertLess(z[2],3)
        self.assertAlmostEqual(js("Math.max(...(a=>a.fit.resid.map(r=>Math.abs(r/a.fit.s)))(window.esaResidualPattern.analyze('linear',60,114)))"),2.76,2)
        for sc,(r,u) in MC.items():
            self.assertIn("%.1f%%"%(r/10),t)
        self.assertIn("in all 1000 of them",t);self.assertIn("48.6% to 50.5%",t)
        self.assertEqual(t.count('<script src="/js/residual-pattern-lab.js" defer></script>'),1)
        for i in ("scenario","n","seed","run","new","reset","status","chart","stats","bins"):self.assertIn('id="esa-rp-%s"'%i,t)
        self.assertNotIn("<h2>Example of Random Scatter</h2>\n\n    \n",t)
        lab=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',lab)
        self.assertNotIn("innerHTML",lab);self.assertNotIn("fetch(",lab)

if __name__=="__main__":
    unittest.main()
