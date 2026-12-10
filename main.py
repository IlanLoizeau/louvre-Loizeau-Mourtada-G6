import time
from mini_jeux import *

def titre():
    texte = "Votre objectif est de découvrir la vérité derrière la disparition des trésors du louvre . Interroger les visiteurs et les employés afin de découvrir un potentiel coupable derrière cette disparition ."
    texteIm = texte.split(" ")
    for i in range(len(texteIm)):
        if texteIm[i] == ".":
            print(texteIm[i])
            time.sleep(1)
        else:
            print(texteIm[i], end=" ")
            time.sleep(0.3)

def main():
    nom_saisi=""
    while nom_saisi=="":
        nom_saisi = input("Saisir le nom du detective : ")
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    titre()
    txt = "Lancement de l'enquête . . ."
    print("")
    txt_im(txt)
    #enigme_logique(detective)
    #mots_cles(detective)
    incoherence()
if __name__=='__main__':
    main()

# diff type =
# key : 'type'
# value : 'voleur_unique' , 'voleur_complice' , 'faux_vol' , 'mise_en_scene'