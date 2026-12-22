"""Batch #118: normal Q-Q plot explorer, corrected assumption and diagnostics pages, four Arabic Diagnostics
lessons with localized labs, and the Arabic Shape hub, at 320 and 375 px."""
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
AS="/modeling/assumptions/"
LESSONS=("residuals","residual-plots","nonlinearity","heteroscedasticity")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser118(unittest.TestCase):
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

    def test_qq_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(AS+"normality/")
                lab=self.page.locator("#esa-qq-lab")
                self.assertEqual([r[1] for r in self.rows("#esa-qq-stats")],["0 of 30","−2.90","1.79","0.9808","0.274"])
                self.assertEqual(lab.locator("#esa-qq-chart circle").count(),30);self.assertEqual(lab.locator("#esa-qq-chart polygon").count(),1)
                self.fit("main",width)
                lab.locator("#esa-qq-shape").select_option("skewed")
                self.assertEqual([r[1] for r in self.rows("#esa-qq-stats")],["10 of 30","−1.60","4.20","0.8884","0.001"])
                self.assertEqual((lab.locator("#esa-qq-chart circle").count(),lab.locator("#esa-qq-chart path.esa-qq-out").count()),(20,10))
                lab.locator("#esa-qq-n").fill("9");lab.locator("#esa-qq-run").click()
                self.assertEqual(lab.locator("#esa-qq-stats tr").count(),0);expect(lab.locator("#esa-qq-status")).to_contain_text("from 10 to 300")
                lab.locator("#esa-qq-reset").focus();self.page.keyboard.press("Enter")
                self.assertEqual(self.rows("#esa-qq-stats")[0][1],"0 of 30")
                lab.locator("#esa-qq-new").click();expect(lab.locator("#esa-qq-seed")).to_have_value("119")
                self.fit("#esa-qq-lab",width)

    def test_corrected_pages_fit(self):
        for route in (AS+"normality/",AS+"independence/",DG+"diagnostic-workflow/",DG+"residual-plots/",SH):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_arabic_labs(self):
        self.visit("/ar"+DG+"residual-plots/");lab=self.page.locator("#esa-rp-lab")
        s=self.rows("#esa-rp-stats");self.assertEqual((s[0],s[5]),(["الحد الثابت b₀","2.006"],["القيمة الاحتمالية لبروش–باغان","0.656"]))
        lab.locator("#esa-rp-scenario").select_option("funnel");self.assertEqual(self.rows("#esa-rp-stats")[4][1],"15.032")
        expect(lab.locator("#esa-rp-status")).to_contain_text("تم التحديث");self.fit("main",320)
        self.visit("/ar"+DG+"heteroscedasticity/");lab=self.page.locator("#esa-rse-lab")
        self.assertEqual([[r[0],r[3]] for r in self.rows("#esa-rse-sim")],[["الكلاسيكي","87.1%"],["HC0","92.8%"],["HC3","94.3%"]])
        lab.locator("#esa-rse-n").fill("5");lab.locator("#esa-rse-run").click();expect(lab.locator("#esa-rse-status")).to_contain_text("بين 10 و300")
        self.fit("main",320)

    def test_arabic_lessons_and_hub(self):
        a="/ar"+DG
        for prev,cur in zip(LESSONS,LESSONS[1:]):
            self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
            self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        for en in [DG+s+"/" for s in LESSONS]+[SH]:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+en)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl");expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    expect(self.page.locator('[role="group"][aria-label*="Language selection"] a[lang="en"]')).to_have_attribute("href",en)
                    self.fit("main",width)
                    self.visit(en);expect(self.page.locator('main a[href="/ar%s"]'%en).first).to_be_visible();self.fit("main",width)
        self.visit("/ar"+SH);self.assertEqual(self.page.locator("main .lesson-card h3 a").count(),9)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
