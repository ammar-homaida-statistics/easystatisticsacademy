"""Batch #137: weights lab, self-check questions, keyboard access to scrolling tables, storage guards and the Arabic
Estimator Properties unit, at 320 and 375 px."""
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
EP="/mathematical-statistics/estimator-properties/";CR="/courses/regression/module-3/";AS="/applied-statistics/";IN="/inference/";FI="/mathematical-statistics/fisher-information-and-efficiency/"
UNIT=[EP+s for s in ("","bias-variance-and-mse/","unbiasedness-and-bias-correction/","consistency-basic-idea/","efficiency-and-comparing-estimators/","sufficiency-preview/")]
ASSUME=[AS+"assumptions/"+s+"/" for s in ("what-are-assumptions","why-assumptions-matter","common-assumptions","violations","checking")]
GUARDED=ASSUME+[AS+"method-selection/"+s+"/" for s in ("common-tests","comparisons-vs-relationships","decision-framework","research-questions","variable-types")]+[FI+s+"/" for s in ("efficiency-and-achieving-the-bound","fisher-information-definition","information-additivity-and-iid","information-and-mle-connection-preview")]
COURSE=[CR+"influential-cases/",CR+"unequal-variances/"]
QUIZ={"hypothesis-testing":("esa-ht-check","bcabac"),"power-sample-size":("esa-power-check","abcabc"),"classical-tests":("esa-tests-check","abcbac")}
OTHER=["/",CR,"/courses/regression/",CR+"residuals-leverage-hat-matrix/","/ar/","/ar/mathematical-statistics/maximum-likelihood-estimation/","/ar/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/","/ar/mathematical-statistics/statistical-models/examples-of-parametric-models/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser137(unittest.TestCase):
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
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def check(self,route,open_details=False):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered()
        if open_details:self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)

    def test_weights_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(COURSE[1]);lab="#esa-wls-lab";status=self.page.locator("#esa-wls-status")
            rows=self.rows("#esa-wls-table");self.assertEqual([r[0] for r in rows],["No weights","Your weights","Correct weights"]);self.assertEqual([r[1] for r in rows],["0.141","0.155","0.109"])
            expect(status).to_contain_text("increase the variance of the slope by 22%");expect(self.page.locator("#esa-wls-chart circle")).to_have_count(2);self.fit(lab,width)
            self.change("#esa-wls-a","1");expect(status).to_contain_text("reduce the variance");self.assertEqual(self.rows("#esa-wls-table")[1][1],"0.117")
            self.change("#esa-wls-a","0");expect(status).to_contain_text("almost unchanged")
            self.change("#esa-wls-n","9");expect(status).to_contain_text("Enter powers from 0 to 4");self.assertEqual(self.rows("#esa-wls-table"),[]);self.fit(lab,width)
            self.page.locator("#esa-wls-reset").click();self.assertEqual(self.rows("#esa-wls-table"),rows)
            self.page.locator("#esa-wls-new").click();expect(self.page.locator("#esa-wls-seed")).to_have_value("138");self.assertEqual([r[1:3] for r in self.rows("#esa-wls-table")],[r[1:3] for r in rows])
    def test_quizzes(self):
        for unit,(pid,answers) in QUIZ.items():
            for prefix,yes,no,review in (("","Correct.","Not quite.","Review the lesson:"),("/ar","صحيح.","ليس تمامًا.","راجع الدرس:")):
                with self.subTest(unit=unit,prefix=prefix):
                    self.page.set_viewport_size({"width":320,"height":820});self.visit(prefix+IN+unit+"/");fields=self.page.locator("#%s fieldset"%pid);expect(fields).to_have_count(6);score=self.page.locator("#%s .esa-check-score"%pid)
                    for i,a in enumerate(answers):
                        f=fields.nth(i);out=f.locator(".esa-check-feedback");wrong="b" if a!="b" else "a"
                        f.locator('input[value="%s"]'%wrong).focus();self.page.keyboard.press("Space");expect(out).to_contain_text(no);expect(out).to_have_attribute("data-state","incorrect")
                        f.locator('input[value="%s"]'%a).check();expect(out).to_contain_text(yes);link=out.locator("a");expect(link).to_contain_text(review);self.assertTrue(link.get_attribute("href").startswith(prefix+IN+unit+"/"))
                    expect(score).to_contain_text("6")
                    for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("#"+pid,width)
                    self.page.locator("#%s .esa-check-reset"%pid).click();expect(score).to_have_text("");expect(self.page.locator("#%s input:checked"%pid)).to_have_count(0);expect(self.page.locator("#%s input"%pid).first).to_be_focused()
    def test_tables_can_be_scrolled_with_the_keyboard(self):
        """Every table container that overflows is focusable and named; the arrow key scrolls it; nothing is added when it fits."""
        find="""()=>[...document.querySelectorAll('#main-content .table-wrap,#main-content table')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+1&&/auto|scroll/.test(getComputedStyle(e).overflowX))
            .map(e=>[e.tagName,e.tabIndex,(e.getAttribute('aria-label')||'').trim(),e.getAttribute('role')])"""
        for route,word in ((AS+"assumptions/what-are-assumptions/","scrollable table"),(AS+"method-selection/common-tests/","scrollable table"),("/ar/foundations/","جدول قابل للتمرير"),(COURSE[0],None)):
            with self.subTest(route=route):
                self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered();self.page.wait_for_timeout(200)
                for tag,tab,label,role in self.page.evaluate(find):self.assertEqual(tab,0,(tag,label));self.assertTrue(label or tag=="TABLE")
        self.visit(AS+"assumptions/what-are-assumptions/");self.page.wait_for_timeout(200);box=self.page.locator("#main-content [data-scroll-label]").first;expect(box).to_have_attribute("tabindex","0")
        self.assertIn("Assumptions Depend on the Method (scrollable table)",box.get_attribute("aria-label"));box.focus();self.page.keyboard.press("ArrowRight");self.page.wait_for_timeout(400);self.assertGreater(box.evaluate("e=>e.scrollLeft"),0)
        self.page.evaluate("()=>document.activeElement.blur()");self.page.set_viewport_size({"width":1280,"height":900});self.page.wait_for_timeout(300);expect(self.page.locator("#main-content [data-scroll-label]")).to_have_count(0);expect(self.page.locator("#main-content .table-wrap[tabindex]")).to_have_count(0)
    def test_lessons_with_blocked_storage(self):
        """Saving progress must not raise an error when storage is denied (tearDown checks page errors)."""
        self.page.add_init_script("Storage.prototype.setItem=()=>{throw new DOMException('denied','SecurityError')}")
        for route in GUARDED:
            with self.subTest(route=route):self.visit(route);expect(self.page.locator("main h1")).to_be_visible()
    def test_changed_pages_fit(self):
        for route in GUARDED+UNIT+COURSE+OTHER+[IN+u+"/" for u in QUIZ]+["/ar"+IN+u+"/" for u in QUIZ]:
            with self.subTest(route=route):self.check(route,route in COURSE)
    def test_arabic_pages(self):
        for en in UNIT:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en);expect(self.page.locator('main a[lang="en"]').first).to_have_attribute("href",en)
        self.visit("/ar"+UNIT[2]);self.assertEqual([r[0] for r in self.rows("#esa-divisor-table")],["n − 1 = 9","n = 10","n + 1 = 11"]);expect(self.page.locator("#esa-divisor-status")).to_contain_text("متوسط مربع خطأ")

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
