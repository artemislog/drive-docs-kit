"""Create a private copy from a local JSON array. Never upload the result."""
from pathlib import Path
import json
import re
import sys

def build(data):
    if not isinstance(data, list) or not data:
        raise ValueError("資料の配列が必要です")
    for i, row in enumerate(data, 1):
        if not isinstance(row, dict) or set(row) != {"title","summary","category","tags","url"}:
            raise ValueError(f"{i}件目の項目を確認")
        if not all(isinstance(row[k], str) and row[k].strip() for k in ("title","summary","category")):
            raise ValueError(f"{i}件目の文字列を確認")
        if not isinstance(row["tags"], list) or not all(isinstance(t,str) for t in row["tags"]):
            raise ValueError(f"{i}件目のタグを確認")
        if not re.fullmatch(r"https://(docs|drive)\.google\.com/[a-zA-Z0-9_/?=&.%#-]+",row["url"]):
            raise ValueError(f"{i}件目のURLを確認")
    raw = json.dumps(data,ensure_ascii=False).replace("<",r"\u003c")
    template = Path(__file__).with_name("index.html").read_text("utf-8")
    start = template.index('type="application/json">') + len('type="application/json">')
    return template[:start] + raw + template[template.index("</script>",start):]

if __name__ == "__main__":
    if len(sys.argv)!=3:
        sys.exit("python build.py private.json private.html")
    result = build(json.loads(Path(sys.argv[1]).read_text("utf-8-sig")))
    with Path(sys.argv[2]).open("x",encoding="utf-8") as out:
        out.write(result)
