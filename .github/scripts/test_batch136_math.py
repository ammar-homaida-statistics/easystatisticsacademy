"""Batch #136: glossary, first software guide, corrected Study Design lessons, Arabic Maximum Likelihood unit.
Guide numbers are recalculated here from the published CSV file; R 4.3.3 and pandas 3.0.5 gave the same values."""
from esa_layout import layout_text
import csv
import html
import json
import math
import re
import statistics as st
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
SD="/applied-statistics/study-design/";ML="/mathematical-statistics/maximum-likelihood-estimation/";GD="/software/import-to-description/";GL="/glossary/"
LESSONS=[ML+s+"/" for s in ("definition-of-mle","finding-mle-by-optimization","invariance-property-of-mle","existence-and-uniqueness","mle-examples-bernoulli-poisson-normal")]
PAIRS=[*LESSONS,ML,GD,GL]
STUDY=("experimental-vs-observational","common-designs","sampling-representativeness","bias-confounding","design-and-conclusions")

def page(route):return (ROOT/route.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(t,k):return re.search(r'^%s: "?(.*?)"?$'%k,t,re.M)[1]
def balanced(case,t,u):
    t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
    for tag in ("div","p","ul","ol","li","table","tr","td","th","a","span","section","details","dl","dt","dd","pre","code"):case.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(u,tag))

class Glossary(unittest.TestCase):
    ROW=re.compile(r'<div id="([a-z0-9-]+)"><dt>(.*?)</dt><dd>(.*?) <a href="([^"]+)" aria-label="([^"]+)">([^<]+)</a></dd></div>')
    def test_same_terms_in_both_languages(self):
        en,ar=self.ROW.findall(page(GL)),self.ROW.findall(page("/ar"+GL));self.assertEqual((len(en),len(ar)),(139,139));self.assertEqual(len({r[0] for r in en}),139)
        for a,b in zip(en,ar):
            self.assertEqual(a[0],b[0]);self.assertEqual("/ar"+a[3],b[3])
            ta=re.fullmatch(r'(.*?) — <span lang="ar" dir="rtl">(.*?)</span>',a[1]);tb=re.fullmatch(r'(.*?) — <span lang="en" dir="ltr">(.*?)</span>',b[1]);self.assertEqual((ta[1],ta[2]),(tb[2],tb[1]),a[0])
            for u in (a[3],b[3]):self.assertTrue(any((ROOT/u.strip("/")/("index."+x)).is_file() for x in ("md","html")),u)
            for r in (a,b):self.assertTrue(20<=len(text(r[2]))<=190,(r[0],len(text(r[2]))));self.assertTrue(text(r[2]).strip().endswith("."))
            self.assertRegex(ta[2],"[\u0600-\u06ff]")
        for t in (page(GL),page("/ar"+GL)):
            topics=re.findall(r'data-topic="([a-z]+)"',t);self.assertEqual(topics,re.findall(r'<option value="([a-z]+)">',t));self.assertEqual(len(topics),6);self.assertIn("139",front(t,"description"))
    def test_filter(self):
        code=("global.window={};global.document={getElementById:()=>null};require(process.argv[1]);const g=window.esaGlossary;"
              "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([q,t])=>g.matches(q,t))));")
        yes=[["cramer","Cramér–Rao lower bound"],["المقدر","المقدِّر"],["الوسيط","قيمة وسيط"],["وسيط","الوسيط"],["z score","Z-score"],["احصاءه","الإحصاءة"],["cooks","Cook’s distance"],["error standard","Standard error"],["","x"],["  ","x"],["BOX","Boxplot"]]
        no=[["median","Mean"],["standard mean","Standard error"],["<b>","Mean"]]
        r=json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/glossary.js"),json.dumps(yes+no)],check=True,capture_output=True,text=True).stdout)
        self.assertEqual(r,[True]*len(yes)+[False]*len(no))
        src=(ROOT/"js/glossary.js").read_text(encoding="utf-8")
        for bad in ("innerHTML","fetch(","eval(","localStorage"):self.assertNotIn(bad,src)

class Guide(unittest.TestCase):
    D=ROOT/GD.strip("/")
    def rows(self):
        with (self.D/"study-habits.csv").open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f))
    def test_raw_problems(self):
        r=self.rows();self.assertEqual(len(r),21);num=lambda k:[float(x[k]) for x in r if x[k]]
        h=num("hours");self.assertEqual((len(h),min(h),round(st.mean(h),2)),(20,-99,1.55));self.assertAlmostEqual(st.stdev(h),23.820546,places=6)
        self.assertEqual(sum(not x["score"] for x in r),1);self.assertEqual(round(st.mean(num("score")),2),73.25)
        self.assertEqual({k:sum(x["mode"]==k for x in r) for k in ("Campus","Online","online","Online ")},{"Campus":11,"Online":8,"online":1,"Online ":1})
        self.assertEqual(round(st.mean([v for v in h if v>=0]),2),6.84)
        seen={tuple(x.values()):x for x in r};self.assertEqual(st.mean(float(x["hours"]) for x in seen.values() if x["hours"]),1.0)
    def test_clean_results(self):
        d=[]
        for x in self.rows():
            y=(x["id"],x["mode"].strip().lower(),None if x["hours"] in ("","-99") else int(x["hours"]),int(x["score"]) if x["score"] else None)
            if y not in d:d.append(y)
        self.assertEqual(len(d),20);self.assertEqual(sum(x[2] is None for x in d),2);self.assertAlmostEqual(st.mean(x[2] for x in d if x[2] is not None),118/18)
        s=sorted(x[3] for x in d if x[3] is not None);self.assertEqual(len(s),19);self.assertAlmostEqual(st.mean(s),72.368421,places=6);self.assertAlmostEqual(st.stdev(s),9.411639,places=6)
        self.assertEqual([s[0],*st.quantiles(s,n=4,method="inclusive"),s[-1]],[55,65.5,72,79.5,90])
        for g,n,m,sd,med in (("campus",9,77,7.87,78),("online",10,68.2,9.02,68)):
            v=[x[3] for x in d if x[1]==g and x[3] is not None];self.assertEqual((len(v),round(st.mean(v),2),round(st.stdev(v),2),st.median(v)),(n,m,sd,med))
        for u in ("",'/ar'):
            t=text(page(u+GD))
            for x in ("1.55","6.84","6.56","73.25","72.37","8.8","72.368421","9.411639"):self.assertIn(x,t)
    def test_code_matches_the_scripts(self):
        for u in ("","/ar"):
            t=page(u+GD)
            for cls,f in (("r","import-to-description.R"),("python","import-to-description.py")):
                src=(self.D/f).read_text(encoding="utf-8");b=[html.unescape(x) for x in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,t,re.S)];self.assertEqual(len(b),6)
                for x in b:self.assertIn(x,src)
                self.assertIn('href="%s%s" download'%(GD,f),t)
        pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(page(GD)),pre(page("/ar"+GD)))
        self.assertEqual(page("/software/").count('href="%s"'%GD),2)

class StudyDesign(unittest.TestCase):
    def test_numbers(self):
        o=lambda a,b:a/(1-a)/(b/(1-b));t=text(page(SD+"bias-confounding/"))
        for a,b,s in ((.4,.2,"2.67"),(.4,.15,"3.78"),(.3,.15,"2.43")):self.assertEqual(f"{o(a,b):.2f}",s);self.assertIn("%.0f%% %.0f%% %s"%(100*a,100*b,s),t)
        t=text(page(SD+"common-designs/"))
        for m,e,s in ((100,20,"67%"),(400,80,"33%")):self.assertEqual("%.0f%%"%(100*40/(40+e)),s);self.assertAlmostEqual(40*(m-e)/(60*e),8/3);self.assertIn("40 of 100 %d of %d %s 2.67"%(e,m,s),t)
        t=text(page(SD+"sampling-representativeness/"));self.assertEqual((math.comb(4,2),round(100*.3/.45)),(6,67));self.assertEqual([100*math.sqrt(.25/n) for n in (100,400)],[5,2.5])
        for s in ("2 of the 6 possible pairs","30/45 = 67%","5 percentage points with n = 100 and 2.5 with n = 400"):self.assertIn(s,t)
    def test_corrected_statements(self):
        for s,bad,good in (("bias-confounding","a third variable influences both","share a common cause"),("bias-confounding","sometimes called a lurking variable","collider"),("bias-confounding","do not remember past events accurately","differ between the groups that are compared"),
                           ("common-designs","who share a common characteristic","do not yet have the outcome"),("common-designs","lack full randomization","without random assignment"),("design-and-conclusions","Because participants are assigned to conditions","Because the assignment is random"),
                           ("design-and-conclusions","require representative sampling","Random Sampling Is Not Random Assignment"),("experimental-vs-observational","related to both the predictor and outcome","a common cause of the predictor and the outcome"),
                           ("sampling-representativeness","has an equal chance of being selected","every possible sample of the chosen size")):
            t=text(page(SD+s+"/"));self.assertNotIn(bad,t);self.assertIn(good,t)
    def test_pages(self):
        for s in STUDY:
            t=page(SD+s+"/");balanced(self,t,s);js=t[t.index("<script>"):t.index("</script>")];self.assertLess(js.index("try {"),js.index("localStorage"));self.assertIn("catch (_)",js);self.assertTrue(70<=len(front(t,"description"))<=200)

class MaximumLikelihood(unittest.TestCase):
    def test_numbers(self):
        """The values quoted in the lessons, recalculated."""
        self.assertEqual([f"{math.comb(10,7)*p**7*(1-p)**3:.3f}" for p in (.3,.5)],["0.009","0.117"])
        lam,rows=2.0,[]
        for _ in range(4):
            q=math.exp(-lam);s=10/lam-5/(1-q);rows.append((f"{lam:.4f}",f"{s+0:.4f}"));lam-=s/(-10/lam**2+5*q/(1-q)**2)
        self.assertEqual(rows,[("2.0000","-0.7826"),("1.5093","0.2065"),("1.5897","0.0091"),("1.5936","0.0000")])
        self.assertEqual((f"{.7**7*.3**3:.6f}",f"{.3**7*.7**3:.6f}"),("0.002224","0.000075"));self.assertEqual((f"{100*.9**10:.1f}",f"{100*math.exp(-1):.1f}"),("34.9","36.8"))
        self.assertAlmostEqual(.9*.21,.189);self.assertEqual(f"{math.sqrt(2/(41/3)):.3f}","0.383");self.assertEqual([f"{1/(s*math.sqrt(2*math.pi)):.3f}" for s in (1,.1,.01)],["0.399","3.989","39.894"])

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
            for tag in ("h1","h2","h3","p","li","tr","th","td","pre","details","dt","dd","option"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub(r"[₀-₉]","",text(t))))
            if u!=GL:self.assertEqual(nums(en),nums(ar),u)  # the glossary writes "one" as 1 in Arabic; its rows are compared above
            tex=lambda t:[re.sub(r"\s","",x) for x in re.findall(r"\\\[(.*?)\\\]|\\\((.*?)\\\)",t,re.S) for x in x if x];self.assertEqual(sorted(tex(en)),sorted(tex(ar)),u)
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
        order=[index.index('href="/ar%s"'%u) for u in (ML,*LESSONS)];self.assertEqual(order,sorted(order))
        self.assertIn('href="/ar%s"'%ML,page("/ar/mathematical-statistics/likelihood-and-log-likelihood/"))
        for p in ("","/ar"):self.assertIn('href="%s/glossary/"'%p,page(p+"/foundations/"))

class Workflow(unittest.TestCase):
    def test_every_browser_test_kept_its_job(self):
        """Splitting browser-2 moved steps; none was dropped or repeated."""
        y=(ROOT/".github/workflows/jekyll-check.yml").read_text(encoding="utf-8");job=lambda a,b:[int(n) for n in re.findall(r"test_batch(\d+)_browser\.py --site _site",y[y.index("\n  %s:\n"%a):y.index("\n  %s:\n"%b)])]
        self.assertEqual(job("browser-2","browser-3"),list(range(111,125)));self.assertEqual(job("browser-3","browser-4"),list(range(125,136)));self.assertEqual(job("browser-4","browser-5"),list(range(136,149)));five=job("browser-5","search");self.assertEqual(five,list(range(149,149+len(five))));self.assertGreaterEqual(len(five),10)
        self.assertEqual(y.count("timeout-minutes: 50"),8)

if __name__=="__main__":unittest.main()
