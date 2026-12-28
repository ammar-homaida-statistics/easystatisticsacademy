"""Batch #140: serve a pinned copy of MathJax to the browser tests.

The pages load MathJax from cdn.jsdelivr.net. The tests' own "https://**" route does not match that address, so every browser job
depended on the network and on whatever version the CDN served. When ESA_MATHJAX_DIR names an unpacked mathjax package, every
browser context answers requests for mathjax@3 (pages use mathjax@3.2.2 since batch #146) from that folder. Test files and pages are unchanged. Python imports this module by
itself because the workflow puts its folder on PYTHONPATH; without ESA_MATHJAX_DIR it does nothing.
"""
import os
import re
import sys
from pathlib import Path

URL = re.compile(r"^https://cdn\.jsdelivr\.net/npm/mathjax@3(?:\.2\.2)?/(es5/[A-Za-z0-9_./-]+)$")
TYPES = {".js": "application/javascript", ".json": "application/json", ".woff": "font/woff"}


def answer(route):
    root = Path(os.environ["ESA_MATHJAX_DIR"]).resolve()
    file = (root / URL.match(route.request.url)[1]).resolve()
    if root not in file.parents or not file.is_file():
        route.fulfill(status=404, body="")
        return
    route.fulfill(status=200, body=file.read_bytes(), headers={
        "content-type": TYPES.get(file.suffix, "application/octet-stream"),
        "access-control-allow-origin": "*", "x-esa-pinned": "1"})


def install():
    try:
        from playwright.sync_api import Browser
    except ImportError:  # for example in the pip command that installs Playwright
        return
    if not (Path(os.environ["ESA_MATHJAX_DIR"]) / "es5" / "tex-mml-chtml.js").is_file():
        sys.stderr.write("ESA_MATHJAX_DIR has no es5/tex-mml-chtml.js\n")
        os._exit(1)  # an exception here would only be printed and ignored

    def pinned(create):
        def wrapper(self, *args, **kwargs):
            made = create(self, *args, **kwargs)
            made.route(URL, answer)  # routes added later by a test are asked first
            return made
        return wrapper

    Browser.new_context = pinned(Browser.new_context)
    Browser.new_page = pinned(Browser.new_page)


if os.environ.get("ESA_MATHJAX_DIR"):
    install()
