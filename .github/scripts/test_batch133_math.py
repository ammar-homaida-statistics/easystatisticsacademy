"""Batch #133: decision and reference/centring labs, corrected Hypothesis Testing and Confidence Intervals pages, Applied Statistics
Block 7, regression lessons 2.9 and 2.10, and the Arabic Inference Foundations and Foundations pages.
Reference values come from closed forms, SciPy, statsmodels 0.15 and R (lm, anova), frozen here as constants."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
HT="/inference/hypothesis-testing/";CI="/inference/confidence-intervals/";IF="/inference/foundations/";FN="/foundations/";PR="/applied-statistics/practice/";CR="/courses/regression/module-2/"
LESSONS=("from-results-to-decisions","practical-vs-statistical-significance","decisions-under-uncertainty","understanding-limitations","context-and-domain-knowledge")
INF=("what-is-statistical-inference","populations-parameters-target","statistics-as-random-variables","estimators-vs-estimates","sampling-distributions-bridge","standard-error-unit-of-uncertainty","sd-vs-se-common-confusion",
     "bias-and-variance-intuition","what-makes-good-estimator","inference-pipeline-estimator-se-ci-test","point-vs-interval-estimation","confidence-vs-significance-preview","independence-and-random-sampling","sampling-bias-vs-statistical-bias","practical-inference-what-can-we-claim")
FND=("what-is-statistics","statistical-thinking","what-is-data","what-statistics-is-not","statistical-questions","observational-units","variables","datasets-as-structures","types-of-data","discrete-vs-continuous-data","binary-data","measurement-scales","populations")
phi=lambda z:0.5*math.erfc(-z/math.sqrt(2))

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

class DecisionLab(unittest.TestCase):
    F="decision-value-lab.js"
    def run_lab(self,e):return node("L.esaDecision.analyze(%s)"%e,self.F)
    def test_normal_tail(self):
        for z,x in ((0,.5),(1,.15865525393145707),(2.9,.0018658133003840339),(3,.0013498980316300933),(5,2.866515718791939e-07),(10,7.61985302416047e-24)):  # SciPy norm.sf
            self.assertAlmostEqual(node("L.esaDecision.upper(%r)"%z,self.F)/x,1,places=11);self.assertAlmostEqual(node("L.esaDecision.upper(%r)"%-z,self.F),1-x,places=12)
    def test_against_numerical_integration(self):
        for e,tau in (("{}",None),("{prior:'skeptical'}",4),("{est:4,se:2.5}",None),("{est:2.5,se:3}",None),("{est:-4,se:2,cost:0}",None)):
            r=self.run_lab("{...L.esaDecision.DEFAULTS,...%s}"%e);p={"est":5.1,"se":2.06,"cost":30,"value":10,**json.loads(re.sub(r"(\w+):",r'"\1":',e).replace("'",'"'))}
            w=1 if tau is None else tau**2/(tau**2+p["se"]**2);m,s=w*p["est"],math.sqrt(w)*p["se"];b=p["cost"]/p["value"];self.assertAlmostEqual(r["mean"],m,places=12);self.assertAlmostEqual(r["sd"],s,places=12)
            f=lambda x:math.exp(-((x-m)/s)**2/2)/s/math.sqrt(2*math.pi);N=40000;h=20*s/N;g=[m-10*s+(i+.5)*h for i in range(N)]
            best=sum(max(0,p["value"]*x-p["cost"])*f(x) for x in g)*h  # with perfect information
            self.assertAlmostEqual(r["loss"],best-max(0,p["value"]*m-p["cost"]),delta=1e-4);self.assertAlmostEqual(r["below"],phi((b-m)/s),places=12);self.assertAlmostEqual(r["p"],math.erfc(abs(p["est"]/p["se"])/math.sqrt(2)),places=12)
            self.assertEqual(r["adopt"],p["value"]*m>p["cost"])
    def test_limits(self):
        for bad in ("se:0","se:NaN","est:1001","cost:-1","value:0","value:Infinity","prior:'toString'","est:'5'"):self.assertIsNone(self.run_lab("{...L.esaDecision.DEFAULTS,%s}"%bad),bad)
    def test_lesson_numbers(self):
        t=text(page(PR+LESSONS[2]));D="L.esaDecision.PRESETS.";a,b,c=(self.run_lab(D+k) for k in ("study","notsig","sig"));d=self.run_lab("{...%sstudy,prior:'skeptical'}"%D)
        self.assertEqual((f"{a['net']:.0f}",f"{a['below']:.0%}",f"{a['loss']:.2f}"),("21","15%","1.65"));self.assertAlmostEqual(2000*a["loss"],3300,delta=20)
        self.assertEqual((f"{b['p']:.3f}",round(b["net"]),round(c["net"]),f"{d['mean']:.2f}",f"{d['net']:.2f}"),("0.110",10,-20,"4.03","10.31"));self.assertLess(c["p"],.001)
        for s in ("= 21 per student","3 points is 15%","1.65 per student","about 3,300","p = 0.110","from 5.1 to 4.03, and the net benefit from 21 to 10.31"):self.assertIn(s,t)
        for k,x in ((1,50),(4,20),(9,10),(19,5)):self.assertAlmostEqual(100/(1+k),x);self.assertIn("%d%%"%x,t)

class CenterLab(unittest.TestCase):
    F="reference-centering-lab.js"
    def rows(self,ref,c):return node("L.esaRefCenter.analyze('%s',%r).map(r=>[r.est,r.se,r.t,r.p])"%(ref,c),self.F)
    def test_against_least_squares(self):
        """R lm(mpg ~ w * region) and the same model with other references and centres."""
        R=[(43.148468519,1.1861118,36.378079,None),(-6.853986381,.3423485,-20.020497,None),(1.124746899,2.8780381,.390803336,.6961582),(11.111681542,3.5743225,3.108751808,.002018094),(.003575153,1.1106111,.003219086,.9974332),(-3.865092785,1.5411226,-2.507972250,.01255214)]
        for got,want in zip(self.rows("USA",0),R):
            for a,b in zip(got,want):
                if b is not None:self.assertAlmostEqual(a,b,delta=2e-5*max(1,abs(b)))
    def test_invariance(self):
        """Theorems 2.9.3 and 2.10.3: slope differences do not move, and values shift by slope times centre."""
        for ref in ("USA","Europe","Japan"):
            a,b=self.rows(ref,0),self.rows(ref,2.978)
            for i in (1,4,5):self.assertEqual(a[i],b[i])
            for v,s in ((0,1),(2,4),(3,5)):self.assertAlmostEqual(b[v][0],a[v][0]+2.978*a[s][0],places=9)
        r=self.rows("USA",2.978)[3];self.assertEqual((f"{r[0]:.2f}",f"{r[3]:.3f}"),("-0.40","0.754"));self.assertIn("−0.40 with",text(page(CR+"interaction-terms/")))
    def test_t_tail_and_limits(self):
        for t,p in ((0,1),(1.96614,.05),(2.5,.012831),(10,4.6e-21)):  # SciPy t(386)
            self.assertAlmostEqual(node("L.esaRefCenter.pValue(%r)"%t,self.F),p,delta=2e-5)
        self.assertEqual(node("[['USA',-1],['USA',6.1],['USA',NaN],['usa',1],['toString',1],['USA','1']].map(a=>L.esaRefCenter.analyze(...a))",self.F),[None]*6)

class Corrections(unittest.TestCase):
    def test_no_badge_contains_a_link_or_a_line_break_in_a_word(self):
        for p in ROOT.rglob("index.md"):
            if any(x.startswith(("_",".")) for x in p.relative_to(ROOT).parts):continue
            for b in re.findall(r'<span class="badge">(.*?)</span>',p.read_text(encoding="utf-8"),re.S):self.assertNotRegex(b,r"<(?:a|p)\b",str(p))
        for s,w in (("one-sided-vs-two-sided","Test Design"),("test-statistic-standardization","Core Mechanics")):
            t=page(HT+s);self.assertIn('<span class="badge">%s</span>'%w,t);self.assertLess(t.index("</h1>"),t.index('href="/ar'+HT+s))
    def test_statements(self):
        for u,bad,good in ((HT+"what-is-a-hypothesis-test","evaluates which explanation is more plausible","does not give the probability of either explanation"),(HT+"power-and-effect-size","If a real effect exists, the study will detect it","has the size assumed in the design"),
                           (CI+"conditions-normality-clt-independence","regardless of the population shape","with finite variance"),(FN+"what-statistics-is-not","likely given the data","the data support this")):
            t=text(page(u));self.assertNotIn(bad,t);self.assertIn(good,t)
        for p in (ROOT/"ar").rglob("index.md"):
            for o in re.findall(r"<option[^>]*>(.*?)</option>",p.read_text(encoding="utf-8"),re.S):self.assertNotIn("\\(",o,str(p))
        # power at half the planned effect: 80% falls to about 29%
        d=1.959964+.841621;self.assertAlmostEqual(phi(d-1.959964)+phi(-d-1.959964),.8,places=5);self.assertLess(phi(d/2-1.959964),.3)

class Practice(unittest.TestCase):
    def test_structure(self):
        hub=page(PR);self.assertEqual(re.findall(r'<h3>\s*<a href="%s([a-z-]+)/">'%PR,hub),list(LESSONS));self.assertNotIn("planned",hub.lower())
        for s in LESSONS:
            t=page(PR+s);self.assertIn('"%s%s/": "%s"'%(PR,s,front(t,"title")),hub);self.assertTrue(70<=len(front(t,"description"))<=200)
            for tag in ("div","p","ul","ol","li","table","td","a"):self.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(s,tag))
        for a,b in zip(LESSONS,LESSONS[1:]):self.assertIn('href="%s%s/">Next: '%(PR,b),page(PR+a));self.assertIn('href="%s%s/">← Previous: '%(PR,a),page(PR+b))
    def test_significance_numbers(self):
        t=text(page(PR+LESSONS[1]))
        for n,q,p,x in ((100,1.972017,"0.48","−1.8 to 3.8"),(1000,1.961152,"0.025","0.1 to 1.9"),(10000,1.960120,None,"0.7 to 1.3")):  # SciPy t.ppf(.975, 2n - 2)
            se=10*math.sqrt(2/n);self.assertEqual(f"{1-q*se:.1f} to {1+q*se:.1f}".replace("-","−"),x);self.assertIn(x,t)
            if p:self.assertAlmostEqual(math.erfc(1/se/math.sqrt(2)),float(p),delta=.002);self.assertIn(p,t)
        for d,x in ((.1,"53%"),(.5,"64%"),(.8,"71%")):self.assertEqual(f"{phi(d/math.sqrt(2)):.0%}",x);self.assertIn(x,t)
        self.assertAlmostEqual(1/(.20-.15),20);self.assertAlmostEqual(1/(.002-.001),1000);self.assertAlmostEqual(1e7*.001,10000)
    def test_limitation_numbers(self):
        t=text(page(PR+LESSONS[3]))
        for v,m,d in ((100,"70.3","3.9"),(69.1,"69.1","5.1"),(40,"67.9","6.3")):x=(48*69.1+2*v)/50;self.assertEqual((f"{x:.1f}",f"{74.2-x:.1f}"),(m,d));self.assertIn("%s %s"%(m,d),t)
        for rr,x in ((2,"3.41"),(1.2,"1.69")):self.assertEqual(f"{rr+math.sqrt(rr*(rr-1)):.2f}",x);self.assertIn(x,t)
    def test_context_numbers(self):
        t=text(page(PR+LESSONS[4]))
        for q,x in ((.01,"8%"),(.30,"79%")):self.assertEqual(f"{.9*q/(.9*q+.1*(1-q)):.0%}",x);self.assertIn(x,t)
        for r,n in ((.2,"50"),(.02,"5")):self.assertEqual(f"{1000*r*.25:.0f}",n)

class Course(unittest.TestCase):
    def test_categorical_lesson(self):
        x=text(page(CR+"categorical-predictors/"));f=lambda a,b,q,m:(a-b)/q/(b/m)
        self.assertEqual(f"{f(7321.2337,7097.0971,2,388):.2f}","6.13");self.assertAlmostEqual((1+2*6.1268/388)**-194,.0024,delta=5e-5);self.assertEqual(f"{f(7098.9881,7097.0971,1,388):.2f}","0.10")
        self.assertAlmostEqual(27.603-20.033,7.57,delta=.002);self.assertAlmostEqual(30.451-20.033,10.417,delta=.002);self.assertAlmostEqual(2.3271-.9709,1.3562,places=3)
        s=6.396*math.sqrt(1/79+1/68);self.assertEqual((f"{s:.3f}",f"{(10.4172-7.5695)/s:.2f}"),("1.058","2.69"))
        for v in ("F = 6.13 on 2 and 388 df, p = 0.0024","7098.99; with codes 1, 3, 2: 7267.05","Japan - Europe: 1.3562, SE 0.7107, t = 1.9082","0.1802","0.0498","18.0% of the samples","\\sqrt{\\frac1{79} + \\frac1{68}} = 1.058"):self.assertIn(v,x)
    def test_interaction_lesson(self):
        x=text(page(CR+"interaction-terms/"));F=(7097.0971-6982.7557)/2/(6982.7557/386);self.assertEqual(f"{F:.2f}","3.16");self.assertAlmostEqual((1+2*F/386)**-193,.0435,delta=1e-4)
        self.assertAlmostEqual(2140.501183+1972.344605+2869.909943,6982.7557,places=3);self.assertAlmostEqual(43.14846852+1.124746899,44.27321542,places=6);self.assertAlmostEqual(43.14846852+11.111681542,54.26015006,places=6)
        self.assertEqual(f"{11.1117/3.8651:.3f}","2.875");b1,b3=-10.7724,5.3554
        for h,v in ((.7,"−7.02"),(1,"−5.42"),(1.5,"−2.74"),(2,"−0.06")):self.assertEqual(f"{b1+b3*h:.2f}".replace("-","−"),v);self.assertIn(v,x)
        self.assertAlmostEqual(b1+b3*1.0447,-5.1777,delta=2e-4);self.assertAlmostEqual(-25.0838+b3*2.9776,-9.1377,delta=2e-4);self.assertEqual(f"{b1+b3*1.2:.2f}","-4.35")
        v13=(.4679070**2-.7738**2-.6649137**2)/2;self.assertEqual(round(-100*v13/.6649137**2),93)
        for v in ("equal slopes: F = 3.16 on 2 and 386 df, p = 0.044","SSE = 7297.8","SSE = 6943.7","0.0508","0.9554","raw 0.93, centred 0.46"):self.assertIn(v,x)
    def test_pages_and_scripts(self):
        for no,u in (("2-9",CR+"categorical-predictors/"),("2-10",CR+"interaction-terms/")):
            t=page(u);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertNotRegex(re.sub(r"<pre.*?</pre>|<script.*?</script>","",t,flags=re.S),r"\$|\*\*")
            for lang,ext in (("r","R"),("python","py")):
                src=(ROOT/("courses/regression/code/lesson-%s.%s"%(no,ext))).read_text(encoding="utf-8");blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
                self.assertEqual(len(blocks),4);self.assertIn("lesson-%s.%s"%(no,ext),t)
                for b in blocks:self.assertIn(b,src)
            ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
            for a in re.findall(r'href="#([^"]+)"',t):self.assertIn(a,ids)
            for img in re.findall(r'src="(/images/[^"]+)"',t):self.assertTrue((ROOT/img.strip("/")).is_file(),img)
            for tag in ("div","p","details","table","ul","ol","span"):self.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(u,tag))
            self.assertIn('href="%s"'%u,page(CR))
        self.assertIn('href="%scategorical-predictors/">Next'%CR,page(CR+"anova-sums-of-squares/"))
    def test_labs(self):
        for file,prefix,rel in (("reference-centering-lab.js","esa-refc",CR+"interaction-terms/"),("decision-value-lab.js","esa-dec",PR+LESSONS[2])):
            src=(ROOT/"js"/file).read_text(encoding="utf-8");t=page(rel);self.assertEqual((t.count("/js/"+file),t.count("{% include lab-noscript.html %}")),(1,1))
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
            for i in set(re.findall(r'"(%s-[a-z]+)"'%prefix,src)):self.assertEqual(t.count('id="%s"'%i),1,i)

class Arabic(unittest.TestCase):
    PAGES=[(FN+s,None) for s in FND]+[(IF+s,None) for s in INF]
    def route(self,src):return re.search(r"^permalink: (\S+)",page(src),re.M)[1]
    def main(self,t):
        t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}|<p class=\"esa-ar-note\">.*?</p>","",t,flags=re.S)
        return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
    def test_structure_and_numbers(self):
        for src,_ in self.PAGES:
            en,raw=self.main(page(src)),page("/ar"+self.route(src));ar=self.main(raw)
            for tag in ("h1","h2","h3","p","li","tr","th","td","input","button","option","fieldset","label","figure"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(src,tag))
            f=lambda t:[re.sub(r"\s","",v) for v in re.findall(r"\\\[(.*?)\\\]",t,re.S)];self.assertEqual(len(f(en)),len(f(ar)),src)
            for a,b in zip(f(en),f(ar)):
                self.assertNotIn(r"\text{",b)
                if r"\text{" not in a:self.assertEqual(a,b,src)
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(re.sub(r"\\\[.*?\\\]"," ",t,flags=re.S))))
            self.assertEqual(nums(en),nums(ar),src);self.assertIsNone(re.search(r"[؀-ۿ]",text(en)),src)
            self.assertEqual(front(raw,"translation_pair"),front(page(src),"translation_pair"));self.assertTrue(70<=len(front(raw,"description"))<=200)
            for link in re.findall(r'href="(/(?!ar/)[^"]*)"',ar):self.assertEqual((src,link),(FN+"populations",FN+"samples/"))
            left=re.sub(r"\([a-z]+\)|\b(?:MSE|SE|SD|CI|AB|vs|Next|Samples|English|MST|Var)\b|p-value","",re.sub(r"\\\[.*?\\\]|&\w+;|<[^>]+>"," ",ar,flags=re.S));self.assertEqual(re.findall(r"[A-Za-z]{3,}",left),[],src)
    def test_hub_and_index(self):
        hub,index=page("/ar"+IF),(ROOT/"ar/index.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r'<h3>\s*<a href="/ar%s([a-z-]+)/">'%IF,hub),list(INF))
        for u in [IF]+[IF+s+"/" for s in INF]+[self.route(FN+s) for s in FND]:self.assertEqual(index.count('href="/ar%s"'%u),1,u)
        for s in INF:self.assertIn(front(page("/ar"+IF+s),"title").split(" — ")[0],re.sub(r"\s+"," ",hub))
    def test_navigation(self):
        for base,names in ((IF,INF),(FN,())):
            for a,b in zip(names,names[1:]):self.assertRegex(page("/ar"+base+a),r'href="/ar%s%s/">\s*التالي: '%(base,b));self.assertRegex(page("/ar"+base+b),r'href="/ar%s%s/">\s*→ السابق: '%(base,a))
        t=page("/ar/foundations/what-you-can-and-cannot-do-with-each-scale/")
        for u in ("measurement-scales","populations"):self.assertIn('href="/ar/foundations/%s/"'%u,t)
    def test_examples(self):
        """Numbers of the translated lessons, recalculated."""
        h=(170,175,168,180,172);self.assertEqual((sum(h)/5,sum((v-173)**2 for v in h)),(173,88));w=2.776445*math.sqrt(22/5);self.assertEqual((f"{173-w:.2f}",f"{173+w:.2f}"),("167.18","178.82"))
        t=text(page(FN+"statistical-thinking"));g=[float(v) for v in re.search(r"height of 5 people: ([\d, ]+?) Det",t)[1].split(",")];m=sum(g)/5;self.assertEqual((f"{m:.1f}",f"{math.sqrt(sum((v-m)**2 for v in g)/4):.1f}"),("170.8","2.8"))
        b=page(IF+"bias-and-variance-intuition");v=[float(x) for x in re.findall(r"\d+",re.search(r"such as:\s*</p>(.*?)<p>\s*These hypothetical",b,re.S)[1])];m=sum(v)/len(v);self.assertEqual((m,sum((x-m)**2 for x in v)/len(v)),(98,426))
        self.assertEqual(f"{100/1.9:.0f}","53");self.assertEqual(f"{math.sqrt(.9):.2f}","0.95")

if __name__=="__main__":unittest.main()
