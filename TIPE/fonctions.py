import objets
import points
import random as rd
import copy

def appartient(plateau, d, a, j):
    for chemin in plateau[d][a]:
        if chemin["joueur"] == j:
            return True
    return False


def minimum(dico):
    mini = float('inf')
    s_mini = None
    for s in dico:
        if dico[s] < mini:
            mini = dico[s]
            s_mini = s
    return s_mini

def maximum(dico):
    max = float('inf')
    s_max = None
    for s in dico:
        if dico[s] > max:
            max = dico[s]
            s_max = s
    return s_max


def max2(prio):     #renvoie un couple de sommets dont la priorite est maximale
    max = -float("inf")
    s_max = None, None
    for d in prio:
        if prio[d] != {}:
            for a in prio[d]:
                if prio[d][a] > max:
                    max = prio[d][a]
                    s_max = a,d
    return s_max

def dijkstra(j,plateau, sommet):            #ne prend en compte que les sommets libres ou du joueur
    pere = {sommet: None}
    if plateau == {}:
        return pere
    D = {}
    d = {k: float("inf") for k in plateau}
    d[sommet] = 0
    while len(d) > 0 and minimum(d) != None:
        s = minimum(d)
        for vois in plateau[s]:
            if appartient(plateau,s,vois,None) or appartient(plateau,s,vois,j):
                arete = plateau[s][vois][0]["taille"]
                if vois not in D:
                    if d[s] + arete < d[vois]:
                        pere[vois] = s
                    d[vois] = min(d[vois],d[s]+arete)
        D[s] = d[s]
        del d[s]

    return pere


def dijkstra2(j,plateau, sommet, prio):
    pere = {sommet: None}
    if plateau == {}:
        return pere
    D = {}
    d = {k: float("inf") for k in plateau}
    d[sommet] = 0
    while len(d) > 0 and minimum(d) != None:
        s = minimum(d)
        for vois in plateau[s]:
            if appartient(plateau,s,vois,j) or vois in prio[s]:    #si on a construit ou on veut construire le chemin, il n'ajoute pas de distance'
                arete = 0
                if vois not in D:
                    if d[s] + arete < d[vois]:
                        pere[vois] = s
                    d[vois] = min(d[vois],d[s]+arete)
            elif appartient(plateau,s,vois,None):      #si le chemin est libre et qu'on ne pense pas le construire, on fait comme d'hab'
                arete = plateau[s][vois][0]["taille"]
                if vois not in D:
                    if d[s] + arete < d[vois]:
                        pere[vois] = s
                    d[vois] = min(d[vois],d[s]+arete)
        D[s] = d[s]
        del d[s]

    return pere


def dijkstra3(j,plateau, sommet):       #ne prend en compte que les chemins du joueur
    pere = {sommet: None}
    if plateau == {}:
        return pere
    D = {}
    d = {k: float("inf") for k in plateau}
    d[sommet] = 0
    while len(d) > 0 and minimum(d) != None:
        s = minimum(d)
        for vois in plateau[s]:
            if appartient(plateau,s,vois,j):
                arete = plateau[s][vois][0]["taille"]
                if vois not in D:
                    if d[s] + arete < d[vois]:
                        pere[vois] = s
                    d[vois] = min(d[vois],d[s]+arete)
        D[s] = d[s]
        del d[s]

    return pere

def pcc(j,plateau, depart, arrivee):
    pere = dijkstra(j,plateau, depart)
    if arrivee not in pere:
        return []
    l = []
    s = arrivee
    while pere[s] != None:
        l.append(s)
        s = pere[s]
    l.append(depart)
    l.reverse()
    return l

def pcc2(j,plateau, depart, arrivee, prio):
    pere = dijkstra2(j,plateau, depart, prio)
    if arrivee not in pere:
        return []
    l = []
    s = arrivee
    while pere[s] != None:
        l.append(s)
        s = pere[s]
    l.append(depart)
    l.reverse()
    return l

def pcc3(j,plateau, depart, arrivee):
    pere = dijkstra3(j,plateau, depart)
    if arrivee not in pere:
        return None
    l = []
    s = arrivee
    while pere[s] != None:
        l.append(s)
        s = pere[s]
    l.append(depart)
    l.reverse()
    return l

def compte(marche):
    d = {}
    for carte in marche:
        if carte not in d:
            d[carte] = 1
        else:
            d[carte] += 1
    return d

def dispo(cartes_wagon, defausse, marche):
    d = {}
    for carte in marche:
        if carte not in d:
            d[carte] = 1
        else:
            d[carte] += 1
    for carte in cartes_wagon:
        if carte not in d:
            d[carte] = 1
        else:
            d[carte] += 1
    for carte in defausse:
        if carte not in d:
            d[carte] = defausse[carte]
        else:
            d[carte] += defausse[carte]
    return d

def melanger(liste):
    n = len(liste)
    l = [None for i in range (n)]
    for i in range (n):
        j = rd.randint(0,n-1)
        while l[j] != None:
            j = rd.randint(0,n-1)
        l[j] = liste[i]
    return l

def total(joueurs, marche):
    d = {}
    for j in joueurs:
        for c in joueurs[j]["couleurs"]:
            if c not in d:
                d[c] = 1
            else:
                d[c] += 1
    for c in marche:
        if c not in d:
            d[c] = 1
        else:
            d[c] += 1
    return d

def lpcc(j,plateau, depart, arrivee):
    c = pcc(j,plateau, depart, arrivee)
    l=0
    for i in range(len(c)-1):
        l+= plateau[c[i]][c[i+1]][0]['taille']
    return l

def lpcc2(j,plateau, depart, arrivee, prio):      #longueur ajoutée (pour l'ia choix 6)
    c = pcc2(j,plateau, depart, arrivee, prio)
    l=0
    for i in range(len(c)-1):
        l+= plateau[c[i]][c[i+1]][0]['taille']
    return l

def prio1(joueurs, j, plateau):
    prio = {ville:{} for ville in objets.villes}
    mission = joueurs[j]["destination"][0]
    c = pcc(j,plateau, mission[0], mission[1])
    i = 0
    while i <= len(c) - 2:
        if not appartient(plateau,c[i],c[i+1],j):
            if c[i] not in prio or c[i+1] not in prio[c[i]]:
                prio[c[i]][c[i+1]] = 1
            else:
                prio[c[i]][c[i+1]] += 1                     #priorité = nb missions qui utilisent le chemin
        i += 1
    for mission in joueurs[j]["destination"][1:]:
        c = pcc2(j,plateau, mission[0], mission[1], prio)
        i = 0
        while i <= len(c) - 2:
            if not appartient(plateau,c[i],c[i+1],j):
                if c[i] not in prio or c[i+1] not in prio[c[i]]:
                    prio[c[i]][c[i+1]] = 1
                else:
                    prio[c[i]][c[i+1]] += 1
            i += 1
    return prio

def prio2(joueurs, j, plateau):
    prio = {ville:{} for ville in objets.villes}
    mission = joueurs[j]["destination"][0]
    c = pcc(j,plateau, mission[0], mission[1])
    i = 0
    while i <= len(c) - 2:
        if not appartient(plateau,c[i],c[i+1],j):
            if (c[i] not in prio or c[i+1] not in prio[c[i]]):
                prio[c[i]][c[i+1]] = mission[2]        #priorité = points de la mission
            elif prio[c[i]][c[i+1]] < mission[2]:
                prio[c[i]][c[i+1]] = mission[2]
        i += 1
    for mission in joueurs[j]["destination"][1:]:
        c = pcc2(j,plateau, mission[0], mission[1], prio)
        i = 0
        while i <= len(c) - 2:
            if not appartient(plateau,c[i],c[i+1],j):
                if(c[i] not in prio or c[i+1] not in prio[c[i]]):
                    prio[c[i]][c[i+1]] = mission[2]        #priorité = points de la mission
                elif prio[c[i]][c[i+1]] < mission[2]:
                    prio[c[i]][c[i+1]] = mission[2]          #priorité = points de la mission
            i += 1
    return prio


def prio3(joueurs, j, plateau):
    prio = {ville:{} for ville in objets.villes}
    mission = joueurs[j]["destination"][0]
    c = pcc(j,plateau, mission[0], mission[1])
    i = 0
    while i <= len(c) - 2:
        if not appartient(plateau,c[i],c[i+1],j):
            if (c[i] not in prio or c[i+1] not in prio[c[i]]):
                prio[c[i]][c[i+1]] = mission[2]/len(c)
            elif prio[c[i]][c[i+1]] < mission[2]/len(c):
                prio[c[i]][c[i+1]] = mission[2]/len(c)          #priorité = points de la mission / longueur
        i += 1
    for mission in joueurs[j]["destination"][1:]:
        c = pcc2(j,plateau, mission[0], mission[1], prio)
        i = 0
        while i <= len(c) - 2:
            if not appartient(plateau,c[i],c[i+1],j):
                if (c[i] not in prio or c[i+1] not in prio[c[i]]):
                    prio[c[i]][c[i+1]] = mission[2]/len(c)
                elif prio[c[i]][c[i+1]] < mission[2]/len(c):
                    prio[c[i]][c[i+1]] = mission[2]/len(c)          #priorité = points de la mission / longueur
            i += 1
    return prio

def prio4(joueurs, j, plateau):
    prio = {ville:{} for ville in objets.villes}
    mission = joueurs[j]["destination"][0]
    c = pcc(j,plateau, mission[0], mission[1])
    i = 0
    while i <= len(c) - 2:
        if not appartient(plateau,c[i],c[i+1],j):
            if (c[i] not in prio or c[i+1] not in prio[c[i]]):
                prio[c[i]][c[i+1]] = mission[2]
            elif prio[c[i]][c[i+1]] < mission[2]:
                prio[c[i]][c[i+1]] = mission[2]          #priorité = points de la mission / longueur
        i += 1
    for mission in joueurs[j]["destination"][1:]:
        c = pcc2(j,plateau, mission[0], mission[1], prio)
        i = 0
        while i <= len(c) - 2:
            if not appartient(plateau,c[i],c[i+1],j):
                if (c[i] not in prio or c[i+1] not in prio[c[i]]):
                    prio[c[i]][c[i+1]] = mission[2]
                elif prio[c[i]][c[i+1]] < mission[2]:
                    prio[c[i]][c[i+1]] = mission[2]          #priorité = points de la mission / longueur
            i += 1
    for d in prio:
        s = 0
        for voisin in plateau[d]:
            if plateau[d][voisin][0]["joueur"] != None:
                for a in prio[d]:
                    prio[d][a] += 1         #on ajoute 1 pour chaque chemin incident occupé
            if len(plateau[d][voisin]) > 1 and plateau[d][voisin][0]["joueur"] != None:
                for a in prio[d]:
                    prio[d][a] += 1
    return prio

def lprio(prio):
    s = 0
    for d in prio:
        for a in prio[d]:
            s += prio[d][a]
    return s