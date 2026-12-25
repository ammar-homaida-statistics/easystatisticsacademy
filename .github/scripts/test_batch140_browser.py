"""Batch #140: leakage block with its lab (EN + AR), Arabic Alternative Estimation unit with the shrinkage lab, corrected lessons and
other changed pages; at 320 and 375 px. In CI the formulas come from the pinned MathJax copy."""
import argparse
import os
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
AE="/mathematical-statistics/alternative-estimation-methods/";UNIT=[AE]+[AE+s+"/" for s in ("method-of-moments","estimating-equations-preview","bayesian-point-estimation-preview","shrinkage-intuition-preview","robustness-preview")]
ML="/machine-learning/split-and-leakage/";BLOCK=[ML]+[ML+s+"/" for s in ("how-to-split-data","types-of-data-leakage","preprocessing-inside-the-split")]
BOTH=["/inference/interpretation-reporting/multiple-testing-and-false-positives/","/inference/interpretation-reporting/statistical-vs-practical-significance/","/inference/confidence-intervals/ci-for-difference-of-means-independent/","/modeling/model-fit-comparison/train-vs-test/","/glossary/","/foundations/"]
OTHER=["/machine-learning/","/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/","/probability/conditional/law-of-total-probability/","/ar/","/ar/software/import-to-description/","/ar/probability/distributions/normal-distribution/","/ar/probability/distributions/lognormal-distribution/","/ar/inference/confidence-intervals/width-and-precision-what-controls/",
       "/ar/inference/hypothesis-testing/p-value-meaning/","/ar/inference/assumptions-robustness/robust-alternatives-nonparametric/","/ar/mathematical-statistics/asymptotic-theory/","/ar/mathematical-statistics/asymptotic-theory/delta-method/","/ar/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/","/ar/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser140(unittest.TestCase):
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
        for u in UNIT+BLOCK:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
    def test_changed_pages_fit(self):
        for u in [p+u for u in BOTH for p in ("","/ar")]+OTHER:
            with self.subTest(route=u):self.check(u)
    def test_leakage_lab(self):
        for p,mark,bad,first in (("","selection before the split reports","multiple of 10","Selection before the split"),("/ar","الاختيار قبل التقسيم دقة","من مضاعفات 10","الاختيار قبل التقسيم")):
            with self.subTest(page=p):
                self.page.set_viewport_size({"width":320,"height":820});self.visit(p+BLOCK[3]);s=self.page.locator("#esa-leak-status");cells=self.page.locator("#esa-leak-table td")
                expect(s).to_contain_text(mark);expect(cells).to_have_text(["87.2%","50.4%","50.0%"]);expect(self.page.locator("#esa-leak-table th").first).to_have_text(first);expect(self.page.locator("#esa-leak-chart rect")).to_have_count(3)
                self.change("#esa-leak-effect","1");expect(cells).to_have_text(["92.3%","70.0%","73.1%"]);self.fit("#esa-leak-lab",320)
                self.change("#esa-leak-n","55");expect(s).to_contain_text(bad);expect(cells).to_have_count(0);expect(self.page.locator("#esa-leak-chart rect")).to_have_count(0)
                self.page.locator("#esa-leak-reset").focus();self.page.keyboard.press("Enter");expect(cells.first).to_have_text("87.2%");self.page.locator("#esa-leak-new").click();expect(self.page.locator("#esa-leak-seed")).to_have_value("141");expect(cells.first).not_to_have_text("87.2%")
                tabs=self.page.locator('.clab-tabs [role="tab"]');expect(tabs).to_have_count(2);tabs.nth(1).click();expect(self.page.locator(".clab-panel").nth(1)).to_be_visible();expect(self.page.locator(".clab-panel").nth(0)).to_be_hidden()
        for f in ("leakage.R","leakage.py"):self.assertEqual(self.ctx.request.get(self.origin+BLOCK[3]+f).status,200)
    def test_arabic_shrinkage_lab(self):
        self.visit("/ar"+UNIT[4]);s=self.page.locator("#esa-shrink-status");expect(s).to_contain_text("التقليص أفضل هنا");expect(s).to_contain_text("0.296");expect(self.page.locator("#esa-shrink-weight")).to_have_text("0.80")
        self.change("#esa-shrink-theta","3");expect(s).to_contain_text("التقليص أسوأ هنا");expect(s).to_contain_text("0.616");self.change("#esa-shrink-n","0");expect(s).to_contain_text("أدخل متوسطًا وهدفًا");self.page.locator("#esa-shrink-reset").click();expect(s).to_contain_text("0.296")
    def test_formulas_come_from_the_pinned_copy(self):
        if not os.environ.get("ESA_MATHJAX_DIR"):self.skipTest("only where the workflow provides the pinned copy")
        seen=[];self.page.on("response",lambda r:seen.append((r.url,r.headers.get("x-esa-pinned"),r.status)));self.visit(UNIT[1]);self.rendered()
        self.assertEqual(self.page.evaluate("()=>window.MathJax.version"),"3.2.2");self.assertGreater(self.page.locator("main mjx-container").count(),3)
        far=[x for x in seen if not x[0].startswith(self.origin) and not x[0].startswith("data:")];self.assertTrue(any("mathjax@3" in x[0] for x in far));self.assertEqual([x for x in far if "mathjax" in x[0] and x[1:]!=("1",200)],[])

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
