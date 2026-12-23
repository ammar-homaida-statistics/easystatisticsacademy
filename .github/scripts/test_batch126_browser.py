"""Batch #126: variance divisor and error explorers, corrected Mathematical Statistics lessons, finished Foundations
lessons and the Arabic Tabular Summaries unit, at 320 and 375 px."""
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
MS="/mathematical-statistics/"
LESSONS=[MS+u for u in ("asymptotic-theory/slutsky-theorem-and-continuous-mapping/","asymptotic-theory/asymptotic-normality-of-mle/",
         "asymptotic-theory/consistency-of-mle-idea/","fisher-information-and-efficiency/information-and-mle-connection-preview/",
         "likelihood-and-log-likelihood/regularity-conditions-preview/","maximum-likelihood-estimation/existence-and-uniqueness/",
         "maximum-likelihood-estimation/invariance-property-of-mle/","estimator-properties/bias-variance-and-mse/",
         "estimator-properties/consistency-basic-idea/","estimator-properties/efficiency-and-comparing-estimators/","estimator-properties/sufficiency-preview/")]
DIVISOR=MS+"estimator-properties/unbiasedness-and-bias-correction/"
TS="/descriptive/tabular-summaries/"
SLUGS=("why-tables-come-first","frequency-tables","relative-frequency-and-percent","cumulative-frequency","grouped-frequency-tables",
       "contingency-tables","choosing-the-right-percentage","handling-missing-values","standard-table-layout-and-reporting","common-table-mistakes")
FOUND=["/foundations/parameters/","/foundations/statistics/","/foundations/random-error-vs-systematic-error/"]
ERROR=FOUND[2]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser126(unittest.TestCase):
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

    def test_divisor_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(DIVISOR);self.rendered();get=lambda k:self.page.locator("#esa-divisor-"+k)
            exact=lambda c:[r[c].split(" (")[0] for r in self.rows("#esa-divisor-table")]
            self.assertEqual(exact(0),["n − 1 = 9","n = 10","n + 1 = 11"]);self.assertEqual(exact(1),["0.000","−0.100","−0.182"]);self.assertEqual(exact(2),["0.222","0.190","0.182"])
            expect(get("status")).to_contain_text("n + 1 = 11 gives the smallest MSE. The best divisor of all is 11.0");self.fit("main",width)
            for dist,best,smallest in (("exponential","16.4","n + 1 = 11"),("uniform","9.9","n = 10"),("laplace","13.7","n + 1 = 11")):
                get("dist").select_option(dist);expect(get("status")).to_contain_text(smallest+" gives");expect(get("status")).to_contain_text("is "+best+".")
            self.assertEqual(self.page.locator("#esa-divisor-chart circle").count(),3);self.change("#esa-divisor-n","100");self.fit("#esa-divisor-lab",width)
            for bad in ("1","101",""):
                self.change("#esa-divisor-n",bad);expect(get("status")).to_contain_text("Enter a whole-number");self.assertEqual(self.page.locator("#esa-divisor-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("10");expect(get("dist")).to_have_value("normal")
            get("new").click();expect(get("seed")).to_have_value("127")

    def test_error_explorer(self):
        for route,equal,systematic,invalid in ((ERROR,"are equal","most of the error is systematic","Enter a bias"),("/ar"+ERROR,"متساويان","معظم الخطأ منهجي","أدخل تحيزًا")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(route);get=lambda k:self.page.locator("#esa-error-"+k)
                self.assertEqual([r[1] for r in self.rows("#esa-error-table")],["1.00","1.00","1.41"]);expect(get("status")).to_contain_text(equal);self.fit("main",width)
                self.assertEqual(self.page.locator("#esa-error-chart circle").count(),40)
                for _ in range(3):get("more").click()
                expect(get("n")).to_have_value("256");self.assertEqual([r[1] for r in self.rows("#esa-error-table")],["1.00","0.13","1.01"]);expect(get("status")).to_contain_text(systematic)
                self.change("#esa-error-bias","-5");self.assertEqual(self.rows("#esa-error-table")[0][1],"−5.00");self.fit("#esa-error-lab",width)
                self.change("#esa-error-bias","9");expect(get("status")).to_contain_text(invalid);self.assertEqual(self.page.locator("#esa-error-chart > *").count(),0)
                get("reset").focus();self.page.keyboard.press("Enter");expect(get("bias")).to_have_value("1");expect(get("n")).to_have_value("4")

    def test_lessons_fit(self):
        for route in LESSONS+FOUND[:2]+[TS+s+"/" for s in SLUGS]+[TS]:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.rendered()
                    expect(self.page.locator("main h1")).to_be_visible();expect(self.page.locator("main")).not_to_contain_text("Under Construction")
                    self.fit("main",width)

    def test_arabic_pages(self):
        for en in [TS]+[TS+s+"/" for s in SLUGS]+FOUND:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+en)
                    root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                    for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                    expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)
                    self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
