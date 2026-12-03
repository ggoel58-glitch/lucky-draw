"""Builds the daily data.json.
Use: python3 make_data.py data.json "DD/MM/YYYY" "range text" "HH:MM" name1 name2 ...
Winner is picked with secrets.randbelow; the previous draw is moved into history.
Prints the winner name to stdout (used for the Vestige check and WhatsApp).
"""
import base64, json, secrets, sys, os

path, date, rng, hhmm, *names = sys.argv[1:]
names = [n.strip() for n in names if n.strip()]
assert names, "no names given"
d, m, y = date.split("/")
idx = secrets.randbelow(len(names))
s = str(idx)
w = base64.b64encode(bytes(ord(c) ^ ord(date[i % len(date)]) for i, c in enumerate(s))).decode()

old = {}
if os.path.exists(path):
    with open(path) as f:
        old = json.load(f)
hist = old.get("history", [])
# move the previous draw into history
if old.get("date") and old.get("names") and old["date"] != date and not any(h["date"] == old["date"] for h in hist):
    prev = old["names"]
    pi = int(bytes(b ^ ord(old["date"][i % len(old["date"])]) for i, b in enumerate(base64.b64decode(old["w"]))).decode())
    hist.append({"date": old["date"], "winner": prev[pi], "count": len(prev)})

out = {
    "date": date,
    "dateLabel": f"{date}",
    "spinAt": f"{y}-{m}-{d}T{hhmm}:00+05:30",
    "range": rng,
    "names": names,
    "w": w,
    "history": hist[-60:],
}
with open(path, "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(names[idx])
