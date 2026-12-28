"""Batch #146: Arabic Reporting unit, regression lesson 4.1 with the selection lab, corrected regression pages, glossary terms, pinned MathJax
and the print button without JavaScript; at 320 and 375 px."""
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
RG="/courses/regression/";L41=RG+"module-4/selection-criteria/";RP="/applied-statistics/reporting/";CI="/inference/confidence-intervals/summary/"
UNIT=[RP]+[RP+s+"/" for s in ("writing-statistical-statements","presenting-results-in-tables","presenting-results-in-figures","reporting-effect-sizes-and-confidence-intervals","transparency-and-reproducibility")]
FIXED=[RG+"module-1/"+s+"/" for s in ("what-is-regression","correlation-vs-regression","ordinary-least-squares","ols-properties","interpreting-coefficients","goodness-of-fit","inference","confidence-and-prediction-intervals","case-study")]+[RG+"module-2/from-one-to-many-predictors/",RG+"module-2/hypothesis-tests-model-comparison/"]
OTHER=["/","/courses/",RG,RG+"module-4/",RG+"module-3/multicollinearity/","/applied-statistics/practice/understanding-limitations/","/glossary/","/ar/glossary/","/ar/","/ar/applied-statistics/","/ar/applied-statistics/case-study/",CI,"/ar"+CI]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser146(unittest.TestCase):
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

    def test_pages_fit(self):
        for u in UNIT:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in [L41]+FIXED:
            with self.subTest(route=u):self.check(u,True)
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_selection_lab(self):
        self.visit(L41);at=lambda i:self.page.locator("#esa-sel4-"+i);rows=lambda:[r.split("\t") for r in self.page.locator("#esa-sel4-table tr").all_inner_texts()]
        r=rows();self.assertEqual(len(r),8);self.assertEqual((r[3][0],r[3][2],r[3][3]),("3 (true)","51.4%","39.3%"));self.assertEqual((r[7][0],r[7][2],r[7][3]),("Average error","5.93","6.88"));expect(at("status")).to_contain_text("AIC gives the better fitted values here.");self.assertEqual(self.page.locator("#esa-sel4-chart rect").count(),25)
        self.change("#esa-sel4-b","0");self.assertEqual(rows()[2][0::2],["2 (true)","68.3%"]);self.change("#esa-sel4-n","1000");self.assertEqual(rows()[2][3],"99.0%");expect(at("status")).to_contain_text("BIC gives the better fitted values here.")
        for bad in ("","19","5001"):self.change("#esa-sel4-n",bad);expect(at("status")).to_contain_text("Enter a whole number of cases");self.assertEqual(self.page.locator("#esa-sel4-table tr").count(),0)
        at("reset").focus();self.page.keyboard.press("Enter");self.assertEqual(rows()[3][2],"51.4%");at("new").click();self.assertEqual(at("seed").input_value(),"147");self.assertNotEqual(rows()[3][2],"51.4%")
        for w in (320,375):self.page.set_viewport_size({"width":w,"height":820});self.fit("#esa-sel4-lab",w)
    def test_scripts_and_figure(self):
        for f in ("courses/regression/code/lesson-4-1.py","courses/regression/code/lesson-4-1.R","images/courses/regression/lesson-4-1-fig1.png"):self.assertEqual(self.ctx.request.get(self.origin+"/"+f).status,200)
    def test_mathjax_request_is_pinned(self):
        seen=[];self.page.on("request",lambda r:seen.append(r.url));self.visit(L41);far=[u for u in seen if "mathjax" in u];self.assertTrue(far);self.assertTrue(all("/js/vendor/mathjax-3.2.2/" in u for u in far),far)
    def test_print_button_needs_javascript(self):
        for p in ("","/ar"):
            self.visit(p+CI);expect(self.page.locator("#esa-print-summary")).to_be_visible()
            ctx=self.browser.new_context(java_script_enabled=False,viewport={"width":320,"height":820});q=ctx.new_page();q.goto(self.origin+p+CI);expect(q.locator("#esa-print-summary")).to_be_hidden();ctx.close()
    def test_glossary_finds_new_terms(self):
        for p,q,i in (("","sensitivity","sensitivity"),("/ar","النوعية","specificity")):
            self.visit(p+"/glossary/");self.page.locator("#esa-gloss-q").fill(q);expect(self.page.locator("#"+i)).to_be_visible()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
