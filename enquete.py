from utils import *
from indices import _cibles
import random as temoin
def trouver_personne(code):
    new, new2 = charger_fichier("visiteurs.json"), charger_fichier("employes.json")
    for i in new:
        if i["code"] == code:
            return ("visiteur", i["nom"], i["role"])
    for i in new2:
        if i["code"] == code:
            return ("employe", i["nom"], i["role"])
    return (None, None, None)
def interroger(detective, code, verite, contexte):
    info = trouver_personne(code)
    tem = charger_fichier("temoignages.json")
    temcod= []
    for i in tem:
        if i["code"] == code:
            temcod.append(i)
    implique = _cibles(info[-1], verite)[0]
    if code in implique:
        statu = "coupable"
    else:
        statu = "innocent"
    attino, attcoup = "calme", "nerveux"
    select = temoin.randint(0, len(temcod[0][statu])-1)
    check = temoin.randint(1, 10)
    if check <= 3:
        attino, attcoup = "nerveux", "calme"
    print("  {} déclare : « {} »".format(temcod[0]["nom"], temcod[0][statu][select]))
    if statu == "coupable":
        micro = attcoup
    else:
        micro,statu = attino, "témoin"
    print(" Micro-attitude : le {} est {} et répond avec précision.".format(statu, micro))
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
    if len(contexte["interroges"]) == 1:
        detective["score"] += 5
    if info[0] == "visiteur":
        if code not in detective["suspects_identifies"]:
            detective["suspects_identifies"].append(code)
