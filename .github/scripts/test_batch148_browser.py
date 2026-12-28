"""Batch #148: software guide 4, Arabic section pages, self-check questions for three Probability units, corrected regression lessons, formulas
rendered with the MathJax copy of the site, and pages that gained a link; at 320 and 375 px."""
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
G4="/software/simple-linear-regression/";PB="/probability/";M2="/courses/regression/module-2/"
QUIZ={PB+"basics/":("esa-basics-check","cabbca"),PB+"random-variables/":("esa-rv-check","bacbac"),PB+"expectation-variance/":("esa-ev-check","bcacab")}
BOTH=[G4,"/software/","/machine-learning/","/mathematical-statistics/"]+list(QUIZ)
OPEN=[M2+s+"/" for s in ("from-one-to-many-predictors","matrix-formulation","least-squares-matrix-form","ols-estimator-properties","inference-coefficients","polynomial-terms-model-specification")]
OTHER=["/ar/","/about/","/code-lab/","/learning-paths/","/learning-paths/beginner/","/learning-paths/intermediate/","/learning-paths/advanced/","/software/two-categorical-variables/","/ar/software/import-to-description/","/ar/software/compare-two-groups/","/ar/software/two-categorical-variables/","/ar/mathematical-statistics/statistical-models/","/ar/machine-learning/evaluation-metrics/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser148(unittest.TestCase):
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
        for u in OPEN:
            with self.subTest(route=u):self.check(u,True)
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_self_checks(self):
        for u,(pid,key) in QUIZ.items():
            for p,right,wrong,score in (("","Correct.","Not quite.","Answered 6 of 6, 5 correct."),("/ar","صحيح.","ليس تمامًا.","أجبت عن 6 من 6، والصحيح منها 5.")):
                self.visit(p+u);f=self.page.locator("#%s fieldset"%pid);self.assertEqual(f.count(),6)
                for i,a in enumerate(key):
                    q=f.nth(i);bad=i==0;pick="abc"["abc".index(a)-1] if bad else a
                    q.locator('input[value="%s"]'%pick).check();expect(q.locator(".esa-check-feedback")).to_contain_text(wrong if bad else right);self.assertTrue(q.locator(".esa-check-feedback a").get_attribute("href").startswith(p+u))
                expect(self.page.locator("#%s .esa-check-score"%pid)).to_have_text(score);self.fit("#"+pid,320)
                self.page.locator("#%s .esa-check-reset"%pid).click();expect(self.page.locator("#%s input:checked"%pid)).to_have_count(0)
    def test_guide_tabs_and_files(self):
        for p in ("","/ar"):
            self.visit(p+G4);self.assertEqual(self.page.locator(".clab-tabs.is-enhanced").count(),5);tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),10);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
            for i in range(2):self.assertGreater(self.page.locator("main .clab > svg").nth(i).bounding_box()["width"],200)
        for f in ("deliveries.csv","simple-linear-regression.R","simple-linear-regression.py"):self.assertEqual(self.ctx.request.get(self.origin+G4+f).status,200)
    def test_language_switch_between_the_sections(self):
        for u in BOTH[1:4]:
            for p,other in (("","/ar"+u),("/ar",u)):self.visit(p+u);self.assertGreaterEqual(self.page.locator('header a[href="%s"]'%other).count(),1);self.assertEqual(self.page.locator('main a[href="%s"]'%other).count(),1)
    def test_formulas_need_no_other_server(self):
        seen=[];self.page.on("request",lambda r:seen.append(r.url));self.page.on("response",lambda r:self.assertLess(r.status,400,r.url));self.visit(OPEN[2]);self.rendered();self.page.wait_for_load_state("networkidle")
        self.assertEqual([u for u in seen if not u.startswith((self.origin,"data:"))],[]);self.assertTrue(any("/fonts/woff-v2/MathJax_" in u for u in seen))
        self.assertEqual(self.page.evaluate("()=>window.MathJax.version"),"3.2.2");self.assertGreater(self.page.locator("main mjx-container").count(),100);self.assertEqual(self.page.locator("main mjx-merror").count(),0)
        self.assertNotIn("\\(",self.page.evaluate("()=>{const m=document.querySelector('main').cloneNode(true);m.querySelectorAll('pre,code,script').forEach(e=>e.remove());return m.textContent}"))
        self.page.evaluate("()=>MathJax.loader.load('a11y/explorer')");self.page.wait_for_load_state("networkidle");self.assertTrue(any("/a11y/" in u for u in seen))   # speech files of the formula menu

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
