import json
import sys
from pathlib import Path

ROOT = Path(r"C:\OSPanel\domains\chinabuy.local")
sys.path.insert(0, str(ROOT / "tools"))
from product_queries import query_for

data = json.loads((ROOT / "assets" / "js" / "data.js").read_text(encoding="utf-8").split("=", 1)[1].strip().rstrip(";"))
products = data["products"]

groups = []
for index in range(0, len(products), 4):
    chunk = products[index:index + 4]
    ids = [int(p["id"]) for p in chunk]
    queries = [query_for(p["title"], p["category_id"]) for p in chunk]
    while len(queries) < 4:
        queries.append("empty light gray background")
    prompt = (
        "A clean 2x2 grid of four separate e-commerce product photos on identical light gray studio backgrounds. "
        f"Top-left: {queries[0]}. Top-right: {queries[1]}. "
        f"Bottom-left: {queries[2]}. Bottom-right: {queries[3]}. "
        "Each product centered in its own quadrant, soft shadows, no text, no borders, no people, catalog photography"
    )
    groups.append({
        "index": len(groups) + 1,
        "ids": ids,
        "titles": [p["title"] for p in chunk],
        "queries": queries,
        "prompt": prompt,
    })

out = ROOT / "tools" / "photo-groups.json"
out.write_text(json.dumps(groups, ensure_ascii=False, indent=2), encoding="utf-8")
print("groups:", len(groups))
for group in groups[:3]:
    print(group["index"], group["ids"], group["titles"])
    print(group["prompt"])
