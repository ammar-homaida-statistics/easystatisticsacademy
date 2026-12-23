"""Batch #125: quartile method selector on Boxplots, bandwidth and rate standardization explorers, corrected Descriptive
lessons, and the complete Arabic Data and Variables unit with its hub, at 320 and 375 px."""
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
DV="/descriptive/data-variables/"
VIS="/descriptive/visualization/"
GROUPS="/descriptive/reporting/comparing-groups-responsibly/"
MISSING="/descriptive/tabular-summaries/handling-missing-values/"
SLUGS=("what-does-it-mean-to-describe-data","units-observations-and-variables","categorical-vs-numerical","nominal-vs-ordinal",
       "discrete-vs-continuous","data-structure-and-datasets","measurement-scales","valid-vs-invalid-operations")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser125(unittest.TestCase):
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
    def test_quartile_methods(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(VIS+"boxplots/");get=lambda k:self.page.locator("#esa-boxplot-"+k)
            expect(get("inside")).to_have_text("5 of 9 (56%)");self.fit("main",width)
            for method,q1,q3,fences in (("hinges","8","15","-2.5 / 25.5"),("linear","8","15","-2.5 / 25.5"),("weibull","7.5","16","-5.25 / 28.75"),("halves","7.5","16","-5.25 / 28.75")):
                get("method").select_option(method);expect(get("q1")).to_have_text(q1);expect(get("q3")).to_have_text(q3);expect(get("fences")).to_have_text(fences);expect(get("median")).to_have_text("12")
            get("data").fill("5, 7, 8, 10, 12, 13, 15, 17, 27")
            for method,flagged in (("halves","none"),("weibull","none"),("hinges","27"),("linear","27")):
                get("method").select_option(method);expect(get("outliers")).to_have_text(flagged)
            # numpy.percentile of 1..10: linear 3.25 and 7.75, weibull 2.75 and 8.25; hinges 3 and 8
            get("data").fill("1 2 3 4 5 6 7 8 9 10")
            for method,q1,q3 in (("linear","3.25","7.75"),("weibull","2.75","8.25"),("hinges","3","8")):
                get("method").select_option(method);expect(get("q1")).to_have_text(q1);expect(get("q3")).to_have_text(q3)
            get("data").fill("1,2");expect(get("inside")).to_have_text("—")
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("method")).to_have_value("halves");expect(get("q1")).to_have_text("7.5")

    def test_bandwidth_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(VIS+"density-curves/");status=self.page.locator("#esa-kde-status")
            self.assertEqual([r[1] for r in self.rows("#esa-kde-table")],["4.22","2","1.000","10.9%"]);expect(status).to_contain_text("in the true density: 2");self.fit("main",width)
            self.change("#esa-kde-mult","0.2");self.assertEqual(self.rows("#esa-kde-table")[1][1],"13")
            self.change("#esa-kde-mult","4");self.assertEqual([r[1] for r in self.rows("#esa-kde-table")[1:3]],["1","1.000"])
            self.page.locator("#esa-kde-reset").focus();self.page.keyboard.press("Enter");expect(self.page.locator("#esa-kde-mult")).to_have_value("1")
            self.page.locator("#esa-kde-shape").select_option("waiting");self.assertEqual(self.rows("#esa-kde-table")[4],["Area below zero","8.7%"]);self.fit("#esa-kde-lab",width)
            self.assertEqual(self.page.locator("#esa-kde-chart [data-series]").count(),2)
            self.change("#esa-kde-n","5");expect(status).to_contain_text("Enter a whole-number n");self.assertEqual(self.page.locator("#esa-kde-chart > *").count(),0);self.assertEqual(self.page.locator("#esa-kde-table tr").count(),0)
            self.page.locator("#esa-kde-reset").click();self.page.locator("#esa-kde-new").click();expect(self.page.locator("#esa-kde-seed")).to_have_value("126")

    def test_rate_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(GROUPS);status=self.page.locator("#esa-rates-status")
            self.assertEqual([r[1:] for r in self.rows("#esa-rates-table")],[["3.0","2.0"],["24.0","20.0"],["7.2","12.8"],["11.4","9.2"]])
            expect(status).to_contain_text("the crude rate is higher in Region B, and the standardized rate is higher in Region A");expect(status).to_contain_text("No choice of standard");self.fit("main",width)
            self.page.locator("#esa-rates-cross").click();expect(status).to_contain_text("changes at a share of 37.5%");self.assertEqual(self.rows("#esa-rates-table")[3][1:],["9.0","9.2"])
            self.change("#esa-rates-share","30");self.assertEqual(self.rows("#esa-rates-table")[3][1:],["8.0","7.4"]);self.fit("#esa-rates-lab",width)
            self.change("#esa-rates-a-yc","9000");expect(status).to_contain_text("Enter whole numbers");self.assertEqual(self.page.locator("#esa-rates-chart > *").count(),0)
            self.page.locator("#esa-rates-reset").focus();self.page.keyboard.press("Enter");expect(self.page.locator("#esa-rates-a-yc")).to_have_value("24");expect(status).to_contain_text("Region A")
            self.assertEqual(self.page.locator("#esa-rates-chart circle").count(),2);self.assertEqual(self.page.locator("#esa-rates-chart [data-crude]").count(),2)

    def test_corrected_pages_fit(self):
        for route in (VIS+"histograms/",MISSING):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)
        self.visit(GROUPS);expect(self.page.locator("main")).not_to_contain_text("Under Construction");expect(self.page.locator("main h1")).to_have_count(1)

    def test_arabic_pages(self):
        a="/ar"+DV
        for prev,cur in zip(SLUGS,SLUGS[1:]):
            self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
            self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        self.visit(a);expect(self.page.locator("#lessons .lesson-card")).to_have_count(8)
        self.visit(a+SLUGS[0]+"/");expect(self.page.locator('main .lesson-nav a[href="%s"]'%a)).to_have_count(1)
        for en in [DV]+[DV+s+"/" for s in SLUGS]:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+en)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl");expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    expect(self.page.locator('[role="group"][aria-label*="Language selection"] a[lang="en"]')).to_have_attribute("href",en)
                    self.assertEqual(self.page.locator('link[rel="alternate"][hreflang="ar"]').get_attribute("href"),"https://easystatisticsacademy.com/ar"+en)
                    self.assertTrue(self.page.evaluate("()=>[...document.querySelectorAll('main img')].every(i=>i.complete&&i.naturalWidth>0)"))
                    self.fit("main",width)
                    self.visit(en);self.fit("main",width);expect(self.page.locator('main a[href="/ar%s"]'%en).first).to_be_visible()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
