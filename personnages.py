from utils import *
import json
def _lire_personnages(x):
    with open(chemin(x), "r" ,encoding= "utf-8") as f1:
        t1 = ()
        t2 = []
        l=json.load(f1)
        f1.close()
        for i in range(len(l)):
            t1 =(l[i]["code"], l[i]['nom'],l[i]['role'])
            t2.append(t1)
        return tuple(t2)

visiteurs = _lire_personnages("visiteurs.json")
employes = _lire_personnages("employes.json")

# -------- aide juste à la compréhension ------------
print(visiteurs)
print(employes)
l = []
h = []
for i in range(len(visiteurs)):
    l.append(visiteurs[i][1])
    h.append(visiteurs[i][0])
print(l)    #liste des noms des visiteurs
print(h)    #liste des codes des visiteurs

g = []
m = []
for j in range(len(employes)):
    g.append(employes[j][0])
    m.append(employes[j][1])
print(g)    #liste des codes des employés
print(m)    #liste des noms des employés
# ----------------------------------------------------
codes = {}
b = -1
for i in h:
    b += 1
    codes[i] = l[b]

b = -1
for j in g:
    b += 1
    codes[j] = m[b]

print(codes)
