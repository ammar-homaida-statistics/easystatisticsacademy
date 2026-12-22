"""Batch #121: post-selection explorer (js/post-selection-lab.js) against the closed form 1 - 0.95^k and frozen NumPy
results (default_rng(121), 200,000 samples); numbers and wording on Model Building, Model Structure, Adjusted Effects,
Coefficients, Dummy Variables and Why Assumptions; five Arabic Multiple Regression lessons, four Arabic Assumptions
lessons and the Arabic Assumptions hub; shared CSS rule for the short tables on unit hubs."""
import html
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
MR="/modeling/multiple-regression/"
AS="/modeling/assumptions/"
PAIRS={"mr-why-multiple":MR+"why-multiple/","mr-model-structure":MR+"model-structure/","mr-adjusted-effects":MR+"adjusted-effects/","mr-confounding":MR+"confounding/",
       "mr-coefficients":MR+"coefficients/","assumption-why":AS+"why-assumptions/","assumption-outliers":AS+"outliers/","assumption-violations":AS+"violations/","assumption-robustness":AS+"robustness/"}
HUB={"assumptions-hub":AS}

def js(expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.esaPostSelection;console.log(JSON.stringify(%s));'''%expression
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js/post-selection-lab.js")],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
def solve(M,v):
    n=len(M);A=[list(map(float,r))+[float(b)] for r,b in zip(M,v)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(A[r][c]));A[c],A[p]=A[p],A[c];d=A[c][c];A[c]=[u/d for u in A[c]]
        for r in range(n):
            if r!=c:f=A[r][c];A[r]=[u-f*w for u,w in zip(A[r],A[c])]
    return [r[n] for r in A]
def ols(cols,y):
    X=[[1.0]*len(y),*cols];return solve([[sum(a*b for a,b in zip(u,v)) for v in X] for u in X],[sum(a*b for a,b in zip(u,y)) for u in X])
def table_rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]

class PostSelectionLab(unittest.TestCase):
    # (k, beta, n): (coverage, p < .05, mean |slope|) for fixed, same data, split; X1 chosen on same data and split.
    REF={(10,0,50):((.9495,.0505,.1159),(.5990,.4010,.2694),(.9498,.0502,.1688),(.1006,.0996)),
         (10,.3,50):((.9495,.5353,.3026),(.7462,.7066,.3495),(.9499,.1362,.2260),(.5801,.3576)),
         (2,0,20):((.9497,.0503,.1908),(.9027,.0973,.2676),(.9492,.0508,.2916),(.5004,.5004))}
    def test_against_numpy_and_closed_form(self):
        for (k,b,n),(f,s,p,c) in self.REF.items():
            r=js("(({lines,...o})=>o)(Q.analyze(%d,%r,%d,7,20000))"%(k,b,n))
            for key,v in (("fixed",f),("same",s),("split",p)):
                for m,x in zip(("cover","significant","size"),v):self.assertLess(abs(r[key][m]-x),.0145,(k,b,n,key,m))
            self.assertLess(abs(r["same"]["first"]-c[0]),.0145);self.assertLess(abs(r["split"]["first"]-c[1]),.0145)
            if b==0:
                q=js("Q.theory(%d)"%k);self.assertAlmostEqual(q["significant"],1-.95**k,places=12);self.assertLess(abs(r["same"]["significant"]-q["significant"]),.0145)
                self.assertAlmostEqual(r["same"]["cover"]+r["same"]["significant"],1,places=12)  # covering 0 is the same event as p >= .05
    def test_fit_and_quantiles(self):
        for df,t in ((8,2.306004135204166),(18,2.10092204024096),(48,2.0106347546964454),(98,1.984467454426692)):self.assertAlmostEqual(js("Q.tcrit(%d)"%df),t,places=7)  # scipy.stats.t.ppf(.975, df)
        x=[1,4,2,8,5,7];y=[2.1,3.9,3.2,7.7,4.4,7.0];b0,b1=ols([x],y);s2=sum((v-b0-b1*u)**2 for u,v in zip(x,y))/4;m=sum(x)/6
        r=js("Q.fit(%s,%s,0,6)"%(x,y));self.assertAlmostEqual(r["b"],b1,places=12);self.assertAlmostEqual(r["se"],(s2/sum((u-m)**2 for u in x))**.5,places=12)
    def test_seed_one_candidate_and_validation(self):
        self.assertEqual(js("Q.analyze(3,.2,30,9,200)"),js("Q.analyze(3,.2,30,9,200)"))
        r=js("Q.analyze(1,.3,40,9,300)");self.assertEqual(r["fixed"],r["same"]);self.assertEqual(len(r["lines"]),40)
        for a in ("0,0,50,1","21,0,50,1","2.5,0,50,1","5,-.1,50,1","5,1.1,50,1","5,NaN,50,1","5,0,18,1","5,0,51,1","5,0,102,1","5,0,50,0","5,0,50,1.5"):self.assertIsNone(js("Q.analyze(%s)"%a),a)
    def test_wiring_and_page(self):
        src=(ROOT/"js/post-selection-lab.js").read_text(encoding="utf-8");t=page(MR+"model-building/");p=text(t);ids=set(re.findall(r'\$\("(esa-sel-[a-z0-9]+)"\)',src));self.assertEqual(len(ids),9)
        for i in ids:self.assertEqual(t.count('id="%s"'%i),1,i)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/post-selection-lab.js"'),1);self.assertIn('root.dataset.locale==="ar"',src)
        for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src)
        self.assertEqual(table_rows(t,"Chance that the strongest of k unrelated predictors looks significant"),[[str(k),"%.1f%%"%(100-95*.95**(k-1)),"%.1f%%"%(95*.95**(k-1))] for k in (1,5,10,20)])
        self.assertEqual(blocks(t),["1-0.95^k"]);self.assertIn("only 59.9% of the time",p);self.assertNotIn("until a satisfactory model is obtained",p)

class Corrections(unittest.TestCase):
    def test_adjusted_effects_example(self):
        for u,lab in ((MR+"adjusted-effects/","Education, experience and salary of five employees"),("/ar"+MR+"adjusted-effects/","التعليم والخبرة والراتب لخمسة موظفين")):
            t=page(u);p=text(t);ed,ex,y=([float(r[i]) for r in table_rows(t,lab)] for i in (1,2,3))
            for a,b in zip(ols([ed,ex],y),(10,3,2)):self.assertAlmostEqual(a,b,places=9)
            a,b=ols([ex],ed);res=[u-a-b*v for u,v in zip(ed,ex)]
            for r,v in zip(res,(2,-1,-2,-1,2)):self.assertAlmostEqual(r,v,places=9)
            self.assertAlmostEqual(sum(r*v for r,v in zip(res,y)),42);self.assertAlmostEqual(sum(r*r for r in res),14)
            d=ols([ed],ex)[1];s=ols([ed],y)[1];self.assertAlmostEqual(3+2*d,s,places=9)
            self.assertIn("2, −1, −2, −1, 2",p);self.assertIn("42 / 14 = 3",p);self.assertIn(("3 + 2 × (%.2f) = %.2f"%(d,s)).replace("-","−"),p)
    def test_model_structure_and_coefficients(self):
        for u in (MR+"model-structure/","/ar"+MR+"model-structure/"):
            p=text(page(u));self.assertIn("50,000 + 120 × 2,000 + 15,000 × 3 = 50,000 + 240,000 + 45,000 = {:,}".format(50000+120*2000+15000*3),p);self.assertIn("+ βₖxₖ + ε",p);self.assertIn("350,000 − 335,000 = ",p)
        for u in (MR+"coefficients/","/ar"+MR+"coefficients/"):self.assertIn("2,500 / 12 = %.2f"%(2500/12),text(page(u)))
        self.assertNotIn("unique contribution",text(page(MR+"coefficients/")))
    def test_dummy_variables(self):
        t=page(MR+"dummy-variables/");mean={"North":50,"South":57,"East":46,"West":52};f=lambda r,g:"—" if g==r else str(mean[g]-mean[r]).replace("-","−")
        self.assertEqual(table_rows(t,"Coefficients for two choices of the reference region"),[["Intercept","50","57"]]+[[g,f("North",g),f("South",g)] for g in mean])
        self.assertIn("drop the intercept",text(t))
    def test_why_assumptions(self):
        t=page(AS+"why-assumptions/");self.assertNotIn("<li>Normality of residuals</li>",t);self.assertNotIn("<li>Limited multicollinearity</li>",t);self.assertIn("<li>Normality of the errors</li>",t)
    def test_hub_tables_wrap(self):
        css=re.sub(r"\s+","",(ROOT/"css/style.css").read_text(encoding="utf-8"))
        self.assertIn(".callout-copy{min-width:0;}",css);self.assertIn("@media(max-width:760px){.callout-copy.table-wraptable{display:table;min-width:0;white-space:normal;}}",css)

class ArabicPages(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in {**PAIRS,**HUB}.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        order=[MR+s+"/" for s in ("why-multiple","model-structure","adjusted-effects","confounding","coefficients")]+[AS]+[AS+s+"/" for s in ("why-assumptions","linearity","independence","homoscedasticity","normality","outliers","violations","robustness")]+["/modeling/diagnostics/"]
        o=[home.index('<p><a href="/ar%s">'%u) for u in order];self.assertEqual(o,sorted(o))
    def test_structure_formulas_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(re.sub(r"<h2>\d+\. ","<h2>",t[t.index("content-narrow"):]))))
        for u in PAIRS.values():
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            for b in re.findall(r"\\\[.*?\\\]",ar,re.S):self.assertIn('<div class="esa-math-ltr">\n'+b,ar)
            for item in ("<li>","<td>","<tr>","concept-box","example-box","{% include lab-noscript.html %}","<option","<input"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            self.assertEqual(set(re.findall(r'id="(esa-[a-z-]+)"',en)),set(re.findall(r'id="(esa-[a-z-]+)"',ar)),u)
    def test_hub(self):
        en,ar=page(AS),page("/ar"+AS);slugs=re.findall(r'<h3>\s*<a href="/modeling/assumptions/([a-z-]+)/"',en);self.assertEqual(len(slugs),8)
        self.assertEqual(re.findall(r'<h3><a href="/ar/modeling/assumptions/([a-z-]+)/"',ar),slugs)
        for s in slugs:self.assertTrue((ROOT/"ar/modeling/assumptions"/s/"index.md").is_file(),s)
        for item in ("<td>","<li>",'class="pill"'):self.assertEqual(en.count(item),ar.count(item),item)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            for u in [*PAIRS.values(),*HUB.values()]:
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),p.read_text(encoding="utf-8")):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
