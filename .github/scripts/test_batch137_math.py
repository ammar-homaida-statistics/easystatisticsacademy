"""Batch #137: corrected Assumptions lessons, Arabic Estimator Properties, regression lessons 3.3 and 3.4 with the weights lab,
self-check questions for three Inference units, keyboard access to scrolling tables and storage guards.
Reference values come from closed forms, NumPy simulation (200,000 samples) and R 4.3.3, frozen here as constants."""
from esa_layout import layout_text
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
EP="/mathematical-statistics/estimator-properties/";CR="/courses/regression/module-3/";AS="/applied-statistics/";IN="/inference/"
A33=CR+"influential-cases/";A34=CR+"unequal-variances/"
LESSONS=[EP+s+"/" for s in ("bias-variance-and-mse","unbiasedness-and-bias-correction","consistency-basic-idea","efficiency-and-comparing-estimators","sufficiency-preview")]
PAIRS=[EP,*LESSONS]
QUIZ={"hypothesis-testing":"esa-ht-check","power-sample-size":"esa-power-check","classical-tests":"esa-tests-check"}
GUARDED=[AS+"assumptions/"+s for s in ("checking","common-assumptions","violations","what-are-assumptions","why-assumptions-matter")]+[AS+"method-selection/"+s for s in ("common-tests","comparisons-vs-relationships","decision-framework","research-questions","variable-types")]+["/mathematical-statistics/fisher-information-and-efficiency/"+s for s in ("efficiency-and-achieving-the-bound","fisher-information-definition","information-additivity-and-iid","information-and-mle-connection-preview")]

def page(route):
    d=ROOT/route.strip("/");return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(t,k):return re.search(r'^%s: "?(.*?)"?$'%k,t,re.M)[1]
def node(script,name):
    code="global.window={};global.document={getElementById:()=>null};require(process.argv[1]);const L=window;console.log(JSON.stringify(%s));"%script
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js"/name)],check=True,capture_output=True,text=True).stdout)
def balanced(case,t,u):
    t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
    for tag in ("div","p","ul","ol","li","table","tr","td","th","a","span","section","details","fieldset","label","legend"):case.assertEqual(len(re.findall(r"<%s[\s>]"%tag,t)),t.count("</%s>"%tag),(u,tag))
phi=lambda z:.5*math.erfc(-z/math.sqrt(2))

class WeightsLab(unittest.TestCase):
    F="variance-weights-lab.js"
    # g, a, n: for no, your and correct weights the SD, the usual SE and the coverage with the usual and the HC3 standard error (NumPy)
    R=((2,4,40,((.1406,.1333,.9373,.9465),(.1545,.1294,.9020,.9393),(.1088,.1087,.9504,.9539))),(2,1,40,((.1405,.1334,.9369,.9460),(.1167,.1151,.9464,.9517),(.1089,.1088,.9507,.9535))),
       (0,2,40,((.1336,.1336,.9503,.9527),(.1882,.1568,.9002,.9328),(.1338,.1336,.9497,.9520))),(4,2,40,((.1581,.1328,.9005,.9412),(.0972,.0898,.9299,.9515),(.0749,.0748,.9500,.9564))),(3,0,20,((.2068,.1828,.9186,.9394),(.2070,.1829,.9183,.9389),(.1256,.1256,.9497,.9601))))
    def test_against_numpy(self):
        for g,a,n,rows in self.R:
            r=node("L.esaWeights.analyze(%r,%r,%d,137)"%(g,a,n),self.F)
            for k,(sd,se,cu,ch) in zip(("none","yours","correct"),rows):
                self.assertAlmostEqual(r[k]["sd"],sd,delta=.0009);self.assertAlmostEqual(r[k]["se"],se,delta=.0003)
                for key,w in (("usual",cu),("hc3",ch)):self.assertAlmostEqual(r[k]["cover"][key],w,delta=4*math.sqrt(w*(1-w)/4000),msg=(g,a,n,k,key))
    def test_correct_weights_are_best_and_honest(self):
        for g in (0,1,2.5,4):
            sd=node("Array.from({length:41},(_,i)=>L.esaWeights.exact(%r,i/10,30).sd)"%g,self.F);self.assertEqual(min(range(41),key=sd.__getitem__),round(10*g))
            r=node("L.esaWeights.exact(%r,%r,30)"%(g,g),self.F);self.assertAlmostEqual(r["sd"],r["se"],places=10)
        self.assertAlmostEqual(node("L.esaWeights.tcrit(38)",self.F),2.024394,places=5)
    def test_limits(self):
        for bad in ("-1,0,40,1","5,0,40,1","0,4.1,40,1","0,0,9,1","0,0,201,1","0,0,40.5,1","0,0,40,0","NaN,0,40,1","'2',0,40,1"):self.assertIsNone(node("L.esaWeights.analyze(%s)"%bad,self.F),bad)
    def test_page_and_ids(self):
        src=(ROOT/"js"/self.F).read_text(encoding="utf-8");t=page(A34);self.assertEqual(t.count("/js/"+self.F),1);self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        for i in set(re.findall(r'\$\("(esa-wls-[a-z0-9]+)"\)',src))|{"esa-wls-lab"}:self.assertEqual(t.count('id="%s"'%i),1,i)
        for k,v in node("L.esaWeights.DEFAULTS",self.F).items():self.assertRegex(t,r'id="esa-wls-%s"[^>]*value="%s"'%(k,v))
        r=node("L.esaWeights.analyze(2,4,40,137)",self.F);self.assertEqual(round(100*((r["yours"]["sd"]/r["none"]["sd"])**2-1)),22)  # quoted in the lesson

class Course(unittest.TestCase):
    def fit(self,x,y,w=None):
        w=w or [1]*len(x);W=sum(w);a=sum(p*q for p,q in zip(w,x))/W;b=sum(p*q for p,q in zip(w,y))/W;s=sum(p*(u-a)**2 for p,u in zip(w,x));k=sum(p*(u-a)*(v-b) for p,u,v in zip(w,x,y))/s;return b-k*a,k,a,s,W
    def test_deletion_formulas(self):
        """Theorems 3.3.1, 3.3.2 and 3.4.2 for simple regression, from real refits."""
        x,y=[1,2,4,7,11,11],[2,1,5,6,12,9];n=len(x);b0,b1,mx,sxx,_=self.fit(x,y);e=[v-b0-b1*u for u,v in zip(x,y)];s2=sum(v*v for v in e)/(n-2);hc=0
        for i in range(n):
            c0,c1,*_=self.fit(x[:i]+x[i+1:],y[:i]+y[i+1:]);h=1/n+(x[i]-mx)**2/sxx;r2=e[i]**2/s2/(1-h)
            self.assertAlmostEqual(b1-c1,(x[i]-mx)/sxx*e[i]/(1-h));hc+=(b1-c1)**2
            self.assertAlmostEqual(sum((b0+b1*u-c0-c1*u)**2 for u in x)/(2*s2),r2/2*h/(1-h))
        self.assertAlmostEqual(hc,sum(((x[i]-mx)/sxx*e[i]/(1-1/n-(x[i]-mx)**2/sxx))**2 for i in range(n)))
    def test_exercise_with_two_equal_points(self):
        x,y=[1,2,3,4,10,10],[1,2,3,4,4,4];b0,b1,mx,sxx,_=self.fit(x,y);self.assertAlmostEqual(b0,1.75);self.assertAlmostEqual(b1,.25)
        s2=sum((v-b0-b1*u)**2 for u,v in zip(x,y))/4;D=[]
        for i in range(6):c0,c1,*_=self.fit(x[:i]+x[i+1:],y[:i]+y[i+1:]);D.append(sum((b0+b1*u-c0-c1*u)**2 for u in x)/(2*s2))
        self.assertEqual([f"{v:.2f}" for v in (D[0],D[4],D[5])],["0.61","0.07","0.07"]);self.assertAlmostEqual(self.fit(x[:5],y[:5])[1],.28)
        c0,c1,*_=self.fit(x[:4],y[:4]);self.assertAlmostEqual(c1,1);self.assertAlmostEqual(sum((b0+b1*u-c0-c1*u)**2 for u in x)/(2*s2),46)
    def test_numbers(self):
        t=text(page(A33));q=.0493/(1-.0493)
        self.assertEqual((f"{2.76**2/6*q:.3f}",f"{-2.78*math.sqrt(q):.2f}"),("0.066","-0.63"));self.assertEqual((math.comb(392,2),f"{4/392:.4f}"),(76636,"0.0102"));self.assertEqual(f"{.035+.043+.013+.070:.3f}","0.161")
        for s in ("76,636","0.0102","0.161","0.654","0.805 to 0.635","1.06 standard errors","19(1), 15–18","0.896","0.717","27 cars"):self.assertIn(s,t)
        t=text(page(A34))
        for a,b,s in ((.323,3.013,"0.107"),(.499,4.016,"0.124"),(.591,5.072,"0.117"),(.767,7.029,"0.109")):self.assertEqual(f"{a/b:.3f}",s);self.assertIn(s,t)
        self.assertEqual((f"{(100*10.2+10.8/.09)/(100+1/.09):.2f}",f"{1/math.sqrt(100+1/.09):.3f}",f"{math.sqrt(.1)/2:.3f}"),("10.26","0.095","0.158"))
        self.assertEqual([round(100/(m+s*1.97*.115*m)) for m in (3,8) for s in (1,-1)],[27,43,10,16])
        for s in ("10.26","0.095","0.158","27 to 43, and 10 to 16","48(4), 817–838","29(3), 305–325","54(3), 217–224","94.4%","1.99","31.6 to 0.2"):self.assertIn(s,t)
    def test_pages_and_scripts(self):
        for no,u in (("3-3",A33),("3-4",A34)):
            t=page(u);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertNotRegex(re.sub(r"<pre.*?</pre>|<script.*?</script>","",t,flags=re.S),r"\$|\*\*")
            for lang,ext in (("r","R"),("python","py")):
                src=(ROOT/("courses/regression/code/lesson-%s.%s"%(no,ext))).read_text(encoding="utf-8");blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
                self.assertEqual(len(blocks),3);self.assertIn("lesson-%s.%s"%(no,ext),t)
                for b in blocks:self.assertIn(b,src)
            ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
            for a in re.findall(r'href="#([^"]+)"',t):self.assertIn(a,ids)
            for img in re.findall(r'src="(/images/[^"]+)"',t):self.assertTrue((ROOT/img.strip("/")).is_file(),img)
            balanced(self,t,u);self.assertIn('href="%s"'%u,page(CR));self.assertIn('href="%s"'%u,(ROOT/"index.html").read_text(encoding="utf-8"));self.assertNotIn("<th>",t)
        self.assertIn('href="%s">Lesson 3.3'%A33,page(CR+"residuals-leverage-hat-matrix/"))

class Assumptions(unittest.TestCase):
    def test_coverage_table(self):
        """Large-sample limits in closed form; the finite-sample values were simulated."""
        t=text(page(AS+"assumptions/violations"))
        for row in ("Skewed data 92% 94% 95%","Unequal variances 81% 82% 82%","Clusters 70% 71% 71%","Selective sample 84% 49% 2%"):self.assertIn(row,t)
        cover=lambda ratio:2*phi(1.959964/ratio)-1
        est,true=(4*1+1*4)/5*(1/4+1),1/4+4;self.assertEqual(round(100*cover(math.sqrt(true/est))),82)   # sizes 4 to 1, SDs 1 and 2, pooled
        self.assertEqual(round(100*cover(math.sqrt(1+24*.1))),71)                                         # design effect 1 + 24 x 0.1
        for n,v in ((100,49),(400,2)):self.assertAlmostEqual(100*(phi(1.96-.2*math.sqrt(n))-phi(-1.96-.2*math.sqrt(n))),v,delta=.7)
    def test_corrected_statements(self):
        for s,bad,good in (("violations","These issues affect generalizability rather than the mechanics","the estimate is biased for the population"),("violations"," Sample sizes are small ","whatever the sample size"),
                           ("checking","Check Assumptions → Run Analysis","Fit Model → Check Residuals"),("checking","Graphical diagnostics often provide a more practical perspective","does not show that the assumption holds"),
                           ("what-are-assumptions","t-Test Normality, equal variances, independence","the variances may differ"),("common-assumptions","certain variables, residuals, or errors follow","not all groups together"),
                           ("common-assumptions","do not systematically influence one another","tells you nothing about the error of another"),("why-assumptions-matter","Misleading significance tests","too often or too rarely")):
            t=text(page(AS+"assumptions/"+s));self.assertNotIn(bad,t);self.assertIn(good,t);balanced(self,page(AS+"assumptions/"+s),s)

class Storage(unittest.TestCase):
    def test_guards(self):
        for u in GUARDED:
            t=page(u);js=t[t.index("<script>"):t.index("</script>")];self.assertLess(js.index("try {"),js.index("localStorage"),u);self.assertIn("catch (_)",js)
            subprocess.run(["node","-e",js.replace("<script>","")],check=True,capture_output=True)  # no localStorage in node: must not throw

class Quizzes(unittest.TestCase):
    ANSWERS={"hypothesis-testing":"bcabac","power-sample-size":"abcabc","classical-tests":"abcbac"}
    def test_structure(self):
        for unit,pid in QUIZ.items():
            seen=[]
            for p in ("","/ar"):
                t=page(p+IN+unit);balanced(self,t,unit);self.assertEqual(t.count("/js/self-check.js"),1);q=t[t.index('id="%s"'%pid):t.index('<script src="/js/self-check.js"')]
                f=re.findall(r'<fieldset data-answer="([abc])" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S);self.assertEqual("".join(x[0] for x in f),self.ANSWERS[unit])
                for i,(_,les,_t,b) in enumerate(f,1):
                    self.assertTrue(les.startswith(p+IN+unit+"/"));self.assertTrue((ROOT/les.strip("/")/"index.md").is_file(),les)
                    self.assertEqual(re.findall(r'name="%s-(\d)" value="([abc])" data-why="[^"]{15,}"'%pid,b),[(str(i),v) for v in "abc"])
                self.assertIn("<noscript>",q);seen.append([(x[0],x[1].replace("/ar/","/")) for x in f])
                seen[-1].append(sorted(re.findall(r"\d[\d,]*\.?\d*",html.unescape(re.sub(r"<noscript>.*?</noscript>","",q,flags=re.S)))) if unit!="classical-tests" else None)
            self.assertEqual(seen[0][:6],seen[1][:6])
    def test_numbers(self):
        self.assertEqual(f"{2*phi(-1.8):.3f}","0.072");self.assertAlmostEqual((2.8*10/5)**2,31.36);self.assertEqual((f"{1.96**2*.25/.03**2:.1f}",f"{1.96**2*.09/.03**2:.1f}"),("1067.1","384.2"));self.assertEqual((3-1)*(4-1),6)
    def test_scripts(self):
        for f in ("self-check.js","table-scroll.js"):
            src=(ROOT/"js"/f).read_text(encoding="utf-8")
            for bad in ("innerHTML","fetch(","eval(","localStorage"):self.assertNotIn(bad,src)
        self.assertEqual(len(re.findall(r'<script src="/js/table-scroll\.js\?v=[0-9a-f]{8}" defer></script>',layout_text(ROOT))),1)  # versioned since #152

class Arabic(unittest.TestCase):
    def main(self,t):
        t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}","",t,flags=re.S);m=re.search(r'<div id="continue-reading',t);depth=0
        if m:  # the "Continue reading" box exists on the English hub only
            for x in re.finditer(r"<div\b|</div>",t[m.start():]):
                depth+=1 if x[0]!="</div>" else -1
                if not depth:t=t[:m.start()]+t[m.start()+x.end():];break
        return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
    def test_structure_numbers_and_formulas(self):
        for u in PAIRS:
            en,raw=self.main(page(u)),page("/ar"+u);ar=self.main(raw);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","option","input","button","label","svg"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub(r"[₀-₉]","",text(t))));self.assertEqual(nums(en),nums(ar),u)
            tex=lambda t:sorted(re.sub(r"\s","",x) for g in re.findall(r"\\\[(.*?)\\\]|\\\((.*?)\\\)",t,re.S) for x in g if x);self.assertEqual(tex(en),tex(ar),u)
            self.assertNotIn("localStorage",raw);self.assertNotRegex("".join(tex(raw)),"[\u0600-\u06ff]")
    def test_pairs_and_links(self):
        index=page("/ar/");layout=layout_text(ROOT);data=(ROOT/"_data/translations.yml").read_text(encoding="utf-8")
        for u in PAIRS:
            en,ar=page(u),page("/ar"+u);pair=front(ar,"translation_pair");self.assertEqual(pair,front(en,"translation_pair"));self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u))
            self.assertEqual(layout.count('translation_pair == "%s"'%pair),1,pair);self.assertEqual(data.count("- id: %s\n  en: %s\n  ar: /ar%s\n"%(pair,u,u)),1,pair);self.assertEqual(len(re.findall(r"^- id: %s$"%re.escape(pair),data,re.M)),1,pair)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertEqual(index.count('href="/ar%s"'%u),1,u);self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en)
            for h,rest in re.findall(r'href="(/(?!ar/)[^"]*/)"([^>]*)>',ar):
                if h!=u:self.assertIn('lang="en" dir="ltr"',rest,(u,h));self.assertFalse((ROOT/"ar"/h.strip("/")/"index.md").is_file(),(u,h))
        order=[index.index('href="/ar%s"'%u) for u in PAIRS];self.assertEqual(order,sorted(order))
        for u in ("maximum-likelihood-estimation","maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal"):self.assertIn('href="/ar%s"'%EP,page("/ar/mathematical-statistics/"+u))
    def test_wording(self):
        """A statement "about" something is not "عبارة عن", which means "consists of"."""
        for u in ["/ar"+p for p in PAIRS]+["/ar"+IN+u for u in QUIZ]:self.assertNotIn("عبارة عن",page(u),u)
        self.assertIn("يتعلق عدم التحيز بحجم عيّنة واحد ثابت",page("/ar"+LESSONS[2]))
    def test_numbers(self):
        self.assertAlmostEqual(2*9/100+.01,.19);self.assertEqual(f"{math.sqrt(2/9)*math.exp(math.lgamma(5)-math.lgamma(4.5)):.3f}","0.973");self.assertEqual(f"{math.sqrt(.9):.2f}","0.95")
        self.assertEqual((f"{math.pi/2:.3f}",f"{2/math.pi:.3f}",f"{2*phi(-.1*math.sqrt(1000)):.4f}"),("1.571","0.637","0.0016"))

if __name__=="__main__":unittest.main()
