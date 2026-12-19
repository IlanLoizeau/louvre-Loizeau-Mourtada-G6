from utils import *
from main import *
import json
import time

def txt_im(x):
    y = x.split(" ")
    for i in range(len(y)):
        if y[i] == ".":
            print(y[i], end=" ")
            time.sleep(1.2)
        else:
            print(y[i], end=" ")
            time.sleep(0.3)


def _charger_enigme(id):
    with open(chemin("enigmes.json"),"r", encoding= "utf-8") as f:
        enigmes = json.load(f)
        found = False
        for enigme in enigmes :
            if enigme["id"]==id:
                found = True
                return enigme

        if found == False:
            return {}


# ex d'usage de la fonction
# E = _charger_enigme("E04")
# print(E)

def _normaliser(txt):
    accents = {
        'à': 'a', 'â': 'a', 'ä': 'a',
        'é': 'e', 'è': 'e', 'ê': 'e', 'ë': 'e',
        'î': 'i', 'ï': 'i',
        'ô': 'o', 'ö': 'o',
        'ù': 'u', 'û': 'u', 'ü': 'u',
        'ÿ': 'y',
        'ç': 'c'
    }
    txt = txt.strip()
    txt = txt.lower()


    for c in txt:
        if c in list(accents.keys()):
            txt=txt.replace(c,accents[c])
    return txt


def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print("")
    print(enigme["titre"])
    time.sleep(0.5)
    print(enigme["question"])
    c = 0
    while c < 3:
        r = input("Saisir le code d'accès : ")
        if r == str(enigme["reponse"]):
            detective["score"] += 10
            return True
        else:
            c += 1

    detective["score"] += -10
    return False

def mots_cles(detective):
    print("")
    enigme = _charger_enigme("E02")
    txt_im(enigme["titre"])
    time.sleep(0.5)
    txt_im(enigme["texte"])
    txt_im("Trouvez le mot clé : ")
    print("")
    c = 0
    while c < 3:
        r = input("Saisir le mot clé : ")
        if r == _normaliser(enigme["reponse"]):
            detective["score"] += 10
            return True
        else:
            c += 1
            detective["score"] += -2

    txt_im("La bonne réponse était : ", _normaliser(enigme["reponse"]))
    return False

#def incoherence():
    print("")
    enigme = _charger_enigme("E03")
    a finir plus tard

#def horaires(detective):S