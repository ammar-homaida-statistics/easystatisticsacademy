"""Batch #158: corrected Foundations, Shape and Beta lessons, Arabic regression Lessons 2.4 to 2.6, Code Lab group 11,
self-checks on four Applied Statistics hubs; at 320 and 375 px."""
import argparse
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
FO="/foundations/";SH="/descriptive/shape/";M2="/courses/regression/module-2/";AD="/code-lab/advanced/";AP="/applied-statistics/"
LESSONS=[M2+s+"/" for s in ("ols-estimator-properties","interpreting-coefficients-multiple","inference-coefficients")]
LABS=[AD+"resampling/"+s+"/" for s in ("bootstrap-interval","permutation-test","cluster-bootstrap")]
HUBS={AP+"method-selection/":("esa-ms-check","acbcab"),AP+"study-design/":("esa-sd-check","bacbca"),AP+"assumptions/":("esa-asm-check","cbaacb"),AP+"effect-sizes/":("esa-es-check","bcacba")}
BOTH=[FO+s+"/" for s in ("statistical-questions","datasets-as-structures","observational-units","common-statistical-misconceptions")]+[SH+s+"/" for s in ("symmetry-and-skewness","z-scores","empirical-rule","standardization-when-and-when-not","skewness-and-center-choice")]+LESSONS+LABS+list(HUBS)+[AD,"/code-lab/","/code-lab/intermediate/debugging/minimal-example/",M2]
OTHER=[FO+"sampling-variability/",FO+"missing-data/","/probability/distributions/beta-distribution/","/","/ar/","/ar/courses/regression/","/ar"+M2+"least-squares-matrix-form/","/ar"+M2+"matrix-formulation/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser158(unittest.TestCase):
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
        for u,want in ((FO+"statistical-questions/","3 out of 5 students"),("/ar"+FO+"statistical-questions/","حصل 3 من 5 طلاب"),(FO+"datasets-as-structures/","in about 42% of the studies"),(SH+"z-scores/","93% of samples with n = 1000"),("/ar"+SH+"symmetry-and-skewness/","في 31% من العيّنات المحاكاة"),("/probability/distributions/beta-distribution/","Beta(α + s, β + f)")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_arabic_lessons(self):
        q=self.page
        for u in LESSONS:
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),100,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u);self.assertNotIn("\\(",q.locator("main").inner_text())
            self.assertTrue(all(x=="esa-abjad" for x in q.locator('main ol[type="a"]').evaluate_all("e=>e.map(x=>getComputedStyle(x).listStyleType)")))
            self.assertTrue(q.evaluate("()=>[...document.querySelectorAll('main style, body style')].some(s=>[...s.sheet.cssRules].some(r=>r.name==='esa-abjad'))"))
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            q.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.getBoundingClientRect().width<=300)"))
    def test_exercises(self):
        q=self.page
        for u in LABS:
            for p in ("","/ar"):
                self.visit(p+u);self.assertEqual(q.locator("main .clab-tabs").count(),3);self.assertEqual(q.locator("main .clab-tabs [role=tab]").count(),6);q.locator("main .clab-tabs [role=tab]").first.click();expect(q.locator('main .clab-tabs [data-lang="r"] pre').first).to_be_visible()
                q.locator("main .clab-tabs [role=tab]").nth(1).click();expect(q.locator('main .clab-tabs [data-lang="py"] pre').first).to_be_visible();expect(q.locator('main .clab-tabs [data-lang="r"] pre').first).to_be_hidden()
                expect(q.locator("main .clab-solution pre").first).to_be_hidden();q.locator("main .clab-solution summary").click();expect(q.locator("main .clab-solution pre").nth(2)).to_be_visible();self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
    def test_self_checks(self):
        q=self.page
        for u,(pid,ans) in HUBS.items():
            for p in ("","/ar"):
                self.visit(p+u);box=q.locator("#"+pid);sets=box.locator("fieldset");self.assertEqual(sets.count(),6)
                for i,a in enumerate(ans):
                    f=sets.nth(i);wrong="abc"[("abc".index(a)+1)%3];f.locator('input[value="%s"]'%wrong).check();first=f.locator(".esa-check-feedback").inner_text();self.assertGreater(len(first),20);f.locator('input[value="%s"]'%a).check();self.assertNotEqual(f.locator(".esa-check-feedback").inner_text(),first)
                    h=f.locator(".esa-check-feedback a").first.get_attribute("href");self.assertTrue(h.startswith(p+u));self.assertEqual(self.ctx.request.get(self.origin+h).status,200)
                self.assertIn("6",box.locator(".esa-check-score").inner_text());self.fit(320);box.locator(".esa-check-reset").click();self.assertEqual(box.locator("input:checked").count(),0)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
