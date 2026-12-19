"""Fill the Words exercise in practice/index.html with the lesson vocabulary.

Run after adding a lesson:  python _build/build_practice.py
It reads the VOCAB list from every build_l*.py (without running the page build)
and writes it between the /*WORDS*/ and /*END*/ markers in practice/index.html.
"""
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "practice" / "index.html"


def vocab_from(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    out = []
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AugAssign)):
            t = node.targets[0] if isinstance(node, ast.Assign) else node.target
            name = t.attr if isinstance(t, ast.Attribute) else getattr(t, "id", "")
            if name == "VOCAB":
                if isinstance(node, ast.Assign):
                    out = []
                out += ast.literal_eval(node.value)  # VOCAB = [...] and VOCAB += [...]
    return out


words, seen = [], set()
for f in sorted((ROOT / "_build").glob("build_l*.py")) + [ROOT / "_build" / "build.py"]:
    for v in vocab_from(f):
        key, word, _ipa, pos, _lvl, cat, definition, greek, swedish = v[:9]
        if key in seen or not greek:
            continue
        seen.add(key)
        words.append([word, pos, definition, greek, swedish, cat, key])

src = APP.read_text(encoding="utf-8")
new = re.sub(r"/\*WORDS\*/.*?/\*END\*/",
             lambda m: "/*WORDS*/" + json.dumps(words, ensure_ascii=False) + "/*END*/", src, count=1, flags=re.S)
APP.write_text(new, encoding="utf-8", newline="\n")
print(f"{len(words)} words written to {APP}")
