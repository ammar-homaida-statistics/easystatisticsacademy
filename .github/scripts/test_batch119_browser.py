"""Batch #119: ridge explorer, corrected Interactions, Cook's Distance, Multicollinearity, Violations and
Homoscedasticity pages, and four Arabic Diagnostics lessons with the localized Cook's Distance lab, at 320 and 375 px."""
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
LESSONS=("heteroscedasticity","outliers","leverage","influence","cooks-distance")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser119(unittest.TestCase):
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

    def test_ridge_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(MR+"multicollinearity/")
                lab=self.page.locator("#esa-ridge-lab");r=self.rows("#esa-ridge-table")
                self.assertEqual([x[1:] for x in r[:6]],[["3.000","2.545"],["2.000","2.211"],["3.203","1.159"],["20.513","2.686"],["0.000","0.252"],["20.513","2.938"]])
                expect(lab.locator("#esa-ridge-status")).to_contain_text("smallest possible MSE here is 1.352, at k = 0.367")
                self.assertEqual(lab.locator("#esa-ridge-chart path[data-series]").count(),4);self.fit("main",width)
                k=lab.locator("#esa-ridge-k");k.focus();self.page.keyboard.press("ArrowRight");expect(lab.locator("#esa-ridge-kvalue")).to_have_text("0.11")
                lab.locator("#esa-ridge-reset").click()
                lab.locator("#esa-ridge-b2").fill("-3");lab.locator("#esa-ridge-sigma").fill("0.5");lab.locator("#esa-ridge-sigma").press("Tab")
                self.assertEqual(self.rows("#esa-ridge-table")[5][1:],["5.128","8.672"]);expect(lab.locator("#esa-ridge-status")).to_contain_text("ridge MSE is larger than")
                k.focus();self.page.keyboard.press("Home");expect(lab.locator("#esa-ridge-status")).to_contain_text("identical")
                lab.locator("#esa-ridge-rho").fill("1");lab.locator("#esa-ridge-rho").press("Tab")
                self.assertEqual(lab.locator("#esa-ridge-table tr").count(),0);expect(lab.locator("#esa-ridge-status")).to_contain_text("from −0.99 to 0.99")
                lab.locator("#esa-ridge-reset").focus();self.page.keyboard.press("Enter");self.assertEqual(self.rows("#esa-ridge-table")[5][2],"2.938")
                lab.locator("#esa-ridge-new").click();expect(lab.locator("#esa-ridge-seed")).to_have_value("120");self.fit("#esa-ridge-lab",width)

    def test_corrected_pages_fit(self):
        for route in (MR+"interactions/",MR+"multicollinearity/",AS+"violations/",AS+"homoscedasticity/",*(DG+s+"/" for s in LESSONS)):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_arabic_cook_lab(self):
        self.visit("/ar"+DG+"cooks-distance/");lab=self.page.locator("#esa-cook-lab");expect(lab.locator("#esa-cook-status")).to_contain_text("تم تحديث")
        d=lab.locator("#esa-cook-d").inner_text();self.assertEqual(lab.locator("#esa-cook-table tr").count(),8)
        lab.locator("#esa-cook-y").focus();self.page.keyboard.press("ArrowLeft");expect(lab.locator("#esa-cook-y-value")).to_have_text("24.5")
        self.assertNotEqual(lab.locator("#esa-cook-d").inner_text(),d);lab.locator("#esa-cook-reset").click();self.assertEqual(lab.locator("#esa-cook-d").inner_text(),d)
        self.visit(DG+"cooks-distance/");self.assertEqual(self.page.locator("#esa-cook-d").inner_text(),d);expect(self.page.locator("#esa-cook-status")).to_contain_text("Updated the full model")

    def test_arabic_lessons(self):
        a="/ar"+DG
        for prev,cur in zip(LESSONS,LESSONS[1:]):
            self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
            self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        for en in [DG+s+"/" for s in LESSONS[1:]]:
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
