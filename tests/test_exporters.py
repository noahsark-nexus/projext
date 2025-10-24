
from pathlib import Path
from projext.exporters.markdown import to_markdown
from projext.exporters.json_exporter import to_json

import json


docs = [
    {
        "path": Path("src/main.py"),
        "size": 120,
        "mode": "full",
        "content": "print('hello')",
        "mime": "text/x-python",
    }
]

def test_to_markdown():
    md = to_markdown(docs, Path("src"))
    assert "# 🧩 Project Tree" in md
    assert "## 📁 ./" in md
    assert "### 📄 main.py" in md
    assert "```python" in md

def test_to_json():
    json_str = to_json(docs, Path("src"))
    data = json.loads(json_str)
    assert "documents" in data
    assert data["documents"][0]["metadata"]["source"] == "main.py"
