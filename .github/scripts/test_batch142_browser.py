"""Batch #142: bilingual Simpson lab, self-check questions for two Probability units, Code Lab group 7, image sizes, corrected lessons
and the Arabic Study Design unit; at 320 and 375 px."""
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
SD="/applied-statistics/study-design/";UNIT=[SD]+[SD+s+"/" for s in ("experimental-vs-observational","common-designs","sampling-representativeness","bias-confounding","design-and-conclusions")]
CL="/code-lab/intermediate/";LABS=[CL+"simulation/"+s+"/" for s in ("random-seeds","interval-coverage","monte-carlo-error")]
W="/inference/power-sample-size/";H="/inference/hypothesis-testing/"
BOTH=[W+"sample-size-for-mean/",W+"sample-size-for-proportion/",W+"underpowered-studies/",H+"ci-and-test-connection/",H+"one-sided-vs-two-sided/","/probability/conditional/law-of-total-probability/"]
QUIZ={"/probability/conditional/":("esa-cond-check","bcabca"),"/probability/sampling-distributions/":("esa-samp-check","bacabc")}
OTHER=["/","/code-lab/",CL,"/ar/","/ar/applied-statistics/","/ar/applied-statistics/method-selection/","/ar/applied-statistics/method-selection/decision-framework/"]
PICTURES=["/descriptive/visualization/misleading-graphs/","/ar/descriptive/visualization/misleading-graphs/","/courses/regression/module-1/case-study/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser142(unittest.TestCase):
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

    def test_new_pages_fit_in_both_languages(self):
        for u in UNIT:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in LABS:
            with self.subTest(route=u):self.check(u,True)
    def test_changed_pages_fit(self):
        for u in [p+u for u in BOTH+list(QUIZ) for p in ("","/ar")]+OTHER:
            with self.subTest(route=u):self.check(u)
    def test_simpson_lab_in_arabic(self):
        self.visit("/ar"+SD+"bias-confounding/");at=lambda i:self.page.locator("#esa-sp-"+i)
        for i,v in (("a1-rate","93.10%"),("b2-out","68.75%"),("a-pooled","78.00%"),("b-pooled","82.57%"),("winner1","A"),("winner-pooled","B"),("winner-standard","A")):expect(at(i)).to_have_text(v)
        expect(at("explanation")).to_contain_text("مفارقة سيمبسون: للمجموعة A");at("balanced").focus();self.page.keyboard.press("Enter")
        expect(at("winner-pooled")).to_have_text("A");expect(at("explanation")).to_contain_text("لا يوجد انعكاس")
        at("a1-s").fill("500");at("run").click();expect(at("status")).to_contain_text("أعداد غير صالحة");at("reset").click();expect(at("winner-pooled")).to_have_text("B");expect(at("status")).to_contain_text("حُسبت")
        for i,v in (("a1-s","1"),("a1-n","2"),("b1-s","1"),("b1-n","2")):at(i).fill(v)
        at("run").click();expect(at("winner1")).to_have_text("تعادل");self.fit("#esa-simpson-lab",320)
    def test_self_checks(self):
        for u,(pid,answers) in QUIZ.items():
            for p,right,wrong,score in (("","Correct.","Not quite.","Answered 6 of 6, 6 correct."),("/ar","صحيح.","ليس تمامًا.","أجبت عن 6 من 6، والصحيح منها 6.")):
                self.visit(p+u);f=self.page.locator("#%s fieldset"%pid);expect(f).to_have_count(6)
                for i,a in enumerate(answers):
                    q=f.nth(i);q.locator('input[value="%s"]'%("a" if a!="a" else "b")).check();expect(q.locator(".esa-check-feedback")).to_contain_text(wrong)
                    q.locator('input[value="%s"]'%a).check();expect(q.locator(".esa-check-feedback")).to_contain_text(right);self.assertTrue(q.locator(".esa-check-feedback a").get_attribute("href").startswith(p+u))
                expect(self.page.locator("#%s .esa-check-score"%pid)).to_have_text(score);self.fit("#"+pid,320)
                self.page.locator("#%s .esa-check-reset"%pid).click();expect(self.page.locator("#%s input:checked"%pid)).to_have_count(0)
    def test_code_lab_tabs_and_solution(self):
        for u in LABS:
            self.visit(u);expect(self.page.locator(".clab-solution")).not_to_have_attribute("open","");self.page.locator(".clab-solution summary").first.click()
            tab=self.page.locator('.clab-solution [role="tab"]',has_text="Python");tab.click();expect(self.page.locator('.clab-solution .clab-panel[data-lang="py"]')).to_be_visible();expect(self.page.locator('.clab-solution .clab-panel[data-lang="r"]')).to_be_hidden()
    def test_images_keep_their_shape_and_reserve_space(self):
        for width in (320,1280):
            self.page.set_viewport_size({"width":width,"height":820})
            for u in PICTURES:
                with self.subTest(route=u,width=width):
                    self.visit(u);r=self.page.evaluate("""async()=>{const o=[];for(const e of document.images){e.loading='eager';await e.decode();const b=e.getBoundingClientRect();
                      if(b.width)o.push([e.currentSrc,b.width/b.height,e.naturalWidth/e.naturalHeight,b.width,e.parentElement.getBoundingClientRect().width]);}return o;}""")
                    self.assertGreater(len(r),1)
                    for src,shown,natural,w,box in r:self.assertLess(abs(shown/natural-1),.02,src);self.assertLessEqual(w,max(box,width)+1,src)
        self.ctx.route("**/*.png",lambda route:route.abort());self.page.goto(self.origin+PICTURES[0]);img=self.page.locator("main img").first   # the space is reserved before the picture arrives
        self.assertEqual(img.evaluate("e=>getComputedStyle(e).aspectRatio"),"auto %s / %s"%(img.get_attribute("width"),img.get_attribute("height")))

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
