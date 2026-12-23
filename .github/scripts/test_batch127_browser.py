"""Batch #127: shrinkage explorer, corrected and finished Mathematical Statistics lessons, the two changed Sampling
Distributions lessons and the Arabic Sampling Distributions unit, at 320 and 375 px."""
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
MS="/mathematical-statistics/";AE=MS+"alternative-estimation-methods/";SHRINK=AE+"shrinkage-intuition-preview/";SD="/probability/sampling-distributions/"
LESSONS=[MS+u for u in ("likelihood-and-log-likelihood/score-function/","likelihood-and-log-likelihood/observed-vs-expected-information/",
         "fisher-information-and-efficiency/fisher-information-definition/","fisher-information-and-efficiency/information-additivity-and-iid/",
         "fisher-information-and-efficiency/efficiency-and-achieving-the-bound/","asymptotic-theory/delta-method/")]
LESSONS+=[AE+u+"/" for u in ("method-of-moments","estimating-equations-preview","bayesian-point-estimation-preview","robustness-preview")]
UNIT=[SD]+[SD+u+"/" for u in ("what-is-a-sampling-distribution","standard-error-and-estimators","z-statistic-and-ci","t-distribution-and-t-test","chi-square-and-variance","f-distribution-and-anova-preview")]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser127(unittest.TestCase):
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
        self.page.evaluate("()=>window.MathJax&&window.MathJax.startup&&window.MathJax.startup.promise")

    def test_shrinkage_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(SHRINK);self.rendered();get=lambda k:self.page.locator("#esa-shrink-"+k)
            exact=lambda:[[c.split(" (")[0] for c in r[1:]] for r in self.rows("#esa-shrink-table")]
            self.assertEqual(exact(),[["0.000","0.400"],["−0.200","0.296"]]);expect(get("status")).to_contain_text("Shrinkage is better here");expect(get("status")).to_contain_text("best weight is 0.714, with MSE 0.286");self.fit("main",width)
            self.assertEqual(self.page.locator("#esa-shrink-chart path").count(),3);self.assertEqual(self.page.locator("#esa-shrink-chart circle").count(),1)
            self.change("#esa-shrink-theta","3");self.assertEqual(exact()[1],["−0.600","0.616"]);expect(get("status")).to_contain_text("Shrinkage is worse here")
            get("reset").click();self.change("#esa-shrink-n","100");self.assertEqual([r[1] for r in exact()],["0.040","0.066"])
            get("reset").click();self.change("#esa-shrink-theta","0");self.assertEqual(exact()[1],["0.000","0.256"]);self.fit("#esa-shrink-lab",width)
            get("reset").click();get("w").focus();self.page.keyboard.press("End");expect(get("weight")).to_have_text("1.00");expect(get("status")).to_contain_text("are equal")
            self.page.keyboard.press("ArrowLeft");expect(get("weight")).to_have_text("0.99")
            for k,bad in (("n","0"),("sigma","0"),("theta","")):
                get("reset").click();self.change("#esa-shrink-"+k,bad);expect(get("status")).to_contain_text("Enter a mean and a target");self.assertEqual(self.page.locator("#esa-shrink-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("10");expect(get("w")).to_have_value("0.8")
            get("new").click();expect(get("seed")).to_have_value("128")

    def test_lessons_fit(self):
        for route in LESSONS+UNIT:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.rendered()
                    expect(self.page.locator("main h1")).to_be_visible();expect(self.page.locator("main")).not_to_contain_text("Under Construction")
                    self.fit("main",width)

    def test_arabic_pages(self):
        for en in UNIT:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+en);self.rendered()
                    root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                    for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                    expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)
                    self.fit("main",width)

    def test_arabic_t_explorer(self):
        self.page.set_viewport_size({"width":320,"height":820});self.visit("/ar"+SD+"t-distribution-and-t-test/")
        expect(self.page.locator("#esa-t-normal-tcrit")).to_have_text("2.2622");expect(self.page.locator("#esa-t-normal-note")).to_contain_text("يفترض التوضيح")
        self.page.locator("#esa-t-normal-n").focus();self.page.keyboard.press("Home");expect(self.page.locator("#esa-t-normal-df")).to_have_text("1")
        expect(self.page.locator("#esa-t-normal-tcrit")).to_have_text("12.7062");expect(self.page.locator("#esa-t-normal-note")).to_contain_text("خارج مدى الرسم")
        self.page.locator("#esa-t-normal-reset").click();expect(self.page.locator("#esa-t-normal-df")).to_have_text("9")

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
