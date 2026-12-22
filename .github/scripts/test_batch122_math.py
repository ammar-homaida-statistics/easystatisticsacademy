"""Batch #122: range explorer (js/r-squared-range-lab.js) and overdispersion explorer (js/overdispersion-lab.js) against
closed forms and frozen NumPy results (default_rng(122), 200,000 samples); numbers and wording on R-Squared, Correlation vs
Regression, GLMs, Link Functions, Robustness, Slope and Regression Equation; four Arabic Multiple Regression lessons with
their hub and five Arabic Simple Linear Regression lessons."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import NormalDist

ROOT=Path(__file__).resolve().parents[2]
MR="/modeling/multiple-regression/"
SL="/modeling/simple-linear-regression/"
EX="/modeling/extensions/"
RB="/modeling/assumptions/robustness/"
PAIRS={"mr-multicollinearity":MR+"multicollinearity/","mr-dummy-variables":MR+"dummy-variables/","mr-interactions":MR+"interactions/","mr-model-building":MR+"model-building/",
       **{"slr-"+s:SL+s+"/" for s in ("what-is-regression","regression-equation","slope","intercept","prediction")}}
HUB={"multiple-regression-hub":MR}

def js(name,expression):
    file={"R":("r-squared-range-lab.js","esaRange"),"O":("overdispersion-lab.js","esaOver")}[name]
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.%s;console.log(JSON.stringify(%s));'''%(file[1],expression)
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js"/file[0])],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
def table_rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]
def r2(b,s,w):v=b*b*w*w/12;return v/(v+s*s)

class RangeLab(unittest.TestCase):
    # (beta, sigma, w, n): mean slope, mean residual SD, mean R-squared
    REF={(4,8,3,60):(3.9972,7.9682,.1679),(4,8,11,60):(4.0005,7.9672,.7168),(-2,5,6,20):(-1.999,4.9331,.3420)}
    def test_against_numpy_and_closed_form(self):
        for (b,s,w,n),(m,sd,r) in self.REF.items():
            o=js("R","Q.analyze(%r,%r,%r,%d,7,20000).yours"%(b,s,w,n))
            self.assertLess(abs(o["avg"]["b1"]-m),.05);self.assertLess(abs(o["avg"]["s"]-sd),.03);self.assertLess(abs(o["avg"]["r2"]-r),.005)
            self.assertAlmostEqual(o["r2"],r2(b,s,w),places=12);self.assertAlmostEqual(o["sdx"],w/12**.5,places=12)
    def test_fit(self):
        f=js("R","Q.fit([1,2,3,4,5],[2,4,5,4,5])");self.assertAlmostEqual(f["b0"],2.2);self.assertAlmostEqual(f["b1"],.6);self.assertAlmostEqual(f["r2"],.6);self.assertAlmostEqual(f["s"],(2.4/3)**.5)
    def test_same_errors_seed_and_validation(self):
        d=js("R","Q.analyze(4,8,3,60,122,50)");self.assertEqual(d,js("R","Q.analyze(4,8,3,60,122,50)"))
        self.assertAlmostEqual(d["full"]["fit"]["s"],d["yours"]["fit"]["s"],places=9)
        self.assertTrue(all(5<=v<=8 for v in d["yours"]["x"]));self.assertTrue(all(1<=v<=12 for v in d["full"]["x"]))
        for a in ("11,8,3,60,1","4,.4,3,60,1","4,8,.5,60,1","4,8,12,60,1","4,8,3,9,1","4,8,3,60.5,1","4,8,3,60,0","NaN,8,3,60,1"):self.assertIsNone(js("R","Q.analyze(%s)"%a),a)
    def test_page(self):
        t=page(SL+"r-squared/");p=text(t)
        self.assertEqual(table_rows(t,"R-squared for three ranges of study hours"),[["%d to %d"%(6.5-w/2,6.5+w/2),"4","8","%.1f%%"%(100*r2(4,8,w))] for w in (3,7,11)])
        self.assertAlmostEqual(r2(.5,1,11),r2(4,8,11),places=12);self.assertEqual(len(blocks(t)),2)
        self.assertNotIn("tightly clustered around a line",p);self.assertIn("in the units of the outcome",p)

class OverdispersionLab(unittest.TestCase):
    # (mu, ratio, phi, n): Poisson coverage, p < .05, SE; adjusted coverage, p < .05, SE; SD of b1; mean dispersion
    REF={(4,1,2,50):(.8352,.1648,.1004,.9503,.0497,.1411,.1421,1.9894),(3,1.5,3,20):(.7457,.6185,.1699,.9497,.2844,.2864,.2948,2.920),
         (10,1,1,100):(.9499,.0501,.0447,.9501,.0499,.0447,.0447,1.0),(2,.5,5,20):(.6345,.6383,.3034,.9582,.2156,.6072,.6660,4.3597)}
    def test_against_numpy(self):
        for (m,q,f,n),v in self.REF.items():
            r=js("O","(({lines,...o})=>o)(Q.analyze(%r,%r,%r,%d,7,20000))"%(m,q,f,n));P,A=r["poisson"],r["adjusted"]
            for x,y in zip((P["cover"],P["significant"],A["cover"],A["significant"]),(v[0],v[1],v[3],v[4])):self.assertLess(abs(x-y),.0145,(m,q,f,n))
            for x,y in zip((P["se"],A["se"],r["sd"],r["phi"]),(v[2],v[5],v[6],v[7])):self.assertLess(abs(x/y-1),.03,(m,q,f,n))
    def test_distribution_and_theory(self):
        for m,f in ((4,1),(4,2),(2,5),(20,1.5)):
            c=js("O","Q.cdf(%r,%r)"%(m,f));p=[b-a for a,b in zip([0]+c,c)];mean=sum(i*v for i,v in enumerate(p));var=sum(i*i*v for i,v in enumerate(p))-mean**2
            self.assertAlmostEqual(c[-1],1,places=10);self.assertAlmostEqual(mean,m,places=7);self.assertAlmostEqual(var,m*f,places=6)
            self.assertAlmostEqual(p[0],math.exp(-m) if f==1 else f**(-m/(f-1)),places=12)
        z=NormalDist().inv_cdf(.975)
        for f in (1,1.5,2,3,5):self.assertAlmostEqual(js("O","Q.theory(%r)"%f),2*NormalDist().cdf(z/f**.5)-1,places=9)
        self.assertAlmostEqual(js("O","Q.tcrit(98)"),1.984467454426692,places=7)
    def test_fit(self):
        a,b=[2,0,5,3],[4,9,1,6];f=js("O","Q.fit(%s,%s)"%(a,b));x,y=sum(a)/4,sum(b)/4
        self.assertAlmostEqual(f["b1"],math.log(y/x));self.assertAlmostEqual(f["se"],(1/sum(a)+1/sum(b))**.5)
        self.assertAlmostEqual(f["phi"],(sum((v-x)**2/x for v in a)+sum((v-y)**2/y for v in b))/6);self.assertIsNone(js("O","Q.fit([0,0],[1,2])"))
    def test_seed_and_validation(self):
        self.assertEqual(js("O","Q.analyze(4,1,2,50,3,200)"),js("O","Q.analyze(4,1,2,50,3,200)"));self.assertEqual(len(js("O","Q.analyze(4,1,2,50,3,200).lines")),40)
        for a in ("1.9,1,2,50,1","21,1,2,50,1","4,.4,2,50,1","4,2.1,2,50,1","4,1,.9,50,1","4,1,5.1,50,1","4,1,2,19,1","4,1,2,50.5,1","4,1,2,201,1","4,1,2,50,0","NaN,1,2,50,1"):self.assertIsNone(js("O","Q.analyze(%s)"%a),a)
    def test_page(self):
        t=page(EX+"glm/");z=NormalDist().inv_cdf(.975)
        self.assertEqual(table_rows(t,"Large-sample coverage of a nominal 95% Poisson interval"),[[f,"%.1f%%"%(200*NormalDist().cdf(z/float(f)**.5)-100)] for f in ("1","1.5","2","3")])
        for b in blocks(t)[2:]:self.assertLessEqual(len(b),70,b)
        self.assertNotIn("appropriate for nonnegative count outcomes",text(t))

class Wiring(unittest.TestCase):
    def test_labs(self):
        for file,prefix,rel,count in (("r-squared-range-lab.js","esa-rng",SL+"r-squared/",11),("overdispersion-lab.js","esa-over",EX+"glm/",10)):
            src=(ROOT/"js"/file).read_text(encoding="utf-8");t=page(rel);ids=set(re.findall(r'\$\("(%s-[a-z0-9]+)"\)'%prefix,src));self.assertEqual(len(ids),count,file)
            for i in ids:self.assertEqual(t.count('id="%s"'%i),1,i)
            self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/%s"'%file),1);self.assertIn('root.dataset.locale==="ar"',src)
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)

class Corrections(unittest.TestCase):
    def test_correlation(self):
        t=page(SL+"correlation-vs-regression/");p=text(t);x,y=[1,2,3,4,5],[2,4,5,4,5];mx,my=3,4
        xx=sum((v-mx)**2 for v in x);yy=sum((v-my)**2 for v in y);xy=sum((a-mx)*(b-my) for a,b in zip(x,y));r=xy/(xx*yy)**.5
        self.assertIn("r = %.3f, with s x = %.3f and s y = %.3f"%(r,(xx/4)**.5,(yy/4)**.5),p)
        self.assertEqual([c[2] for c in table_rows(t,"Slopes of the two regressions for the same five points")],["%.1f"%(xy/xx),"%.1f"%(xy/yy)])
        self.assertAlmostEqual(xy/xx*xy/yy,r*r);self.assertIn("1 / 0.6 = %.3f"%(xx/xy),p);self.assertEqual(blocks(t),[r"b_1=r\,\frac{s_y}{s_x}"]);self.assertIn("R² = %.2f"%.8**2,p)
    def test_link_functions(self):
        t=page(EX+"link-functions/");m=(math.log(2)+math.log(8))/2
        self.assertEqual(table_rows(t,"Log of the mean and mean of the logs for the counts 2 and 8"),
            [["Log scale","log(5) = %.3f"%math.log(5),"(%.3f + %.3f) / 2 = %.3f"%(math.log(2),math.log(8),m)],["Back to counts","5","%.0f"%math.exp(m)]])
        for old in ("log-counts","transforms an outcome into","Link functions connect outcomes"):self.assertNotIn(old,text(t))
    def test_robustness_and_hub(self):
        ratio="%.0f%%"%(100*((1-.5)/(1+.5))**.5);self.assertEqual(ratio,"58%")
        for u in (RB,"/ar"+RB):self.assertIn(ratio,text(page(u)));self.assertEqual(page(u).count("<li>"),page(RB).count("<li>"))
        self.assertNotIn("frequently increase robustness",page(RB));self.assertNotIn("Normality of Residuals",page("/modeling/assumptions/"))
    def test_slope_is_not_strength(self):
        self.assertNotIn("strength",text(page(SL+"slope/")).replace("signal strength",""));self.assertNotIn("quantifies the strength",page(SL+"regression-equation/"))
        for u in (SL+"regression-equation/","/ar"+SL+"regression-equation/"):self.assertIn("y = β₀ + β₁x + ε",text(page(u)))

class ArabicPages(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in {**PAIRS,**HUB}.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        order=[SL+s+"/" for s in ("what-is-regression","regression-equation","slope","intercept","prediction")]+[MR]+[MR+s+"/" for s in ("why-multiple","model-structure","adjusted-effects","confounding","coefficients","multicollinearity","dummy-variables","interactions","model-building")]+["/modeling/assumptions/"]
        o=[home.index('<p><a href="/ar%s">'%u) for u in order];self.assertEqual(o,sorted(o))
    def test_structure_formulas_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(re.sub(r"<h2>\d+\. ","<h2>",re.sub(r"<script>.*?</script>","",t[t.index("content-narrow"):],flags=re.S)))))
        for u in [*PAIRS.values(),RB]:
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            for b in re.findall(r"\\\[.*?\\\]",ar,re.S):self.assertIn('<div class="esa-math-ltr">\n'+b,ar)
            for item in ("<li>","<td>","<tr>","concept-box","example-box","{% include lab-noscript.html %}","<option","<input"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            ids=lambda t:set(re.findall(r'id="(esa-[a-z0-9-]+)"',t));self.assertEqual(ids(en),ids(ar),u)
    def test_hub(self):
        en,ar=page(MR),page("/ar"+MR);slugs=re.findall(r'<h3>\s*<a href="/modeling/multiple-regression/([a-z-]+)/"',en);self.assertEqual(len(slugs),9)
        self.assertEqual(re.findall(r'<h3><a href="/ar/modeling/multiple-regression/([a-z-]+)/"',ar),slugs)
        for s in slugs:self.assertTrue((ROOT/"ar/modeling/multiple-regression"/s/"index.md").is_file(),s)
        for item in ("<td>","<li>",'class="pill"'):self.assertEqual(en.count(item),ar.count(item),item)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            for u in [*PAIRS.values(),*HUB.values()]:
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),p.read_text(encoding="utf-8")):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
