"""Batch #128: six finished Foundations lessons in English and Arabic, ordinal coding explorer (js/scale-coding-lab.js),
Foundations hub links, regression lessons 2.7 and 2.8, and the partial F explorer (js/partial-f-lab.js).
Reference values come from closed forms, SciPy 1.18, statsmodels 0.15 and R (anova, car::Anova), frozen here."""
import html
import json
import math
import re
import statistics
import subprocess
import unittest
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
FN="/foundations/";CR="/courses/regression/module-2/"
PAIRS={"fnd-scale-operations":FN+"what-you-can-and-cannot-do-with-each-scale/","fnd-collection-vs-analysis":FN+"data-collection-vs-data-analysis/",
       "fnd-ethics-data-collection":FN+"ethical-considerations-in-data-collection/","fnd-common-misconceptions":FN+"common-statistical-misconceptions/",
       "fnd-statistical-literacy":FN+"why-statistical-literacy-matters/","fnd-next-descriptive":FN+"what-comes-next-descriptive-statistics/"}
SCALE,COLLECT,ETHICS,MYTHS,LITERACY,NEXT=PAIRS.values()
TESTS,ANOVA=CR+"hypothesis-tests-model-comparison/",CR+"anova-sums-of-squares/"

def run(file,name,expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.%s;console.log(JSON.stringify(%s));'''%(name,expression)
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js"/file)],text=True,capture_output=True,check=True).stdout)
scale=lambda e:run("scale-coding-lab.js","esaScale",e)
pf=lambda e:run("partial-f-lab.js","esaPartialF",e)
def page(rel):
    d=ROOT/rel.strip("/");return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>"," ",t,flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def rows(t,label):
    m=re.search(r'aria-label="%s">.*?<tbody>(.*?)</tbody>'%re.escape(label),t,re.S)
    return [[text(c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",m.group(1),re.S)]

class Foundations(unittest.TestCase):
    def test_poll(self):
        a,b=1293669,972897;t=text(page(MYTHS));self.assertEqual(round(100*a/(a+b)),57);self.assertEqual("%.2f"%(196*math.sqrt(.25/(a+b))),"0.07")
        for s in ("1,293,669","972,897","57%","0.07 percentage points","1.29","16,608","not sufficient evidence of causation"):self.assertIn(s,t)
        self.assertNotIn("is not evidence of causation",t)
    def test_anscombe(self):
        x=[10,8,13,9,11,14,6,4,12,7,5];x4=[8]*7+[19]+[8]*3
        ys=[[8.04,6.95,7.58,8.81,8.33,9.96,7.24,4.26,10.84,4.82,5.68],[9.14,8.14,8.74,8.77,9.26,8.10,6.13,3.10,9.13,7.26,4.74],
            [7.46,6.77,12.74,7.11,7.81,8.84,6.08,5.39,8.15,6.42,5.73],[6.58,5.76,7.71,8.84,8.47,7.04,5.25,12.50,5.56,7.91,6.89]]
        for u,y in zip((x,x,x,x4),ys):
            b,a=statistics.linear_regression(u,y);self.assertEqual((statistics.mean(u),"%.2f"%statistics.mean(y),"%.2f"%statistics.correlation(u,y),"%.1f"%b,"%.1f"%a),(9,"7.50","0.82","0.5","3.0"))
    def test_temperature(self):
        t=page(SCALE);self.assertEqual(("%.2f"%(68/50),"%.2f"%(293.15/283.15)),("1.36","1.04"))
        for s in ("1.36","1.04","283.15 K","293.15 K"):self.assertIn(s,t)
    def test_clinics(self):
        t=page(SCALE);r=rows(t,"Number of patients who gave each answer in two clinics");A,B=([int(x[i]) for x in r] for i in (1,2))
        self.assertEqual(scale("Q.COUNTS"),{"A":A,"B":B})
        for codes,want in (((1,2,3,4,5),("39/11 = 3.55","34/11 = 3.09")),((1,6,7,8,9),("75/11 = 6.82","78/11 = 7.09"))):
            for c,w in zip((A,B),want):
                s=sum(n*k for n,k in zip(c,codes));self.assertEqual("%d/11 = %.2f"%(s,s/11),w);self.assertIn(w,t);self.assertIn(w,page("/ar"+SCALE))
        cum=lambda c:[sum(c[:i+1]) for i in range(5)];self.assertEqual((cum(A),cum(B)),([2,3,4,7,11],[0,2,8,11,11]))
    def test_no_reversal_without_crossing(self):
        """If the cumulative counts never cross, every increasing coding gives the same order of the means."""
        import itertools
        A,B=(0,1,2,4,4),(2,2,3,3,1)
        self.assertTrue(all(sum(A[:i+1])<=sum(B[:i+1]) for i in range(5)))
        for c in itertools.combinations(range(12),5):self.assertGreater(sum(n*k for n,k in zip(A,c)),sum(n*k for n,k in zip(B,c)))
    def test_bias_table_and_figure(self):
        t=page(COLLECT);want=[]
        for n in (25,100,2500):se=10/math.sqrt(n);want.append(["{:,}".format(n),"%.2f"%se,"2.00","%.2f"%math.hypot(2,se)])
        self.assertEqual(rows(t,"Standard error and total error for three sample sizes when the bias is 2"),want)
        X=lambda v:172+34*(v-72);ends=[tuple(map(float,m)) for m in re.findall(r'<line x1="([\d.]+)" y1="(?:35|72|109)" x2="([\d.]+)"',t)]
        for n,(a,b) in zip((25,100,2500),ends):
            h=19.6/math.sqrt(n);self.assertAlmostEqual(a,X(72-h),delta=.06);self.assertAlmostEqual(b,X(72+h),delta=.06);self.assertEqual(72-h<=70,n==25)
        self.assertEqual(("%.1f"%(8800/749),"%.1f"%(9900/2778)),("11.7","3.6"));self.assertEqual(X(70),104)
    def test_literacy_numbers(self):
        t=text(page(LITERACY));tp,fp=1000*.01*.9,1000*.99*.09;self.assertEqual((round(tp),round(fp),round(tp+fp),round(100*tp/(tp+fp))),(9,89,98,9));self.assertEqual(round(1e5/7000),14)
        self.assertEqual(rows(page(LITERACY),"Expected results for 1,000 tested people"),[["With the disease","10","9"],["Without the disease","990","89"],["Total","1,000","98"]]);self.assertIn("0.63",t)
    def test_preview_numbers(self):
        a=[12,15,15,18,20,22,80];b=a[:-1];f=lambda v:("%.1f"%statistics.mean(v),"%.1f"%statistics.median(v),str(max(v)-min(v)),"%.1f"%statistics.stdev(v))
        self.assertEqual([tuple(r[1:]) for r in rows(page(NEXT),"Summaries of seven travel times with and without the longest one")],list(zip(f(a),f(b))));self.assertEqual(sum(v<26 for v in a),6)
    def test_finished_and_referenced(self):
        for u in PAIRS.values():
            for rel in (u,"/ar"+u):
                t=page(rel)
                for bad in ("Under Construction","🚧"):self.assertNotIn(bad,t,rel)
        for u,refs in ((MYTHS,("27(1), 17–21","38(2), 257–279","8(1), 65–84","52(1), 125–133","288(3), 321–333")),(COLLECT,("383(25), 2477–2478",)),(ETHICS,("111–125","366(6464), 447–453")),(LITERACY,("8(2), 53–96","181(8), 1065–1070"))):
            for rel in (u,"/ar"+u):
                for r in refs:self.assertIn(r,page(rel),rel)

class ScaleLab(unittest.TestCase):
    def test_analysis(self):
        r=scale("Q.analyze(Q.EQUAL)");self.assertAlmostEqual(r["meanA"],39/11);self.assertAlmostEqual(r["meanB"],34/11);self.assertEqual((r["medianA"],r["medianB"],r["higher"]),(3,2,"A"))
        r=scale("Q.analyze(Q.STRETCHED)");self.assertEqual((r["medianA"],r["medianB"],r["higher"]),(3,2,"B"))
        r=scale("Q.analyze([0,5,6,7,8])");self.assertEqual(r["higher"],"B")
    def test_limits(self):
        for a in ("[1,2,3,4]","[1,2,2,4,5]","[5,4,3,2,1]","[1,2,3,4,101]","[-1,2,3,4,5]","[1,2,3,4,5.5]","[NaN,2,3,4,5]","null"):self.assertIsNone(scale("Q.analyze(%s)"%a),a)

class PartialF(unittest.TestCase):
    def test_distribution_against_scipy(self):
        # scipy.stats.f.sf(f, q, m) and f.ppf(0.95, q, m)
        for f,q,m,want in ((.39442222328516857,3,386,.757088),(74.78314811493554,2,37,1.0030391456149222e-13),(4.958865086736889,2,389,.007471158886259887),(135.1329612089299,2,386,3.27294030637469e-45),(1,3,386,.3928191)):
            self.assertAlmostEqual(pf("Q.fTail(%r,%d,%d)"%(f,q,m))/want,1,delta=2e-6)
        for q,m,want in ((3,386,2.62802762555603),(2,388,3.0188)):self.assertAlmostEqual(pf("Q.fCritical(0.05,%d,%d)"%(q,m)),want,delta=5e-4)
        # closed forms: F(2, m) and F(1, 1)
        for f,m in ((.5,7),(3,40),(12,500)):self.assertAlmostEqual(pf("Q.fTail(%r,2,%d)"%(f,m)),(1+2*f/m)**(-m/2),places=12)
        self.assertAlmostEqual(pf("Q.fTail(3,1,1)"),1-2/math.pi*math.atan(math.sqrt(3)),places=12)
    def test_density_integrates_to_the_tail(self):
        for q,m,a,b in ((3,386,.5,4),(1,36,1,5),(8,20,.2,3)):
            got=pf("(()=>{const N=20000,h=(%r-%r)/N;let s=0;for(let i=0;i<N;i++)s+=Q.fDensity(%r+(i+.5)*h,%d,%d)*h;return [s,Q.fTail(%r,%d,%d)-Q.fTail(%r,%d,%d)];})()"%(b,a,a,q,m,a,q,m,b,q,m))
            self.assertAlmostEqual(got[0],got[1],places=8)
    def test_presets(self):
        r=pf("Q.analyze(Q.PRESETS.auto)");self.assertEqual((r["m"],"%.3f"%r["F"],"%.3f"%r["p"],["%.4f"%v for v in r["adj"]]),(386,"0.394","0.757",["0.8072","0.8063"]))
        r=pf("Q.analyze(Q.PRESETS.cars73)");self.assertEqual((r["m"],"%.2f"%r["F"]),(37,"74.78"));self.assertAlmostEqual(r["adj"][0],0,places=12)
        r=pf("Q.analyze(Q.PRESETS.border)");self.assertAlmostEqual(r["F"],20/(380/36));self.assertEqual("%.2f"%r["critical"],"4.11");self.assertGreater(r["adj"][1],r["adj"][0])
    def test_adjusted_r2_rises_exactly_when_f_exceeds_one(self):
        """Exact rational check of Proposition 2.7.4."""
        for m in (5,37,386):
            for q in (1,2,5):
                for k in range(0,300,7):
                    F=Fraction(k,100);full=Fraction(1);red=full*(1+q*F/m);self.assertEqual(full/m<red/(m+q),F>1)
    def test_limits(self):
        for change in ("n:4","n:10.5","r:-1","q:0","q:51","ssf:0","ssr:4000","sst:4000","ssf:NaN","n:1e6","r:0"):self.assertIsNone(pf("Q.analyze({...Q.PRESETS.auto,%s})"%change),change)
        self.assertEqual(pf("Q.check({...Q.PRESETS.auto,r:0})"),"empty")

class Course(unittest.TestCase):
    def test_tests_lesson(self):
        t=page(TESTS);x=text(t)
        self.assertAlmostEqual((4568.95-4554.99)/3/(4554.99/386),.394,delta=5e-4);self.assertAlmostEqual((861.60-170.87)/2/(170.87/37),74.78,delta=.01)
        for s in ("F = 0.3944 on 3 and 386 df","SSE reduced = 4568.95, SSE full = 4554.99","F = 74.78 on 2 and 37 df","restricted SSE = 4685.44, F = 4.959","P(F > 1) under H0 = 0.3928","instead of 0.394"):self.assertIn(s,x)
        s1,f1=(float(v) for v in re.search(r"has SSE ([\d.]+) on 388.*?\(F = ([\d.]+)\\\)",x).groups());self.assertAlmostEqual((s1-4554.989)/2/(4554.989/386),f1,delta=.06)
        s2,f2=(float(v) for v in re.search(r"has SSE ([\d.]+) instead of 4568.95.*?is ([\d.]+) instead",x).groups());self.assertAlmostEqual((s2-4554.989)/3/(4554.989/386),f2,delta=.006)
    def test_anova_lesson(self):
        x=text(page(ANOVA));one=[16497.76,2752.28,3.30];two=[2925.49,1894.77,14433.08];part=[2925.49,2428.19,3.30]
        for v in (one,two):self.assertAlmostEqual(sum(v),19253.34,delta=.02)
        self.assertAlmostEqual(sum(part),5356.99,delta=.02);self.assertAlmostEqual(19253.34+4565.65,23818.99,delta=.01);self.assertAlmostEqual(19253.34/3/(4565.65/388),545.40,delta=.01)
        self.assertAlmostEqual((2752.28+3.30)/2/11.767,117.09,delta=.01);self.assertLess((1+2*117.09/388)**(-194),1e-39)
        for v in ("16,497.76","14,433.08","5356.99","545.40"):self.assertIn(v,x)
    def test_unbalanced_example_exactly(self):
        """Sums of squares from exact rational least squares."""
        size=[4,1,2,5];y=[10,12,14,12,20,13,15,17,19,18,18,18];A=[0]*5+[1]*7;B=[0]*4+[1]+[0]*2+[1]*5;one=[1]*12;AB=[a*b for a,b in zip(A,B)];S=lambda v:[2*u-1 for u in v]
        def sse(cols):
            k=len(cols);M=[[Fraction(sum(p*q for p,q in zip(u,v))) for v in cols]+[Fraction(sum(p*q for p,q in zip(u,y)))] for u in cols]
            for i in range(k):
                p=next(r for r in range(i,k) if M[r][i]!=0);M[i],M[p]=M[p],M[i];M[i]=[v/M[i][i] for v in M[i]]
                for r in range(k):
                    if r!=i:M[r]=[a-M[r][i]*b for a,b in zip(M[r],M[i])]
            return sum((v-sum(M[j][k]*c[i] for j,c in enumerate(cols)))**2 for i,v in enumerate(y))
        full=sse([one,A,B,AB]);SA,SB=S(A),S(B);SAB=[a*b for a,b in zip(SA,SB)];x=text(page(ANOVA))
        got=["%.3f"%float(v) for v in (sse([one])-sse([one,A]),sse([one,B])-sse([one,A,B]),sse([one,SB,SAB])-sse([one,SA,SB,SAB]),sse([one,B,AB])-full,sse([one,A,B])-full)]
        self.assertEqual(full,12);self.assertEqual(got,["30.943","0.462","0.000","5.333","8.205"])
        for v in got:self.assertIn(v,x)
    def test_exercise_with_partial_sums_above_ssr(self):
        x1,x2=(1,-1,1,-1),(2,-1,0,-1);y=[b-a for a,b in zip(x1,x2)];d=lambda a,b:Fraction(sum(p*q for p,q in zip(a,b)))
        self.assertEqual((sum(x1),sum(x2),d(y,y),d(x1,y),d(x1,x2)),(0,0,2,0,4));self.assertGreater(2+(2-d(x2,y)**2/d(x2,x2)),2);self.assertEqual("%.3f"%float(4-d(x2,y)**2/d(x2,x2)),"3.333")
    def test_pages_and_scripts(self):
        for no,u,n in (("2-7",TESTS,4),("2-8",ANOVA,4)):
            t=page(u);self.assertNotIn("@@",t);self.assertTrue(70<=len(front(u)["description"])<=200)
            for lang,ext in (("r","R"),("python","py")):
                src=(ROOT/("courses/regression/code/lesson-%s.%s"%(no,ext))).read_text(encoding="utf-8");blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
                self.assertEqual(len(blocks),n)
                for b in blocks:self.assertIn(b,src)
                self.assertIn("lesson-%s.%s"%(no,ext),t)
            ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
            for a in re.findall(r'href="#([^"]+)"',t):self.assertIn(a,ids)
            for img in re.findall(r'src="(/images/[^"]+)"',t):self.assertTrue((ROOT/img.strip("/")).is_file(),img)
            for tag in ("div","p","details","table","ul","ol","span"):self.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),(u,tag))
        self.assertIn('href="%s"'%TESTS,page(CR+"inference-coefficients/"));self.assertIn('href="%s"'%ANOVA,page(TESTS))
        self.assertEqual(page(CR).count("Status: Available"),10);self.assertIn("10 of 12 lessons available",page("/courses/regression/"))

class Pages(unittest.TestCase):
    def test_labs(self):
        for file,ar,prefix,rels in (("scale-coding-lab.js",True,"esa-scale",(SCALE,"/ar"+SCALE)),("partial-f-lab.js",False,"esa-pf",(TESTS,))):
            src=(ROOT/"js"/file).read_text(encoding="utf-8")
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
            for rel in rels:
                t=page(rel);self.assertEqual((t.count("/js/"+file),t.count("{% include lab-noscript.html %}")),(1,1))
                for i in set(re.findall(r'"(%s-[a-z]+)"'%prefix,src))-{prefix+"-c"}:self.assertEqual(t.count('id="%s"'%i),1,i)
        for i in range(1,6):self.assertEqual(page("/ar"+SCALE).count('id="esa-scale-c%d"'%i),1)
    def test_hub(self):
        t=page(FN);links=re.findall(r'<div class="card lesson-card"><h3><a href="(/foundations/[a-z-]+/)">',t);self.assertEqual((len(links),len(set(links))),(35,35));self.assertIn("35 lessons",t)
        for u in [*PAIRS.values(),FN+"parameters/",FN+"statistics/",FN+"random-error-vs-systematic-error/"]:self.assertIn(u,links)
        urls={front("/"+str(p.parent.relative_to(ROOT))+"/").get("permalink") for p in (ROOT/"foundations").glob("*/index.md")}
        for u in links:self.assertIn(u,urls)
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en);self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en));self.assertEqual(home.count('<p><a href="/ar%s">'%en),1)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
    def test_structure_and_numbers(self):
        def body(rel):t=page(rel);return re.sub(r"<script>.*?</script>","",t[t.index("</section>",t.index('<section class="hero')):],flags=re.S)
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(t)))
        for u in PAIRS.values():
            en,ar=body(u),body("/ar"+u)
            for item in ("<h2>","<h3","<li>","<td","<tr","<th ","<svg","<input","<button","<details","<table","<figcaption>"):
                if item=="<li>":self.assertEqual(len(re.findall("<li[ >]",en)),len(re.findall("<li[ >]",ar)),u)
                else:self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            for tag in ("span","p","div","strong","em","li"):self.assertEqual(len(re.findall("<%s[ >]"%tag,ar)),ar.count("</%s>"%tag),(u,tag))
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in PAIRS.values():
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
