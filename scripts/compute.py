import json, os
D = os.path.dirname(os.path.abspath(__file__))
careers = json.load(open(f"{D}/careers.json"))
champs = json.load(open(f"{D}/champs.json"))  # season -> driverId

def is_indy(r):
    return r["Circuit"]["circuitId"] == "indianapolis" and int(r["season"]) <= 1960

rows = []
for did, races in careers.items():
    seen = {}
    for r in races:
        if is_indy(r):
            continue
        k = (int(r["season"]), int(r["round"]))
        won = any(x["position"] == "1" for x in r["Results"])
        if k in seen:
            seen[k]["won"] = seen[k]["won"] or won
        else:
            seen[k] = {"date": r["date"], "name": r["raceName"], "won": won,
                       "drv": r["Results"][0]["Driver"]}
    order = sorted(seen)
    wins = [i + 1 for i, k in enumerate(order) if seen[k]["won"]]
    if not wins:
        continue  # Indy-500-only winners
    drv = seen[order[0]]["drv"]
    f, l = seen[order[0]], seen[order[-1]]
    fw, lw = seen[order[wins[0] - 1]], seen[order[wins[-1] - 1]]
    rows.append({
        "id": did,
        "driver": f'{drv["givenName"]} {drv["familyName"]}',
        "titles": sorted(int(y) for y, c in champs.items() if c == did),
        "nationality": drv["nationality"],
        "first_race": 1, "first_win": wins[0], "last_win": wins[-1], "last_race": len(order),
        "wins": len(wins),
        "win_races": wins,
        "first_race_label": f'{order[0][0]} {f["name"]}',
        "first_win_label": f'{order[wins[0]-1][0]} {fw["name"]}',
        "last_win_label": f'{order[wins[-1]-1][0]} {lw["name"]}',
        "last_race_label": f'{order[-1][0]} {l["name"]}',
        "first_season": order[0][0], "last_season": order[-1][0],
        "dob": drv.get("dateOfBirth"),
        "dates": [f["date"], fw["date"], lw["date"], l["date"]],
        "win_dates": [seen[order[i - 1]]["date"] for i in wins],
    })

latest = max(r["last_season"] for r in rows)
for r in rows:
    r["active"] = r["last_season"] == latest
rows.sort(key=lambda r: -r["last_race"])
meta = [{"label": "compute.py", "value": open(__file__).read(), "type": "code", "lang": "python"},
        {"label": "Input", "value": "Jolpica (Ergast) F1 API: results/1 and drivers/{id}/results for every winner"}]
json.dump({"rows": rows, "meta": meta}, open(f"{D}/f1_winners.json", "w"))
print(len(rows), "drivers")
for r in rows[:5]: print(r["driver"], r["first_win"], r["last_win"], r["last_race"], r["wins"])
