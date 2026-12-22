"""Batch #121: short tables on every unit hub, post-selection explorer (also with Arabic labels), corrected Multiple
Regression lessons, Arabic Multiple Regression lessons with the localized adjustment lab, and the complete Arabic
Assumptions unit with its hub, at 320 and 375 px."""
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
AS="/modeling/assumptions/"
MULTIPLE=("why-multiple","model-structure","adjusted-effects","confounding","coefficients")
ASSUMPTIONS=("why-assumptions","linearity","independence","homoscedasticity","normality","outliers","violations","robustness")
HUBS=["/applied-statistics/%s/"%s for s in ("assumptions","common-mistakes","effect-sizes","method-selection","practice","reporting","study-design")]
HUBS+=["/inference/%s/"%s for s in ("assumptions-robustness","classical-tests","confidence-intervals","foundations","hypothesis-testing","interpretation-reporting","power-sample-size")]
HUBS+=["/modeling/%s/"%s for s in ("assumptions","diagnostics","extensions","foundations","model-fit-comparison","multiple-regression","simple-linear-regression")]
HUBS+=["/probability/%s/"%s for s in ("basics","conditional","distributions","expectation-variance","lln-clt","random-variables","sampling-distributions")]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser121(unittest.TestCase):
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

    def test_unit_hubs_fit(self):
        for route in HUBS:
            self.visit(route)
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width);self.assertGreater(self.page.locator(".callout-copy table").count(),0)

    def test_post_selection_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(MR+"model-building/");lab=self.page.locator("#esa-sel-lab");r=lambda i:self.rows("#esa-sel-table")[i][1:]
                self.assertEqual([r(0),r(1),r(3)],[["95.0%","60.1%","94.8%"],["5.0%","39.9%","5.1%"],["100.0%","10.5%","10.2%"]])
                self.assertEqual(lab.locator("#esa-sel-chart line[data-miss]").count(),40);missed=lab.locator('#esa-sel-chart line[data-miss="1"]').count();expect(lab.locator("#esa-sel-status")).to_contain_text("%d miss it"%missed);self.fit("main",width)
                lab.locator("#esa-sel-k").fill("1");lab.locator("#esa-sel-k").press("Tab");self.assertEqual(r(0)[0],r(0)[1])
                lab.locator("#esa-sel-n").fill("51");lab.locator("#esa-sel-n").press("Tab");self.assertEqual(lab.locator("#esa-sel-table tr").count(),0);expect(lab.locator("#esa-sel-status")).to_contain_text("even n from 20 to 100")
                lab.locator("#esa-sel-reset").focus();self.page.keyboard.press("Enter");self.assertEqual(r(0)[1],"60.1%")
                lab.locator("#esa-sel-new").click();expect(lab.locator("#esa-sel-seed")).to_have_value("122");self.fit("#esa-sel-lab",width)

    def test_corrected_pages_fit(self):
        for route in [MR+s+"/" for s in (*MULTIPLE,"dummy-variables","model-building")]+[AS+s+"/" for s in ASSUMPTIONS]:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_arabic_adjustment_lab(self):
        self.visit(MR+"confounding/");en=[r[1:] for r in self.rows("#esa-adj-table")]
        self.visit("/ar"+MR+"confounding/");lab=self.page.locator("#esa-adj-lab");self.assertEqual([r[1:] for r in self.rows("#esa-adj-table")],en);self.assertIn("الأثر الكلي",self.rows("#esa-adj-table")[0][0])
        expect(lab.locator("#esa-adj-status")).to_contain_text("إدخال Z يعطي الأثر الكلي");lab.locator("#esa-adj-role").select_option("collider");expect(lab.locator("#esa-adj-status")).to_contain_text("إغفال Z يعطي الأثر الكلي")
        self.assertEqual(self.rows("#esa-adj-table")[1][1:],["0.500","−0.250"]);self.fit("#esa-adj-lab",320)

    def test_arabic_pages(self):
        for base,chain in ((MR,MULTIPLE),(AS,ASSUMPTIONS)):
            a="/ar"+base
            for prev,cur in zip(chain,chain[1:]):
                self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
                self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        self.visit("/ar"+AS);expect(self.page.locator("#lessons .lesson-card")).to_have_count(8)
        for en in [MR+s+"/" for s in MULTIPLE]+[AS]+[AS+s+"/" for s in ("why-assumptions","outliers","violations","robustness")]:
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
