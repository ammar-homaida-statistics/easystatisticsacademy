"""Batch #130: convergence and effect-interval explorers, Cramer-Rao in both languages, regression Module 1 and lesson 2.1 with every
solution open, the Reporting unit in both languages, the Effect Sizes lessons and Code Lab, at 320 and 375 px."""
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
MS="/mathematical-statistics/";MODES=MS+"asymptotic-theory/modes-of-convergence-review/";CRLB=MS+"fisher-information-and-efficiency/cramer-rao-lower-bound/"
COURSE=["/courses/regression/module-1/"+u+"/" for u in ("what-is-regression","correlation-vs-regression","ordinary-least-squares","ols-properties","inference","goodness-of-fit",
        "confidence-and-prediction-intervals","interpreting-coefficients","case-study")]+["/courses/regression/module-2/from-one-to-many-predictors/"]
REP="/descriptive/reporting/"
UNIT=[REP]+[REP+u+"/" for u in ("from-numbers-to-message","complete-description-checklist","how-to-write-a-summary-paragraph","reporting-tables-properly","reporting-graphs-properly",
      "comparing-groups-responsibly","association-not-causation","outliers-and-exclusions","mini-case-study-end-to-end")]
EFF="/applied-statistics/effect-sizes/";CI=EFF+"confidence-intervals-in-interpretation/"
LESSONS=[EFF+u+"/" for u in ("what-is-effect-size","statistical-vs-practical-significance","direction-and-strength","confidence-intervals-in-interpretation","common-interpretation-mistakes")]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser130(unittest.TestCase):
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
    def rows(self,sel):
        return [[c.strip() for c in r] for r in self.page.locator(sel+" tr").evaluate_all("rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))")]

    def change(self,sel,value):
        self.page.locator(sel).fill(value);self.page.locator(sel).press("Tab")
    def rendered(self):
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def check(self,route,open_details=False):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered()
        if open_details:self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)

    def test_convergence_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(MODES);self.rendered();get=lambda k:self.page.locator("#esa-modes-"+k)
            self.assertEqual([r[:2] for r in self.rows("#esa-modes-table")],[["At time m","0.0100"],["From m to N","0.9901"]]);expect(get("status")).to_contain_text("there is no almost sure convergence")
            self.assertEqual(self.page.locator('#esa-modes-chart circle[data-n="1"]').count(),20)
            for r in self.rows("#esa-modes-table"):self.assertAlmostEqual(float(r[1]),float(r[2]),delta=0.012)
            get("rule").select_option("2");self.assertEqual([r[1] for r in self.rows("#esa-modes-table")],["0.0001","0.0099"]);expect(get("status")).to_contain_text("1/m = 0.0100: the paths settle")
            get("reset").click();self.change("#esa-modes-end","1000000");self.assertEqual(self.rows("#esa-modes-table")[1][1],"0.9999");self.fit("#esa-modes-lab",width)
            for k,bad in (("m","1"),("m","1001"),("m","2.5"),("end","99"),("end","1000001"),("seed","0"),("seed","")):
                get("reset").click();self.change("#esa-modes-"+k,bad);expect(get("status")).to_contain_text("Enter a whole-number start time");self.assertEqual(self.page.locator("#esa-modes-table > *, #esa-modes-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("m")).to_have_value("100");get("new").click();expect(get("seed")).to_have_value("131")

    def test_effect_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(CI);get=lambda k:self.page.locator("#esa-effect-"+k);values=lambda:[r[1] for r in self.rows("#esa-effect-table")]
            self.assertEqual(values(),["0.03 to 7.97","0.68 to 7.32","0.048","0.40"]);expect(get("status")).to_contain_text("its size is open")
            get("large").click();self.assertEqual(values()[0],"2.03 to 5.97");expect(get("status")).to_contain_text("Large enough")
            get("small").click();self.assertEqual(values()[:3],["0.61 to 1.39","0.67 to 1.33","<0.001"]);expect(get("status")).to_contain_text("still statistically significant")
            get("wide").click();self.assertEqual(values(),["−10.79 to 26.79","−7.51 to 23.51","0.383","0.40"]);expect(get("status")).to_contain_text("Inconclusive")
            get("reset").click();self.change("#esa-effect-diff","0.5");self.change("#esa-effect-n","2000");self.assertEqual(values()[1],"−0.02 to 1.02");expect(get("status")).to_contain_text("evidence against an important difference")
            self.assertEqual(self.page.locator("#esa-effect-chart [data-ci]").count(),2);self.fit("#esa-effect-lab",width)
            for k,bad in (("diff",""),("sd","0"),("n","1"),("n","10.5"),("margin","0")):
                get("reset").click();self.change("#esa-effect-"+k,bad);expect(get("status")).to_contain_text("Enter a difference");self.assertEqual(self.page.locator("#esa-effect-table > *, #esa-effect-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("50")

    def test_pages_fit(self):
        for route in [MODES,CRLB,"/ar"+CRLB,EFF,"/code-lab/"]+LESSONS+UNIT:
            with self.subTest(route=route):
                self.check(route)
                if route in (MODES,CRLB):expect(self.page.locator("main")).not_to_contain_text("Under Construction")

    def test_regression_lessons_with_open_solutions(self):
        for route in COURSE:
            with self.subTest(route=route):
                self.check(route,True);box=self.page.locator(".esa-long-math")
                if box.count():
                    self.assertEqual(box.first.evaluate("e=>getComputedStyle(e).display"),"block")
                    self.page.set_viewport_size({"width":1100,"height":820});self.assertEqual(box.first.evaluate("e=>getComputedStyle(e).display"),"inline")

    def test_arabic_unit(self):
        for en in UNIT:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)

    def test_rates_lab_in_both_languages(self):
        seen=[]
        for prefix in ("","/ar"):
            self.visit(prefix+REP+"comparing-groups-responsibly/");r=[self.rows("#esa-rates-table")];self.page.locator("#esa-rates-cross").click();r.append(self.rows("#esa-rates-table"));seen.append([[x[1:] for x in t] for t in r])
        self.assertEqual(seen[0],seen[1]);self.assertEqual(seen[0][0][3],["11.4","9.2"]);expect(self.page.locator("#esa-rates-status")).to_contain_text("المجتمع المعياري")

    def test_effect_sizes_resume(self):
        for route in LESSONS:
            with self.subTest(route=route):
                self.visit(route);title=self.page.locator("main h1").text_content();self.visit(EFF)
                expect(self.page.locator("#continue-reading-effect-sizes-btn")).to_have_attribute("href",route);expect(self.page.locator("#continue-reading-effect-sizes-label")).to_have_text("You last visited: "+title)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
