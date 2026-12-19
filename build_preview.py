import json
from pathlib import Path
root = Path(__file__).resolve().parent
template = (root / "preview-template.html").read_text(encoding="utf-8")
data = json.loads((root / "playbook.json").read_text(encoding="utf-8"))
out = root
out.mkdir(exist_ok=True)
(out / "index.html").write_text(template.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")), encoding="utf-8")
