from utils import *
import json
def _lire_personnages(nom_fichier):
    with open(chemin(nom_fichier), "r" ,encoding= "utf-8") as f1:
        t1 = ()
        t2 = []
        l=json.load(f1)
    for i in range(len(l)):
        t1 =(l[i]["code"], l[i]['nom'],l[i]['role'])
        t2.append(t1)
    return tuple(t2)

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}
for code, nom, role in VISITEURS + EMPLOYES:
    CODES[code] = nom

print(VISITEURS)
print(EMPLOYES)
print(CODES)