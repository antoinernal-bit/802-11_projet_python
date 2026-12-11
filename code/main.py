import gzip
import json
import csv

with gzip.open(r"../cadastre-07221-parcelles.json.gz", "rt", encoding="utf-8") as fichier_json:
    data = json.load(fichier_json)
    print(data)

with open(r"../Export_Parcelles_par_adresse SaintCierge.csv", 'r') as fichier_csv:
    reader = csv.reader(fichier_csv, delimiter=';')
    l = 0
    parcelles = {}
    for row in reader:
        l += 1
        if l == 1:
            continue
        parcelle, proprio = row[2], row[7]
        parcelle = parcelle.split(' ')
        a, b = len(parcelle[1]), len(parcelle[2])
        parcelle = parcelle[0] + '0' * (5 - a) + parcelle[1] + '0' * (4 - b) + parcelle[2]
        if parcelle not in parcelles.keys():
            parcelles[parcelle] = []
        parcelles[parcelle].append(proprio)
    print(parcelles)