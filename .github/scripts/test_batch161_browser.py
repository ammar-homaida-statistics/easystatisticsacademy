"""Batch #161: corrected lessons, Arabic Module 3 page and Lessons 3.1 to 3.3 with the violation lab, Code Lab group 12, three self-checks and
captions in Probability and Modeling; at 320 and 375 px."""
import argparse
import re
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
M3="/courses/regression/module-3/";AP="/applied-statistics/";AD="/code-lab/advanced/"
LESSONS=[M3+s+"/" for s in ("assumptions-and-violations","residuals-leverage-hat-matrix","influential-cases")]
CHANGED=[AP+"study-design/sampling-representativeness/",AP+"study-design/bias-confounding/",AP+"method-selection/variable-types/",AP+"method-selection/decision-framework/",AP+"method-selection/common-tests/","/machine-learning/cross-validation/k-fold-cross-validation/"]
G12=[AD+"reproducibility/"+s+"/" for s in ("one-clean-run","independent-random-streams","detect-changes")]
HUBS=[(AP+"common-mistakes/","bcacba"),(AP+"reporting/","cabacb"),(AP+"practice/","acbcab")]
# Pages with the widest tables or the longest new captions.
CAPTIONS=["/probability/distributions/geometric-distribution/","/probability/distributions/hypergeometric-distribution/","/probability/distributions/negative-binomial-distribution/","/probability/lln-clt/central-limit-theorem/","/probability/sampling-distributions/t-distribution-and-t-test/","/probability/sampling-distributions/f-distribution-and-anova-preview/","/modeling/extensions/comparing-linear-and-logistic/","/modeling/extensions/link-functions/","/modeling/multiple-regression/confounding/","/modeling/multiple-regression/model-building/","/modeling/model-fit-comparison/train-vs-test/","/modeling/summary/"]
BOTH=CHANGED+LESSONS+G12+[u for u,_ in HUBS]+CAPTIONS+[M3,"/courses/regression/",AD,"/code-lab/"]
OTHER=["/","/ar/","/courses/","/ar"+AP+"practice/practical-vs-statistical-significance/","/ar/courses/regression/module-2/case-study/","/ar"+AD+"resampling/cluster-bootstrap/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser161(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(args.site.resolve())))
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.origin="http://127.0.0.1:"+str(cls.server.server_port)
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True)
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop();cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={"width":320,"height":820})
        self.ctx.route("https://**",lambda route:route.fulfill(status=200,body=""))
        self.page=self.ctx.new_page();self.errors=[]
        self.page.on("pageerror",lambda e:self.errors.append(str(e)))
    def tearDown(self):
        self.assertFalse(self.errors,self.errors)
        self.ctx.close()
    def visit(self,route):
        self.page.goto(self.origin+route,wait_until="networkidle")
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def fit(self,width):
        """The main column and the page are not wider than the screen. A failure names the elements outside."""
        r=self.page.locator("main").evaluate("""(m,w)=>({left:m.getBoundingClientRect().left,right:m.getBoundingClientRect().right,extra:m.scrollWidth-m.clientWidth,doc:document.documentElement.scrollWidth,
            wide:[...m.querySelectorAll('*')].filter(e=>{const b=e.getBoundingClientRect();return b.right>w+1||b.left<-1}).slice(0,12).map(e=>e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30)+' '+Math.round(e.getBoundingClientRect().left)+' '+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,40))})""",width)
        self.assertGreaterEqual(r["left"],-2,r);self.assertLessEqual(r["right"],width+2,r);self.assertLessEqual(r["extra"],2,r);self.assertLessEqual(r["doc"],width+1,r)
    def check(self,route):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route)
        self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible();self.assertEqual(self.page.locator("main mjx-merror").count(),0)
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit(width)
    def test_pages_fit(self):
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):
                    self.check(p+u);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar" if p else "en")
                    if p:expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_corrected_sentences(self):
        for u,want in ((CHANGED[0],"does not protect against nonresponse"),("/ar"+CHANGED[0],"لا يحمي من عدم الاستجابة"),(CHANGED[1],"the odds ratio is 2.18"),("/ar"+CHANGED[1],"كانت نسبة الأرجحية 2.18"),(CHANGED[2],"Ratios need a true zero"),(CHANGED[3],"independent, paired, or clustered."),(CHANGED[4],"standard errors of ordinary regression"),(CHANGED[5],"Cross-validation prefers the parabola"),("/ar"+CHANGED[5],"يفضّل القطع المكافئ")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()),u)
    def test_arabic_lessons(self):
        q=self.page
        for u,n in zip(LESSONS,(70,120,100)):
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),n,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u);self.assertNotIn("\\(",q.locator("main").inner_text())
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            q.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.getBoundingClientRect().width<=300)"))
        self.visit("/ar"+M3);q.locator("main").get_by_role("link",name="ابدأ بالدرس 3.1").click();q.wait_for_load_state();expect(q.locator("main h1")).to_contain_text("ماذا يفعل كل افتراض")
    def test_violation_lab_in_arabic(self):
        q=self.page;got={}
        for p in ("","/ar"):
            self.visit(p+LESSONS[0]);cells=lambda:q.locator("#esa-viol-table td").all_inner_texts();a=cells();self.fit(320);q.locator("#esa-viol-kind").select_option("curve");b=cells();t=q.locator("#esa-viol-lab").inner_text()+q.locator("#esa-viol-chart").get_attribute("aria-label");q.locator("#esa-viol-kind").select_option("none");t+=q.locator("#esa-viol-status").inner_text()
            q.locator("#esa-viol-strength").fill("2");q.locator("#esa-viol-strength").press("Tab");t+=q.locator("#esa-viol-status").inner_text();self.assertEqual(q.locator("#esa-viol-table > *, #esa-viol-chart > *").count(),0);q.locator("#esa-viol-reset").click();self.assertEqual(cells(),a);got[p]=(a,b)
        self.assertEqual(got[""],got["/ar"]);self.assertEqual(len(got[""][0]),12);self.assertTrue(got[""][1][4].startswith("−"));self.assertNotRegex(t.replace("Auto MPG",""),r"[A-Za-z]{3,}");self.assertIn("أدخل شدة من 0 إلى 1",t);self.assertIn("تختلف التغطية عن 95%",t);self.assertIn("تغطية الفترات الثلاث",t)
    def test_code_lab(self):
        q=self.page
        for p,tab in (("","Python"),("/ar","Python")):
            for u in G12:
                self.visit(p+u);q.locator("details.clab-solution summary").click();box=q.locator("details.clab-solution");box.get_by_role("tab",name=tab).click();expect(box.locator("pre.python")).to_be_visible();expect(box.locator("pre.r")).to_be_hidden()
            self.visit(p+AD);self.assertEqual(q.locator('main a[href^="%s/code-lab/advanced/reproducibility/"]'%p).count(),4)
    def test_self_checks(self):
        q=self.page
        for u,ans in HUBS:
            for p in ("","/ar"):
                self.visit(p+u);f=q.locator("[data-self-check] fieldset");self.assertEqual(f.count(),6)
                for i,a in enumerate(ans):
                    f.nth(i).locator('input[value="%s"]'%a).check();expect(f.nth(i).locator(".esa-check-feedback")).to_contain_text("صحيح" if p else "Correct");expect(f.nth(i).locator(".esa-check-feedback a")).to_have_count(1)
                f.nth(0).locator('input[value="%s"]'%("a" if ans[0]!="a" else "b")).check();expect(f.nth(0).locator(".esa-check-feedback")).not_to_have_text("");self.fit(320)
    def test_captions(self):
        for u in CAPTIONS:
            for p in ("","/ar"):self.visit(p+u);self.assertEqual(self.page.locator("main table:not(:has(caption))").count(),0,p+u)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
