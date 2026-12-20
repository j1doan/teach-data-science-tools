"""Open every web page in headless Edge, click every demo button and report script errors."""
import re, subprocess, sys, tempfile
from pathlib import Path

EDGE = next(Path("C:/Program Files (x86)/Microsoft/Edge/Application").glob("msedge.exe"))
HOOK = "<head><script>window.__errs=[];window.onerror=(m,s,l)=>__errs.push(m+' @'+l)</script>"
PROBE = """<script>
addEventListener('load',()=>{try{
 for(const b of document.querySelectorAll('.demo button,.demo .chips button,.demo [data-click],.check-btn')){try{b.click()}catch(e){__errs.push('click '+b.textContent+': '+e.message)}}
 for(const i of document.querySelectorAll('.demo input:not([type=checkbox]),.demo select,.demo textarea')){try{i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){__errs.push('input: '+e.message)}}
}catch(e){__errs.push('probe '+e.message)}
const p=document.createElement('pre');p.id='errs';p.textContent='ERRS:'+JSON.stringify(__errs);document.body.append(p)});
</script></body>"""

def check(path):
    t = Path(tempfile.mkdtemp()) / path.name
    t.write_text(path.read_text(encoding="utf8").replace("<head>", HOOK).replace("</body>", PROBE), encoding="utf8")
    (t.parent / "style.css").write_text("", encoding="utf8")
    r = subprocess.run([str(EDGE), "--headless", "--disable-gpu", "--virtual-time-budget=4000", "--dump-dom", t.as_uri()],
                       capture_output=True, timeout=60)
    m = re.search(r"ERRS:(\[.*?\])", r.stdout.decode("utf8", "replace"))
    return m[1] if m else "NO PROBE OUTPUT"

if __name__ == "__main__":
    pages = [Path(a) for a in sys.argv[1:]] or sorted(Path(__file__).resolve().parent.parent.glob("web/w*.html"))
    bad = 0
    for p in pages:
        e = check(p)
        print(p.name, e)
        bad += e != "[]"
    sys.exit(bad)
