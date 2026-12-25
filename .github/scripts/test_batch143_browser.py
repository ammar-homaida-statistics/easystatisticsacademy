"""Batch #143: lesson 3.6 with the collinear-estimates lab, printable hypothesis-testing summary, Arabic Assumptions & Validity unit,
corrected distribution lessons and their Arabic order, sitemap dates and page titles; at 320 and 375 px."""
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
ROOT=Path(__file__).resolve().parents[2]
AV="/applied-statistics/assumptions/";UNIT=[AV]+[AV+s+"/" for s in ("what-are-assumptions","why-assumptions-matter","common-assumptions","violations","checking")]
L36="/courses/regression/module-3/multicollinearity/";HS="/inference/hypothesis-testing/summary/";PD="/probability/distributions/%s-distribution/"
DIST=("negative-binomial","geometric","normal","gamma","lognormal","poisson");ARONLY=("bernoulli","binomial","hypergeometric","uniform","exponential","beta")
OTHER=["/","/courses/","/courses/regression/","/courses/regression/module-3/","/courses/regression/module-3/correlated-errors/","/courses/regression/module-2/interpreting-coefficients-multiple/","/learning-paths/","/learning-paths/beginner/","/learning-paths/advanced/",
    "/inference/hypothesis-testing/","/ar/inference/hypothesis-testing/","/ar/","/ar/applied-statistics/","/ar/applied-statistics/study-design/","/ar/applied-statistics/study-design/design-and-conclusions/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser143(unittest.TestCase):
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
    def widest(self,selector):
        """Elements and text that end to the right of the box, widest first, plus the font in use."""
        found=self.page.locator(selector).evaluate("""m=>{const R=m.getBoundingClientRect().left+m.clientWidth,o=[];
            for(const e of m.querySelectorAll('*')){const c=getComputedStyle(e),r=e.getBoundingClientRect();
              if(r.right>R+1||(e.scrollWidth>e.clientWidth+1&&e.clientWidth&&c.overflowX==='visible'))
                o.push([Math.round(r.right-R),Math.round(r.width),e.scrollWidth,e.tagName+'#'+e.id+'.'+String(e.className.baseVal??e.className).slice(0,30),(e.textContent||'').trim().slice(0,50),c.whiteSpace]);}
            const w=document.createTreeWalker(m,4);let n;while(n=w.nextNode()){const g=document.createRange();g.selectNodeContents(n);
              const x=Math.max(0,...[...g.getClientRects()].map(c=>c.right))-R;if(x>1)o.push([Math.round(x),'text',n.parentElement.tagName,n.nodeValue.trim().slice(0,60)]);}
            return o.sort((a,b)=>b[0]-a[0]).slice(0,14);}""")
        cdp=self.ctx.new_cdp_session(self.page);cdp.send("DOM.enable");cdp.send("CSS.enable")
        root=cdp.send("DOM.getDocument")["root"]["nodeId"]
        node=cdp.send("DOM.querySelector",{"nodeId":root,"selector":"main p"})["nodeId"]
        return {"font":[f["familyName"] for f in cdp.send("CSS.getPlatformFontsForNode",{"nodeId":node})["fonts"]],"found":found}

    def fit(self,selector,width):
        rect=self.page.locator(selector).evaluate("""e=>({left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,scroll:e.scrollWidth,client:e.clientWidth})""")
        self.assertGreaterEqual(rect["left"],-2,rect)
        self.assertLessEqual(rect["right"],width+2,rect)
        if rect["scroll"]-rect["client"]>2:rect["wide"]=self.widest(selector)  # name the cause in the failure message
        self.assertLessEqual(rect["scroll"]-rect["client"],2,rect)
        doc=self.page.evaluate("()=>document.documentElement.scrollWidth")
        wide=self.page.evaluate("""w=>[...document.querySelectorAll('body *')].filter(e=>{if(e.getBoundingClientRect().right<=w+1)return false;
            for(let a=e.parentElement;a&&a!==document.body;a=a.parentElement){const o=getComputedStyle(a).overflowX;
              if(o!=="visible"&&o!=="clip"&&a.getBoundingClientRect().right<=w+1)return false;}return true;})
          .slice(0,12).map(e=>e.tagName+'#'+e.id+'.'+String(e.className).slice(0,40)+' r='+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,50))""",width)
        self.assertLessEqual(doc,width+1,{"outside":wide})

    def change(self,sel,value):
        self.page.locator(sel).fill(value);self.page.locator(sel).press("Tab")
    def rendered(self):
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def check(self,route,open_details=False):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered()
        if open_details:self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)

    def test_new_pages_fit_in_both_languages(self):
        for u in UNIT+[HS]:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        with self.subTest(route=L36):self.check(L36,True)
    def test_changed_pages_fit(self):
        for u in [p+PD%d for d in DIST for p in ("","/ar")]+["/ar"+PD%d for d in ARONLY]+OTHER:
            with self.subTest(route=u):self.check(u)
    def test_lab(self):
        self.visit(L36);at=lambda i:self.page.locator("#esa-colle-"+i);cells=self.page.locator("#esa-colle-table td")
        expect(at("status")).to_have_text("VIF 5.26, condition index 4.4. The sum is estimated 4.4 times as precisely as the difference.")
        expect(cells).to_have_count(16);self.assertEqual([cells.nth(i).inner_text() for i in (0,1,3,5,7,9,11,13,15)],["1.0","0.649","6.2%","0.649","22.0%","0.290","< 0.1%","1.265","34.6%"])
        self.fit("#esa-colle-lab",320);self.assertGreater(self.page.locator("#esa-colle-chart circle").count(),280);self.assertIn("-0.90",at("chart").get_attribute("aria-label"))
        first=cells.nth(2).inner_text();at("new").focus();self.page.keyboard.press("Enter");expect(at("seed")).to_have_value("144");self.assertNotEqual(cells.nth(2).inner_text(),first);expect(cells.nth(1)).to_have_text("0.649")
        self.change("#esa-colle-r","-0.9");expect(at("status")).to_contain_text("The difference is estimated 4.4 times as precisely as the sum.")
        self.change("#esa-colle-r","0");expect(at("status")).to_contain_text("equally precise")
        self.change("#esa-colle-r","1");expect(at("status")).to_contain_text("Enter a correlation");expect(cells).to_have_count(0)
        at("reset").click();expect(cells.nth(2)).to_have_text(first);self.change("#esa-colle-n","1000");expect(cells.nth(7)).to_have_text("< 0.1%")
    def test_summary_prints_and_works_without_script(self):
        for p in ("","/ar"):
            self.visit(p+HS);b=self.page.locator("#esa-print-summary");expect(b).to_be_visible();self.page.evaluate("()=>{window.print=()=>{window.printed=true}}");b.focus();self.page.keyboard.press("Enter");self.assertTrue(self.page.evaluate("()=>window.printed"))
            self.assertLessEqual(self.page.pdf(prefer_css_page_size=True).count(b"/Type /Page\n"),3)
        ctx=self.browser.new_context(java_script_enabled=False);pg=ctx.new_page();pg.goto(self.origin+HS);expect(pg.locator("#esa-print-summary")).to_be_hidden();ctx.close()
    def test_sitemap_dates_and_titles(self):
        s=(args.site/"sitemap.xml").read_text(encoding="utf-8");urls=s.split("<url>")[1:];self.assertGreater(len(urls),870)
        for u in urls:self.assertRegex(u,r"<lastmod>20\d\d-\d\d-\d\d</lastmod>")
        self.visit("/modeling/extensions/odds/");self.assertTrue(self.page.title().startswith("Odds in Logistic Regression |"));expect(self.page.locator("main h1")).to_have_text("Odds")

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
