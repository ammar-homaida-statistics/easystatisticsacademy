"""Batch #162: corrected Applied Statistics lessons, Arabic regression Lessons 3.4 to 3.6 with three labs, software guide 8, Applied Statistics
summary and the related-lessons block in three more sections; at 320 and 375 px."""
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
M3="/courses/regression/module-3/";AP="/applied-statistics/";G8="/software/before-after-control/";SM=AP+"summary/"
LESSONS=[M3+s+"/" for s in ("unequal-variances","correlated-errors","multicollinearity")]
CHANGED=[AP+s+"/" for s in ("common-mistakes/overinterpretation-of-results","practice/practical-vs-statistical-significance","practice/understanding-limitations","practice/context-and-domain-knowledge","assumptions/common-assumptions","assumptions/why-assumptions-matter","effect-sizes/statistical-vs-practical-significance")]
# Pages with long titles in the related-lessons block, one or more per section.
BLOCK=["/foundations/statistical-thinking-vs-deterministic-thinking/","/foundations/random-error-vs-systematic-error/","/foundations/how-all-of-this-fits-together/","/foundations/binary-data/","/descriptive/spread/interquartile-range/","/descriptive/tabular-summaries/frequency-tables/","/descriptive/visualization/boxplots/","/descriptive/reporting/association-not-causation/","/descriptive/data-variables/nominal-vs-ordinal/",AP+"method-selection/common-tests/",AP+"common-mistakes/multiple-comparisons-problem/",AP+"effect-sizes/direction-and-strength/",AP+"practice/decisions-under-uncertainty/"]
BOTH=CHANGED+LESSONS+[G8,SM]+BLOCK+[M3,"/courses/regression/","/software/",AP,"/software/logistic-regression/","/modeling/multiple-regression/dummy-variables/"]
OTHER=["/ar/","/courses/","/learning-paths/","/ar/learning-paths/","/ar"+M3+"influential-cases/"]

PAGES={"":2,"/ar":2}

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser162(unittest.TestCase):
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
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):
                    self.check(p+u);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar" if p else "en")
                    if p:expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_corrected_sentences(self):
        for u,want in ((CHANGED[0],"66% is not the share of patients who benefit"),("/ar"+CHANGED[0],"ليست نسبة المرضى المستفيدين"),(CHANGED[1],"An interval from −8 to 2"),(CHANGED[2],"15 ÷ 7.5 = 2.0"),("/ar"+CHANGED[2],"فهاتان القيمتان كافيتان أيضًا"),(CHANGED[3],"the same sensitivity and specificity in both settings"),(CHANGED[4],"Chi-square tests for counts"),(CHANGED[5],"only about 0.4% of studies"),(CHANGED[6],"It is about 8%.")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()),u)
    def test_arabic_lessons(self):
        q=self.page
        for u in LESSONS:
            self.visit(u);n=q.locator("main mjx-container").count();self.assertGreater(n,60,u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertEqual(q.locator("main mjx-container").count(),n,u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u);self.assertNotIn("\\(",q.locator("main").inner_text())
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            q.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.getBoundingClientRect().width<=300)"))
    def test_labs_in_arabic(self):
        """Same numbers in both languages; messages, labels and the error text are Arabic."""
        q=self.page
        for u,i,cells,field,bad,words in ((LESSONS[0],"wls",12,"a","9",("مقارنةً بعدم وجود أوزان","أدخل أسين")),(LESSONS[1],"corr",8,"n","41",("الخطأ المعياري المعتاد هو","أدخل ارتباطًا")),(LESSONS[2],"colle",16,"r","2",("عامل تضخم التباين","أدخل ارتباطًا"))):
            got=[]
            for p in ("","/ar"):
                self.visit(p+u);td=lambda:[x.strip("\u2066\u2069") for x in q.locator("#esa-%s-table td"%i).all_inner_texts()];st=q.locator("#esa-%s-status"%i);a=td();self.assertEqual(len(a),cells,u);t=st.inner_text()+q.locator("#esa-%s-chart"%i).get_attribute("aria-label")+q.locator("#esa-%s-chart"%i).text_content()+" ".join(q.locator("#esa-%s-table th"%i).all_inner_texts());self.fit(320)
                q.locator("#esa-%s-new"%i).click();b=td();f=q.locator("#esa-%s-%s"%(i,field));f.fill(bad);f.press("Tab");e=st.inner_text();self.assertEqual(q.locator("#esa-%s-table > *, #esa-%s-chart > *"%(i,i)).count(),0);q.locator("#esa-%s-reset"%i).click();self.assertEqual(td(),a);got.append((a,b))
            self.assertEqual(got[0],got[1],u);self.assertNotRegex((t+e).replace("GLS",""),r"[A-Za-z]{2,}");self.assertIn(words[0],t);self.assertIn(words[1],e)
    def test_guide(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+G8);self.assertEqual(q.locator(".clab-tabs").count(),5);box=q.locator(".clab-tabs").nth(2);box.get_by_role("tab",name="Python").click();expect(box.locator("pre.python")).to_be_visible();expect(box.locator("pre.r")).to_be_hidden();expect(box.locator("pre.clab-output").nth(1)).to_contain_text("11.327")
            for f in ("reading.csv","before-after-control.R","before-after-control.py"):self.assertEqual(self.ctx.request.get(self.origin+G8+f).status,200,f)
    def test_summary_prints_on_two_pages(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+SM);expect(q.locator("#esa-print-summary")).to_be_visible();self.assertLessEqual(len(re.findall(rb"/Type\s*/Page[^s]",q.pdf(prefer_css_page_size=True))),PAGES[p],p)
    def test_related_block(self):
        q=self.page
        for u in BLOCK:
            for p in ("","/ar"):
                self.visit(p+u);a=q.locator(".esa-related li a");self.assertEqual(a.count(),2,p+u);self.assertEqual(len(set(a.all_inner_texts())),2)
                for h in a.evaluate_all("e=>e.map(x=>x.getAttribute('href'))"):self.assertEqual(self.ctx.request.get(self.origin+h).status,200,h)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
