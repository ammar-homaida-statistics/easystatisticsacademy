"""Batch #149: cross-validation lessons with the nested cross-validation lab, penguin case study, Arabic learning paths, corrected Model Fit
lessons and pages that gained a link; at 320 and 375 px."""
import argparse
import re
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
ROOT=Path(__file__).resolve().parents[2]
CV="/machine-learning/cross-validation/";CASE="/modeling/case-study/";LAB=CV+"nested-cross-validation/";MF="/modeling/model-fit-comparison/"
BLOCK=[CV,CV+"k-fold-cross-validation/",CV+"repeated-and-grouped-cross-validation/",LAB]
PATHS=["/learning-paths/","/learning-paths/beginner/","/learning-paths/intermediate/","/learning-paths/advanced/"]
BOTH=BLOCK+[CASE]+PATHS+[MF+s+"/" for s in ("underfitting","train-vs-test","aic-bic")]+["/machine-learning/","/modeling/","/machine-learning/evaluation-metrics/mae-and-rmse/"]
OTHER=["/ar/","/ar/software/","/ar/applied-statistics/","/ar/applied-statistics/practice/","/ar/probability/sampling-distributions/f-distribution-and-anova-preview/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser149(unittest.TestCase):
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

    def change(self,sel,value):
        self.page.locator(sel).fill(value);self.page.locator(sel).press("Tab")
    def rendered(self):
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def check(self,route,open_details=False):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered()
        if open_details:self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)

    def test_pages_fit(self):
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_lab(self):
        for p,worse,bad in (("","The true error of the chosen model is 1.144","Enter a number of cases"),("/ar","أما الخطأ الحقيقي للنموذج المختار فهو","أدخل عدد حالات")):
            self.visit(p+LAB);s=self.page.locator("#esa-nest-status");expect(s).to_contain_text(worse);cells=self.page.locator("#esa-nest-table td");self.assertEqual(cells.all_text_contents(),["0.945","1.202","1.144","1.021"]);self.assertEqual(self.page.locator("#esa-nest-chart rect").count(),4)
            self.change("#esa-nest-m","1");self.assertEqual(cells.all_text_contents()[:3],["1.044","1.044","1.040"]);self.change("#esa-nest-m","200");self.assertEqual(cells.all_text_contents()[:3:2],["0.886","1.194"])
            self.page.locator("#esa-nest-reset").click();self.change("#esa-nest-effect","0.5");expect(s).to_contain_text("69%");self.assertEqual(cells.nth(2).text_content(),"1.163");self.fit("#esa-nest-lab",320)
            for sel,v in (("n","55"),("m","0"),("effect","2"),("seed","")):
                self.change("#esa-nest-"+sel,v);expect(s).to_contain_text(bad);expect(cells).to_have_count(0);self.page.locator("#esa-nest-reset").click()
            self.page.locator("#esa-nest-new").click();expect(self.page.locator("#esa-nest-seed")).to_have_value("150");expect(cells).to_have_count(4)
    def test_code_tabs_and_files(self):
        for u,n in ((BLOCK[1],1),(CASE,6)):
            for p in ("","/ar"):
                self.visit(p+u);self.assertEqual(self.page.locator(".clab-tabs.is-enhanced").count(),n);tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),2*n);tabs.nth(1).click()
                expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
        self.assertGreater(self.page.locator("main .clab > svg").first.bounding_box()["width"],200)
        for f in (BLOCK[1]+"cv.R",BLOCK[1]+"cv.py",CASE+"adelie-sex.csv",CASE+"case-study.R",CASE+"case-study.py"):self.assertEqual(self.ctx.request.get(self.origin+f).status,200)
    def test_language_switch(self):
        for u in BLOCK+[CASE]+PATHS:
            for p,other in (("","/ar"+u),("/ar",u)):
                self.visit(p+u);self.assertGreaterEqual(self.page.locator('header [role="group"] a[href="%s"]'%other).count(),1);self.assertEqual(self.page.locator('main a[href="%s"]'%other).count(),1)
    def test_formulas(self):
        for u in (BLOCK[1],LAB):
            for p in ("","/ar"):self.visit(p+u);self.rendered();self.assertEqual(self.page.locator("main mjx-container").count(),1);self.assertEqual(self.page.locator("main mjx-merror").count(),0)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
