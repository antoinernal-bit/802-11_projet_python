import csv
import gzip
import json


parcelles = {}
nb_parcelles = {}

with open(r"data/Export_Parcelles_par_adresse SaintCierge.csv", 'r', encoding="utf-8") as fichier_csv:
    reader = csv.reader(fichier_csv, delimiter=';')

    l = 0   # Compteur de lignes

    for row in reader:
        l += 1
        if l == 1:
            continue    # Ignore la première ligne du csv
        
        # Formatage des identifiants de parcelles
        parcelle, proprio = row[2], row[7]
        parcelle = parcelle.split(' ')
        a, b = len(parcelle[1]), len(parcelle[2])
        parcelle = parcelle[0] + '0' * (5 - a) + parcelle[1] + '0' * (4 - b) + parcelle[2]

        # Noms des proprios par parcelle
        if parcelle not in parcelles.keys():
            parcelles[parcelle] = []
        parcelles[parcelle].append(proprio)

        # Nombre de parcelles par proprio
        if proprio not in nb_parcelles.keys():
            nb_parcelles[proprio] = 0
        nb_parcelles[proprio] += 1

    print(parcelles, nb_parcelles)




with gzip.open(r"data/cadastre-07221-parcelles.json.gz", "rt", encoding="utf-8") as fichier_json:
    data = json.load(fichier_json)
    print(data)