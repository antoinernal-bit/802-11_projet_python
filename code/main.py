import json

with open(r"../cadastre-07221-parcelles.json", 'r') as fichier_json:
    data = json.load(fichier_json)
    print(data)