import random as mystere
from indices import *
from enquete import *
from mini_jeux import *
from utils import *
from sauvegarde import *
import os
def entrer():
    input("appuyer sur entrée")
def _generer_partie():
    affaires = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]
    aff = mystere.randint(0, len(affaires)-1)
    coup, comp = charger_fichier("visiteurs.json"), charger_fichier("employes.json")
    guilt = mystere.randint(0, len(coup)-1)
    verite = {}
    if affaires[aff] == "faux_vol":
        verite["coupable_principal"] = None
    else:
        verite["coupable_principal"] = coup[guilt]["code"]
    tmp = mystere.randint(0, len(comp)-1)
    if affaires[aff] == "voleur_complice":
        verite["complice"] = comp[tmp]["code"]
        del comp[tmp]
    else:
        verite["complice"] = None
    verite["type_affaire"]= affaires[aff]
    if affaires[aff] == "mise_en_scene":
        inno = mystere.randint(0, len(comp) - 1)
        verite["innocente"] = coup[inno]["code"]
    else:
        verite["innocente"] = None
    verite["vol_au_depart"] = 0
    obj = charger_fichier("objets_voles.json")
    for i in obj:
        verite["vol_au_depart"] += i["valeur_estime"]
    verite["score_de_bases"] = {}
    for i in coup:
        verite["score_de_bases"][i["code"]] = mystere.randint(5,30)
    for i in comp:
        verite["score_de_bases"][i["code"]] = mystere.randint(5,30)
    with open(chemin("verite_partie.json"), "w", encoding = "utf-8") as f:
        json.dump(verite, f, ensure_ascii = False, indent= 4)
    return verite
def _afficher_etat(detective, verite):
    print("--- État de l'enquête - Chapitre {} ---".format(detective["chapitre"]))
    print("Score du détective : {}".format(detective["score"]))
    new, idperso = choisir_indices(verite["type_affaire"]), []
    visi = charger_fichier("visiteurs.json")
    for i in detective["suspects_identifies"]:
        for j in visi:
            if j["code"] == i:
                idperso.append(j["nom"])
                break
    print(f"Suspects identifiés ({len(detective["suspects_identifies"])}/{len(visi)}) : ", end= "")
    for i in range(len(idperso)-1):
        print(idperso[i], end =", ")
    print(idperso[-1])
    print(f"Indices trouvés ({len(detective["indices_trouves"])}/{len(new)}) : ", end = " ")
    for i in detective["indices_trouves"][:-1]:
        print(i, end = ", ")
    print(detective["indices_trouves"][-1])

def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)

def _chapitre1(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 1 - DÉCOUVERTE DU VOL")
    print("==============================================================")
    print()
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print()
    print("« Détective {}, il faut venir immédiatemment ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeurers ont disparu »".format(detective["nom"]))
    new = charger_fichier("objets_voles.json")
    print()
    print("Liste des pièces disparues : ")
    for i in new:
        res, str1 = "", str(i["valeur_estimee"])
        k = len(str1) - 1
        while k >= 0:
            j = k
            while j >= 0 and j >= k - 2:
                res, j = res + str1[j], j - 1
            res += " "
            k = j
        print(" • {} - {} - vitrine {} - {} - {} €".format(i["id"], i["nom"], i["vitrine"], i["emplacement"], res[:-1][::-1]))
    res, str1 = "", str(verite["vol_au_depart"])
    k = len(str1)-1
    while k >= 0:
        j = k
        while j >= 0 and j >= k - 2:
            res, j = res + str1[j], j -1
        res += " "
        k = j
    print( "Valeur totale estimée : {} €".format(res[:-1][::-1]))
    print()
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence.")
    print()
    input("Appuyez sur Entrée pour continuer...")
    detective["chapitre"] = 2
    noter_au_journal("Il y a eu un vol")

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
_chapitre1(detective, {}, verite)
def _chapitre2(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("==============================================================")
    print()
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    _relever_indice(detective, "I01", verite)
    print("[+ Indice I01 ajouté à votre dossier]")
    print()
    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour ")
    print("consulter les enregistrements de la nuit. ")
    print()
    print()
    print("---  ÉNIGME LOGIQUE ---")
    print("Le technicien a laissé une note : « Le code d'accès est le nombre de ")
    print("lettres de GALERIE D'APOLLON (sans espace ni apostrophe), suivi du nombre")
    print("de pièces dérobées. »")
    if enigme_logique(detective):
        print("Bien vu ! Le voyant passe au vert.")
        print()
        print("La salle des caméras est ouverte. Les images sont copiées ; leur analyse ")
        print("demandera quelques heures (elle sera disponible au chapitre 4).")
        print()
        input("Appuyez sur Entrée pour continuer...")
    else:
        print("code forcé")
    detective["chapitre"] = 3
    noter_au_journal("Enigme logique résolu !")
    input("Appuyez sur entrée pour continuer")

def _chapitre3(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("==============================================================")
    print()
    new1, new2 = charger_fichier("visiteurs.json"), charger_fichier("employes.json")
    print("sept visiteurs étaient présents au musée durant la nuit : ")
    for i in new1:
        print("{} - {} ({})".format(i["code"], i["nom"], i["role"]))
    print()
    for i in new2:
        print("{} - {} ({})".format(i["code"], i["nom"], i["role"]))
    print("Interrogez les personnes une à une. Tapez un code (V01 à V07, E01 à")
    print("E05),'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre")
    print("suivant.")
    print()
    cestfait = []
    while (new1 != [] or new2 != []):
        c = input("Code : ").upper()
        if c.lower() == "aide":
            print("Visiteurs : {} à {}. Employés : {} à {}".format(new1[0]["code"], new1[-1]["code"], new2[0]["code"], new2[-1]["code"]))
        elif c.lower() == "suite":
            break
        else:
            while trouver_personne(c) == (None, None, None) or c in cestfait:
                c= input("Erreur. Ca n'existe pas... //saisir le code : ").upper()
            print()
            print("Vous interrogez {}, {} (présent(e) hier soir).".format(trouver_personne(c)[1], trouver_personne(c)[2]))
            interroger(detective, c, verite, contexte)
            cestfait.append(c)
            for i in range(len(new1)):
                if new1[i] == c:
                    del new1[i]
                    break
            for i in range(len(new2)):
                if new2[i] == c:
                    del new2[i]
                    break

    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")
    _relever_indice(detective, "I03", verite)
    print("  [+ Indice I03 ajouté à votre dossier]")
    print()
    print("--- RECHERCHE DE MOTS-CLES ---")
    print("Contenu du registre (clé USB trouvée dans le bureau de la sécurité) :")
    print(" « 23:41 porte B — passage réserves. 23:47 couloir sud — aller réserves. 23:55 retour réserves. 00:03 réserves nord — contrôle. 00:12 réserves :rien à signaler. »")
    print("Quel mot-clé revient le plus souvent dans ce registre ?")
    if mots_cles(detective):
        print("Exact. Ce détail confirme plusieurs présences.")
        _relever_indice(detective, "I04", verite)
        print("  [+ Indice I04 ajouté à votre dossier]")
    else:
        print("Le registre reste inexploitable")
    print("En recoupant les déclarations, vous repérez une contradiction nette.")
    if "I05" in choisir_indices(verite["type_affaire"]):
        _relever_indice(detective, "I05", verite)
        print(" [+ Indice I05 ajouté à votre dossier]")
    noter_au_journal("Fin des interrogations")
    detective["chapitre"] = 4
    input("Appuyez sur Entrée pour continuer...")
_chapitre3(detective, {"interroges": ["V01", "V03", "E02"]}, verite)
def _chapitre4(detective, contexte, verite):
    pass

def _chapitre5(detective, contexte, verite):
    pass

def _chapitre6(detective, contexte, verite):
    pass

def debuter_enquete(detective):
    if verifier():
        res = charger()
        detective = res[0]
    else:
        veri, contexte = _generer_partie(), {"interroges": []}
    while detective["chapitre"] < 6:
        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, veri)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, veri)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, veri)
        elif detective["chapitre"] == 4:
            _chapitre4(detective, contexte, veri)
        else:
            _chapitre5(detective, contexte, veri)
        sauvegarder(detective, contexte, veri)
    _chapitre6(detective, contexte, veri)
    effacer()
