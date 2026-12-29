"""Batch #152: corrected Visualization lessons, Arabic Code Lab groups 4 to 6 and Beginner page, software guide 5, regression summary,
versioned shared scripts; at 320 and 375 px."""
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
V="/descriptive/visualization/";CL="/code-lab/beginner/";G5="/software/compare-several-groups/";SM="/modeling/summary/"
NEW=[CL+"describing-data/"+s+"/" for s in ("standard-deviation-divisor","quantiles-and-quartiles","rounding-for-reports")]+[CL+"first-plots/"+s+"/" for s in ("histogram-bins","boxplot-outliers","bar-chart-order")]+[CL+"functions-and-loops/"+s+"/" for s in ("first-function","loops-and-empty-input","loop-or-vectorised")]
LESSONS=[V+s+"/" for s in ("scatterplots","misleading-graphs","boxplots","choosing-the-right-graph")]
BOTH=NEW+LESSONS+[CL,G5,SM,"/software/","/software/simple-linear-regression/","/modeling/","/code-lab/","/learning-paths/intermediate/"]
OTHER=["/ar/","/ar/software/import-to-description/","/ar/code-lab/beginner/data-frames/joining-tables/"]
SCRIPTS=("search.js","js/site.js","back-to-top.js","lesson-toc.js","table-scroll.js")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser152(unittest.TestCase):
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
                    self.check(p+u)
                    root=self.page.locator("html");expect(root).to_have_attribute("lang","ar" if p else "en")
                    if p:expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_corrected_sentences(self):
        for u,want in ((LESSONS[0],"look for a curved pattern"),(LESSONS[1],"equal distances show equal ratios"),(LESSONS[2],"37% of the samples with n = 50 and 52% of those with n = 100"),(LESSONS[3],"Side-by-side boxplots"),("/ar"+LESSONS[0],"ابحث عن نمط منحنٍ"),("/ar"+LESSONS[3],"مخططات صندوقية متجاورة")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_code_tabs(self):
        for u in ["/ar"+u for u in NEW]+[G5,"/ar"+G5]:
            self.visit(u);n=self.page.locator(".clab-tabs.is-enhanced").count();self.assertEqual(n,5 if G5 in u else 3);tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),2*n);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
            self.assertEqual(self.page.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
    def test_language_links(self):
        for u in NEW+[CL,G5,SM]:
            for p,other in (("","/ar"+u),("/ar",u)):self.visit(p+u);self.assertGreaterEqual(self.page.locator('header [role="group"] a[href="%s"]'%other).count(),1);self.assertEqual(self.page.locator('main a[href="%s"]'%other).count(),1)
    def test_guide_files_and_figure(self):
        for p in ("","/ar"):
            self.visit(p+G5);links=self.page.locator("main a[download]");self.assertEqual(links.count(),3)
            for h in links.evaluate_all("e=>e.map(x=>x.getAttribute('href'))"):self.assertEqual(self.ctx.request.get(self.origin+h).status,200,h)
            self.assertEqual(self.page.locator("main svg circle").count(),58)
    def test_summary(self):
        for p in ("","/ar"):
            self.visit(p+SM);self.assertEqual(self.page.locator("main mjx-container").count(),7);self.assertEqual(self.page.locator("main mjx-merror").count(),0);expect(self.page.locator("#esa-print-summary")).to_be_visible();self.assertEqual(self.page.locator(".esa-rg-cards .card").count(),6)
        ctx=self.browser.new_context(java_script_enabled=False);q=ctx.new_page();q.goto(self.origin+SM);expect(q.locator("#esa-print-summary")).to_be_hidden();ctx.close()
    def test_versioned_scripts_load(self):
        for u in ("/","/ar/","/ar"+G5):
            seen={};page=self.ctx.new_page();page.on("response",lambda r:seen.__setitem__(r.url[len(self.origin):],r.status));page.goto(self.origin+u,wait_until="networkidle");page.close()
            for f in SCRIPTS:self.assertEqual([s for k,s in seen.items() if re.fullmatch(r"/js/%s\?v=[0-9a-f]{8}"%re.escape(f),k)],[200],(u,f))

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
