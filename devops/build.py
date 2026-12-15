#!/usr/bin/env python3
"""Build the AEF DevOps & Copado guide: inserts src/*.js into src/template.html."""
from pathlib import Path
here = Path(__file__).resolve().parent
src = here / "src"
js = "\n".join((src / n).read_text(encoding="utf-8") for n in ("d1_learn.js", "d2_aef.js", "app.js"))
assert "</script" not in js.lower(), "JS must not contain a closing script tag"
tpl = (src / "template.html").read_text(encoding="utf-8")
assert tpl.count("/*@JS@*/") == 1
out = here / "AEF_Salesforce_DevOps_Copado_Implementation.html"
out.write_text(tpl.replace("/*@JS@*/", js), encoding="utf-8")
print(f"wrote {out.name} ({out.stat().st_size:,} bytes)")
