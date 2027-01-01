"""Batch #148: corrected statements in regression Module 2, software guide 4 (simple linear regression) with data and scripts, Arabic section
pages for Software, Machine Learning and Mathematical Statistics, self-check questions for three Probability units, MathJax served from the site.
The scripts of the guide were run in R 4.3.3 and Python (pandas 3.0.5, SciPy 1.18.1); the closed forms are repeated here without SciPy.
RESET: 4,000 samples per setting in NumPy (frozen: 5.3% and 100%)."""
import csv
import hashlib
import html
import math
import re
import statistics as st
import unittest
from fractions import Fraction
from itertools import product
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

M2="courses/regression/module-2/";G4="/software/simple-linear-regression/";PB="/probability/"
SECTIONS=("software","machine-learning","mathematical-statistics")
QUIZ={PB+"basics/":("esa-basics-check","cabbca"),PB+"random-variables/":("esa-rv-check","bacbac"),PB+"expectation-variance/":("esa-ev-check","bcacab")}
raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
lesson=lambda s:text(raw(M2+s+"/index.html"))

class Corrections(unittest.TestCase):
    def test_p_value(self):
        t=raw(M2+"inference-coefficients/index.html");self.assertNotIn("10^{-100}",t);self.assertIn(r"p \approx 7\times10^{-81}",t)
        # two-sided p from the t density: integral over the tail with df 390 (t = b/se of the simple regression)
        T,m=24.489135,390;c=math.exp(math.lgamma((m+1)/2)-math.lgamma(m/2))/math.sqrt(m*math.pi);h=.002
        p=2*h*sum((.5 if k in (0,8000) else 1)*c*(1+(T+k*h)**2/m)**(-(m+1)/2) for k in range(8001));self.assertAlmostEqual(p/7.03e-81,1,delta=.01)
    def test_reset(self):
        t=lesson("polynomial-terms-model-specification");self.assertNotIn("does not find an omitted variable whose effect is linear",t)
        for w in ("is itself curved","it rejected in 5% of the samples","if the mean of that variable is linear in the predictors"):self.assertIn(w,t)
    def test_leverage(self):
        t=lesson("least-squares-matrix-form")
        for w in ("The check works in one direction only","0.0173","the heaviest 1982 car in the data weighs 3035 lb","A smaller leverage does not rule it out"):self.assertIn(w,t)
        A=[[398,1182.229,30252],[1182.229,3796.427,89480.187],[30252,89480.187,2304884]]                 # X'X as printed in Lesson 2.2
        def h(x):
            M=[r[:]+[v] for r,v in zip(A,x)]
            for i in range(3):
                for k in range(i+1,3):f=M[k][i]/M[i][i];M[k]=[a-f*b for a,b in zip(M[k],M[i])]
            z=[0]*3
            for i in (2,1,0):z[i]=(M[i][3]-sum(M[i][j]*z[j] for j in range(i+1,3)))/M[i][i]
            return sum(a*b for a,b in zip(x,z))
        self.assertAlmostEqual(h([1,4,82]),.0173,delta=.0002);self.assertAlmostEqual(h([1,4.5,82]),.0239,delta=.0002)
    def test_software_statements_and_pointers(self):
        t=lesson("matrix-formulation");self.assertNotIn("never inverts",t);self.assertIn("PROC REG in SAS",t);self.assertNotIn("Module 5",t)
        self.assertNotIn("Statistical software uses the",lesson("least-squares-matrix-form"));self.assertNotIn("Module 5",lesson("from-one-to-many-predictors"));self.assertIn("Lesson 2.3 gives a formal tool",lesson("from-one-to-many-predictors"));self.assertNotIn("splines (Module 5)",lesson("polynomial-terms-model-specification"))

class Guide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.all=list(csv.DictReader((ROOT/G4.strip("/")/"deliveries.csv").open(encoding="utf-8")));cls.d=[(float(r["distance_km"]),float(r["minutes"])) for r in cls.all if r["minutes"]]
    def test_results(self):
        x,y=zip(*self.d);n=len(x);mx,my=st.mean(x),st.mean(y);sxx=sum((a-mx)**2 for a in x);b=sum((a-mx)*(c-my) for a,c in self.d)/sxx;a0=my-b*mx;e=[c-a0-b*a for a,c in self.d];s=math.sqrt(sum(v*v for v in e)/(n-2));t=2.003241
        se=s/math.sqrt(sxx);r2=1-sum(v*v for v in e)/sum((c-my)**2 for c in y);rev=b*sxx/sum((c-my)**2 for c in y);h=1/n+(10-mx)**2/sxx;m=a0+10*b;q=[v/s/math.sqrt(1-1/n-(a-mx)**2/sxx) for v,a in zip(e,x)]
        self.assertEqual((len(self.all),n,min(x),max(x)),(60,58,1.6,19.9))
        self.assertEqual([f"{v:.3f}" for v in (a0,b,s,r2,rev,1/b)],["13.150","2.476","5.198","0.870","0.351","0.404"])
        self.assertEqual([f"{v:.2f}" for v in (b,b-t*se,b+t*se,min(q),max(q),b*rev)],["2.48","2.22","2.73","-2.35","2.06","0.87"])
        self.assertEqual([f"{v:.1f}" for v in (m,m-t*s*h**.5,m+t*s*h**.5,m-t*s*(1+h)**.5,m+t*s*(1+h)**.5,a0+60*b,a0+1.6*b,a0+19.9*b)],["37.9","36.5","39.3","27.4","48.4","161.7","17.1","62.4"])
        z=[v*v for v in x];                                                                                  # squared term: partial F on 1 and 55 df
        zr=[c-st.mean(z)-(a-mx)*sum((p-mx)*r for p,r in zip(x,z))/sxx for a,c in zip(x,z)];g=sum(p*r for p,r in zip(zr,e))**2/sum(p*p for p in zr);sse=sum(v*v for v in e);self.assertAlmostEqual(g/((sse-g)/(n-3)),2.2298,places=3)
        for u in (G4,"/ar"+G4):
            w=text(page(u));[self.assertIn(v,w,u) for v in ("13.15","2.476","2.48","2.22","2.73","5.198","0.870","36.5","39.3","27.4","48.4","161.7","0.351","0.404","0.14","−2.35","2.06","4.3","5.1","5.5")]
    def test_code_matches_the_scripts(self):
        en,ar=page(G4),page("/ar"+G4);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(en),pre(ar));self.assertEqual(len(pre(en)),20)
        for cls,ext in (("r","R"),("python","py")):
            src=raw(G4.strip("/")+"/simple-linear-regression."+ext);left=src
            for x in [html.unescape(b) for b in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,en,re.S)]:self.assertIn(x,src);left=left.replace(x,"")
            self.assertEqual([l for l in left.splitlines() if l.strip() and not l.startswith("#")],[])
            if ext=="py":compile(src,"guide4.py","exec")
    def test_parity_and_links(self):
        en,ar=main(page(G4)),main(page("/ar"+G4))
        for tag in ("h2","p","li","tr","th","td","details","strong","em","svg","circle"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),tag)
        strip=lambda t:re.sub(r"<pre.*?</pre>|<noscript>.*?</noscript>","",t,flags=re.S);self.assertEqual(nums(strip(page(G4))),nums(strip(page("/ar"+G4))));self.assertEqual(en.count("<circle"),116)
        for u in (G4,"/ar"+G4):t=page(u);balanced(self,t,u);ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)));[self.assertIn(a,ids) for a in re.findall(r'href="#([^"]+)"',t)];self.assertTrue(70<=len(front(t,"description"))<=200)
        for p in ("","/ar"):self.assertEqual(page(p+"/software/").count('href="%s%s"'%(p,G4)),2);self.assertIn('href="%s%s"'%(p,G4),page(p+"/software/two-categorical-variables/"))

class Sections(unittest.TestCase):
    def test_pairs_and_structure(self):
        rows=pairs(ROOT);paired={r[1] for r in rows};index=page("/ar/")
        for s in SECTIONS:
            u="/%s/"%s;en,ar=page(u),page("/ar"+u);self.assertIn((s+"-section",u,"/ar"+u),rows);self.assertEqual({front(t,"translation_pair") for t in (en,ar)},{s+"-section"});self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertEqual(index.count('href="/ar%s"'%u),1)
            for t in (en,ar):balanced(self,t,u);self.assertTrue(70<=len(front(t,"description"))<=200,u)
            a,b=(re.sub(r'<div id="continue-reading.*?(?=<div class="grid)',"",re.sub(r"<script.*?</script>|<!--.*?-->","",t,flags=re.S),flags=re.S) for t in (en,ar))
            for tag in ("h1","h2","h3","p","li","section"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,a)),len(re.findall(r"<%s[ >]"%tag,b)),(u,tag))
            for h,rest in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>',ar):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest)
            left=re.sub(r'<!--.*?-->|<a [^>]*lang="en".*?</a>|<[^>]+>'," ",ar.split("---",2)[2],flags=re.S);self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",left),[],u)
            for f in (ROOT/"ar"/s).glob("*/index.md"):self.assertIn('href="/ar%s"'%u,f.read_text(encoding="utf-8"),f)
    def test_no_promise_of_missing_guides(self):
        self.assertNotRegex(raw("about.md"),"SPSS|Excel")
        for f in ("beginner","index","intermediate"):self.assertNotRegex(re.sub(r"[Gg]uides for SPSS and Excel are planned","",raw("learning-paths/%s.md"%f)),"SPSS|Excel",f)
        for p in ("","/ar"):self.assertNotRegex(front(page(p+"/software/"),"description"),"SPSS|Excel")
        n=len([d for d in (ROOT/"software").iterdir() if d.is_dir()]);self.assertEqual(n,8);self.assertIn("Eight guides cover R and Python",raw("learning-paths/index.md"));self.assertIn("Its eight guides",raw("learning-paths/beginner.md"))

class SelfChecks(unittest.TestCase):
    def test_structure_keys_and_parity(self):
        for u,(pid,key) in QUIZ.items():
            got=[]
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);self.assertEqual(t.count("/js/self-check.js"),1);q=t[t.index('id="%s"'%pid):t.index('<script src="/js/self-check.js"')];self.assertNotIn("$",q)
                F=re.findall(r'<fieldset data-answer="(.)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S);self.assertEqual("".join(f[0] for f in F),key);self.assertEqual(len({f[1] for f in F}),6)
                for _,l,title,body in F:self.assertEqual(html.unescape(title),front(page(l),"title"));self.assertTrue(l.startswith(p+u));self.assertEqual(re.findall(r'value="(.)"',body),list("abc"));self.assertTrue(all(len(w)>15 for w in re.findall(r'data-why="([^"]+)"',body)))
                note=re.search(r"<noscript>(.*?)</noscript>",q,re.S)[1];W=("first","second","third") if not p else ("الأول","الثاني","الثالث");self.assertEqual([W.index(x) for x in re.findall("|".join(W),note)],["abc".index(a) for a in key]);got.append(t)
                self.assertEqual(q.count("\u2066"),q.count("\u2069"))
    def test_answers(self):
        coins=["".join(c) for c in product("HT",repeat=2)];self.assertEqual(sum("H" in c for c in coins),3);self.assertAlmostEqual(.5+.4-.2,.7)
        die=range(1,7);self.assertEqual({k for k in die if k%2==0 and k>3},{4,6});self.assertEqual({k for k in die if k%2==0 or k>3},{2,4,5,6});self.assertEqual(Fraction(sum(a+b==7 for a in die for b in die),36),Fraction(1,6))
        self.assertAlmostEqual(1-.2-.5,.3);self.assertAlmostEqual(.9-.6,.3);self.assertEqual((10*.1,st.pstdev([0,10]),st.pvariance([0,10])),(1,5,25))
        self.assertEqual((2*3+5,4+9,(3-2)**2),(11,13,1));self.assertEqual(sum(x*x*x for x in (-1,0,1)),0);self.assertEqual(f"{math.sqrt(.25*100+.25*100):.1f}","7.1")
        sd=lambda r:math.sqrt(50+2*.25*100*r);self.assertEqual((sd(1),sd(-.5)),(10,5))

class MathJax(unittest.TestCase):
    V=ROOT/"js/vendor/mathjax-3.2.2"
    def test_copy_is_unchanged(self):
        """Combined checksum of the 94 files, computed from the npm package mathjax-3.2.2.tgz (sha512 06df9249553c78…e5b43a11b, checked by the workflow until batch 149)."""
        files=sorted(p.relative_to(self.V).as_posix() for p in self.V.rglob("*") if p.is_file());h=hashlib.sha256()
        for f in files:h.update(f.encode()+b"\0"+hashlib.sha256((self.V/f).read_bytes()).hexdigest().encode()+b"\n")
        self.assertEqual((len(files),h.hexdigest()),(94,"38fd53dd4a996efac9105f186a13c217d14b191aedbb5b29bfb77062b903a63c"));self.assertIn("Apache License",(self.V/"LICENSE").read_text(encoding="utf-8"))
    def test_no_external_script(self):
        t=raw("_layouts/default.html");self.assertEqual(re.findall(r'(?:src|script\.src)\s*=\s*"(https?://[^"]+)"',t),[]);self.assertNotIn("jsdelivr",t)
        for f in ("tex-mml-chtml.js","input/tex/extensions/boldsymbol.js","a11y/explorer.js","sre/mathmaps/en.json","output/chtml/fonts/woff-v2/MathJax_Main-Regular.woff"):self.assertTrue((self.V/"es5"/f).is_file(),f)

if __name__=="__main__":unittest.main()
