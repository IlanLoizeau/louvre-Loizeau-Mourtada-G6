from utils import *
from indices import *
import random as temoin
"""
pour les visiteurs : [
  {"code": "V01", "nom": "Arsène Lupin", "role": "guide du musée"},
  {"code": "V02", "nom": "Fantômas", "role": "mécène anonyme"},
  {"code": "V03", "nom": "Carmen Sandiego", "role": "experte en art"},
  {"code": "V04", "nom": "Catwoman", "role": "collectionneuse"},
  {"code": "V05", "nom": "Rocambole", "role": "journaliste"},
  {"code": "V06", "nom": "Raffles", "role": "antiquaire"},
  {"code": "V07", "nom": "Vautrin", "role": "historien"}
]

pour les employés : [
  {"code": "E01", "nom": "Indiana Jones", "role": "chef de la sécurité"},
  {"code": "E02", "nom": "Tintin", "role": "garde de nuit"},
  {"code": "E03", "nom": "Lara Croft", "role": "conservatrice"},
  {"code": "E04", "nom": "Sherlock Holmes", "role": "responsable des réserves"},
  {"code": "E05", "nom": "Phileas Fogg", "role": "régisseur des salles"}
]

"""
def trouver_personne(code):
    new, new2 = charger_fichier("visiteurs.json"), charger_fichier("employes.json")
    for i in new:
        if i["code"] == code:
            return ("visiteur", i["nom"], i["role"])
    for i in new2:
        if i["code"] == code:
            return ("employe", i["nom"], i["role"])
    return (None, None, None)
"""
pour les visiteurs : [
  {"code": "V01", "nom": "Arsène Lupin", "role": "guide du musée"},
  {"code": "V02", "nom": "Fantômas", "role": "mécène anonyme"},
  {"code": "V03", "nom": "Carmen Sandiego", "role": "experte en art"},
  {"code": "V04", "nom": "Catwoman", "role": "collectionneuse"},
  {"code": "V05", "nom": "Rocambole", "role": "journaliste"},
  {"code": "V06", "nom": "Raffles", "role": "antiquaire"},
  {"code": "V07", "nom": "Vautrin", "role": "historien"}
]

pour les employés : [
  {"code": "E01", "nom": "Indiana Jones", "role": "chef de la sécurité"},
  {"code": "E02", "nom": "Tintin", "role": "garde de nuit"},
  {"code": "E03", "nom": "Lara Croft", "role": "conservatrice"},
  {"code": "E04", "nom": "Sherlock Holmes", "role": "responsable des réserves"},
  {"code": "E05", "nom": "Phileas Fogg", "role": "régisseur des salles"}
]

"""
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
    print("témoignage obtenu :", temcod[0][statu][select])
    if statu == "coupable":
        print("microattitude = ", attcoup)
    else:
        print("microattitude = ", attino)
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
    if len(contexte["interroges"]) == 1:
        detective["score"] += 5
    if info[0] == "visiteur":
        if code not in detective["suspects_identifies"]:
            detective["suspects_identifies"].append(code)
