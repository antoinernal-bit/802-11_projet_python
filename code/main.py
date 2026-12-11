import gzip
import json

with gzip.open(r"../cadastre-07221-parcelles.json.gz", "rt", encoding="utf-8") as f:
    data = json.load(f)
    print(data)