"""Batch #120: adjustment and prediction interval explorers (also with Arabic labels), corrected Confounding, Prediction,
Logistic Coefficients and Linearity pages, Arabic Assumptions lessons with the localized Q-Q lab, Arabic Diagnostic
Workflow and Arabic Diagnostics hub, at 320 and 375 px."""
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
MR="/modeling/multiple-regression/"
DG="/modeling/diagnostics/"
AS="/modeling/assumptions/"
PR="/modeling/simple-linear-regression/prediction/"
LESSONS=("linearity","independence","homoscedasticity","normality")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser120(unittest.TestCase):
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

    def test_adjustment_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(MR+"confounding/")
                lab=self.page.locator("#esa-adj-lab");col=lambda i:[r[1:] for r in self.rows("#esa-adj-table")][i]
                self.assertEqual([col(i) for i in range(3)],[["0.500","0.500"],["1.000","0.500"],["0.500","0.000"]])
                expect(lab.locator("#esa-adj-path")).to_have_text("Z → X, Z → Y, X → Y");self.assertEqual(lab.locator("#esa-adj-chart path[data-series]").count(),2);self.fit("main",width)
                lab.locator("#esa-adj-role").select_option("mediator");self.assertEqual(col(1),["1.500","0.500"]);expect(lab.locator("#esa-adj-status")).to_contain_text("Leaving Z out gives the total effect")
                lab.locator("#esa-adj-role").select_option("collider");self.assertEqual(col(1),["0.500","−0.250"]);self.fit("#esa-adj-lab",width)
                lab.locator("#esa-adj-b").fill("0");lab.locator("#esa-adj-b").press("Tab");expect(lab.locator("#esa-adj-status")).to_contain_text("Both models")
                lab.locator("#esa-adj-n").fill("5");lab.locator("#esa-adj-n").press("Tab");self.assertEqual(lab.locator("#esa-adj-table tr").count(),0);expect(lab.locator("#esa-adj-status")).to_contain_text("from 20 to 500")
                lab.locator("#esa-adj-reset").focus();self.page.keyboard.press("Enter");self.assertEqual(col(1),["1.000","0.500"])
                lab.locator("#esa-adj-new").click();expect(lab.locator("#esa-adj-seed")).to_have_value("121")

    def test_prediction_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(PR);lab=self.page.locator("#esa-pi-lab")
                v=lambda i:self.rows("#esa-pi-table")[i][1]
                self.assertEqual([v(0),v(1),v(2)],["90.84","87.49 to 94.18","82.04 to 99.63"]);self.assertEqual(lab.locator("#esa-pi-chart path[data-series]").count(),3);self.fit("main",width)
                x=lab.locator("#esa-pi-x0");x.focus();self.page.keyboard.press("ArrowRight");expect(lab.locator("#esa-pi-xvalue")).to_have_text("10.5")
                self.page.keyboard.press("End");expect(lab.locator("#esa-pi-status")).to_contain_text("outside the data")
                lab.locator("#esa-pi-reset").click();lab.locator("#esa-pi-shape").select_option("skewed");lab.locator("#esa-pi-n").fill("200");lab.locator("#esa-pi-n").press("Tab");self.assertEqual(v(6),"0.0%");self.fit("#esa-pi-lab",width)
                lab.locator("#esa-pi-sigma").fill("0");lab.locator("#esa-pi-sigma").press("Tab");self.assertEqual(lab.locator("#esa-pi-table tr").count(),0);expect(lab.locator("#esa-pi-status")).to_contain_text("from 5 to 200")
                lab.locator("#esa-pi-reset").focus();self.page.keyboard.press("Enter");self.assertEqual(v(0),"90.84")

    def test_corrected_pages_fit(self):
        for route in ("/modeling/extensions/interpreting-logistic-coefficients/",*(AS+s+"/" for s in LESSONS),DG,DG+"diagnostic-workflow/"):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_arabic_qq_lab(self):
        self.visit(AS+"normality/");en=[r[1] for r in self.rows("#esa-qq-stats")][1:]
        self.visit("/ar"+AS+"normality/");lab=self.page.locator("#esa-qq-lab");expect(lab.locator("#esa-qq-status")).to_contain_text("تم التحديث")
        self.assertEqual([r[1] for r in self.rows("#esa-qq-stats")][1:],en);self.assertIn("النقاط خارج النطاق",self.rows("#esa-qq-stats")[0][0])
        first=lab.locator("#esa-qq-stats td").first;expect(first).to_have_text("0 من 30");expect(first).to_have_attribute("dir","rtl")  # keeps "0 of 30" in reading order
        lab.locator("#esa-qq-shape").select_option("skewed");lab.locator("#esa-qq-run").click();expect(lab.locator("#esa-qq-status")).to_contain_text("ملتوية نحو اليمين")

    def test_arabic_pages(self):
        a="/ar"+AS
        for prev,cur in zip(LESSONS,LESSONS[1:]):
            self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
            self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        self.visit("/ar"+DG);expect(self.page.locator("#lessons .lesson-card")).to_have_count(9)
        for en in [AS+s+"/" for s in LESSONS]+[DG,DG+"diagnostic-workflow/"]:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+en)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl");expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    expect(self.page.locator('[role="group"][aria-label*="Language selection"] a[lang="en"]')).to_have_attribute("href",en)
                    self.assertEqual(self.page.locator('link[rel="alternate"][hreflang="ar"]').get_attribute("href"),"https://easystatisticsacademy.com/ar"+en)
                    self.fit("main",width)
                    self.visit(en);expect(self.page.locator('main a[href="/ar%s"]'%en).first).to_be_visible()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
