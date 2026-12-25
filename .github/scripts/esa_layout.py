"""Shared by the batch tests. Since batch #139 the layout writes the language links of every bilingual page from
_data/translations.yml. Older tests look for one branch per pair in the layout; layout_text() returns the layout with the generated
block written out in that form, so each of those tests still fails if its pair is missing, duplicated or has a wrong address."""
import re
from pathlib import Path

START='  {% assign esa_translation = site.data.translations | where: "id", page.translation_pair | first %}\n'
LINKS=('  <link rel="alternate" hreflang="en" href="{{ site.url }}{{ esa_translation.en }}" />\n'
       '  <link rel="alternate" hreflang="ar" href="{{ site.url }}{{ esa_translation.ar }}" />\n')

def pairs(root):
    data=(Path(root)/"_data/translations.yml").read_text(encoding="utf-8")
    return re.findall(r"^- id: (\S+)\n  en: (\S+)\n  ar: (\S+)$",data,re.M)

def layout_text(root):
    text=(Path(root)/"_layouts/default.html").read_text(encoding="utf-8")
    if text.count(START)!=1 or text.count(LINKS)!=1:raise AssertionError("the layout no longer writes the language links from _data/translations.yml")
    rows=sorted(pairs(root),key=lambda r:r[0]=="classical-tests-hub")  # the hub was always the last branch
    out="".join('  {%% %s page.translation_pair == "%s" %%}\n  <link rel="alternate" hreflang="en" href="{{ site.url }}%s" />\n'
                '  <link rel="alternate" hreflang="ar" href="{{ site.url }}%s" />\n'%("elsif" if i else "if",*r) for i,r in enumerate(rows))
    return text.replace(LINKS,out+"  {% endif %}\n")
