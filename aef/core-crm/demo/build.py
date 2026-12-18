"""Concatenate src/ into one self-contained index.html."""
from pathlib import Path

d = Path(__file__).parent / "src"
shell = (d / "shell.html").read_text()
css = (d / "style.css").read_text()
js = "\n".join((d / f).read_text() for f in ["data.js","data2.js", "views.js", "views2.js", "views3.js", "setup.js", "main.js"])
out = shell.replace("/*CSS*/", css).replace("/*JS*/", js)
(Path(__file__).parent / "index.html").write_text(out)
print(len(out), "bytes")
