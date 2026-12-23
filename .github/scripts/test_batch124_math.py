"""Batch #124: smaller-model explorer (js/smaller-model-lab.js) against the exact formula and frozen NumPy simulation
results; corrected wording and numbers on five Foundations lessons, two Extensions lessons and Robustness; the complete
Arabic Modeling Foundations and Extensions units with their hubs."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
FD="/modeling/foundations/"
EX="/modeling/extensions/"
FOUND=("what-is-a-model","variables","signal-noise","parameters","prediction-vs-explanation")
NEWEXT=("interpreting-logistic-coefficients","glm","link-functions","comparing-linear-and-logistic","bridge-to-machine-learning")
ALLEXT=("why-extensions","logistic-regression","probability-vs-logit","odds")+NEWEXT
PAIRS={**{"found-"+s:FD+s+"/" for s in FOUND},**{"ext-"+s:EX+s+"/" for s in NEWEXT}}
HUBS={"modeling-foundations-hub":FD,"extensions-hub":EX}

def js(expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.esaSmall;console.log(JSON.stringify(%s));'''%expression
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js/smaller-model-lab.js")],text=True,capture_output=True,check=True).stdout)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->"," ",t,flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def blocks(t):return [re.sub(r"\s+","",b) for b in re.findall(r"\\\[(.*?)\\\]",t,re.S)]
def table_rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip().replace("−","-") for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]

class SmallerModel(unittest.TestCase):
    # beta2, rho, sigma, n: prediction error full / small and slope of X1 full / small, NumPy, 100,000 samples each
    REF={(.5,.8,2,20):(4.6024,4.4932,.9972,1.3988),(.5,.8,2,50):(4.2388,4.2472,.9977,1.3997),(.5,.8,2,100):(4.1208,4.1712,1.0014,1.4),
         (1,.8,2,20):(4.5993,4.757,1.001,1.8002),(.5,0,2,20):(4.6041,4.6521,1.001,1.001),(0,.8,2,20):(4.5998,4.4014,1.0003,.9991)}
    def test_formula_against_numpy(self):
        for k,(full,small,_,slope) in self.REF.items():
            t=js("Q.theory(%r,%r,%r,%r)"%k)
            for got,want in ((t["full"],full),(t["small"],small),(t["slope"],slope)):self.assertLess(abs(got/want-1),.002,k)
    def test_simulation_against_formula(self):
        for k in self.REF:
            r=js("Q.analyze(%r,%r,%r,%r,124)"%k);t=r["theory"]
            for m,slope in (("full",1),("small",t["slope"])):
                self.assertLess(abs(r[m]["mse"]/t[m]-1),.02,(k,m));self.assertLess(abs(r[m]["slope"]-slope),.06,(k,m))
    def test_break_even_is_the_standard_error(self):
        t=js("[[.8,2,20],[0,1,10],[.95,5,200]].map(([r,s,n])=>{const l=Q.theory(0,r,s,n).limit,e=Q.theory(l,r,s,n);return [l,s/Math.sqrt(n*(1-r*r)),e.full-e.small,Q.theory(l*.9,r,s,n).small<e.full,Q.theory(l*1.1,r,s,n).small>e.full];})")
        for l,se,gap,under,over in t:self.assertAlmostEqual(l,se,places=12);self.assertAlmostEqual(gap,0,places=9);self.assertTrue(under and over)
    def test_design_and_fit(self):
        r=js("""[[0,10],[.8,20],[.95,200]].map(([rho,n])=>{const {x1,x2}=Q.design(rho,n,7),m=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0)/n,o=x1.map(()=>1),
            f=Q.fit(x1,x2,x1.map((v,i)=>10+v+.5*x2[i]));return [m(x1,o),m(x2,o),m(x1,x1),m(x2,x2),m(x1,x2)-rho,...f.full,...f.small.slice(0,2),1+.5*rho];})""")
        for a in r:
            for got,want in zip(a,(0,0,1,1,0,10,1,.5,10,a[-1])):self.assertAlmostEqual(got,want,places=9)
    def test_input_limits(self):
        for a in ("-0.1,.8,2,20,1","2.1,.8,2,20,1",".5,.96,2,20,1",".5,-.1,2,20,1",".5,.8,0,20,1",".5,.8,6,20,1",".5,.8,2,9,1",".5,.8,2,201,1",".5,.8,2,20.5,1",".5,.8,2,20,0","NaN,.8,2,20,1"):self.assertIsNone(js("Q.analyze(%s)"%a),a)
        self.assertEqual(js("[Q.analyze(.5,.8,2,20,9),Q.analyze(.5,.8,2,20,9)].map(r=>r.full.mse)[0]===Q.analyze(.5,.8,2,20,9).full.mse"),True)
    def test_page_numbers(self):
        rows=[["%d"%n]+["%.2f"%js("Q.theory(.5,.8,2,%d)"%n)[k] for k in ("full","small")] for n in (20,50,100)]
        t=page(FD+"prediction-vs-explanation/");self.assertEqual(table_rows(t,"Expected squared prediction error of the full and the smaller model at three sample sizes"),rows)
        self.assertEqual(table_rows(page("/ar"+FD+"prediction-vs-explanation/"),"مربع خطأ التنبؤ المتوقع للنموذج الكامل والنموذج الأصغر عند ثلاثة أحجام للعيّنة"),rows)
        self.assertLess(4/(.25*.36),50);self.assertEqual(round(100*(1-4.49/4.6)),2);self.assertIn("1 + 0.8 × 0.5 = 1.4",text(t));self.assertIn("25(3), 289–310",text(t))

class Corrections(unittest.TestCase):
    def test_straight_line_and_logistic_on_the_same_data(self):
        """Least squares by hand; the logistic coefficients are those verified against SciPy in Batch #123."""
        x=range(1,11);y=[0,0,0,1,0,1,0,1,1,1];mx=5.5;my=.5
        b=sum((a-mx)*(c-my) for a,c in zip(x,y))/sum((a-mx)**2 for a in x);a=my-b*mx
        rows=[[str(v),"%.3f"%(a+b*v),"%.3f"%(1/(1+math.exp(3.72188167-.67670576*v)))] for v in (1,5,10,12)]
        t=page(EX+"comparing-linear-and-logistic/");self.assertEqual(table_rows(t,"Predicted probability of passing from a straight line and from logistic regression"),rows)
        self.assertEqual(table_rows(page("/ar"+EX+"comparing-linear-and-logistic/"),"احتمال النجاح المتنبأ به من خط مستقيم ومن الانحدار اللوجستي"),rows)
        self.assertIn("%.3f + %.3fx"%(a,b),text(t).replace("−","-"))
    def test_sample_size_and_noise(self):
        rows=[[str(n),"%.2f"%(10/n**.5),"%.2f"%(10*(1+1/n)**.5)] for n in (25,100,400)]
        self.assertEqual(table_rows(page(FD+"signal-noise/"),"Standard error of the mean and typical error for a new score at three sample sizes"),rows)
        self.assertEqual(table_rows(page("/ar"+FD+"signal-noise/"),"الخطأ المعياري للمتوسط والخطأ المعتاد لدرجة جديدة عند ثلاثة أحجام للعيّنة"),rows)
        p=text(page(FD+"signal-noise/"))
        for ratio,share in ((1,50),(3,75)):self.assertEqual(round(100*ratio/(1+ratio)),share);self.assertIn("%d%%"%share,p)
    def test_old_claims_are_gone(self):
        for rel,old in ((EX+"comparing-linear-and-logistic/","affect the outcome directly"),(EX+"comparing-linear-and-logistic/","Income increases by"),(EX+"bridge-to-machine-learning/","Carefully designed statistical models"),
                        (FD+"parameters/","depends heavily on accurate parameter estimation"),(FD+"parameters/","transform raw data"),(FD+"signal-noise/","random variation that cannot be explained by the variables"),
                        (FD+"variables/","Arithmetic operations on these values"),(FD+"prediction-vs-explanation/","Statistical significance"),(FD,"Understand estimation as a source")):self.assertNotIn(old,text(page(rel)),rel)
        self.assertIn("assumes that the observations are independent",text(page("/modeling/assumptions/robustness/")));self.assertIn("يفترض أن المشاهدات مستقلة",page("/ar/modeling/assumptions/robustness/"))
        t=text(page(EX+"comparing-linear-and-logistic/"));self.assertIn("Constant error variance Yes, for the usual standard errors No, the variance is p(1 − p)",t)

class ArabicPages(unittest.TestCase):
    def test_labs(self):
        for file,root,rel in (("smaller-model-lab.js","esa-small-lab",FD+"prediction-vs-explanation/"),("overdispersion-lab.js","esa-over-lab",EX+"glm/")):
            src=(ROOT/"js"/file).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src)
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src,file)
            ids=set(re.findall(r'\$\("(esa-[a-z0-9-]+)"\)',src))
            for u,ar in ((rel,0),("/ar"+rel,1)):
                t=page(u);self.assertEqual(t.count("/js/%s"%file),1,u);self.assertEqual(t.count('id="%s" data-locale="ar"'%root),ar)
                self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
                for i in ids|{root}:self.assertEqual(t.count('id="%s"'%i),1,(u,i))
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in {**PAIRS,**HUBS}.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for order in ([FD]+[FD+s+"/" for s in FOUND]+["/modeling/simple-linear-regression/"],["/modeling/model-fit-comparison/model-selection-thinking/",EX]+[EX+s+"/" for s in ALLEXT]):
            o=[home.index('<p><a href="/ar%s">'%u) for u in order];self.assertEqual(o,sorted(o))
    def test_structure_formulas_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(re.sub(r"<h2>\d+\. ","<h2>",t[t.index("content-narrow"):]))))
        for u in PAIRS.values():
            en,ar=page(u),page("/ar"+u)
            self.assertEqual(blocks(en),blocks(ar),u);self.assertEqual(en.count("<h2>"),ar.count("<h2>"),u);self.assertEqual(en.count("<h3"),ar.count("<h3"),u)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),u)
            self.assertEqual(ar.count('<div class="esa-math-ltr">\n\\['),len(blocks(ar)),u)
            for item in ("<li>","<td>","<tr>","<th","concept-box","example-box","<input","<button","<figure","<caption>"):self.assertEqual(en.count(item),ar.count(item),(u,item))
            self.assertEqual(num(en),num(ar),u)
            ids=lambda t:set(re.findall(r'id="(esa-[a-z0-9-]+)"',t));self.assertEqual(ids(en),ids(ar),u)
            self.assertNotIn("{{",ar,u);self.assertEqual(ar.count("<span"),ar.count("</span>"),u)
    def test_hubs(self):
        for base,count in ((FD,5),(EX,9)):
            en,ar=page(base),page("/ar"+base);slugs=re.findall(r'<h3>\s*<a href="%s([a-z-]+)/"'%base,en);self.assertEqual(len(slugs),count)
            self.assertEqual(re.findall(r'<h3><a href="/ar%s([a-z-]+)/"'%base,ar),slugs)
            for s in slugs:self.assertTrue((ROOT/("ar"+base)/s/"index.md").is_file(),s)
            for item in ("<td>","<li>",'class="pill"'):self.assertEqual(en.count(item),ar.count(item),(base,item))
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in [*PAIRS.values(),*HUBS.values()]:
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

if __name__=="__main__":unittest.main()
