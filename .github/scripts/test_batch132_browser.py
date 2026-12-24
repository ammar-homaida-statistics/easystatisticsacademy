"""Batch #132: two-dice, sampling-distribution and event-relationship labs, corrected lessons, the Reporting block
and the Arabic Probability Basics unit, at 320 and 375 px."""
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
PB="/probability/basics/";IF="/inference/foundations/";RP="/applied-statistics/reporting/"
BASICS=[PB]+[PB+s+"/" for s in ("what-is-probability","outcomes-sample-spaces-events","probability-axioms-and-basic-rules","union-intersection-and-venn-thinking",
        "equally-likely-and-counting-intuition","independence-vs-disjointness","conditional-language-traps","modeling-randomness-mini-cases")]
DICE=PB+"equally-likely-and-counting-intuition/";EVENTS=PB+"independence-vs-disjointness/";BRIDGE=IF+"sampling-distributions-bridge/"
ENGLISH=[IF+s+"/" for s in ("sampling-distributions-bridge","statistics-as-random-variables","bias-and-variance-intuition","what-makes-good-estimator")]
LESSONS=[RP+s+"/" for s in ("writing-statistical-statements","presenting-results-in-tables","presenting-results-in-figures","reporting-effect-sizes-and-confidence-intervals","transparency-and-reproducibility")]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser132(unittest.TestCase):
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

    def test_dice_lab_in_both_languages(self):
        seen=[]
        for prefix,result,bad in (("","Pairs in the event: 6 of 36","Enter a whole-number sum"),("/ar","عدد الأزواج في الحدث","أدخل مجموعًا صحيحًا")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+DICE);self.rendered();get=lambda k:self.page.locator("#esa-dice-"+k);on=lambda:self.page.locator('#esa-dice-grid [data-on="1"]').count()
                rows=self.rows("#esa-dice-table");self.assertEqual([r[1] for r in rows],list("12345654321"));self.assertEqual(rows[5][:3],["7","6","16.7%"]);self.assertEqual(on(),6);expect(get("status")).to_contain_text(result)
                get("event").select_option("six");self.assertEqual(on(),11);expect(get("k")).to_be_disabled();expect(get("status")).to_contain_text("30.6%")
                get("event").select_option("double");self.assertEqual(on(),6);get("event").select_option("atleast");self.change("#esa-dice-k","10");self.assertEqual(on(),6);self.fit("#esa-dice-lab",width)
                for k,v in (("k","1"),("k","13"),("k",""),("n","9"),("n","100001"),("seed","0")):
                    get("reset").click();self.change("#esa-dice-"+k,v);expect(get("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-dice-table > *, #esa-dice-grid > *").count(),0)
                get("reset").focus();self.page.keyboard.press("Enter");expect(get("k")).to_have_value("7");get("new").click();expect(get("seed")).to_have_value("133")
            seen.append(rows)
        self.assertEqual(seen[0],seen[1])

    def test_sampling_distribution_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(BRIDGE);self.rendered();get=lambda k:self.page.locator("#esa-sdist-"+k);col=lambda i:[r[i] for r in self.rows("#esa-sdist-table")]
            self.assertEqual(col(1),["2.290","0.640","56.2%"]);expect(get("status")).to_contain_text("not the distribution itself")
            get("many").click();self.assertEqual(col(1),["2.290","0.640","56.2%"]);self.assertAlmostEqual(float(col(2)[0]),2.29,delta=0.03);expect(get("status")).to_contain_text("has not changed");self.fit("#esa-sdist-lab",width)
            self.change("#esa-sdist-n","30");self.assertEqual(col(1),["2.290","0.261","94.5%"]);get("pop").select_option("ends");self.assertEqual(col(1)[0],"3.500")
            get("reset").click();self.change("#esa-sdist-m","1");self.assertEqual(col(2)[1],"—");self.assertEqual(self.page.locator("#esa-sdist-chart [data-dot]").count(),1)
            for k,v in (("n","0"),("n","31"),("m","0"),("m","20001"),("m",""),("seed","0")):
                get("reset").click();self.change("#esa-sdist-"+k,v);expect(get("status")).to_contain_text("Enter a whole-number sample size");self.assertEqual(self.page.locator("#esa-sdist-table > *, #esa-sdist-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("m")).to_have_value("5")

    def test_event_lab_in_arabic(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+EVENTS);self.rendered();get=lambda k:self.page.locator("#esa-basics-"+k)
            for preset,ind,dis,verdict in (("disjoint","لا","نعم","متنافيان لكنهما غير مستقلين"),("both","نعم","نعم","يجتمع الاستقلال والتنافي"),("neither","لا","لا","غير مستقلين وغير متنافيين"),("independent","نعم","لا","مستقلان لكنهما غير متنافيين")):
                get("preset-"+preset).click();expect(get("independent")).to_have_text("الاستقلال: "+ind);expect(get("disjoint")).to_have_text("التنافي: "+dis);expect(get("verdict")).to_contain_text(verdict);self.fit("#esa-basics-event-lab",width)
            expect(get("product")).to_have_text("0.2500");self.assertIn("A فقط 0.25",get("region-bars").get_attribute("aria-label"))

    def test_english_pages_fit(self):
        for route in ENGLISH+LESSONS+[RP,"/ar/probability/lln-clt/law-of-large-numbers/"]+BASICS:
            with self.subTest(route=route):self.check(route)

    def test_arabic_unit(self):
        for en in BASICS:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)
                self.visit(en);expect(self.page.locator('main a[lang="ar"]').first).to_have_attribute("href","/ar"+en)

    def test_reporting_resume(self):
        for route in LESSONS:
            with self.subTest(route=route):
                self.visit(route);title=self.page.locator("main h1").text_content();self.visit(RP)
                expect(self.page.locator("#continue-reading-reporting-btn")).to_have_attribute("href",route);expect(self.page.locator("#continue-reading-reporting-label")).to_have_text("You last visited: "+title)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
