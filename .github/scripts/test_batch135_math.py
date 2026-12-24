"""Batch #135: pairing, quantile and assumption labs, corrected Classical Tests and Random Variables pages, regression lessons
3.1 and 3.2, twelve Arabic Mathematical Statistics pages, the Arabic Welch simulation and five Arabic section pages.
Reference values come from closed forms, SciPy, NumPy simulation and R, frozen here as constants."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
CT="/inference/classical-tests/";RV="/probability/random-variables/";MS="/mathematical-statistics/";CR="/courses/regression/module-3/"
A31=CR+"assumptions-and-violations/";A32=CR+"residuals-leverage-hat-matrix/"
UNITS={MS+"statistical-models/":("what-is-a-statistical-model","parameter-space-and-identifiability","iid-and-modeling-assumptions","examples-of-parametric-models","likelihood-preview-why-models-matter"),
       MS+"likelihood-and-log-likelihood/":("probability-vs-likelihood","likelihood-and-log-likelihood","score-function","observed-vs-expected-information","regularity-conditions-preview")}
LESSONS=[u+s+"/" for u,l in UNITS.items() for s in l]
SECTIONS=("/probability/","/inference/","/modeling/","/descriptive/","/foundations/")
PAIRS=LESSONS+list(UNITS)+list(SECTIONS)+[CT+"welch-pooled-monte-carlo/"]

def page(route):
    d=ROOT/route.strip("/");return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(t,k):return re.search(r'^%s: "?(.*?)"?$'%k,t,re.M)[1]
def node(script,name,extra=()):
    code=("const fs=require('fs'),vm=require('vm');const c={window:{},document:{getElementById:()=>null}};vm.createContext(c);"
          "for(const f of process.argv.slice(1))vm.runInContext(fs.readFileSync(f,'utf8'),c);const L=c.window;console.log(JSON.stringify(%s));"%script)
    return json.loads(subprocess.run(["node","-e",code]+[str(ROOT/"js"/n) for n in (*extra,name)],check=True,capture_output=True,text=True).stdout)
def balanced(case,t,u,tags=("div","p","ul","ol","li","table","tr","td","a","span","section","details")):
    for tag in tags:case.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(u,tag))

class PairingLab(unittest.TestCase):
    F="pairing-gain-lab.js"
    def test_against_scipy(self):
        """SciPy: t.ppf(0.975, df) and the noncentral t distribution."""
        for args,tc,pa,pb in (("12,10,6,.7",2.2009851600916384,.6859889,.2901288),("3,10,6,0",4.302652729749462,.0746824,.0887747),("12,10,6,-.5",2.2009851600916384,.1952723,.2901288),("200,1,.2,.5",1.971956544249395,.8036667,.5140816),("30,5,-3,.4",2.045229642132703,.8262306,.6275046)):
            r=node("L.esaPairing.analyze(%s)"%args,self.F);self.assertAlmostEqual(r["paired"]["t"],tc,places=6);self.assertAlmostEqual(r["paired"]["power"],pa,places=6);self.assertAlmostEqual(r["separate"]["power"],pb,places=6)
    def test_formulas(self):
        for n,s,p in ((12,10,.7),(40,3,-.4),(5,1,0)):
            r=node("L.esaPairing.analyze(%d,%r,1,%r)"%(n,s,p),self.F);self.assertAlmostEqual(r["paired"]["se"],s*math.sqrt(2*(1-p)/n));self.assertAlmostEqual(r["separate"]["se"],s*math.sqrt(2/n));self.assertAlmostEqual(r["sdDiff"]**2,2*s*s*(1-p))
            e=r["even"];self.assertAlmostEqual(node("(r=>r.paired.half/r.separate.half)(L.esaPairing.analyze(%d,%r,1,%r))"%(n,s,e),self.F),1,places=9);self.assertGreater(e,0)
        self.assertAlmostEqual(node("L.esaPairing.paired(12,10,0,.3).power",self.F),.05,places=8)
    def test_limits_and_text(self):
        for bad in ("2,1,1,0","201,1,1,0","12.5,1,1,0","12,0,1,0","12,1,NaN,0","12,1,1,.96","12,1,1,-.91","'12',1,1,0"):self.assertIsNone(node("L.esaPairing.analyze(%s)"%bad,self.F),bad)
        self.assertEqual((f"{10*math.sqrt(.6/12):.2f}",f"{10*math.sqrt(2/12):.2f}"),("2.24","4.08"))
        for p in ("","/ar"):
            for s in ("2.24","4.08","2.201","2.074"):self.assertIn(s,text(page(p+CT+"paired-t-test")))

class QuantileLab(unittest.TestCase):
    F="quantile-cdf-lab.js"
    def test_values(self):
        for d,x,u,F,left,q,at in (("mixed",0,.5,.3,0,5*math.log(1.4),.5),("mixed",0,.2,.3,0,0,.3),("mixed",-1,.3,0,0,0,.3),("die",3,.5,.5,1/3,3,.5),("die",3.5,.51,.5,.5,4,2/3),("die",9,.999,1,1,6,1),("wait",5,.9,1-math.exp(-1),1-math.exp(-1),5*math.log(10),.9)):
            r=node("L.esaQuantile.analyze('%s',%r,%r,135)"%(d,x,u),self.F)
            for k,v in (("F",F),("left",left),("point",F-left),("q",q),("atQ",at)):self.assertAlmostEqual(r[k],v,places=10,msg=(d,x,u,k))
            self.assertAlmostEqual(r["share"],F,delta=4*math.sqrt(F*(1-F)/5000)+1e-9)
        for d,m,sd in (("mixed",3.5,math.sqrt(.7*50-3.5**2)),("die",3.5,math.sqrt(35/12)),("wait",5,5)):
            r=node("L.esaQuantile.analyze('%s',0,.5,135)"%d,self.F);self.assertEqual(r["mean"],m);self.assertAlmostEqual(r["average"],m,delta=4*sd/math.sqrt(5000))
    def test_quantile_is_the_smallest_value(self):
        """Q(u) = min{x: F(x) >= u} on a grid of probabilities."""
        for d in ("die","wait","mixed"):
            bad=node("Array.from({length:999},(_,i)=>(i+1)/1000).filter(u=>{const D=L.esaQuantile.DISTS['%s'],q=D.Q(u);return D.F(q)<u-1e-9||(q>1e-6&&D.F(q-1e-6)>=u+1e-9);})"%d,self.F);self.assertEqual(bad,[],d)
    def test_limits_and_text(self):
        for bad in ("'coin',0,.5,1","'die',101,.5,1","'die',0,0,1","'die',0,1,1","'die',NaN,.5,1","'die',0,.5,0","'toString',0,.5,1"):self.assertIsNone(node("L.esaQuantile.analyze(%s)"%bad,self.F),bad)
        self.assertEqual(f"{5*math.log(.7/.5):.2f}","1.68")
        for p in ("","/ar"):self.assertIn("1.68",text(page(p+RV+"cumulative-distribution-function")))

class ViolationLab(unittest.TestCase):
    F="assumption-violation-lab.js"
    # kind, s, n, x0: slope SD, slope SE, mean bias, mean SD, mean SE (R, exact) and coverage of slope, mean, new case (NumPy, 100,000+ samples)
    R=(("none",0,40,1,.267,.267,0,.310,.310,.950,.950,.950),("curve",.8,40,1,.267,.300,-1.039,.310,.349,.972,.147,.890),("spread",.8,40,1,.283,.267,0,.407,.310,.936,.865,.792),("serial",.8,40,1,.585,.235,0,.696,.274,.571,.561,.853),("skew",1,40,1,.267,.267,0,.310,.310,.951,.945,.944))
    def test_exact_and_simulated(self):
        for kind,s,n,x0,a,b,c,d,e,*cover in self.R:
            r=node("L.esaViolation.analyze('%s',%r,%d,%r,135)"%(kind,s,n,x0),self.F)
            for got,want in zip((r["slope"]["sd"],r["slope"]["se"],r["mean"]["bias"],r["mean"]["sd"],r["mean"]["se"]),(a,b,c,d,e)):self.assertAlmostEqual(got,want,delta=.00051,msg=kind)
            self.assertAlmostEqual(r["slope"]["bias"],0,places=9)
            for k,w in zip(("slope","mean","fresh"),cover):self.assertAlmostEqual(r[k]["cover"],w,delta=4*math.sqrt(w*(1-w)/4000)+.004,msg=(kind,k))
        for df,t in ((8,2.306004),(38,2.024394),(198,1.972017)):self.assertAlmostEqual(node("L.esaViolation.tcrit(%d)"%df,self.F),t,places=5)
    def test_limits(self):
        for bad in ("'x',0,40,0,1","'none',1.1,40,0,1","'none',0,9,0,1","'none',0,201,0,1","'none',0,40,1.1,1","'none',0,40,0,0","'none',NaN,40,0,1"):self.assertIsNone(node("L.esaViolation.analyze(%s)"%bad,self.F),bad)

class Labs(unittest.TestCase):
    def test_pages_and_ids(self):
        for file,prefix,rels in (("pairing-gain-lab.js","esa-pair",(CT+"paired-t-test","/ar"+CT+"paired-t-test")),("quantile-cdf-lab.js","esa-quant",(RV+"cumulative-distribution-function","/ar"+RV+"cumulative-distribution-function")),("assumption-violation-lab.js","esa-viol",(A31,))):
            src=(ROOT/"js"/file).read_text(encoding="utf-8")
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
            for rel in rels:
                t=page(rel);self.assertEqual(t.count("/js/"+file),1,rel);self.assertIn("noscript",t);self.assertEqual('id="%s-lab" data-locale="ar"'%prefix in t,rel.startswith("/ar/"))
                for i in set(re.findall(r'\$\("(%s-[a-z0-9]+)"\)'%prefix,src)):self.assertEqual(t.count('id="%s"'%i),1,(rel,i))
    def test_welch_script_is_bilingual_and_unchanged(self):
        dep=("welch-two-sample-explorer.js","pooled-two-sample-comparison.js");r=node("L.esaT89Simulation.simulate({n1:12,n2:30,sd1:1,sd2:2,effect:1,reps:300,seed:2026})","welch-pooled-monte-carlo.js",dep)
        self.assertEqual(r["reps"],300);self.assertLess(r["nullPooled"]["rate"],r["nullWelch"]["rate"])  # small group, small SD: pooled test is conservative
        self.assertIn("ويلش",(ROOT/"js/welch-pooled-monte-carlo.js").read_text(encoding="utf-8"))

class Corrections(unittest.TestCase):
    def test_classical_tests(self):
        for s,bad,good in (("post-hoc-tests-and-multiple-comparisons-preview","performed after a significant omnibus test","Not for the Tukey, Bonferroni or Holm procedures"),("post-hoc-tests-and-multiple-comparisons-preview","We now know that at least one mean differs","This is evidence, not proof"),
                           ("one-way-anova-f-test","A significant result implies","is evidence that at least one mean differs, not proof"),("one-way-anova-f-test","Is always positive","Takes no negative values"),("decision-framework-and-assumptions","Most test statistics follow","an F statistic is a ratio of two mean squares"),
                           ("decision-framework-and-assumptions","differ mainly in their formulas","A level chosen afterwards no longer limits"),("cohens-kappa","is systematic disagreement","is less agreement than expected by chance"),("paired-t-test","Pairing often reduces variability","only if the correlation is positive")):
            t=text(page(CT+s));self.assertNotIn(bad,t);self.assertIn(good,t)
        for s,good in (("post-hoc-tests-and-multiple-comparisons-preview","لا يلزم ذلك لإجراءات توكي وبونفيروني وهولم"),("one-way-anova-f-test","لا برهان عليه"),("cohens-kappa","فهي لا تثبت وجود اختلاف منهجي"),("decision-framework-and-assumptions","نسبة بين متوسطي مربعات"),("paired-t-test","فقط إذا كان الارتباط موجبًا")):self.assertIn(good,text(page("/ar"+CT+s)))
        for p in ("","/ar"):self.assertIn("81(396), 1000–1004",text(page(p+CT+"post-hoc-tests-and-multiple-comparisons-preview")))
    def test_random_variables(self):
        for s,bad,good in (("continuous-random-variables","A continuous variable has infinitely many possible values. Probability must","Infinitely many possible values are not the reason"),("cumulative-distribution-function","the CDF is usually smooth","The CDF Is Continuous from the Right"),("expectation","Although the mathematical details differ","The Cauchy distribution has no expected value at all")):
            t=text(page(RV+s));self.assertNotIn(bad,t);self.assertIn(good,t)
        self.assertIn("وليس لتوزيع كوشي قيمة متوقعة أصلًا",text(page("/ar"+RV+"expectation")))

class Course(unittest.TestCase):
    def test_numbers(self):
        x=text(page(A31))
        for s in ("0.585 0.235 0.696 0.274","95.0 14.7 86.4 55.9 94.6","−1.039","skewness 0.86","1(5), 799–821"):self.assertIn(s,x)
        self.assertEqual(f"{(.585/.235)**2:.1f}","6.2")
        x=text(page(A32));m=386;r=lambda e,h,s:e/(s*math.sqrt(1-h));t=lambda r,m:r*math.sqrt((m-1)/(m-r*r))
        for e,h,a,b in ((2.690088,.018177,4.741,4.879),(-1.539,.049,-2.756,-2.780)):self.assertAlmostEqual(r(e,h,.57271),a,delta=.002);self.assertAlmostEqual(t(r(e,h,.57271),m),b,delta=.003)
        self.assertAlmostEqual(2.690/(1-.018177),2.740,delta=.001);self.assertAlmostEqual(.412784/(1-.10141),.459,delta=.001);self.assertEqual((f"{6/392:.4f}",f"{12/392:.4f}"),("0.0153","0.0306"))
        y=[1,2,3,2,1,50];mean=sum(y)/6;s=math.sqrt(sum((v-mean)**2 for v in y)/5);q=r(50-mean,1/6,s);self.assertEqual((f"{q:.2f}",f"{t(q,5):.1f}"),("2.23","52.6"))
        for s in ("2.23","52.6","0.0006","32(1), 17–22","PRESS is 131.2"):self.assertIn(s,x)
    def test_leverage_theorem(self):
        """Theorem 3.2.1 and 3.2.3 for simple regression, recalculated from the definitions."""
        x,y=[1,2,4,7,11,11],[2,1,5,6,12,9];n=len(x);mx=sum(x)/n;sxx=sum((v-mx)**2 for v in x)
        def fit(x,y):
            a,b=sum(x)/len(x),sum(y)/len(y);k=sum((u-a)*(v-b) for u,v in zip(x,y))/sum((u-a)**2 for u in x);return b-k*a,k
        h=[1/n+(v-mx)**2/sxx for v in x];self.assertAlmostEqual(sum(h),2);self.assertLessEqual(h[-1],.5);b0,b1=fit(x,y)
        for i in range(n):
            c0,c1=fit(x[:i]+x[i+1:],y[:i]+y[i+1:]);self.assertAlmostEqual(y[i]-c0-c1*x[i],(y[i]-b0-b1*x[i])/(1-h[i]))
    def test_pages_and_scripts(self):
        for no,u in (("3-1",A31),("3-2",A32)):
            t=page(u);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertNotRegex(re.sub(r"<pre.*?</pre>|<script.*?</script>","",t,flags=re.S),r"\$|\*\*")
            for lang,ext in (("r","R"),("python","py")):
                src=(ROOT/("courses/regression/code/lesson-%s.%s"%(no,ext))).read_text(encoding="utf-8");blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
                self.assertEqual(len(blocks),3);self.assertIn("lesson-%s.%s"%(no,ext),t)
                for b in blocks:self.assertIn(b,src)
            ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
            for a in re.findall(r'href="#([^"]+)"',t):self.assertIn(a,ids)
            for img in re.findall(r'src="(/images/[^"]+)"',t):self.assertTrue((ROOT/img.strip("/")).is_file(),img)
            balanced(self,t,u);self.assertIn('href="%s"'%u,page(CR));self.assertIn('href="%s"'%u,(ROOT/"index.html").read_text(encoding="utf-8"))
        self.assertIn('href="%s">Lesson 3.1'%A31,page("/courses/regression/module-2/case-study/"));self.assertIn('href="%s"'%CR,page("/courses/regression/"))

class Arabic(unittest.TestCase):
    def main(self,t):
        t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}","",t,flags=re.S);m=re.search(r'<div id="continue-reading',t);depth=0
        if m:  # the "Continue reading" box exists on the English pages only
            for x in re.finditer(r"<div\b|</div>",t[m.start():]):
                depth+=1 if x[0]!="</div>" else -1
                if not depth:t=t[:m.start()]+t[m.start()+x.end():];break
        return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
    def test_structure_numbers_and_formulas(self):
        for u in PAIRS:
            en,raw=self.main(page(u)),page("/ar"+u);ar=self.main(raw);balanced(self,raw,u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","input","button","label","figure","svg","select"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub(r"[₀-₉]","",text(t))));self.assertEqual(nums(en),nums(ar),u)
            tex=lambda t:[re.sub(r"\s","",x) for x in re.findall(r"\\\[(.*?)\\\]",t,re.S)];self.assertEqual(tex(en),tex(ar),u)
            self.assertNotIn("localStorage",raw);self.assertNotRegex("".join(tex(raw)),"[\u0600-\u06ff]")
    def test_pairs_and_links(self):
        index=page("/ar/");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");data=(ROOT/"_data/translations.yml").read_text(encoding="utf-8")
        for u in PAIRS:
            en,ar=page(u),page("/ar"+u);pair=front(ar,"translation_pair");self.assertEqual(pair,front(en,"translation_pair"))
            self.assertEqual(layout.count('translation_pair == "%s"'%pair),1,pair);self.assertEqual(data.count("- id: %s\n  en: %s\n  ar: /ar%s\n"%(pair,u,u)),1,pair);self.assertEqual(len(re.findall(r"^- id: %s$"%re.escape(pair),data,re.M)),1,pair)
            self.assertTrue(70<=len(front(ar,"description"))<=200,u);self.assertEqual(index.count('href="/ar%s"'%u),1,u);self.assertIn('href="/ar%s" lang="ar"'%u,en)
            for h,rest in re.findall(r'href="(/(?!ar/)[^"]*)"([^>]*)>',ar):
                if h!=u:self.assertIn('lang="en" dir="ltr"',rest,(u,h));self.assertFalse((ROOT/"ar"/h.strip("/")/"index.md").is_file(),(u,h))
    def test_section_pages(self):
        for s in SECTIONS:
            hrefs=lambda t:re.findall(r'<h3>\s*<a href="([^"]+)"',t);en,ar=hrefs(page(s)),hrefs(page("/ar"+s));self.assertEqual(["/ar"+h for h in en],ar);self.assertGreaterEqual(len(ar),7)
            if s!="/foundations/":
                for h in ar:self.assertIn('href="/ar%s"'%s,page(h),h)
        self.assertIn('href="/ar/foundations/"',page("/ar/foundations/what-comes-next-descriptive-statistics"))
    def test_code_alignment_rule(self):self.assertIn('html[dir="rtl"] pre{direction:ltr;text-align:left}',(ROOT/"_layouts/default.html").read_text(encoding="utf-8"))

if __name__=="__main__":unittest.main()
