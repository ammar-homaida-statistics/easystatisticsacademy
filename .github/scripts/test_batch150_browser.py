"""Batch #150: regression lesson 4.2 with the fold-choice lab, Arabic Code Lab pages, corrected Modeling lessons, glossary terms, Arabic header
and footer; at 320 and 375 px."""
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
MR="/modeling/multiple-regression/";DG="/modeling/diagnostics/";CL="/code-lab/beginner/vectors-and-arrays/";LAB="/courses/regression/module-4/cross-validation/"
EXS=[CL+s+"/" for s in ("recycling-and-broadcasting","missing-values","comparing-decimals")]
BOTH=["/code-lab/"]+EXS+[MR+"why-multiple/",MR+"adjusted-effects/",DG+"residuals/",DG+"residual-plots/",DG+"heteroscedasticity/","/modeling/extensions/bridge-to-machine-learning/","/glossary/"]
OTHER=["/","/courses/regression/","/courses/regression/module-4/","/courses/regression/module-4/selection-criteria/","/ar/","/ar/software/","/ar/learning-paths/"]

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
        self.check(LAB,True)
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_lab(self):
        self.visit(LAB);s=self.page.locator("#esa-fold-status");rows=self.page.locator("#esa-fold-table tr");expect(rows).to_have_count(8);cells=self.page.locator("#esa-fold-table td")
        self.assertEqual(rows.nth(2).locator("td").all_text_contents(),["66.0%","50.0%","74.0%"]);expect(rows.nth(2).locator("th")).to_have_text("2 (true)");expect(s).to_contain_text("in 50.0% with 2 folds and one split")
        self.change("#esa-fold-k","10");self.assertEqual(rows.nth(2).locator("td").all_text_contents(),["66.0%","63.5%","67.7%"]);self.fit("#esa-fold-lab",320)
        for sel,v in (("n","20"),("b","2"),("k","1"),("seed","")):
            self.change("#esa-fold-"+sel,v);expect(s).to_contain_text("Enter a whole number of cases");expect(cells).to_have_count(0);self.page.locator("#esa-fold-reset").click()
        self.page.locator("#esa-fold-new").click();expect(self.page.locator("#esa-fold-seed")).to_have_value("151");expect(rows).to_have_count(8)
    def test_formulas_and_files(self):
        self.visit(LAB);self.rendered();self.assertGreater(self.page.locator("main mjx-container").count(),60);self.assertEqual(self.page.locator("main mjx-merror").count(),0)
        for f in ("/courses/regression/code/lesson-4-2.R","/courses/regression/code/lesson-4-2.py","/images/courses/regression/lesson-4-2-fig1.png"):self.assertEqual(self.ctx.request.get(self.origin+f).status,200)
    def test_arabic_code_lab(self):
        for u in EXS:
            self.visit("/ar"+u);self.assertEqual(self.page.locator(".clab-tabs.is-enhanced").count(),3);tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),6);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
            self.assertEqual(self.page.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
        for u in ["/code-lab/"]+EXS:
            for p,other in (("","/ar"+u),("/ar",u)):self.visit(p+u);self.assertGreaterEqual(self.page.locator('header [role="group"] a[href="%s"]'%other).count(),1);self.assertEqual(self.page.locator('main a[href="%s"]'%other).count(),1)
    def test_header_and_footer_follow_the_language(self):
        for u,p,foot,top in (("/ar/glossary/","/ar","محتوى تعليمي","العودة إلى أعلى الصفحة"),("/glossary/","","Educational content","Back to top")):
            self.visit(u);expect(self.page.locator(".footer-center")).to_contain_text(foot);expect(self.page.locator("#back-to-top")).to_have_attribute("aria-label",top);self.assertEqual(self.page.locator(".footer-social a").count(),3)
            for s in ("","beginner/","intermediate/","advanced/"):self.assertEqual(self.page.locator('#site-primary-nav a[href="%s/learning-paths/%s"]'%(p,s)).count(),1)
        for s in ("","beginner/"):self.visit("/ar/learning-paths/"+s);expect(self.page.locator('#site-primary-nav a[aria-current="page"]')).to_have_attribute("href","/ar/learning-paths/"+s)
    def test_glossary_finds_the_new_terms(self):
        for p,q,i in (("","collider","collider"),("/ar","التحقق المتقاطع","cross-validation")):self.visit(p+"/glossary/");self.page.locator("#esa-gloss-q").fill(q);expect(self.page.locator("#"+i)).to_be_visible();expect(self.page.locator("#median")).to_be_hidden()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
