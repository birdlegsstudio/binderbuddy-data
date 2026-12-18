"""Build decks.json for Binder Buddy from tools/extract.js output.

Usage: python3 tools/build_decks.py raw.json picks.json decks.json "Standard (Temporal Forces – Delta Reign)"
picks.json: [{"tournament": 587, "place": 1, "name": "Basic Box (Mega Kangaskhan)",
              "event": "Las Vegas Regional", "date": "2026-12-03"}, ...]
Checks every deck is exactly 60 cards and names are unique; refuses to write otherwise.
"""
import json, sys, datetime

raw, picks_path, out_path, fmt = sys.argv[1:5]
tours = {t["id"]: t for t in json.load(open(raw))}
picks = json.load(open(picks_path))

def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1:'st',2:'nd',3:'rd'}.get(n % 10, 'th')}"

decks, names = [], set()
for p in picks:
    deck = next(d for d in tours[p["tournament"]]["decks"] if d["place"] == p["place"])
    parts = {"pokemon": [], "trainer": [], "energy": []}
    for c in deck["cards"]:
        parts[c["type"]].append(f'{c["count"]} {c["name"]} {c["set"]} {c["number"]}')
    total = sum(c["count"] for c in deck["cards"])
    assert total == 60, f'{p["name"]}: {total} cards'
    assert p["name"] not in names, f'duplicate name {p["name"]}'
    names.add(p["name"])
    cnt = lambda key: sum(int(l.split()[0]) for l in parts[key])
    text = (f"Pokémon: {cnt('pokemon')}\n" + "\n".join(parts["pokemon"]) +
            f"\nTrainer: {cnt('trainer')}\n" + "\n".join(parts["trainer"]) +
            f"\nEnergy: {cnt('energy')}\n" + "\n".join(parts["energy"]))
    pretty = datetime.date.fromisoformat(p["date"]).strftime("%b %-d, %Y")
    decks.append({"name": p["name"], "note": f'{ordinal(p["place"])} place, {p["event"]} ({pretty})',
                  "place": p["place"], "date": p["date"], "list": text})

assert 8 <= len(decks) <= 20, f"{len(decks)} decks"
today = datetime.date.today().strftime("%b %-d, %Y")
json.dump({"version": 1, "updated": today, "format": fmt, "source": "Limitless TCG", "decks": decks},
          open(out_path, "w"), ensure_ascii=False, indent=1)
print(f"wrote {len(decks)} decks")
