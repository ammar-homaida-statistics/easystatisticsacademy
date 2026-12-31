"""Batch #157: corrected Probability lessons, Arabic regression Module 2 page and Lessons 2.1 to 2.3, Lesson 4.4 with its lab,
Probability case study, related lessons on 260 pages; at 320 and 375 px."""
import argparse
import html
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
RV="/probability/random-variables/";DI="/probability/distributions/";MC="/probability/basics/modeling-randomness-mini-cases/";M2="/courses/regression/module-2/";M4="/courses/regression/module-4/";L44=M4+"validation-on-new-data/";CS="/probability/case-study/"
LESSONS=[M2+s+"/" for s in ("from-one-to-many-predictors","matrix-formulation","least-squares-matrix-form")]
BOTH=[MC,CS,M2,"/probability/","/courses/regression/",DI+"poisson-distribution/"]+LESSONS
# Pages with the longest titles in the related-lessons block.
RELATED=["/probability/expectation-variance/variance-rules-and-sums/","/probability/lln-clt/central-limit-theorem/","/probability/basics/equally-likely-and-counting-intuition/","/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/","/inference/classical-tests/chi-square-independence-test/","/inference/power-sample-size/what-is-statistical-power/"]
OTHER=[RV+"continuous-random-variables/",DI+"exponential-distribution/",DI+"lognormal-distribution/",L44,M4,M4+"bias-variance-tradeoff/","/courses/","/","/ar/","/ar/courses/regression/module-1/case-study/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser157(unittest.TestCase):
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
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def fit(self,width):
        """The main column and the page are not wider than the screen. A failure names the elements outside."""
        r=self.page.locator("main").evaluate("""(m,w)=>({left:m.getBoundingClientRect().left,right:m.getBoundingClientRect().right,extra:m.scrollWidth-m.clientWidth,doc:document.documentElement.scrollWidth,
            wide:[...m.querySelectorAll('*')].filter(e=>{const b=e.getBoundingClientRect();return b.right>w+1||b.left<-1}).slice(0,12).map(e=>e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30)+' '+Math.round(e.getBoundingClientRect().left)+' '+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,40))})""",width)
        self.assertGreaterEqual(r["left"],-2,r);self.assertLessEqual(r["right"],width+2,r);self.assertLessEqual(r["extra"],2,r);self.assertLessEqual(r["doc"],width+1,r)
    def check(self,route):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route)
        self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible();self.assertEqual(self.page.locator("main mjx-merror").count(),0)
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit(width)
    def test_pages_fit(self):
        for u in BOTH+RELATED:
            for p in ("","/ar"):
                with self.subTest(route=p+u):
                    self.check(p+u);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar" if p else "en")
                    if p:expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_corrected_sentences(self):
        for u,want in ((RV+"continuous-random-variables/","if no single value has a positive probability"),(DI+"exponential-distribution/","rate × time"),(DI+"poisson-distribution/","it is 4.6%"),(DI+"lognormal-distribution/","1.65 times the median"),(MC,"Compare the model with data"),("/ar"+MC,"قارن النموذج بالبيانات إن وُجدت")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_related_lessons_on_every_page(self):
        """The built pages: 130 English and 130 Arabic lessons have two named links to published pages in the same language."""
        site=args.site.resolve();n={"en":0,"ar":0}
        for f in site.rglob("index.html"):
            t=f.read_text(encoding="utf-8");b=re.findall(r'<section class="esa-related">.*?</section>',t,re.S)
            if not b:continue
            self.assertEqual(len(b),1,f);links=re.findall(r'<li><a href="([^"]+)">([^<]+)</a> <span class="muted-mini">\(([^)<]+)\)</span></li>',b[0]);self.assertEqual(len(links),2,f);ar=f.relative_to(site).parts[0]=="ar";n["ar" if ar else "en"]+=1
            for h,name,place in links:
                self.assertEqual(h.startswith("/ar/"),ar);self.assertTrue((site/h.strip("/")/"index.html").is_file(),h);self.assertGreater(len(html.unescape(name).strip()),2,f);self.assertNotRegex(name,r"^\d+\. ")
                if ar:self.assertRegex(name+place,"[\u0600-\u06ff]")
        self.assertEqual(n,{"en":130,"ar":130})
    def test_related_block(self):
        q=self.page
        for p,title in (("","Related lessons in other sections"),("/ar","دروس مرتبطة في أقسام أخرى")):
            self.visit(p+RELATED[1]);n=q.get_by_role("navigation",name=title);expect(n).to_be_visible();expect(n.get_by_role("link")).to_have_count(2);n.get_by_role("link").first.click();q.wait_for_load_state();expect(q.locator("main h1")).to_be_visible();self.assertIn("/conditions-normality-clt-independence/",q.url)
    def test_arabic_lessons(self):
        q=self.page
        for u in LESSONS:
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),100,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u);self.assertNotIn("\\(",q.locator("main").inner_text())
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            q.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.getBoundingClientRect().width<=300)"))
    def test_case_study(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+CS);self.assertEqual(q.locator("main .clab-tabs").count(),7);self.assertEqual(q.locator("main .clab-tabs [role=tab]").count(),14);q.locator("main .clab-tabs [role=tab]").nth(1).click();expect(q.locator('main .clab-tabs [data-lang="py"] pre').first).to_be_visible();self.assertEqual(q.locator("main svg circle").count(),6);self.fit(320)
            for h in q.locator("main a[download]").evaluate_all("e=>e.map(x=>x.getAttribute('href'))"):self.assertEqual(self.ctx.request.get(self.origin+h).status,200,h)
    def test_validation_lab(self):
        q=self.page;self.visit(L44);status=q.locator("#esa-valid-status");cells=lambda:q.locator("#esa-valid-table td").all_inner_texts()
        self.assertEqual(cells()[:4],["1.000","0.250","0.041","1.291"]);expect(status).to_contain_text("in 86.7% of them");self.assertEqual(q.locator("#esa-valid-plot circle").count(),50);self.assertEqual(q.locator("#esa-valid-bars rect").count(),24);self.fit(320)
        q.locator("#esa-valid-a").fill("0");q.locator("#esa-valid-c").fill("-1");q.locator("#esa-valid-c").press("Tab");self.assertEqual(cells()[1],"0.360");expect(status).to_contain_text("in 12.9% of them");expect(status).to_contain_text("0.50 × prediction")
        q.locator("#esa-valid-m").fill("5");q.locator("#esa-valid-m").press("Tab");expect(status).to_contain_text("Enter 10 to 400");self.assertEqual(cells(),[]);q.locator("#esa-valid-reset").click();self.assertEqual(cells()[3],"1.291")
        q.locator("#esa-valid-new").click();self.assertEqual(q.locator("#esa-valid-seed").input_value(),"158");self.assertEqual(cells()[3],"1.291")
        for k in ("n","m","d","a","c","seed"):self.assertTrue(q.locator("#esa-valid-"+k).evaluate("e=>e.labels.length===1&&e.labels[0].textContent.trim().length>3"))
        self.assertGreater(q.locator("main mjx-container").count(),60);self.assertEqual(self.ctx.request.get(self.origin+"/images/courses/regression/lesson-4-4-fig1.png").status,200)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
