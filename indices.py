from utils import *
from personnages import *
def choisir_indices(type_affaire):
    new= ["I01", "I02", "I03", "I04", "I04", "I05", "I06", "I07"]
    if type_affaire.lower() == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    if type_affaire.lower() == "mise_en_scene":
        new.append("I08")
    return new

def _cibles(role, verite):
    implique, innocente = [], []
    if role.lower() == "contournement_alarme" or role.lower() == "temoignage_contradictoire":
        if verite["complice"] is not None:
            implique.append(verite["complice"])
        else:
            implique.append(verite["coupable_principal"])
    if role.lower() == "emprunte_gants" or role.lower() == "chronologie_trou":
        implique.append(verite["coupable_principal"])
    if role.lower() == "extrait_camera":
        implique.append(verite["coupable_principal"])
    if role.lower() == "mise_en_scene":
        implique.append(verite["innocente"])
    if role.lower() == "alibi_solide":
        new = charger_fichier("visiteurs.json")
        for i in new:
            innocente.append(i["code"])
    if role.lower() == "faux_vol":
        new = charger_fichier("visiteurs.json")
        for i in new:
            innocente.append(i["code"])
    return implique, innocente
"""
detective = {
 "nom": "Warne",
 "chapitre": 4,
 "score": 25,
 "suspects_identifies": ["V01", "V03", "V05"],
 "indices_trouves": ["I01", "I03", "I04", "I05"]
}
verite = {
 "coupable_principal": "V04",
 "complice": "E02",
 "type_affaire": "voleur_complice",
 "innocente": None,
 "vol_au_depart": 20600000,
 "scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
 "V05": 21, "V06": 9, "V07": 28, "E01": 15,
 "E02": 23, "E03": 8, "E04": 19, "E05": 11
 } }
"""
def cartes_trouvees(detective, verite):
    new = charger_fichier("indices.json")
    ind = []
    for i in new:
        if i["id"] in detective["indices_trouves"]:
            ind.append(i)
    res = []
    for i in ind:
        dico = {}
        dico["id"] = i["id"]
        dico["titre"] = i["titre"]
        dico["texte"] = i["texte"]
        dico["role"] = i["role"]
        dico["les impliqués"], dico["les innocents"] = _cibles(i["role"], verite)
        res.append(dico)
    return res
"""
detective = {
 "nom": "Warne",
 "chapitre": 4,
 "score": 25,
 "suspects_identifies": ["V01", "V03", "V05"],
 "indices_trouves": ["I01", "I03", "I04", "I05"]
}"""
def analyser(detective, verite):
    scores = {}
    new = cartes_trouvees(detective, verite)
    for i in verite["scores_de_base"].keys():
        scores[i] = verite["scores_de_base"][i]
    for i in new:
        for j in i["les impliqués"]:
            if scores[j] < 100:
                scores[j] += 15
            if scores[j] >= 100:
                scores[j] = 100
        for j in i["les innocents"]:
            if scores[j] > 0:
                scores[j] -= 20
            if scores[j] < 0:
                scores[j] = 0
        detective["hypotheses"] = []

    return scores
detective = {
 "nom": "Warne",
 "chapitre": 4,
 "score": 25,
 "suspects_identifies": ["V01", "V03", "V05"],
 "indices_trouves": ["I01", "I03", "I04", "I05"]}
verite = {"coupable_principal": "V04",
 "complice": "E02",
 "type_affaire": "voleur_complice",
 "innocente": None,
 "vol_au_depart": 20600000,
 "scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
 "V05": 21, "V06": 9, "V07": 28, "E01": 15,
 "E02": 23, "E03": 8, "E04": 19, "E05": 11
 } }
print(analyser(detective, verite))
def afficher_cartes(detective, verite):
    new = cartes_trouvees(detective, verite)
    for i in new:
        print(i)

def afficher_scores(scores):
    new = trier(scores)
    for i in new:
        print(i[0])