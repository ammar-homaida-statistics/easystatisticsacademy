"""Batch #133: decision and reference/centring labs, Applied Statistics Block 7, regression lessons 2.9 and 2.10, corrected pages
and the Arabic Inference Foundations and Foundations lessons, at 320 and 375 px."""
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
PR="/applied-statistics/practice/";CR="/courses/regression/module-2/";IF="/inference/foundations/";FN="/foundations/";HT="/inference/hypothesis-testing/"
LESSONS=[PR+s+"/" for s in ("from-results-to-decisions","practical-vs-statistical-significance","decisions-under-uncertainty","understanding-limitations","context-and-domain-knowledge")]
INF=[IF]+[IF+s+"/" for s in ("what-is-statistical-inference","populations-parameters-target","statistics-as-random-variables","estimators-vs-estimates","sampling-distributions-bridge","standard-error-unit-of-uncertainty","sd-vs-se-common-confusion",
     "bias-and-variance-intuition","what-makes-good-estimator","inference-pipeline-estimator-se-ci-test","point-vs-interval-estimation","confidence-vs-significance-preview","independence-and-random-sampling","sampling-bias-vs-statistical-bias","practical-inference-what-can-we-claim")]
FND=[FN+s+"/" for s in ("what-is-statistics","statistical-thinking-vs-deterministic-thinking","what-is-data","what-statistics-is-not","statistical-questions","observational-units","variables","datasets-as-structures","types-of-data","discrete-vs-continuous-data","binary-data","measurement-scales","populations")]
CHANGED=[HT+s+"/" for s in ("one-sided-vs-two-sided","test-statistic-standardization","what-is-a-hypothesis-test","power-and-effect-size")]+["/inference/confidence-intervals/conditions-normality-clt-independence/","/ar/inference/classical-tests/one-sample-z-test-for-mean/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser133(unittest.TestCase):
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

    def test_decision_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(LESSONS[2]);self.rendered();get=lambda k:self.page.locator("#esa-dec-"+k);col=lambda:[r[1] for r in self.rows("#esa-dec-table")]
            self.assertEqual(col(),["3.00","5.10","21.00","15.4%","1.65","0.013"]);expect(get("status")).to_contain_text("The two rules agree");self.fit("#esa-dec-lab",width)
            get("notsig").click();self.assertEqual((col()[2],col()[5]),("10.00","0.110"));expect(get("status")).to_contain_text("The two rules disagree")
            get("sig").click();self.assertEqual((col()[2],col()[3],col()[5]),("−20.00","> 99.9%","< 0.001"));expect(get("status")).to_contain_text("Expected net benefit: do not adopt");self.fit("#esa-dec-lab",width)
            get("reset").click();get("prior").select_option("skeptical");self.assertEqual(col()[1:3],["4.03","10.31"])
            for k,v in (("se","0"),("se",""),("cost","-1"),("value","0"),("est","1001")):
                get("reset").click();self.change("#esa-dec-"+k,v);expect(get("status")).to_contain_text("Enter an estimate");self.assertEqual(self.page.locator("#esa-dec-table > *, #esa-dec-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("est")).to_have_value("5.1")

    def test_centering_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(CR+"interaction-terms/");self.rendered();get=lambda k:self.page.locator("#esa-refc-"+k);rows=lambda:self.rows("#esa-refc-table")
            lines=lambda:self.page.locator("#esa-refc-chart [data-line]").evaluate_all("l=>l.map(e=>[e.getAttribute('y1'),e.getAttribute('y2')].join())")
            first=lines();r=rows();self.assertEqual(r[3],["Japan − USA at weight 0","11.11","3.57","0.002"]);expect(get("status")).to_contain_text("USA, Europe, Japan");self.fit("#esa-refc-lab",width)
            get("mean").click();m=rows();self.assertEqual(m[3][1:],["−0.40","1.27","0.754"]);self.assertEqual(m[4:],r[4:]);self.assertEqual(lines(),first);expect(get("status")).to_contain_text("Outside the observed weights of: Japan.")
            get("light").click();expect(get("status")).to_contain_text("All three regions");get("ref").select_option("Japan");self.assertEqual(rows()[0][0],"Intercept: Japan at weight 2.2");self.assertEqual(lines(),first);self.fit("#esa-refc-lab",width)
            for v in ("-1","7",""):self.change("#esa-refc-center",v);expect(get("status")).to_contain_text("Enter a centre");self.assertEqual(self.page.locator("#esa-refc-table > *, #esa-refc-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("center")).to_have_value("0");expect(get("ref")).to_have_value("USA")

    def test_arabic_labs_match_the_english_ones(self):
        seen=[]
        for prefix,few in (("","not the distribution itself"),("/ar","وليست التوزيع نفسه")):
            self.visit(prefix+IF+"sampling-distributions-bridge/");self.rendered();expect(self.page.locator("#esa-sdist-status")).to_contain_text(few);self.fit("#esa-sdist-lab",320);a=[r[1:] for r in self.rows("#esa-sdist-table")]
            self.visit(prefix+IF+"sampling-bias-vs-statistical-bias/");self.rendered();self.fit("#esa-sampbias-lab",320);seen.append((a,[r[1:] for r in self.rows("#esa-sampbias-table")]))
        self.assertEqual(seen[0],seen[1]);self.assertEqual(seen[1][0][0][0],"2.290");self.assertIn("37.1%",str(seen[1][1]))

    def test_arabic_self_checks(self):
        for route,n in ((FND[0],3),(FND[11],5)):
            self.visit("/ar"+route);q=self.page.locator("#esa-self-check fieldset");expect(q).to_have_count(n)
            for i in range(n):
                f=q.nth(i);right=f.get_attribute("data-answer")
                for o in f.locator("input").all():
                    o.check();expect(f.locator(".esa-check-feedback")).to_contain_text("صحيح. " if o.get_attribute("value")==right else "ليس تمامًا. ")

    def test_badges_and_options(self):
        for s,w in (("one-sided-vs-two-sided/","Test Design"),("test-statistic-standardization/","Core Mechanics")):
            self.visit(HT+s);self.assertEqual(self.page.locator("main .badge").all_text_contents()[-1].strip(),w)
        self.visit(CHANGED[-1]);self.assertEqual([o.strip("\u2066\u2069").split("\u2066")[-1] for o in self.page.locator("#esa-omz-side option").all_text_contents()],["μ ≠ μ₀","μ > μ₀","μ < μ₀"])

    def test_english_pages_fit(self):
        for route in LESSONS+[PR,"/applied-statistics/",CR,"/courses/regression/"]+CHANGED+INF+FND:
            with self.subTest(route=route):self.check(route)
    def test_course_pages_fit(self):
        for route in (CR+"categorical-predictors/",CR+"interaction-terms/"):
            with self.subTest(route=route):self.check(route,True)

    def test_arabic_pages(self):
        for en in INF+FND:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)
                self.visit(en);expect(self.page.locator('main a[lang="ar"]').first).to_have_attribute("href","/ar"+en)

    def test_practice_resume(self):
        for route in LESSONS:
            with self.subTest(route=route):
                self.visit(route);title=self.page.locator("main h1").text_content();self.visit(PR)
                expect(self.page.locator("#continue-reading-practice-btn")).to_have_attribute("href",route);expect(self.page.locator("#continue-reading-practice-label")).to_have_text("You last visited: "+title)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
