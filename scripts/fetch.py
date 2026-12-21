import json, time, urllib.request, sys, os

BASE = "https://api.jolpi.ca/ergast/f1"
OUT = os.path.dirname(os.path.abspath(__file__))

def get(url):
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "f1-chart-script"})
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.load(r)
            time.sleep(0.3)
            return d
        except Exception as e:
            print("retry", url, e, file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(url)

def paged(path):
    races, off = [], 0
    while True:
        d = get(f"{BASE}/{path}?limit=100&offset={off}")["MRData"]
        races += d["RaceTable"]["Races"]
        off += 100
        if off >= int(d["total"]):
            return races

winners = paged("results/1/")
json.dump(winners, open(f"{OUT}/winners.json", "w"))
ids = sorted({r["Results"][0]["Driver"]["driverId"] for r in winners})
print(len(winners), "races,", len(ids), "winners")

careers = {}
for i, did in enumerate(ids):
    careers[did] = paged(f"drivers/{did}/results/")
    print(i, did, len(careers[did]), flush=True)
json.dump(careers, open(f"{OUT}/careers.json", "w"))

champs = {}
for y in range(1950, int(winners[-1]["season"]) + 1):
    L = get(f"{BASE}/{y}/driverstandings/1/")["MRData"]["StandingsTable"]["StandingsLists"]
    champs[y] = L[0]["DriverStandings"][0]["Driver"]["driverId"] if L else None
json.dump(champs, open(f"{OUT}/champs.json", "w"))
