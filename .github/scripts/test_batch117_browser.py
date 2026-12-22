"""Batch #117: robust standard error explorer, restored figures and tables, diagnostics additions and
four new Arabic Shape lessons with their chain, at 320 and 375 px."""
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
SH="/descriptive/shape/"
DG="/modeling/diagnostics/"
MD="/inference/assumptions-robustness/model-assumptions-vs-design-assumptions/"
LESSONS=("empirical-rule","z-scores","standardization-when-and-when-not","shape-in-reporting")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser117(unittest.TestCase):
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

    def test_robust_se_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(DG+"heteroscedasticity/")
                lab=self.page.locator("#esa-rse-lab")
                self.assertEqual([[r[0],r[3]] for r in self.rows("#esa-rse-sim")],[["Classical","87.1%"],["HC0","92.8%"],["HC3","94.3%"]])
                self.assertEqual(len(self.rows("#esa-rse-one")),3);self.assertEqual(lab.locator("#esa-rse-chart circle").count(),50)
                self.fit("main",width)
                lab.locator("#esa-rse-pattern").select_option("funnel");lab.locator("#esa-rse-design").select_option("skewed")
                lab.locator("#esa-rse-n").fill("20");lab.locator("#esa-rse-run").click()
                self.assertEqual([r[3] for r in self.rows("#esa-rse-sim")],["68.0%","75.6%","88.8%"])
                lab.locator("#esa-rse-n").fill("5");lab.locator("#esa-rse-run").click()
                self.assertEqual(lab.locator("#esa-rse-sim tr").count(),0)
                expect(lab.locator("#esa-rse-status")).to_contain_text("from 10 to 300")
                lab.locator("#esa-rse-reset").focus();self.page.keyboard.press("Enter")
                self.assertEqual(self.rows("#esa-rse-sim")[0][3],"87.1%")
                lab.locator("#esa-rse-new").click();expect(lab.locator("#esa-rse-seed")).to_have_value("118")
                self.fit("#esa-rse-lab",width)

    def test_restored_examples_and_diagnostics_pages(self):
        for route,sel,count in ((DG+"heteroscedasticity/",'figure svg#esa-funnel-figure circle',60),(DG+"nonlinearity/",'figure svg#esa-curve-figure circle',60),
                          ("/modeling/extensions/probability-vs-logit/",'figure svg#esa-logistic-figure circle',4),(MD,'main .table-wrap tbody tr',6),
                          ("/ar"+MD,'main .table-wrap[role="region"] tbody tr',6),(DG+"outliers/",'main .table-wrap[role="region"]',2),(DG+"influence/",'main .table-wrap[role="region"]',2),
                          (DG+"leverage/",'main .example-box',1),(DG+"residuals/",'main a[href="/modeling/diagnostics/leverage/"]',1)):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    self.assertGreaterEqual(self.page.locator(sel).count(),count)
                    self.assertGreater(self.page.locator(sel).first.bounding_box()["width"],0)
                    self.fit("main",width)

    def test_arabic_shape_lessons_chain_and_fit(self):
        a="/ar"+SH;chain=("normal-distribution-concept",)+LESSONS
        for prev,cur in zip(chain,chain[1:]):
            with self.subTest(link=cur):
                self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
                self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        for slug in LESSONS:
            for width in (320,375):
                with self.subTest(route=a+slug,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(a+slug+"/")
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl");expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",SH+slug+"/")
                    self.fit("main",width)
                    self.visit(SH+slug+"/");expect(self.page.locator('main a[href="%s%s/"]'%(a,slug)).first).to_be_visible();self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
