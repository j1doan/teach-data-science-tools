import json, shutil, subprocess
from pathlib import Path
import pytest

JS = Path(__file__).parent / "web_parts" / "shared.js"
CASES = [  # (answer, key terms, expected grade)
    ("Hello from docker", ["Hello from Docker!"], "ok"),
    ("ValueError no ratings", ["ValueError: no ratings"], "ok"),
    ("Initalized empty Git", ["Initialized empty Git"], "close"),
    ("3 passed in 0.1s", ["2 passed"], "no"),
    ("2 passed in 0.1s", ["2 passed"], "ok"),
    ("date", ["data"], "no"),
    ("main", ["man"], "no"),
    ("tests", ["test_"], "ok"),
    ("", ["data"], "blank"),
    ("anything", None, "compare"),
]


@pytest.mark.skipif(not shutil.which("node"), reason="node not installed")
def test_fuzzy_grade():
    prog = ("globalThis.location={pathname:'x.html'};globalThis.document={};"
            + JS.read_text(encoding="utf8")
            + f";console.log(JSON.stringify({json.dumps(CASES)}.map(([a,t])=>grade(t?{{m:'t',t}}:{{m:'c'}},[a]))))")
    out = subprocess.run(["node", "-e", prog], capture_output=True, text=True, check=True).stdout
    assert json.loads(out) == [c[2] for c in CASES]
