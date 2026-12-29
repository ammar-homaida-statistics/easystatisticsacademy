"""Batch #153: corrected Tabular Summaries and Classical Tests lessons, Arabic Code Lab Intermediate, Machine Learning block 6 with the
model-difference lab, self-checks on four Modeling hubs, shared rule for hidden MathML; at 320 and 375 px."""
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
T="/descriptive/tabular-summaries/";CT="/inference/classical-tests/";CL="/code-lab/intermediate/";MC="/machine-learning/model-comparison/";M="/modeling/"
NEW=[CL+g+"/"+s+"/" for g,l in (("simulation",("random-seeds","interval-coverage","monte-carlo-error")),("testing",("known-answers","edge-cases","reference-check")),("linear-algebra",("normal-equations-or-qr","redundant-columns","centring-and-scaling"))) for s in l]
LESSONS=[T+s+"/" for s in ("contingency-tables","relative-frequency-and-percent","grouped-frequency-tables","common-table-mistakes")]+[CT+"chi-square-independence-test/",CT+"fisher-exact-vs-chi-square/"]
BLOCK=[MC]+[MC+s+"/" for s in ("baselines","paired-comparison","fair-comparison")];LAB=BLOCK[2]
QUIZ={M+"multiple-regression/":("esa-mr-check","acbbac"),M+"diagnostics/":("esa-diag-check","bacbac"),M+"model-fit-comparison/":("esa-mfit-check","cabcba"),M+"extensions/":("esa-ext-check","cbabca")}
BOTH=NEW+LESSONS+BLOCK+list(QUIZ)+[CL,"/code-lab/","/machine-learning/","/machine-learning/cross-validation/nested-cross-validation/","/learning-paths/","/learning-paths/advanced/"]
OTHER=["/ar/","/ar/code-lab/beginner/functions-and-loops/loop-or-vectorised/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser153(unittest.TestCase):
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
            wide:[...m.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().right>w+1).slice(0,12).map(e=>e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30)+' '+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,40))})""",width)
        self.assertGreaterEqual(r["left"],-2,r);self.assertLessEqual(r["right"],width+2,r);self.assertLessEqual(r["extra"],2,r);self.assertLessEqual(r["doc"],width+1,r)
    def check(self,route):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route)
        self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit(width)
    def test_pages_fit(self):
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):
                    self.check(p+u);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar" if p else "en")
                    if p:expect(root).to_have_attribute("dir","rtl")
                    self.assertEqual(self.page.locator("main mjx-merror").count(),0)
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_corrected_sentences(self):
        for u,want in ((LESSONS[0],"no test answers it"),(LESSONS[1],"select all that apply"),(LESSONS[2],"75 and not 74.5"),(LESSONS[4],"evidence of an association, not proof"),(LESSONS[5],"Fisher's test is conservative too"),("/ar"+LESSONS[1],"اختر كل ما ينطبق"),("/ar"+LESSONS[5],"اختبار فيشر محافظ أيضًا")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_code_tabs(self):
        for u in ["/ar"+u for u in NEW]+[p+u for u in BLOCK[1:] for p in ("","/ar")]:
            self.visit(u);n=self.page.locator(".clab-tabs.is-enhanced").count();self.assertEqual(n,1 if MC in u else 3,u);tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),2*n);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
            self.assertEqual(self.page.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            for h in self.page.locator("main a[download]").evaluate_all("e=>e.map(x=>x.getAttribute('href'))"):self.assertEqual(self.ctx.request.get(self.origin+h).status,200,h)
    def test_lab(self):
        for p,word in (("","paired comparison"),("/ar","المقارنة المزدوجة")):
            self.visit(p+LAB);q=self.page;box=q.locator("#esa-mdiff-lab");st=q.locator("#esa-mdiff-status");rows=q.locator("#esa-mdiff-table tr")
            expect(st).to_contain_text(word);expect(rows).to_have_count(2);expect(rows.nth(0)).to_contain_text("60.8%");expect(rows.nth(0)).to_contain_text("4.5");expect(rows.nth(1)).to_contain_text("15.0%");expect(box.locator("[data-bar]")).to_have_count(2)
            def put(i,v):q.locator("#esa-mdiff-"+i).fill(v);q.locator("#esa-mdiff-"+i).dispatch_event("change")
            put("diff","0");expect(rows.nth(0)).to_contain_text("5.3%");q.locator("#esa-mdiff-reset").click();put("dis","30");expect(rows.nth(0)).to_contain_text("25.4%");expect(rows.nth(1)).to_contain_text("25.9%")
            q.locator("#esa-mdiff-reset").click();put("n","350");expect(rows.nth(0)).to_contain_text("82.2%")
            put("dis","4");expect(rows).to_have_count(0);self.assertGreater(len(st.inner_text()),60);put("n","50");put("dis","11");expect(st).to_contain_text("ماكنمار" if p else "McNemar")
            q.locator("#esa-mdiff-reset").click();expect(rows.nth(0)).to_contain_text("60.8%");q.locator("#esa-mdiff-new").click();expect(q.locator("#esa-mdiff-seed")).to_have_value("154");self.fit(320)
    def test_self_checks(self):
        for u,(pid,key) in QUIZ.items():
            for p in ("","/ar"):
                self.visit(p+u);box=self.page.locator("#"+pid);expect(box.locator("fieldset")).to_have_count(6)
                for i,a in enumerate(key):
                    f=box.locator("fieldset").nth(i);f.locator('input[value="%s"]'%a).check();expect(f.locator(".esa-check-feedback a")).to_have_count(1)
                expect(box.locator(".esa-check-score")).to_contain_text("6");self.fit(320)
                box.locator(".esa-check-reset").click();expect(box.locator("input:checked")).to_have_count(0)
    def test_language_links(self):
        for u in NEW+[CL]+BLOCK:
            for p,other in (("","/ar"+u),("/ar",u)):self.visit(p+u);self.assertGreaterEqual(self.page.locator('header [role="group"] a[href="%s"]'%other).count(),1);self.assertEqual(self.page.locator('main a[href="%s"]'%other).count(),1)
    def test_hidden_mathml(self):
        """The hidden copy of a formula is one pixel wide everywhere, but still in the accessibility tree."""
        for u in ("/ar/modeling/simple-linear-regression/least-squares/",BLOCK[1],"/ar"+LESSONS[5]):
            self.visit(u);m=self.page.locator("main mjx-assistive-mml");self.assertGreater(m.count(),0,u)
            r=m.evaluate_all("e=>e.map(x=>[x.offsetWidth,x.offsetHeight,getComputedStyle(x).display,getComputedStyle(x).visibility,x.getAttribute('aria-hidden')])");self.assertTrue(all(w<=2 and h<=2 and d!="none" and v=="visible" and a is None for w,h,d,v,a in r),(u,r[:3]))

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
