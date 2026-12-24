"""Batch #131: sampling-bias and running-mean labs, corrected English lessons, Common Mistakes lessons, Mathematical Statistics hubs,
and the Arabic Expectation & Variance and LLN & CLT units, at 320 and 375 px."""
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
IF="/inference/foundations/";LLN="/probability/lln-clt/";EV="/probability/expectation-variance/";CM="/applied-statistics/common-mistakes/";MS="/mathematical-statistics/"
BIAS=IF+"sampling-bias-vs-statistical-bias/";LAW=LLN+"law-of-large-numbers/";RULES=EV+"variance-rules-and-sums/"
ENGLISH=[IF+s+"/" for s in ("estimators-vs-estimates","independence-and-random-sampling","point-vs-interval-estimation","standard-error-unit-of-uncertainty","confidence-vs-significance-preview",
         "sampling-bias-vs-statistical-bias")]
LESSONS=[CM+s+"/" for s in ("choosing-the-wrong-statistical-test","misinterpreting-p-values","multiple-comparisons-problem","misinterpreting-non-significant-results","overinterpretation-of-results")]
PAIRS=[EV]+[EV+s+"/" for s in ("linearity-of-expectation","variance-rules-and-sums","covariance","correlation","indicator-random-variables","applications-mini-cases")]+[
       LLN]+[LLN+s+"/" for s in ("convergence-intuition","law-of-large-numbers","weak-vs-strong-lln","normal-approximation","inference-bridge")]
BLOCKS=[MS+s+"/" for s in ("statistical-models","likelihood-and-log-likelihood","maximum-likelihood-estimation","estimator-properties","fisher-information-and-efficiency","asymptotic-theory","alternative-estimation-methods")]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser131(unittest.TestCase):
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

    def test_sampling_bias_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(BIAS);self.rendered();get=lambda k:self.page.locator("#esa-sampbias-"+k);col=lambda:[r[1] for r in self.rows("#esa-sampbias-table")]
            self.assertEqual(col(),["46.2%","53.85","4.85","2.12","37.1%"]);expect(get("status")).to_contain_text("it does not move its center")
            hits=self.page.locator("#esa-sampbias-chart [data-hit]");self.assertEqual(hits.count(),20)
            sim=self.rows("#esa-sampbias-table");self.assertAlmostEqual(float(sim[1][2]),53.85,delta=0.3);self.assertAlmostEqual(float(sim[4][2].rstrip("%")),37.1,delta=6)
            get("large").click();self.assertEqual(col()[3:],["0.67","0.0%"]);self.fit("#esa-sampbias-lab",width)
            get("fair").click();self.assertEqual(col()[2:],["0.00","0.64","95.0%"]);expect(get("status")).to_contain_text("No sampling bias")
            get("reset").click();self.change("#esa-sampbias-k","0.5");self.assertEqual(col()[2],"−3.71")
            for k,bad in (("k","0"),("k","11"),("n","19"),("n","2001"),("n","50.5"),("seed","0"),("seed","")):
                get("reset").click();self.change("#esa-sampbias-"+k,bad);expect(get("status")).to_contain_text("Enter a reach ratio");self.assertEqual(self.page.locator("#esa-sampbias-table > *, #esa-sampbias-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("100");get("new").click();expect(get("seed")).to_have_value("132")

    def test_running_mean_lab_in_both_languages(self):
        seen=[]
        for prefix,ok,none,bad in (("","gather around μ = 0.5","no mean to approach","Enter a whole number"),("/ar","تتركز المسارات الثلاثة","لا يوجد متوسط يُقترب منه","أدخل عددًا صحيحًا")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+LAW);self.rendered();get=lambda k:self.page.locator("#esa-running-"+k);r=[self.rows("#esa-running-table")]
                self.assertEqual([x[0] for x in r[0]],["10","100","1,000","10,000"]);self.assertEqual(r[0][3][4],"0.005");expect(get("status")).to_contain_text(ok)
                for v in r[0][3][1:4]:self.assertAlmostEqual(float(v),0.5,delta=0.02)
                get("dist").select_option("cauchy");expect(get("status")).to_contain_text(none);r.append(self.rows("#esa-running-table"));self.assertEqual(r[1][0][4],"—");self.assertEqual(self.page.locator("#esa-running-chart [data-mu]").count(),0)
                get("dist").select_option("exponential");self.assertEqual(self.page.locator("#esa-running-chart [data-path]").count(),3);self.change("#esa-running-n","100000");self.assertEqual(self.rows("#esa-running-table")[-1][4],"0.003");self.fit("#esa-running-lab",width)
                for k,v in (("n","99"),("n","100001"),("n",""),("seed","0")):
                    get("reset").click();self.change("#esa-running-"+k,v);expect(get("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-running-table > *, #esa-running-chart > *").count(),0)
                get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("10000");expect(get("dist")).to_have_value("coin")
            seen.append(r)
        self.assertEqual(seen[0],seen[1])

    def test_variance_explorer_in_both_languages(self):
        seen=[]
        for prefix in ("","/ar"):
            self.visit(prefix+RULES);out=[]
            for rho in ("-1","0","1"):
                self.page.locator('#esa-variance-explorer [data-rho="%s"]'%rho).click();out.append([self.page.locator("#esa-variance-"+k).inner_text() for k in ("cov","plus","minus")])
            self.change("#esa-variance-sdx","0");expect(self.page.locator("#esa-variance-error")).to_be_visible();seen.append(out)
        self.assertEqual(seen[0],[["-6","1","25"],["0","13","13"],["6","25","1"]]);self.assertEqual(seen[0],seen[1]);expect(self.page.locator("#esa-variance-error")).to_contain_text("أدخل انحرافين")

    def test_english_pages_fit(self):
        for route in ENGLISH+LESSONS+[CM,MS]+BLOCKS+PAIRS+["/learning-paths/","/learning-paths/advanced/"]:
            with self.subTest(route=route):
                self.check(route)
                if route.startswith(MS):expect(self.page.locator("main")).not_to_contain_text("Under Construction")

    def test_arabic_units(self):
        for en in PAIRS+[LLN+"central-limit-theorem/"]:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)
                self.visit(en);expect(self.page.locator('main a[lang="ar"]').first).to_have_attribute("href","/ar"+en)

    def test_common_mistakes_resume(self):
        for route in LESSONS:
            with self.subTest(route=route):
                self.visit(route);title=self.page.locator("main h1").text_content();self.visit(CM)
                expect(self.page.locator("#continue-reading-common-mistakes-btn")).to_have_attribute("href",route);expect(self.page.locator("#continue-reading-common-mistakes-label")).to_have_text("You last visited: "+title)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
