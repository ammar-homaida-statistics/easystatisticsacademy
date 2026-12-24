"""Batch #131: sampling-bias and running-mean labs, corrections in Inference Foundations, LLN & CLT and Expectation & Variance,
five Common Mistakes lessons, availability of Mathematical Statistics, and Arabic versions of eleven lessons and two hubs.
SciPy 1.x and NumPy references are frozen as constants."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
IF="/inference/foundations/";LLN="/probability/lln-clt/";EV="/probability/expectation-variance/";CM="/applied-statistics/common-mistakes/";MS="/mathematical-statistics/"
LESSONS=("choosing-the-wrong-statistical-test","misinterpreting-p-values","multiple-comparisons-problem","misinterpreting-non-significant-results","overinterpretation-of-results")
EVS=("linearity-of-expectation","variance-rules-and-sums","covariance","correlation","indicator-random-variables","applications-mini-cases")
LLNS=("convergence-intuition","law-of-large-numbers","weak-vs-strong-lln","normal-approximation","inference-bridge")
PAIRS=[EV+s for s in EVS]+[LLN+s for s in LLNS]
phi=lambda z:0.5*math.erfc(-z/math.sqrt(2))

def page(route):return (ROOT/route.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def node(script,name):
    code=("const fs=require('fs'),vm=require('vm');const c={window:{},document:{getElementById:()=>null}};vm.createContext(c);"
          "vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);const L=c.window;console.log(JSON.stringify(%s));"%script)
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js"/name)],check=True,capture_output=True,text=True).stdout)

class SamplingBiasLab(unittest.TestCase):
    F="sampling-bias-lab.js"
    def test_theory(self):
        for z in (-8,-3.5,-3,-1,0,0.3,2,3.1,6):self.assertAlmostEqual(node("L.esaSampBias.phi(%s)"%z,self.F),phi(z),places=13)
        for k,n in ((2,25),(2,100),(2,1000),(1,100),(0.5,100),(10,20)):
            r=node("L.esaSampBias.theory(%s,%s)"%(k,n),self.F);q=0.3*k/(0.3*k+0.7);b=30*(q-0.3);se=math.sqrt((225+900*q*(1-q))/n)
            for key,v in (("share",q),("bias",b),("center",49+b),("se",se),("coverage",phi(1.959964-b/se)-phi(-1.959964-b/se))):self.assertAlmostEqual(r[key],v,places=6)
    def test_simulation(self):
        # NumPy, 20,000 surveys each: coverage 0.7795, 0.376, 0.945, 0.486
        for k,n,cover in ((2,25,0.7795),(2,100,0.376),(1,100,0.945),(0.5,100,0.486)):
            r=node("L.esaSampBias.analyze(%s,%s,131)"%(k,n),self.F);self.assertLess(abs(r["simCoverage"]-cover),4*math.sqrt(cover*(1-cover)/1000)+0.004)
            self.assertLess(abs(r["simCenter"]-r["center"]),4*r["se"]/math.sqrt(1000));self.assertEqual(len(r["shown"]),20)
        self.assertEqual(node("[[0,100,1],[11,100,1],[2,19,1],[2,2001,1],[2,50.5,1],[2,100,0],[NaN,100,1]].map(a=>L.esaSampBias.analyze(...a))",self.F),[None]*7)

class RunningMeanLab(unittest.TestCase):
    F="running-mean-lab.js"
    def test_moments(self):
        for dist,mu,sd in (("coin",0.5,0.5),("exponential",1,1)):
            z=node("Array.from({length:300},(_,i)=>L.esaRunning.analyze('%s',1000,i+1).at[2]).flat()"%dist,self.F);m=sum(z)/900
            self.assertLess(abs(m-mu),4*sd/math.sqrt(1000*900));self.assertAlmostEqual(math.sqrt(sum((x-m)**2 for x in z)/900)/(sd/math.sqrt(1000)),1,delta=0.1)
    def test_cauchy_mean_never_settles(self):
        for i,n in enumerate((10,100,1000)):  # the mean of n Cauchy values is Cauchy: P(|mean| > 1) = 1/2
            z=node("Array.from({length:300},(_,i)=>L.esaRunning.analyze('cauchy',1000,i+1).at[%d]).flat()"%i,self.F);self.assertLess(abs(sum(abs(x)>1 for x in z)/900-0.5),4*0.5/30)
    def test_shape(self):
        r=node("(r=>[r.marks,r.se,r.away,r.paths.map(p=>p[p.length-1][0]),r.at[3].map((v,i)=>v===r.paths[i][r.paths[i].length-1][1])])(L.esaRunning.analyze('coin',10000,131))",self.F)
        self.assertEqual(r[0],[10,100,1000,10000]);self.assertAlmostEqual(r[1][3],0.005);self.assertTrue(0.4<r[2]<0.6);self.assertEqual(r[3:],[[10000]*3,[True]*3])
        self.assertEqual(node("[['coin',99,1],['coin',100001,1],['normal',100,1],['coin',100,0],['toString',100,1]].map(a=>L.esaRunning.analyze(...a))",self.F),[None]*5)

class Corrections(unittest.TestCase):
    def test_old_claims_are_gone(self):
        for route,bad in ((IF+"point-vs-interval-estimation",("every confidence interval is centered","Every confidence interval is centered","Point estimate = Center")),
                          (IF+"standard-error-unit-of-uncertainty",("and therefore a standard error","Every estimator has a standard error")),
                          (IF+"independence-and-random-sampling",("the effective amount of information is smaller than it appears",)),
                          (IF+"sampling-bias-vs-statistical-bias",("entirely different","fundamentally different")),
                          (IF+"estimators-vs-estimates",("x̄ is the estimator",)),(IF+"confidence-vs-significance-preview",("for or against",)),
                          (LLN+"law-of-large-numbers",("Record daily temperatures","tend to cancel each other out")),(LLN+"convergence-intuition",("closer and closer","smaller and smaller")),
                          (LLN+"normal-approximation",("Replace 10 with 10.5",)),(EV+"correlation",("0.7 to 0.9","-0.3 to -0.7")),(EV+"applications-mini-cases",("assets offset one another",))):
            t=text(page(route))
            for b in bad:self.assertNotIn(b,t,route)
    def test_numbers(self):
        t={s:text(page(IF+s)) for s in ("point-vs-interval-estimation","independence-and-random-sampling","sampling-bias-vs-statistical-bias")}
        z=1.959964;n,p=20,0.1;c=(p+z*z/2/n)/(1+z*z/n);h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n)
        self.assertEqual((f"{c-h:.2f} to {c+h:.2f}",f"{c:.2f}"),("0.03 to 0.30","0.16"));self.assertIn("0.03 to 0.30 0.16",t["point-vs-interval-estimation"])
        lo,hi=19*100/32.8523269,19*100/8.9065165;self.assertEqual((f"{lo:.1f} to {hi:.1f}",f"{(lo+hi)/2:.1f}"),("57.8 to 213.3","135.6"));self.assertIn("57.8 to 213.3 135.6",t["point-vs-interval-estimation"])
        for rho,var,worth in ((0.5,"0.75","1.33"),(0,"0.50","2"),(-0.5,"0.25","4")):
            self.assertEqual((f"{(1+rho)/2:.2f}",f"{2/(1+rho):.2f}".rstrip("0").rstrip(".")),(var,worth))
        self.assertAlmostEqual(100/1.9,53,delta=0.5);self.assertAlmostEqual(math.sqrt(0.9),0.95,places=2)
        self.assertEqual((f"{0.6/1.3:.1%}",f"{0.6/1.3*70+0.7/1.3*40:.1f}"),("46.2%","53.8"));self.assertIn("about 37% of the intervals",t["sampling-bias-vs-statistical-bias"])
        pm=lambda k:math.comb(40,k)*0.3**k*0.7**(40-k);s=math.sqrt(8.4);na=text(page(LLN+"normal-approximation"))
        for v,x in ((sum(map(pm,range(11))),"0.309"),(phi(-2/s),"0.245"),(phi(-1.5/s),"0.302"),(s,"2.898")):self.assertEqual(f"{v:.3f}",x);self.assertIn(x,na)
        ap=text(page(EV+"applications-mini-cases"))
        for r,x in ((1,"20.0%"),(0.5,"17.3%"),(0,"14.1%"),(-0.5,"10.0%")):self.assertEqual(f"{20*math.sqrt((1+r)/2):.1f}%",x);self.assertIn(x,ap)

class CommonMistakes(unittest.TestCase):
    def test_hub_and_order(self):
        hub=page(CM);self.assertNotIn("lanned",hub);self.assertEqual(re.findall(r'<h3>\s*<a href="%s([a-z-]+)/">'%CM,hub),list(LESSONS))
        allowed=json.loads(re.search(r"ALLOWED = (\{.*?\});",hub,re.S).group(1));self.assertEqual(list(allowed),[CM+s+"/" for s in LESSONS])
        for s in LESSONS:
            t=page(CM+s);self.assertIn('label: "%s"'%allowed[CM+s+"/"],t);self.assertIn("catch (_)",t)
            for q in re.findall(r"<p>(.*?)</p>",t,re.S):self.assertLess(q.count("$"),2)
        for a,b in zip(LESSONS,LESSONS[1:]):self.assertIn('href="%s%s/">Next: '%(CM,b),page(CM+a));self.assertIn('href="%s%s/">← Previous: '%(CM,a),page(CM+b))
    def test_wrong_test(self):
        t=text(page(CM+LESSONS[0]));rows=[tuple(map(int,r)) for r in re.findall(r"<tr><td>\d+</td><td>(\d+)</td><td>(\d+)</td><td>(\d+)</td></tr>",page(CM+LESSONS[0]))]
        self.assertEqual(len(rows),10);self.assertTrue(all(b-a==d for b,a,d in rows))
        def ms(x):m=sum(x)/len(x);return m,math.sqrt(sum((v-m)**2 for v in x)/(len(x)-1))
        (mb,sb),(ma,sa),(md,sd)=(ms([r[i] for r in rows]) for i in range(3))
        self.assertEqual((f"{md:.1f}",f"{sb:.1f}",f"{sa:.1f}",f"{sd:.1f}"),("4.6","8.3","7.1","2.1"));self.assertEqual((f"{md/(sd/math.sqrt(10)):.2f}",f"{md/math.sqrt((sb**2+sa**2)/10):.2f}"),("6.87","1.34"))
        h=2.262157*sd/math.sqrt(10);self.assertEqual((f"{md-h:.1f}",f"{md+h:.1f}"),("3.1","6.1"))
        # SciPy: p = 7.34e-05 and 0.198. NumPy: pooled 0.1823 / 0.0053, Welch 0.0508 / 0.0499, clusters ignored 0.253, class means 0.0498
        for s in ("18.2% 5.1%","0.5% 5.0%","about 25% of studies","6.87 < 0.001","1.34 0.20"):self.assertIn(s,t)
        self.assertAlmostEqual(math.erfc(math.sqrt(5.0505050505/2)),0.025,places=3)
        tab=[math.comb(9,k)*math.comb(11,10-k)/math.comb(20,10) for k in range(10)];self.assertAlmostEqual(sum(x for x in tab if x<=tab[7]*(1+1e-9)),0.070,places=3)
    def test_p_values(self):
        t=text(page(CM+LESSONS[1]))
        for true,cells in ((100,("80","45","125","36%")),(500,("400","25","425","6%"))):
            tp,fp=0.8*true,0.05*(1000-true);self.assertEqual((f"{tp:.0f}",f"{fp:.0f}",f"{tp+fp:.0f}",f"{fp/(tp+fp):.0%}"),cells)
        for z,x in ((1.959964,0.50),(2.807034,0.80)):self.assertAlmostEqual(phi(z-1.959964)+phi(-z-1.959964),x,delta=0.002)
        for z,p in ((2.05,0.04),(1.88,0.06),(3.1/(3.2/1.959964),0.06)):self.assertAlmostEqual(math.erfc(z/math.sqrt(2)),p,delta=0.003)
        for s in ("1 5% 2 8% 5 14% 10 20%",):self.assertIn(s,t)  # C simulation, 1,000,000 studies: 0.0498 0.0838 0.1434 0.1956
    def test_multiple_comparisons(self):
        t=text(page(CM+LESSONS[2]))
        for k,x in ((1,"5%"),(5,"23%"),(10,"40%"),(20,"64%"),(100,"99.4%")):self.assertEqual(f"{1-0.95**k:.{1 if k==100 else 0}%}",x);self.assertIn("%d %s"%(k,x),t)
        p=[0.001,0.012,0.021,0.040,0.300];holm=0
        while holm<5 and p[holm]<=0.05/(5-holm):holm+=1
        self.assertEqual((sum(x<=0.01 for x in p),holm,max(i+1 for i in range(5) if p[i]<=0.05*(i+1)/5+1e-12)),(1,2,4));self.assertIn("Total ✓ 1 2 4",t)
    def test_non_significant(self):
        t=text(page(CM+LESSONS[3]))
        for d,n,c95,c90,x in ((4.0,20,2.024394,None,"−2.4 to 10.4"),(0.3,400,1.962929,1.646757,"−1.1 to 1.7")):
            se=10*math.sqrt(2/n);self.assertEqual(f"{d-c95*se:.1f} to {d+c95*se:.1f}".replace("-","−"),x);self.assertIn(x,t)
            if c90:self.assertEqual(f"{d-c90*se:.1f} to {d+c90*se:.1f}".replace("-","−"),"−0.9 to 1.5")
        self.assertAlmostEqual(0.905**30,0.05,places=3)
        for s in ("20 34%","50 70%","64 80%","100 94%"):self.assertIn(s,t)  # SciPy noncentral t: 0.338 0.697 0.801 0.940
    def test_overinterpretation(self):
        t=text(page(CM+LESSONS[4]));self.assertEqual(f"{phi(0.4):.0%}","66%");self.assertEqual(130+0.6*30,148)
        groups=re.findall(r"<td>[ABC]</td><td>((?:\d h: \d+(?:, )?)+)</td>",page(CM+LESSONS[4]));self.assertEqual(len(groups),3)
        for g,(h,y) in zip(groups,((2,60),(4,70),(6,80))):
            v=[tuple(map(int,x)) for x in re.findall(r"(\d) h: (\d+)",g)];self.assertEqual((sum(a for a,_ in v)/3,sum(b for _,b in v)/3),(h,y));self.assertEqual([v[1][1]-v[0][1],v[2][1]-v[1][1]],[-2,-2])
        self.assertIn("ecological fallacy",t)

class MathematicalStatistics(unittest.TestCase):
    def test_blocks_are_available(self):
        hubs=sorted((ROOT/"mathematical-statistics").glob("*/index.md"));self.assertEqual(len(hubs),7);self.assertEqual(len(list((ROOT/"mathematical-statistics").glob("*/*/index.md"))),35)
        for f in hubs+[ROOT/"mathematical-statistics/index.md",ROOT/"learning-paths/index.md",ROOT/"learning-paths/advanced.md"]:
            self.assertNotIn("under construction",f.read_text(encoding="utf-8").lower(),str(f))

class Arabic(unittest.TestCase):
    def test_structure_and_numbers(self):
        for r in PAIRS:
            en=page(r).split('<div class="content-narrow">')[1].split('<!-- NAVIGATION -->')[0];ar=page("/ar"+r).split('<div class="content-narrow">')[1].split('<div class="lesson-nav">')[0]
            for tag in ("h2","h3","p","li","tr","th","td","input","button","option"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(r,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(re.sub(r"\\\[.*?\\\]"," ",t,flags=re.S))))
            self.assertEqual(nums(en),nums(ar),r)
            strip=lambda t:[re.sub(r"\\q?quad|\\text\{[^}]*\}|\(\\text\{i\.i\.d.*?\}\)|[\s()]|\\forall|\\,|X_i=1|\}\)","",m) for m in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
            a,b=strip(en),strip(ar);self.assertEqual(len(a),len(b),r);self.assertGreaterEqual(sum(x==y for x,y in zip(a,b)),len(a)-1,r)
            for m in re.findall(r"\\(?:text|mathrm|operatorname)\{([^}]*)\}",ar):self.assertIsNone(re.search(r"[؀-ۿ]",m),r)
            self.assertNotRegex(text(re.sub(r"\\\[.*?\\\]"," ",ar,flags=re.S)),r"[{}]");self.assertIsNone(re.search(r"[؀-ۿ]",text(en)),r)
    def test_navigation(self):
        index=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for base,order in ((EV,EVS),(LLN,LLNS[:3]+("central-limit-theorem",)+LLNS[3:])):
            self.assertEqual(re.findall(r'<h3><a href="/ar%s([a-z-]+)/">'%base,page("/ar"+base)),list(order))
            for s in ("",)+tuple(x+"/" for x in order):self.assertIn('href="/ar%s%s"'%(base,s),index)
            for a,b in zip(order,order[1:]):self.assertIn('href="/ar%s%s/"'%(base,b),page("/ar"+base+a));self.assertIn('href="/ar%s%s/"'%(base,a),page("/ar"+base+b))
        self.assertNotIn("(English)",page("/ar"+LLN+"central-limit-theorem"))

if __name__=="__main__":unittest.main()
