"""Batch #123: logistic fitting explorer (js/logistic-fit-lab.js) against frozen SciPy results (BFGS, then Nelder-Mead) and
the score equations; residual size against new prediction errors; corrected wording on Parameters, Residuals, Least Squares
and the Extensions lessons; the complete Arabic Simple Linear Regression unit with its hub and four Arabic Extensions
lessons; the shared labs that replaced two inline scripts; and the parallel CI jobs."""
from esa_layout import layout_text
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
SL="/modeling/simple-linear-regression/"
EX="/modeling/extensions/"
PAIRS={**{"slr-"+s:SL+s+"/" for s in ("residuals","least-squares","r-squared","correlation-vs-regression")},
       **{"ext-"+s:EX+s+"/" for s in ("why-extensions","logistic-regression","probability-vs-logit","odds")}}
HUB={"simple-linear-regression-hub":SL}

def js(expression,file="logistic-fit-lab.js",name="esaLogFit"):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.%s;console.log(JSON.stringify(%s));'''%(name,expression)
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js"/file)],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->"," ",t,flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
def table_rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip().replace("−","-") for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]

class LogisticFit(unittest.TestCase):
    # outcomes for 1 to 10 hours: intercept, slope, SE of the slope, log-likelihood
    REF={"0001010111":(-3.72188167,.67670576,.39790488,-4.33511144),"0010011011":(-2.44128794,.44387053,.29808617,-5.43336501),
         "1000000001":(-1.38629436,0,.27524094,-5.00402424),"0111111101":(.98065672,.07636845,.27857814,-4.96599337),
         "1101001000":(2.29028272,-.52786020,.33771168,-4.90136568)}
    def test_against_scipy(self):
        for s,ref in self.REF.items():
            f=js("Q.fit([%s])"%",".join(s))
            for got,want in zip((f["b0"],f["b1"],f["se"],f["ll"]),ref):self.assertAlmostEqual(got,want,places=6,msg=s)
    def test_every_outcome_pattern(self):
        """1,004 of the 1,024 patterns overlap and solve the score equations; 2 are constant and 18 are cut by one value of x."""
        r=js('''(()=>{let n=0,cut=0,all=0,worst=0;for(let m=0;m<1024;m++){const y=[...Array(10)].map((_,i)=>m>>i&1),k=Q.separation(y),f=Q.fit(y);
            if(k!=="none"){if(f)throw 1;k==="cut"?cut++:all++;continue;}n++;let a=0,b=0;y.forEach((v,i)=>{const e=v-Q.prob(f.b0+f.b1*(i+1));a+=e;b+=e*(i+1);});worst=Math.max(worst,Math.abs(a),Math.abs(b));}
            return {n,cut,all,worst};})()''')
        self.assertEqual((r["n"],r["cut"],r["all"]),(1004,18,2));self.assertLess(r["worst"],1e-8)
    def test_loglik_is_the_definition_and_does_not_overflow(self):
        y=[0,0,0,1,0,1,0,1,1,1];p=[1/(1+math.exp(2-.5*x)) for x in range(1,11)]
        self.assertAlmostEqual(js("Q.loglik(Q.DEFAULTS.y,-2,.5)"),sum(math.log(a if v else 1-a) for v,a in zip(y,p)),places=12)
        v=js("Q.loglik(Q.DEFAULTS.y,100,20)");self.assertTrue(math.isfinite(v) and v<-100)
        steep=js("[1,2,5,10].map(k=>Q.loglik(Q.SEPARATED,-5.5*k,k))");self.assertEqual(steep,sorted(steep));self.assertLess(max(steep),0)
        for a in ("[0,1],0,0","Q.DEFAULTS.y,101,0","Q.DEFAULTS.y,0,21","Q.DEFAULTS.y,NaN,0","[2,0,0,1,0,1,0,1,1,1],0,0"):self.assertIsNone(js("Q.loglik(%s)"%a),a)
    def test_page_numbers(self):
        t=page(EX+"logistic-regression/");f=js("Q.fit(Q.DEFAULTS.y)");l=lambda a,b:"%.3f"%js("Q.loglik(Q.DEFAULTS.y,%r,%r)"%(a,b))
        self.assertEqual(table_rows(t,"Log-likelihood of three curves for the ten students"),
            [["p = 0.5 for all","0","0",l(0,0)],["A guess","-2","0.5",l(-2,.5)],["Fitted","%.3f"%f["b0"],"%.3f"%f["b1"],"%.3f"%f["ll"]]])
        self.assertAlmostEqual(js("Q.loglik(Q.DEFAULTS.y,0,0)"),10*math.log(.5),places=12)
        self.assertEqual(table_rows(t,"Log-likelihood for steeper curves when the groups are separated"),[[str(k),"%.3f"%js("Q.loglik(Q.SEPARATED,%r,%d)"%(-5.5*k,k))] for k in (1,2,5,10)])
        p=text(t);self.assertIn("exp(0.677) = %.2f"%math.exp(f["b1"]),p);self.assertIn("slope is %.3f"%f["se"],p)
        self.assertEqual(blocks(t)[-1],r"\ell(\beta_0,\beta_1)=\sum_i\left[y_i\logp_i+(1-y_i)\log(1-p_i)\right]");self.assertLessEqual(len(blocks(t)[-1]),75)

class Corrections(unittest.TestCase):
    def test_residual_size_and_new_errors(self):
        """E(mean squared residual) = s^2 (1 - p/n); for new outcomes at the same x it is s^2 (1 + p/n)."""
        rows=table_rows(page(SL+"residuals/"),"Typical size of residuals and of new prediction errors")
        self.assertEqual(rows,[[str(n),str(p),"%.2f"%(4*(1-p/n)**.5),"%.2f"%(4*(1+p/n)**.5)] for n,p in ((10,2),(10,6),(50,2))])
        self.assertEqual(table_rows(page("/ar"+SL+"residuals/"),"الحجم المعتاد للبواقي ولأخطاء التنبؤ الجديدة"),rows)
    def test_old_claims_are_gone(self):
        for rel,old in (("/modeling/foundations/parameters/","larger slope implies a stronger"),(SL+"residuals/","better predictive performance"),(SL+"least-squares/","Smaller residuals imply better"),
                        ("/modeling/diagnostics/residuals/","indicate more accurate predictions"),(EX+"probability-vs-logit/","converts probabilities into logits, fits a linear model"),
                        (EX+"why-extensions/","with normally distributed errors"),(EX+"why-extensions/","Curved relationships"),(EX+"odds/","follow the same basic logic")):self.assertNotIn(old,text(page(rel)),rel)
        self.assertNotIn("تدل عمومًا على تنبؤات أدق",page("/ar/modeling/diagnostics/residuals/"))
    def test_units_and_betting_odds(self):
        self.assertAlmostEqual(6/60,.1);self.assertIn("6 points per hour is the same line as 0.1 points per minute",text(page("/modeling/foundations/parameters/")))
        p=text(page(EX+"odds/"));self.assertIn("1 / (1 + 3) = %.0f%%"%(100/(1+3)),p);self.assertIn("mean a probability of %.0f%%"%(100*3/(1+3)),p)
        for u in (EX+"probability-vs-logit/",EX+"logistic-regression/"):self.assertIn("maximum likelihood",text(page(u)));self.assertIn("الإمكان الأعظم",text(page("/ar"+u)))

class Wiring(unittest.TestCase):
    LABS=(("logistic-fit-lab.js","esa-fit-lab",EX+"logistic-regression/"),("logistic-curve-lab.js","esa-logistic-lab",EX+"logistic-regression/"),
          ("least-squares-lab.js","esa-ols-explorer",SL+"least-squares/"),("ols-residual-explorer.js","esa-residual-lab",SL+"residuals/"),("r-squared-range-lab.js","esa-rng-lab",SL+"r-squared/"))
    def test_labs(self):
        for file,root,rel in self.LABS:
            src=(ROOT/"js"/file).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src)
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src,file)
            for u,ar in ((rel,0),("/ar"+rel,1)):
                t=page(u);self.assertEqual(t.count("/js/%s"%file),1,u);self.assertEqual(t.count('id="%s"'%root),1);self.assertEqual(t.count('id="%s" data-locale="ar"'%root),ar)
                self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        src=(ROOT/"js/logistic-fit-lab.js").read_text(encoding="utf-8");t=page(EX+"logistic-regression/")
        ids=set(re.findall(r'\$\("(esa-fit-[a-z0-9]+)"\)',src))-{"esa-fit-lab","esa-fit-y"};self.assertEqual(len(ids),8)
        for i in [*ids,*("esa-fit-y%d"%k for k in range(1,11))]:self.assertEqual(t.count('id="%s"'%i),1,i)
        self.assertEqual([int(k) for k in re.findall(r'id="esa-fit-y(\d+)" checked',t)],[4,6,8,9,10])
    def test_ci_jobs(self):
        y=(ROOT/".github/workflows/jekyll-check.yml").read_text(encoding="utf-8");gate=y[y.index("\n  build:\n"):]
        self.assertIn("    name: Validate YAML and build GitHub Pages\n    if: ${{ always() }}\n    needs: [checks, site, browser-1, browser-2, browser-3, browser-4, browser-5, search]\n",gate)
        jobs=re.findall(r"(?m)^  ([a-z0-9-]+):\n    name:",y);self.assertEqual(jobs,["checks","site","browser-1","browser-2","browser-3","browser-4","browser-5","search","build"])
        self.assertIn('test "$RESULTS" = "%s"'%" ".join(["success"]*8),gate);self.assertNotIn("continue-on-error",y)
        for p in (ROOT/".github/scripts").glob("test_batch*_*.py"):
            if re.fullmatch(r"test_batch\d+_(math|browser)\.py",p.name):self.assertEqual(y.count(p.name),1,p.name)

class ArabicPages(unittest.TestCase):
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=layout_text(ROOT)
        for i,en in {**PAIRS,**HUB}.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for order in ([SL]+[SL+s+"/" for s in ("what-is-regression","regression-equation","slope","intercept","residuals","least-squares","r-squared","correlation-vs-regression","prediction")]+["/modeling/multiple-regression/"],
                      ["/modeling/model-fit-comparison/model-selection-thinking/"]+[EX+s+"/" for s in ("why-extensions","logistic-regression","probability-vs-logit","odds")]):
            o=[home.index('<p><a href="/ar%s">'%u) for u in order];self.assertEqual(o,sorted(o))
    def test_structure_formulas_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(re.sub(r"<h2>\d+\. ","<h2>",t[t.index("content-narrow"):]))))
        for u in PAIRS.values():
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u);self.assertEqual(en.count("<h3"),ar.count("<h3"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            self.assertEqual(ar.count('<div class="esa-math-ltr">\n\\['),len(blocks(ar)),u)
            for item in ("<li>","<td>","<tr>","<th","concept-box","example-box","<input","<button","<output","<figure"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            ids=lambda t:set(re.findall(r'id="(esa-[a-z0-9-]+)"',t));self.assertEqual(ids(en),ids(ar),u)
    def test_hub(self):
        en,ar=page(SL),page("/ar"+SL);slugs=re.findall(r'<h3>\s*<a href="%s([a-z-]+)/"'%SL,en);self.assertEqual(len(slugs),9)
        self.assertEqual(re.findall(r'<h3><a href="/ar%s([a-z-]+)/"'%SL,ar),slugs)
        for s in slugs:self.assertTrue((ROOT/("ar"+SL)/s/"index.md").is_file(),s)
        for item in ("<td>","<li>",'class="pill"'):self.assertEqual(en.count(item),ar.count(item),item)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in [*PAIRS.values(),*HUB.values()]:
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
