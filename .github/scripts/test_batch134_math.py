"""Batch #134: beta shape, random assignment and polynomial labs, corrected Foundations and Probability pages, regression lessons
2.11 and 2.12, eleven Arabic Foundations lessons and nine Arabic unit hubs.
Reference values come from closed forms, SciPy and R (lm, AIC, predict), frozen here as constants."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
FN="/foundations/";CR="/courses/regression/module-2/";DI="/probability/distributions/";POLY=CR+"polynomial-terms-model-specification/";CASE=CR+"case-study/"
FND=("samples","parameters-vs-statistics","surveys","observational-studies","experiments","bias","outliers-conceptual-introduction","descriptive-statistics-conceptual-overview","inferential-statistics-conceptual-overview","why-probability-is-needed","how-all-of-this-fits-together")
HUBS=("/probability/conditional/","/probability/random-variables/",DI,"/inference/confidence-intervals/","/inference/hypothesis-testing/","/inference/power-sample-size/","/inference/interpretation-reporting/","/inference/assumptions-robustness/","/modeling/model-fit-comparison/")

def page(route):
    d=ROOT/route.strip("/");return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(t,k):return re.search(r'^%s: "?(.*?)"?$'%k,t,re.M)[1]
def node(script,name):
    code=("const fs=require('fs'),vm=require('vm');const c={window:{},document:{getElementById:()=>null}};vm.createContext(c);"
          "vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);const L=c.window;console.log(JSON.stringify(%s));"%script)
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js"/name)],check=True,capture_output=True,text=True).stdout)
def balanced(case,t,u,tags=("div","p","ul","ol","li","table","tr","td","a","span","section")):
    for tag in tags:case.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(u,tag))

class BetaLab(unittest.TestCase):
    F="beta-shape-lab.js"
    def test_against_scipy(self):
        for a,b,x,f,c in ((2,5,.5,.9375,.890625),(.5,.5,.5,.6366197723675814,.5),(.1,200,.001,73.31565201351765,.8792913190008217),(200,200,.51,14.727257040963632,.6553444275547478),(20,20,.4,2.3089228777078743,.10205863128940823),(.5,3,.5,.3314563036811943,.9501747372194231),(5,2,.3,.1701,.010935)):
            got=node("[L.esaBeta.pdf(%r,%r,%r),L.esaBeta.cdf(%r,%r,%r)]"%(x,a,b,x,a,b),self.F);self.assertAlmostEqual(got[0]/f,1,places=10);self.assertAlmostEqual(got[1]/c,1,places=10)
    def test_shapes_match_the_density(self):
        """The label is compared with the sign of the density's slope on a grid."""
        for a,b,want in ((1,1,"flat"),(2,5,"right"),(5,2,"left"),(3,3,"peak"),(.5,.5,"u"),(.5,3,"falling"),(1,3,"falling"),(.5,1,"falling"),(3,1,"rising"),(3,.5,"rising"),(1,.5,"rising")):
            r=node("({s:L.esaBeta.analyze(%r,%r,.5),f:Array.from({length:99},(_,i)=>L.esaBeta.pdf((i+1)/100,%r,%r))})"%(a,b,a,b),self.F);self.assertEqual(r["s"]["shape"],want)
            d=[y-x for x,y in zip(r["f"],r["f"][1:])];up=[v>1e-12 for v in d];turns=sum(p!=q for p,q in zip(up,up[1:]))
            if want=="flat":self.assertLess(max(map(abs,d)),1e-12)
            elif want in ("right","left","peak"):self.assertEqual((up[0],up[-1],turns),(True,False,1));self.assertAlmostEqual(r["s"]["mode"],(a-1)/(a+b-2))
            elif want=="u":self.assertEqual((up[0],up[-1],turns),(False,True,1))
            else:self.assertEqual((up[0],turns),(want=="rising",0))
            self.assertAlmostEqual(r["s"]["mean"],a/(a+b));self.assertAlmostEqual(r["s"]["sd"]**2,a*b/((a+b)**2*(a+b+1)));self.assertAlmostEqual(r["s"]["below"]+r["s"]["above"],1,places=12)
    def test_limits(self):
        for bad in ("0,1,.5","1,201,.5","1,1,1.1","1,1,-.1","NaN,1,.5","'2',1,.5"):self.assertIsNone(node("L.esaBeta.analyze(%s)"%bad,self.F),bad)

class AssignLab(unittest.TestCase):
    F="random-assignment-lab.js"
    def test_simulation_matches_theory(self):
        for n in (20,40,200):
            r=node("(({random:a,choice:b},t)=>({a:{...a,est:0},b:{...b,est:0},t}))(L.esaAssign.analyze(%d,2,134),L.esaAssign.theory(%d,2))"%(n,n),self.F);sd=math.sqrt(200/n)
            self.assertAlmostEqual(r["t"]["random"]["sd"],sd);self.assertEqual((r["t"]["random"]["mean"],r["t"]["choice"]["mean"]),(2,8));se=sd/math.sqrt(2000)
            self.assertAlmostEqual(r["a"]["mean"],2,delta=4*se);self.assertAlmostEqual(r["b"]["mean"],8,delta=4*se);self.assertAlmostEqual(r["a"]["sd"]/sd,1,delta=.07)
            self.assertAlmostEqual(r["a"]["gap"],0,delta=4/math.sqrt(n*2000));self.assertAlmostEqual(r["b"]["gap"],.6,delta=.02)
            m=n//2;pmf=[math.comb(m,k)/2**m for k in range(m+1)];far=sum(p*q for i,p in enumerate(pmf) for j,q in enumerate(pmf) if abs(i-j)>=m/10-1e-9);self.assertAlmostEqual(r["a"]["far"],far,delta=.045)  # exact binomial
    def test_limits_and_text(self):
        for bad in ("41,2,1","18,2,1","1002,2,1","40,11,1","40,NaN,1","40,2,0"):self.assertIsNone(node("L.esaAssign.analyze(%s)"%bad,self.F),bad)
        self.assertAlmostEqual(10*(.8-.2),6)
        for p,s in (("","0.6 × 10 = 6 points"),("/ar","0.6 × 10 = 6")):self.assertIn(s,text(page(p+FN+"experiments")))

class PolynomialLab(unittest.TestCase):
    F="polynomial-degree-lab.js"
    def test_against_r(self):
        """R: lm(mpg ~ poly(x, k)), AIC, predict(interval = "confidence")."""
        R=((1,100,9385.916,2363.324,-24.48914,24.15139,23.66096,24.64182),(2,100,7442.029,2274.354,10.08009,22.5865,22.05324,23.11975),(2,260,7442.029,2274.354,10.08009,18.87504,14.57834,23.17173),(3,260,7426.436,2275.531,-.9026016,15.59582,7.25958,23.93205),
           (5,100,7223.372,2268.663,3.068076,21.83604,21.12529,22.54678),(5,260,7223.372,2268.663,3.068076,58.00244,20.08344,95.92143),(6,260,7150.334,2266.68,-1.983089,-18.78193,-103.7675,66.20365),(8,40,7081.923,2266.911,.505274,26.01466,12.84516,39.18416))
        for d,h,*want in R:
            r=node("L.esaPoly.analyze(%d,%d)"%(d,h),self.F)
            for k,w in zip(("sse","aic","t","y","lower","upper"),want):self.assertAlmostEqual(r[k]/w,1,places=5,msg=(d,h,k))
        for d,p in ((3,.3672973),(4,.2361851),(5,.002306428)):self.assertAlmostEqual(node("L.esaPoly.analyze(%d,100).p"%d,self.F),p,places=6)
        self.assertEqual(node("[L.esaPoly.N,Math.min(...L.esaPoly.HP),Math.max(...L.esaPoly.HP)]",self.F),[392,46,230])
    def test_slope(self):
        for h,s in ((70,-29.39),(100,-22.01),(150,-9.70),(200,2.60)):
            self.assertAlmostEqual(node("L.esaPoly.analyze(2,%d).slope"%h,self.F),s,delta=.006)
            a,b,c=node("(f=>[L.esaPoly.at(f,%d).slope,L.esaPoly.at(f,%d+.01).y,L.esaPoly.at(f,%d-.01).y])(L.esaPoly.fit(5))"%(h,h,h),self.F);self.assertAlmostEqual(a,(b-c)/.0002,delta=1e-3)
    def test_limits(self):
        for bad in ("0,100","9,100","2.5,100","2,29","2,301","2,NaN","'2',100"):self.assertIsNone(node("L.esaPoly.analyze(%s)"%bad,self.F),bad)

class Corrections(unittest.TestCase):
    def test_foundations(self):
        for s,bad,good in (("surveys","cannot be reduced by larger samples","a larger sample alone does not reduce"),("parameters-vs-statistics","We never observe the entire population","Outside a complete census"),("experiments","Randomization removes confounding","chance imbalance remains"),
                           ("observational-studies","cannot prove","rests mainly on many consistent observational studies"),("why-probability-is-needed","likely between 165 and 175","It is not the probability that this one interval contains it"),("bias","Cannot be fixed later by analysis","any correction needs extra information"),("inferential-statistics-conceptual-overview","We never know the population","Unless we observe the whole population")):
            t=text(page(FN+s));self.assertNotIn(bad,t);self.assertIn(good,t)
        t=page(FN+"surveys");i,j,k=t.index("2. Response Bias"),t.index("recall bias"),t.index("3. Nonresponse Bias");self.assertTrue(i<j<k);self.assertEqual(t.count("recall bias"),1)
        a=[10,11,12,12,13];med=lambda v:(sorted(v)[(len(v)-1)//2]+sorted(v)[len(v)//2])/2;self.assertEqual((med(a),med(a+[95]),sum(a)/5,sum(a+[95])/6),(12,12,11.6,25.5))
    def test_probability(self):
        t=text(page(DI+"hypergeometric-distribution"));self.assertIn("every draw has the same success probability, K/N",t);self.assertIn("The Three Parameters",t);self.assertNotIn("Probability Constant?",t)
        N,K=10,3;self.assertAlmostEqual(K/N*(K-1)/(N-1)+(N-K)/N*K/(N-1),K/N)  # second draw
        t=text(page("/probability/conditional/base-rate-neglect-and-fallacies"));self.assertEqual((.95*100,.05*9900,f"{95/590:.1%}"),(95,495,"16.1%"))
        for s in ("95 of 590","about 16.1%","86(6), 2019–2047"):self.assertIn(s,t)
        self.assertNotIn("hours, or approximately",text(page(DI+"exponential-distribution")));self.assertIn("X/(X + Y) ~ Beta(α, β)",text(page(DI+"beta-distribution")))

class Course(unittest.TestCase):
    def test_polynomial_lesson(self):
        x=text(page(POLY));b1,b2=-46.61896,12.30536
        for h,v in ((.7,"−29.4"),(1,"−22.0"),(1.5,"−9.7"),(2,"2.6")):self.assertEqual(f"{b1+2*b2*h:.1f}".replace("-","−"),v);self.assertIn(v,x)
        self.assertEqual((f"{-b1/2/b2*100:.1f}",f"{b1+2*b2*1.0446939:.2f}",f"{b1+2*b2*1.2:.2f}"),("189.4","-20.91","-17.09"));self.assertEqual(f"{1-9385.916/23818.99:.2f}","0.61")
        F=(7442.029-7223.372)/3/(7223.372/386);self.assertEqual(f"{F:.2f}","3.89")
        self.assertEqual(f"{1/math.sqrt(50*.51):.3f}","0.198")
        for g,m,r in ((.1,"1.071","0.158"),(.5,"1.351","0.378")):  # bias 0.7 g, SD 1/sqrt(50)
            self.assertAlmostEqual(1+.7*g,float(m),delta=.002);self.assertAlmostEqual(math.hypot(.7*g,1/math.sqrt(50)),float(r),delta=.002);self.assertIn(m,x);self.assertIn(r,x)
        for s in ("F = 51.19 on 2 and 388 df","F = 4.19 on 2 and 387 df, p = 0.016","18.9 and 58.0 mpg","17 of the 392 cars","31(2), 350–371"):self.assertIn(s,x)
    def test_omission_rule(self):
        """Theorem 2.11.3, recalculated from bias and variance."""
        for n,r,s in ((50,.7,1),(30,-.4,2),(200,.95,.5)):
            limit=s/math.sqrt(n*(1-r*r))
            for f in (.5,.99,1.01,3):g=f*limit;self.assertEqual(s*s/n+(g*r)**2<s*s/(n*(1-r*r)),f<1)
    def test_case_study(self):
        x=text(page(CASE))
        for a,b in ((1.184,.090),(.805,.235)):self.assertIn(f"{a-1.966*b:.2f} to {a+1.966*b:.2f}",x)
        self.assertEqual((f"{100/5.966721:.1f}",f"{100/3.709059:.1f}",f"{100/10-100/12:.2f}",f"{100/30-100/32:.2f}"),("16.8","27.0","1.67","0.21"))
        self.assertAlmostEqual(.481+1.184*2.2+.805*.7-.131*4-.137,2.99,delta=.005);self.assertEqual((round(1e4/10-1e4/12),round(1e4/30-1e4/40)),(167,83))
        self.assertAlmostEqual(1.966*.573,1.126,delta=.001);self.assertEqual(f"{6/398:.1%}","1.5%")
        for s in ("F = 1.29 on 2 and 384 df, p = 0.28","CV error 2.96 mpg","41.6 on 5 df","16.8 to 27.0","0.35 in the third","47(5), 1287–1294","17(1), 107–112"):self.assertIn(s,x)
    def test_pages_and_scripts(self):
        for no,u in (("2-11",POLY),("2-12",CASE)):
            t=page(u);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertNotRegex(re.sub(r"<pre.*?</pre>|<script.*?</script>","",t,flags=re.S),r"\$|\*\*")
            for lang,ext in (("r","R"),("python","py")):
                src=(ROOT/("courses/regression/code/lesson-%s.%s"%(no,ext))).read_text(encoding="utf-8");blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
                self.assertEqual(len(blocks),4);self.assertIn("lesson-%s.%s"%(no,ext),t)
                for b in blocks:self.assertIn(b,src)
            ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
            for a in re.findall(r'href="#([^"]+)"',t):self.assertIn(a,ids)
            for img in re.findall(r'src="(/images/[^"]+)"',t):self.assertTrue((ROOT/img.strip("/")).is_file(),img)
            balanced(self,t,u,("div","p","details","table","ul","ol","span"));self.assertIn('href="%s"'%u,page(CR))
        self.assertNotIn("In preparation",page(CR));self.assertIn('href="%s">Next'%POLY,page(CR+"interaction-terms/"));self.assertIn('href="%s"'%CASE,page(POLY))
    def test_labs(self):
        for file,prefix,rels in (("polynomial-degree-lab.js","esa-poly",(POLY,)),("beta-shape-lab.js","esa-beta",(DI+"beta-distribution","/ar"+DI+"beta-distribution")),("random-assignment-lab.js","esa-assign",(FN+"experiments","/ar"+FN+"experiments"))):
            src=(ROOT/"js"/file).read_text(encoding="utf-8")
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
            for rel in rels:
                t=page(rel);self.assertEqual((t.count("/js/"+file),t.count("{% include lab-noscript.html %}")),(1,1),rel);self.assertEqual('data-locale="ar"' in t,rel.startswith("/ar/"))
                for i in set(re.findall(r'\$\("(%s-[a-z]+)"\)'%prefix,src)):self.assertEqual(t.count('id="%s"'%i),1,(rel,i))
        self.assertIn("CC BY 4.0",(ROOT/"js/polynomial-degree-lab.js").read_text(encoding="utf-8"))

class Arabic(unittest.TestCase):
    def main(self,t):
        t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}","",t,flags=re.S)
        return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
    def test_lessons(self):
        index=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for s in FND:
            en,raw=self.main(page(FN+s)),page("/ar"+FN+s);ar=self.main(raw);balanced(self,raw,s)
            for tag in ("h1","h2","h3","p","li","tr","th","td","input","button","label","figure","img"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(s,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(t)));self.assertEqual(nums(en),nums(ar),s)
            self.assertEqual(front(raw,"translation_pair"),front(page(FN+s),"translation_pair"));self.assertTrue(70<=len(front(raw,"description"))<=200)
            self.assertEqual(re.findall(r'href="(/(?!ar/)[^"]*)"',ar),[],s);self.assertEqual(re.findall(r"[A-Za-z]{2,}",re.sub(r"&\w+;|<[^>]+>"," ",ar)),[],s)
            self.assertEqual(index.count('href="/ar%s%s/"'%(FN,s)),1,s)
    def test_chain(self):
        """Every Arabic Foundations lesson links to its neighbours in the order of the English hub."""
        order=list(dict.fromkeys(re.findall(r'href="/foundations/([a-z0-9-]+)/"',page(FN))));self.assertEqual(len(order),35)
        for a,b in zip(order,order[1:]):
            if a in FND or b in FND:self.assertIn('href="/ar%s%s/"'%(FN,b),page("/ar"+FN+a),(a,b));self.assertIn('href="/ar%s%s/"'%(FN,a),page("/ar"+FN+b),(b,a))
    def test_hubs(self):
        index=(ROOT/"ar/index.md").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");count=lambda r,t:len(re.findall(r,t))
        for u in HUBS:
            en,ar=page(u),page("/ar"+u);cards=lambda t,b:re.findall(r'<h3>\s*<a href="%s([a-z0-9-]+)/"'%b,t);self.assertEqual(cards(en,u),cards(ar,"/ar"+u),u);balanced(self,ar,u)
            for s in cards(ar,"/ar"+u):self.assertTrue((ROOT/("ar%s%s/index.md"%(u,s))).is_file())
            a,b=en[en.index('id="lessons"'):],ar[ar.index('id="lessons"'):]
            for tag in ("<tr","<li"):self.assertEqual(count(tag,a),count(tag,b),(u,tag))
            self.assertEqual(count('class="pill"',a),count('class="pill"',b),u);self.assertEqual(count('class="mini-title"',en),count('class="mini-title"',ar),u)
            pair=front(ar,"translation_pair");self.assertEqual(pair,front(en,"translation_pair"));self.assertEqual(layout.count('translation_pair == "%s"'%pair),1);self.assertEqual(index.count('href="/ar%s"'%u),1,u);self.assertTrue(70<=len(front(ar,"description"))<=200)
            self.assertEqual([l for l in re.findall(r'href="(/(?!ar/)[^"]*)"',ar) if l!=u],[],u)
    def test_hub_tools(self):
        for u,sel in ((DI,"esa-distribution-scenario"),("/inference/confidence-intervals/","esa-ci-goal")):
            en,ar=page(u),page("/ar"+u);opts=lambda t:re.findall(r'<option value="([^"]*)"',t);self.assertIn(sel,ar);self.assertEqual(opts(en),opts(ar))
            self.assertNotIn("localStorage",ar);self.assertIn(r"/^\/ar"+u.rstrip("/").replace("/",r"\/"),ar)
        q=lambda t:re.findall(r'<fieldset data-answer="(\w)"',t);self.assertEqual(q(page("/inference/confidence-intervals/")),q(page("/ar/inference/confidence-intervals/")))

if __name__=="__main__":unittest.main()
