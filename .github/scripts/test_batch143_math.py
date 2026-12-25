"""Batch #143: corrected statements in the Common Distributions lessons (EN + AR), Arabic Assumptions & Validity unit, regression lesson 3.6
(multicollinearity) with its lab, printable summary of hypothesis testing, dates in the sitemap, llms.txt and page titles. Closed forms are
recomputed here with the standard library; p-values come from SciPy 1.18.1; the car results come from R 4.3.3 and NumPy."""
import datetime
import html
import json
import math
import re
import subprocess
import unittest
from statistics import NormalDist,mean,stdev
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main
from update_last_modified import pages,visible

D="/probability/distributions/%s-distribution/";AV="/applied-statistics/assumptions/";L36="/courses/regression/module-3/multicollinearity/";HS="/inference/hypothesis-testing/summary/"
UNIT=[AV]+[AV+s+"/" for s in ("what-are-assumptions","why-assumptions-matter","common-assumptions","violations","checking")]
ORDER=("bernoulli","binomial","geometric","negative-binomial","poisson","hypergeometric","uniform","exponential","gamma","beta","normal","lognormal")
phi=NormalDist().cdf

class Corrections(unittest.TestCase):
    CASES=[("negative-binomial",("skewness becomes more pronounced when success probabilities are small",),("but not more skewed","(2 − p)/√(r(1 − p))","1.16 when p = 0.05","2.01 when p = 0.9"),("(2 − p)/√(r(1 − p))","1.16","2.01")),
        ("geometric",("Any first-success waiting problem",),("Equipment that wears out",),("يبلى مع الاستعمال",)),
        ("normal",("averages of many independent observations tend",),("finite, positive variance","Cauchy"),("تباينه منتهيًا",)),
        ("gamma",("Greater shape values increase variability",),("1/√α","0.25 for α = 16"),("1/√α","0.25")),
        ("lognormal",("appear whenever growth","Repeated multiplication naturally","Strong right skewness is common"),("not a proof that it fits","always right-skewed"),("لوغاريتم حاصل الضرب",)),
        ("poisson",("The average rate remains constant.",),("average event intensity is constant",),())]
    def test_statements(self):
        for d,bad,good,agood in self.CASES:
            t,a=text(page(D%d)),text(page("/ar"+D%d));[self.assertNotIn(x,t,d) for x in bad];[self.assertIn(x,t,d) for x in good];[self.assertIn(x,a,d) for x in agood]
            balanced(self,page(D%d),d);balanced(self,page("/ar"+D%d),"ar "+d)
    def test_negative_binomial_skewness(self):
        def skew(r,p):                                                    # from the probabilities themselves
            f=p**r;k=r;m=[0]*4;x=[]
            while k<r/p+60*math.sqrt(r*(1-p))/p+60:x.append((k,f));k+=1;f*=(k-1)/(k-r)*(1-p)
            mu=sum(k*f for k,f in x);v=sum((k-mu)**2*f for k,f in x);return sum((k-mu)**3*f for k,f in x)/v**1.5
        for p,w in ((.05,"1.16"),(.5,"1.22"),(.9,"2.01")):self.assertAlmostEqual(skew(3,p),(2-p)/math.sqrt(3*(1-p)),6);self.assertEqual(f"{skew(3,p):.2f}",w)
        self.assertLess(skew(6,.5),skew(3,.5))
    def test_arabic_lessons_follow_the_unit(self):
        for i,d in enumerate(ORDER):
            t=page("/ar"+D%d);nav=re.findall(r'href="([^"]+)"',t[t.rindex('<div class="lesson-nav">'):])
            self.assertEqual(nav[:2],["/ar"+D%ORDER[i-1] if i else "/ar/probability/distributions/","/ar"+D%ORDER[i+1] if i<11 else "/ar/probability/lln-clt/"],d);self.assertNotIn("الدرس التالي باللغة الإنجليزية",t)
    def test_learning_paths(self):
        for f in ("index","advanced"):self.assertIn("3 lessons",(ROOT/("learning-paths/%s.md"%f)).read_text(encoding="utf-8"))
        for f in ("index","beginner"):self.assertNotIn("first guide",(ROOT/("learning-paths/%s.md"%f)).read_text(encoding="utf-8"))
        self.assertEqual(len([p for p in (ROOT/"machine-learning/split-and-leakage").iterdir() if p.is_dir()]),3)

class Assumptions(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","ul","table","strong","section"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(ar),u)
            for bad in ("localStorage","[[","عبارة عن","حجوم"," | "):self.assertNotIn(bad,raw,u)
            self.assertEqual(re.findall(r"<th>",raw),[],u)
    def test_no_english_sentences_remain(self):
        for u in UNIT+[HS]:
            t=re.sub(r'<a [^>]*lang="en".*?</a>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b(id|class|style|href|type|src|role|for|dir|scope)="[^"]*"',"",re.sub(r"^---.*?^---|\\\[.*?\\\]|\{%.*?%\}|<script.*?</script>|<style.*?</style>","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}));paired={r[1] for r in rows}
        for u in UNIT+[HS]:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows)
            self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(ar,"description"))<=200,u);self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="(%s[^"]*)"[^>]*>(?!English version)'%AV,f.read_text(encoding="utf-8")):self.fail((f,h))
    def test_selective_sample_row(self):
        z=1.96
        for n,w in ((100,"49%"),(400,"2%")):s=.2*math.sqrt(n);self.assertEqual(f"{100*(phi(z-s)-phi(-z-s)):.0f}%","48%" if n==100 else w)   # known sigma: 48.4%; the page uses t
        self.assertIn("49%",text(page("/ar"+AV+"violations/")))

def js(expr):
    code="const vm=require('vm'),fs=require('fs');const w={},c={window:w,document:{getElementById(){return null}},Math,Number,Array,Object,String};vm.createContext(c);vm.runInContext(fs.readFileSync('js/collinear-estimates-lab.js','utf8'),c);const Q=w.esaColle;console.log(JSON.stringify(%s))"%expr
    return json.loads(subprocess.run(["node","-e",code],cwd=ROOT,capture_output=True,text=True,check=True).stdout)

class Lab(unittest.TestCase):
    def test_exact_values(self):
        for r,n,s in ((.9,50,2),(0,50,2),(-.9,50,2),(.99,10,10),(.5,1000,.1)):
            q=js("Q.analyze(%s,%s,%s,143)"%(r,n,s));v=s*s/n/(1-r*r);sd=[math.sqrt(v),math.sqrt(v),math.sqrt(2*v*(1-r)),math.sqrt(2*v*(1+r))]
            for row,x in zip(q["rows"],sd):
                self.assertAlmostEqual(row["sd"],x,9);self.assertAlmostEqual(row["wrong"],phi(-row["value"]/x),7);self.assertLess(abs(row["simSD"]/x-1),.09)   # 4 standard errors of an SD from 1000 draws
            self.assertAlmostEqual(q["vif"],1/(1-r*r),9);self.assertAlmostEqual(q["index"],math.sqrt((1+abs(r))/(1-abs(r))),9);self.assertEqual(len(q["draws"]),1000)
    def test_correlation_of_the_estimates(self):
        d=js("Q.draws(.9,50,2,143)");x,y=zip(*d);c=sum((a-mean(x))*(b-mean(y)) for a,b in d)/999/stdev(x)/stdev(y);self.assertAlmostEqual(c,-.9,delta=.03);self.assertAlmostEqual(mean(x),1,delta=.09);self.assertAlmostEqual(mean(y),.5,delta=.09)
    def test_input_limits_and_safety(self):
        self.assertEqual(js("[Q.analyze(1,50,2,1),Q.analyze(.9,9,2,1),Q.analyze(.9,50,0,1),Q.analyze(.9,50.5,2,1),Q.analyze(.9,50,2,0),Q.analyze(NaN,50,2,1)]"),[None]*6);self.assertEqual(js("Q.draws(.9,50,2,7)"),js("Q.draws(.9,50,2,7)"))
        src=(ROOT/"js/collinear-estimates-lab.js").read_text(encoding="utf-8");[self.assertNotIn(w,src) for w in ("innerHTML","fetch(","localStorage","Math.random")]
    def test_numbers_in_the_text(self):
        t=text(page(L36));q=js("Q.analyze(.9,50,2,143)");r=q["rows"];self.assertEqual((f'{q["vif"]:.2f}',f'{100*r[1]["wrong"]:.1f}',f'{r[3]["sd"]/r[2]["sd"]:.1f}'),("5.26","22.0","4.4"))
        for x in ("the VIF is 5.26","22.0% of all studies","4.4 times as precise"):self.assertIn(x,t)
        self.assertLess(js("Q.exact(.9,1000,2)")[1]["wrong"],.001)

class Lesson36(unittest.TestCase):
    def test_theorems(self):
        r=.95;self.assertAlmostEqual(math.sqrt((1+r)/(1-r)),6.245,3)
        s2,S11,S22,rho=1.7,3.,5.,.6                                         # Theorem 3.6.3: equality exactly at |b2| = SD(b2 hat)
        for f,better in ((.99,True),(1.01,False)):
            b2=f*math.sqrt(s2/((1-rho**2)*S22));short=s2/S11+(b2*rho*math.sqrt(S11*S22)/S11)**2;self.assertEqual(short<s2/((1-rho**2)*S11),better)
        lam=(.0325,.094,.1445,.4299,.8312,1.2757,4.1923);vif=(8.577,6.159,1.294,1.649,1.763,22.716,10.710)
        self.assertAlmostEqual(sum(vif),52.87,2);self.assertAlmostEqual(sum(1/x for x in lam),52.87,delta=.1);self.assertAlmostEqual(sum(lam),7,2);self.assertEqual(f"{math.sqrt(lam[-1]/lam[0]):.1f}","11.4");self.assertLessEqual(max(vif),1/lam[0])
    def test_arithmetic(self):
        t=text(page(L36))
        self.assertEqual((f"{math.sqrt(8.58/4.92):.2f}",f"{.099/.076:.1f}",f"{1/.0325:.1f}"),("1.32","1.3","30.8"));self.assertEqual((round(100*.041/1.305),round(100*.137/.366)),(3,37));self.assertAlmostEqual(.211/.041,5,delta=.2)
        F=((126.60678510441151-123.87568420397669)/2)/(123.87568420397669/384);self.assertEqual(f"{F:.2f}","4.23");self.assertEqual(f"{(1+2*F/384)**(-192):.3f}","0.015")   # exact upper tail for 2 and 384 df
        self.assertEqual((f"{.6-1.96*.5:.1f}",f"{.6+1.96*.5:.1f}"),("-0.4","1.6"))
        for x in ("4.23","34.2","factor 1.31","37%","1.22 to 1.39","from 0.010 to 0.153","−0.125 (SE 0.100)"):self.assertIn(x,t)
    def test_code_matches_the_scripts(self):
        t=page(L36)
        for ext,lang in (("R","r"),("py","python")):
            src=(ROOT/("courses/regression/code/lesson-3-6."+ext)).read_text(encoding="utf-8");b=[html.unescape(x) for x in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
            self.assertEqual(len(b),3);left=src
            for x in b:self.assertIn(x,src);left=left.replace(x,"")
            self.assertEqual([l for l in left.splitlines() if l.strip() and not l.startswith("#")],[])
            if ext=="py":compile(src,"lesson-3-6.py","exec")
        for x in ("displacement    -0.349  0.131  22.716","sum of 1/eigenvalue 52.87, sum of the VIFs 52.87","all four up            1.305  0.041  1.224  1.386"):self.assertIn(x,html.unescape(t))
    def test_structure_and_navigation(self):
        t=page(L36);balanced(self,t,L36);ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)));[self.assertIn(a,ids) for a in re.findall(r'href="#([^"]+)"',t)];self.assertTrue(70<=len(front(t,"description"))<=200)
        self.assertNotIn("$",re.sub(r"<pre.*?</pre>","",t,flags=re.S));self.assertEqual(t.count("\\("),t.count("\\)"));self.assertEqual(t.count("\\["),t.count("\\]"))
        self.assertIn('href="%s">Lesson 3.6'%L36,page("/courses/regression/module-3/correlated-errors/"));self.assertIn('href="%s"'%L36,page("/courses/regression/module-3/"));self.assertIn('href="%s"'%L36,(ROOT/"index.html").read_text(encoding="utf-8"));self.assertIn("Modules 1 to 3 complete",page("/courses/"))
        self.assertEqual(text(page("/courses/regression/module-2/interpreting-coefficients-multiple/")).count("Lesson 3.6"),2)

class Summary(unittest.TestCase):
    def test_parity(self):
        en,ar=main(page(HS)),main(page("/ar"+HS));self.assertEqual(nums(re.sub(r"\\\[.*?\\\]","",en,flags=re.S)),nums(re.sub(r"\\\[.*?\\\]","",ar,flags=re.S)));self.assertEqual(re.findall(r"\\\[.*?\\\]",en,re.S),re.findall(r"\\\[.*?\\\]",ar,re.S))
        for tag in ("h2","h3","p","li","tr","th","td","strong"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),tag)
        for u in (HS,"/ar"+HS):balanced(self,page(u),u);self.assertEqual(page(u).count('class="card"'),8)
        for p in ("","/ar"):self.assertIn('href="%s%s"'%(p,HS),page(p+"/inference/hypothesis-testing/"))
    def test_examples(self):
        t=text(page(HS));two=lambda z:2*phi(-abs(z))
        self.assertAlmostEqual((492-500)/(20/10),-4);self.assertEqual(f"{two(4):.5f}","0.00006");self.assertAlmostEqual((18-20)/(4/5),-2.5)
        x=(5,4,5,3,4);T=mean(x)/(stdev(x)/math.sqrt(5));self.assertEqual((mean(x),f"{T:.2f}"),(4.2,"11.22"));u=T/math.sqrt(4+T*T);self.assertEqual(f"{1-u*(1+.5*(1-u*u)):.4f}","0.0004")
        a,b=100/25,144/25;self.assertEqual((f"{6/math.sqrt(a+b):.2f}",f"{(a+b)**2/(a*a/24+b*b/24):.1f}"),("1.92","46.5"));h=2.0123*math.sqrt(a+b);self.assertEqual((f"{6-h:.1f}",f"{6+h:.1f}"),("-0.3","12.3"))
        z=.1/math.sqrt(.25/200);self.assertEqual((f"{z:.2f}",f"{two(z):.4f}"),("2.83","0.0047"));z=.15/math.sqrt(.525*.475*.01);self.assertEqual((f"{z:.2f}",f"{two(z):.4f}"),("3.00","0.0027"))
        c=2*(15**2/55+15**2/45);self.assertEqual((f"{c:.2f}",f"{two(math.sqrt(c)):.5f}"),("18.18","0.00002"));self.assertEqual(f"{(1+2*13/6)**-3:.4f}","0.0066")   # upper tail of F(2, 6)
        self.assertEqual(f"{100*(1-.95**20):.0f}%","64%")
        for w in ("z = −4.00, p = 0.00006","t = −2.50, df = 24, p = 0.020","t = 11.22, df = 4, p = 0.0004","t = 1.92, df = 46.5, p = 0.061","z = 2.83, p = 0.0047","z = 3.00, p = 0.0027","χ² = 18.18, df = 1, p = 0.00002","F = 13.00, df = 2 and 6, p = 0.0066","it is 64%"):self.assertIn(w,t)

class Metadata(unittest.TestCase):
    def test_every_page_has_a_date(self):
        d=json.loads((ROOT/"_data/last_modified.json").read_text(encoding="utf-8"));want={p for p,_ in pages()}
        self.assertEqual(want-set(d),set(),"Run .github/scripts/update_last_modified.py");self.assertEqual(set(d)-want,set())
        days=[datetime.date.fromisoformat(x) for x in d.values()];self.assertGreater(len(set(days)),20);self.assertLessEqual(max(days),datetime.datetime.now(datetime.timezone.utc).date()+datetime.timedelta(days=1))
        self.assertIn("site.data.last_modified[page.path]",(ROOT/"sitemap.xml").read_text(encoding="utf-8"))
    def test_only_visible_text_counts(self):
        a='---\ntitle: T\npermalink: /x/\n---\n<p class="a">Text</p><script>1</script>';self.assertEqual(visible(a),visible(a.replace('class="a"','class="b"').replace("1<","2<").replace("/x/","/y/")));self.assertNotEqual(visible(a),visible(a.replace("Text","Test")))
    def test_schema_and_titles(self):
        s=(ROOT/"_includes/schema-org.html").read_text(encoding="utf-8");self.assertNotIn("SPSS",s);self.assertNotIn("Excel",s)
        seen=set()
        for u in ("extensions/odds","simple-linear-regression/prediction","simple-linear-regression/slope","simple-linear-regression/intercept","diagnostics/influence","diagnostics/leverage","assumptions/normality","assumptions/linearity","assumptions/independence","multiple-regression/coefficients"):
            t=front(page("/modeling/%s/"%u),"seo_title");self.assertTrue(20<=len(t)<=60,t);seen.add(t)
        self.assertEqual(len(seen),10)

if __name__=="__main__":unittest.main()
