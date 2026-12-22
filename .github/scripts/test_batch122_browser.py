"""Batch #122: range explorer on R-Squared and overdispersion explorer on GLMs (both also with Arabic labels), corrected
pages, the complete Arabic Multiple Regression unit with its hub and localized labs, and five Arabic Simple Linear
Regression lessons with the localized prediction lab, at 320 and 375 px."""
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
SL="/modeling/simple-linear-regression/"
EX="/modeling/extensions/"
MULTIPLE=("why-multiple","model-structure","adjusted-effects","confounding","coefficients","multicollinearity","dummy-variables","interactions","model-building")
SIMPLE=("what-is-regression","regression-equation","slope","intercept")
NEW=[MR]+[MR+s+"/" for s in MULTIPLE[5:]]+[SL+s+"/" for s in (*SIMPLE,"prediction")]
CORRECTED=[SL+"r-squared/",SL+"correlation-vs-regression/",EX+"glm/",EX+"link-functions/","/modeling/assumptions/","/modeling/assumptions/robustness/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser122(unittest.TestCase):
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
    def arabic_labels(self,route,lab):
        """Serve the English page with data-locale="ar" on the lab, to exercise labels no Arabic page uses yet."""
        def handler(r):
            x=r.fetch();r.fulfill(response=x,body=x.text().replace('id="%s"'%lab,'id="%s" data-locale="ar"'%lab,1))
        self.page.route("**"+route,handler);self.visit(route);self.page.unroute("**"+route)

    def test_range_explorer(self):
        route=SL+"r-squared/"
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(route);r=lambda i:self.rows("#esa-rng-table")[i][1:]
                self.assertEqual([r(0),r(1)],[["3.18","0.87"],["71.6%","15.8%"]]);self.assertEqual(r(3)[0],r(3)[1]);self.assertEqual(r(6)[0],r(6)[1])
                self.assertEqual(self.page.locator("#esa-rng-chart circle").count(),60);expect(self.page.locator("#esa-rng-status")).to_contain_text("true R² is 15.8%, against 71.6%")
                self.fit("main",width);slider=self.page.locator("#esa-rng-width");slider.focus();self.page.keyboard.press("End")
                self.assertEqual(r(1)[0],r(1)[1]);expect(self.page.locator("#esa-rng-wvalue")).to_have_text("1.00 to 12.00")
                self.change("#esa-rng-n","9");self.assertEqual(self.page.locator("#esa-rng-table tr").count(),0);expect(self.page.locator("#esa-rng-status")).to_contain_text("n from 10 to 200")
                self.page.locator("#esa-rng-reset").focus();self.page.keyboard.press("Enter");self.assertEqual(r(1)[1],"15.8%")
                self.page.locator("#esa-rng-new").click();expect(self.page.locator("#esa-rng-seed")).to_have_value("123");self.fit("#esa-rng-lab",width)
        self.arabic_labels(route,"esa-rng-lab");self.assertIn("R² الحقيقي",self.rows("#esa-rng-table")[1][0]);expect(self.page.locator("#esa-rng-status")).to_contain_text("على المدى الكامل")

    def test_overdispersion_explorer(self):
        route=EX+"glm/"
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(route);r=lambda i:self.rows("#esa-over-table")[i][1:];status=self.page.locator("#esa-over-status")
                self.assertEqual(r(0)[0],"84.4%");self.assertTrue(94<float(r(0)[1][:-1])<97);self.assertEqual(r(3)[0],r(3)[1])
                expect(status).to_contain_text("large-sample formula: 83.4%");missed=self.page.locator('#esa-over-chart line[data-miss="1"]').count()
                self.assertEqual(self.page.locator("#esa-over-chart line[data-miss]").count(),40);expect(status).to_contain_text("%d miss."%missed);self.fit("main",width)
                self.change("#esa-over-phi","1");self.assertTrue(94<float(r(0)[0][:-1])<96.5)
                self.change("#esa-over-phi","6");self.assertEqual(self.page.locator("#esa-over-table tr").count(),0);expect(status).to_contain_text("ratio from 1 to 5")
                self.page.locator("#esa-over-reset").focus();self.page.keyboard.press("Enter");self.assertEqual(r(0)[0],"84.4%")
                self.page.locator("#esa-over-new").click();expect(self.page.locator("#esa-over-seed")).to_have_value("123");self.fit("#esa-over-lab",width)
        self.arabic_labels(route,"esa-over-lab");self.assertIn("متوسط الخطأ المعياري",self.rows("#esa-over-table")[2][0]);expect(self.page.locator("#esa-over-status")).to_contain_text("فترات بواسون")

    def test_corrected_pages_fit(self):
        for route in [*CORRECTED,*NEW,"/ar/modeling/assumptions/robustness/"]:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_localized_labs(self):
        for route,lab,table,words in ((MR+"multicollinearity/","esa-ridge-lab","#esa-ridge-table","تم التحديث"),(MR+"model-building/","esa-sel-lab","#esa-sel-table","تم التحديث"),(SL+"prediction/","esa-pi-lab","#esa-pi-table","تم التحديث")):
            with self.subTest(lab=lab):
                num=lambda:[[c.replace(" إلى "," to ") for c in r[1:]] for r in self.rows(table)]
                self.visit(route);en=num();self.assertTrue(en);self.visit("/ar"+route);self.assertEqual(num(),en)
                expect(self.page.locator("#%s [role=status]"%lab)).to_contain_text(words);self.fit("#"+lab,320)
        self.visit("/ar"+MR+"multicollinearity/");rho=self.page.locator("#esa-vif-rho");rho.evaluate("e=>{e.value='0.95';e.dispatchEvent(new Event('input'))}")
        expect(self.page.locator("#esa-vif-value")).to_have_text("10.2564");rho.focus();self.page.keyboard.press("End");expect(self.page.locator("#esa-vif-value")).to_contain_text("غير معرَّف");self.fit("#esa-vif-lab",320)

    def test_arabic_pages(self):
        for base,chain in ((MR,MULTIPLE),(SL,SIMPLE)):
            a="/ar"+base
            for prev,cur in zip(chain,chain[1:]):
                self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
                self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        self.visit("/ar"+MR);expect(self.page.locator("#lessons .lesson-card")).to_have_count(9)
        for route in (SL+"prediction/","/modeling/assumptions/",MR+"why-multiple/"):
            self.visit("/ar"+route);expect(self.page.locator('main .lesson-nav a[href="/ar%s"]'%MR)).to_have_count(1)
        for en in NEW:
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
