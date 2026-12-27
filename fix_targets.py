import json

with open("src/targets_netflix_95_unfiltered.json") as f:
  n95 = json.load(f)

with open("src/dictionary.json") as f:
  dic = set(json.load(f))

new_n95 = []
excluded = []
for w in n95:
  if w in dic:
    new_n95.append(w)
  else:
    excluded.append(w)

with open("src/targets_netflix_95.json", "w") as f:
  json.dump(new_n95, f, indent=4)
