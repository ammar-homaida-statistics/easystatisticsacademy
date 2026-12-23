"""Batch #128: ordinal coding explorer (EN + AR), partial F explorer, six Foundations lessons in both languages, the
Foundations hub and regression lessons 2.7 and 2.8, at 320 and 375 px."""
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
FN="/foundations/"
LESSONS=[FN+s+"/" for s in ("what-you-can-and-cannot-do-with-each-scale","data-collection-vs-data-analysis","ethical-considerations-in-data-collection",
         "common-statistical-misconceptions","why-statistical-literacy-matters","what-comes-next-descriptive-statistics")]
SCALE=LESSONS[0]
CR="/courses/regression/module-2/"
TESTS,ANOVA=CR+"hypothesis-tests-model-comparison/",CR+"anova-sums-of-squares/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser128(unittest.TestCase):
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

    def test_coding_explorer(self):
        for route,first,second,invalid,words in ((SCALE,"Clinic A has the higher mean","Clinic B has the higher mean","Enter five increasing",("Clinic A","Good","Clinic B","Fair")),
                                                 ("/ar"+SCALE,"متوسط العيادة أ أعلى","متوسط العيادة ب أعلى","أدخل خمسة أعداد",("العيادة أ","جيدة","العيادة ب","مقبولة"))):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(route);get=lambda k:self.page.locator("#esa-scale-"+k)
                a,ma,b,mb=words
                self.assertEqual(self.rows("#esa-scale-table"),[[a,"3.55",ma],[b,"3.09",mb]]);expect(get("status")).to_contain_text(first);self.fit("main",width)
                get("stretch").focus();self.page.keyboard.press("Enter")
                self.assertEqual(self.rows("#esa-scale-table"),[[a,"6.82",ma],[b,"7.09",mb]]);expect(get("status")).to_contain_text(second);self.fit("#esa-scale-lab",width)
                self.change("#esa-scale-c2","9");expect(get("status")).to_contain_text(invalid);self.assertEqual(self.rows("#esa-scale-table"),[])
                get("reset").click();expect(get("c2")).to_have_value("2");expect(get("status")).to_contain_text(first)

    def test_partial_f_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(TESTS);self.rendered();get=lambda k:self.page.locator("#esa-pf-"+k)
            expect(get("status")).to_contain_text("F = 0.394 on 3 and 386 degrees of freedom, p = 0.75");expect(get("status")).to_contain_text("does not reject")
            self.assertEqual(self.rows("#esa-pf-table")[1],["Adjusted R²","0.8072","0.8063"]);self.fit("#esa-pf-lab",width)
            get("cars").focus();self.page.keyboard.press("Enter");expect(get("status")).to_contain_text("F = 74.7");expect(get("status")).to_contain_text("p < 0.0001");expect(get("r")).to_have_value("0")
            get("border").click();expect(get("status")).to_contain_text("F = 1.895 on 1 and 36");expect(get("status")).to_contain_text("does not reject the reduced model. Adjusted R² rises");self.fit("#esa-pf-lab",width)
            self.assertGreater(self.page.locator("#esa-pf-chart path").count(),1)
            self.change("#esa-pf-ssr","100");expect(get("status")).to_contain_text("must satisfy");self.assertEqual(self.page.locator("#esa-pf-chart > *").count(),0)
            get("auto").click();self.change("#esa-pf-q","0");expect(get("status")).to_contain_text("Enter whole numbers")

    def test_lessons_fit(self):
        for route in [u for l in LESSONS for u in (l,"/ar"+l)]+[FN,"/ar/",CR,TESTS,ANOVA]:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.rendered()
                    expect(self.page.locator("main h1")).to_be_visible();expect(self.page.locator("main")).not_to_contain_text("Under Construction")
                    self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true;})")
                    self.fit("main",width)

    def test_self_check_answers_open(self):
        for route in (LESSONS[5],"/ar"+LESSONS[5]):
            self.visit(route);d=self.page.locator("main details.example-box");self.assertEqual(d.count(),3)
            d.first.locator("summary").focus();self.page.keyboard.press("Enter");expect(d.first.locator("p")).to_be_visible()

    def test_arabic_pages(self):
        for en in LESSONS:
            with self.subTest(route=en):
                self.visit("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
