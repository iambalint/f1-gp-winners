"""Fill scripts/template.html with data/f1_winners.json and write index.html."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(f"{ROOT}/data/f1_winners.json"))["rows"]
last = max(r["last_season"] for r in rows)
last_race = next(r["last_race_label"] for r in rows if r["last_season"] == last)
t = open(f"{ROOT}/scripts/template.html").read()
t = t.replace("__DATA__", json.dumps(rows, ensure_ascii=False)).replace("__LAST__", str(last)).replace("__LASTRACE__", last_race)
open(f"{ROOT}/index.html", "w").write(t)
print("index.html built:", len(rows), "drivers, through the", last_race)
