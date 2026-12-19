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

def analyser(detective, verite):
    scores = {}
    new = cartes_trouvees(detective, verite)
    for i in verite["scores_de_base"].keys():
        scores[i] = verite["scores_de_base"][i]
    visi, e = {}, {}
    fich1, fich2 = charger_fichier("visiteurs.json"), charger_fichier("employes.json")
    for i in fich1:
        visi[i["code"]]= i["nom"]
    for i in fich2:
        e[i["code"]] = i["nom"]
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
    for i in scores:
        if i in visi:
            v = visi[i]
        else:
            v = e[i]
        if scores[i] >= 70:
            detective["hypotheses"].append("{} : très suspect - concentrez vos recherches".format(v))
        elif 45 <= scores[i] < 70:
            detective["hypotheses"].append("{} : suspect - il faut l'interroger en priorité".format(v))
        elif scores[i] <= 10:
            detective["hypotheses"].append("{} : quasiment innocenté".format(v))
    return detective

def afficher_cartes(detective, verite):
    new = cartes_trouvees(detective, verite)
    for i in new:
        print(i)

def afficher_scores(scores):
    new = trier(scores)
    for i in new:
        print(i[0])