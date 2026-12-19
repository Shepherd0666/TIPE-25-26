## Actions d'un tour de jeu 'classique': tirage wagon
import objets
import random as rd
import mep
import fonctions
import map
import opti
import fonctions

def verif(marche, cartes_wagon,joueurs,defausse):
    """verifie si : - la pile de cartes est vide
                    - il y a moins de 3 joker sur le marche
                    """
    cdef=0 # cartes defaussees
    for e in defausse:
        cdef += defausse[e]

    if len(cartes_wagon)==0:

        if cdef == 0 : # si defausse + wagon vide, on prends des cartes aux joueurs
            j=rd.randint(0,len(joueurs)-1)
            while joueurs[j]["couleurs"] == []:
                j=rd.randint(0,len(joueurs)-1)
            i=rd.randint(0,len(joueurs[j]["couleurs"])-1)
            cartes_wagon.append(joueurs[j]["couleurs"].pop(i))


        else :
            for e in defausse:
                for i in range(defausse[e]):
                    cartes_wagon.append(e)
                    defausse[e]-=1

    joker=0
    for carte in marche: #compte les jokers
        if carte=="joker":
            joker +=1
    boucle = 0

    while joker>=3 and boucle<5: # verifie le marche

        if len(marche) < 5:
            print(joueurs, cartes_wagon)
        for i in range(5):
            cartes_wagon.append(marche.pop(0))
        fonctions.melanger(cartes_wagon + marche)
        joker = 0
        for i in range(5):
            carte=cartes_wagon.pop(0)
            marche.append(carte)
            if carte=="joker":
                joker +=1
        boucle += 1

    if joker >=3 and boucle ==10:
        for j in joueurs:
            if joueurs[j]["ia_action"] == 3:
                joueurs[j]["ia_action"] = 2
        if cdef == 0:
            j=rd.randint(0,len(joueurs)-1)
            while joueurs[j]["couleurs"] == []:
                j=rd.randint(0,len(joueurs)-1)
            i=rd.randint(0,len(joueurs[j]["couleurs"])-1)
            cartes_wagon.append(joueurs[j]["couleurs"].pop(i))
        else :
            for e in defausse:
                for i in range(defausse[e]):
                    cartes_wagon.append(e)
                    defausse[e]-=1
        print(cartes_wagon,marche)
        return verif(marche, cartes_wagon,joueurs,defausse)

    return joker, marche, cartes_wagon


def tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse):
    """ ia possibles pour tirer un coup dans la pioche, un coup sur le marche """
    joker, marche, cartes_wagon = verif(marche, cartes_wagon,joueurs,defausse)
    joueurs[j]['couleurs'].append(cartes_wagon.pop(0))
    return joueurs, cartes_wagon


def tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, couleur = None):
    """differents choix en fonction de l'ia implementee :
        1 : hasard : prend toujours 2 cartes au hasard
        2 : geographe : prends la carte la plus utile sur le plateau, 3 cartes les + utiles > loco > reste
        3 : recherche : cherche dans le marche la couleur donnee en argument optionnel
        4 : prio : utilise une file de prio sur les chemins pour décider de la couleur
        """

    # la fonction a enormement de copie colle pour piocher et remetre une carte dans marche
    # seuls des if / else sont interessants.
    #print("tirage")
    ia=joueurs[j]['ia_tirage']
    verif(marche, cartes_wagon,joueurs,defausse)

    joker=0
    for carte in marche: #compte les jokers
        if carte=="joker":
            joker +=1

    if ia==1:
        tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
        tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)


    elif ia==2:
        D={}
        for e in plateau:
            for v in plateau[e]:
                if v != 'gare':
                    for chemin in plateau[e][v]:
                        c=chemin['couleur']
                        if c[1] != '_' and c != 'gris' and fonctions.appartient(plateau,e,v,None):
                            if c not in D:
                                D[c] = plateau[e][v][0]['taille']
                            else:
                                D[c] += plateau[e][v][0]['taille']
        liste_prio = []
        m=0
        c=''
        for k in D:
            for e in D:
                if e not in liste_prio and D[e]>m:
                    m=D[e]
                    c = e
            liste_prio.append(c)

        c1,c2,c3 = liste_prio[0],liste_prio[1],liste_prio[2] ## si on veut les 2 cartes les + importantes, on enlève le cas 3
        n1,n2,n3=0,0,0
        for e in marche:
            if e==c1:
                n1 += 1
            elif e==c2:
                n2+=1
            elif e==c3 :
                n3 += 1
        if n1+n2+n3 > 0:
            pioche=2
            while pioche>0:
                if c1 in marche:
                    joueurs[j]['couleurs'].append(c1)
                    pioche-=1
                    marche.remove(c1)
                    marche.append(cartes_wagon.pop(0))
                    verif(marche, cartes_wagon,joueurs,defausse)
                elif c2 in marche:
                    joueurs[j]['couleurs'].append(c2)
                    pioche-=1
                    marche.remove(c2)
                    marche.append(cartes_wagon.pop(0))
                    verif(marche, cartes_wagon,joueurs,defausse)
                elif c3 in marche:
                    joueurs[j]['couleurs'].append(c3)
                    pioche-=1
                    marche.remove(c3)
                    marche.append(cartes_wagon.pop(0))
                    verif(marche, cartes_wagon,joueurs,defausse)
                else:
                    for _ in range(pioche):
                        tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
                        pioche-=1

        elif joker>0:

            joueurs[j]['couleurs'].append('joker')
            marche.remove('joker')
            marche.append(cartes_wagon.pop(0))

        else :
            tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
            tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)


    elif ia == 3:
        if couleur == None:                     #si on n'a pas precise de couleur, on prend au hasard
            tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
            tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
        elif couleur != "gris" and couleur[0] !="1" and couleur[0] !="2":                     #si la couleur voulue n'est pas gris ou joker
            if couleur not in marche:               #si aucune bonne carte, on prend 2 fois au pif
                tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
                tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
            else:
                joueurs[j]['couleurs'].append(couleur)
                marche.remove(couleur)
                marche.append(cartes_wagon.pop(0))
                verif(marche, cartes_wagon,joueurs,defausse)
                if couleur in marche:
                    joueurs[j]['couleurs'].append(couleur)
                    marche.remove(couleur)
                    marche.append(cartes_wagon.pop(0))
                else:
                    tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
        elif couleur == "gris":
            couleurs_tri = {}
            for e in joueurs[j]['couleurs']:
                if e not in couleurs_tri:
                    couleurs_tri[e] = 1
                else :
                    couleurs_tri[e] += 1
            max = fonctions.maximum(couleurs_tri)           #si c'est gris, on essaye de piocher une couleur qu'on a deja beaucoup
            return tirage_wagon_marche(j,joueurs,marche,cartes_wagon, plateau,defausse,max)
        elif couleur[0] !="1" or couleur[0] !="2":              #si on a besoin de jokers
            nb_joker = 0
            for e in joueurs[j]["couleurs"]:
                if e == "joker":
                    nb_joker += 1
            if nb_joker < int(couleur[0]):                  #si on en a pas assez, on en pioche
                return tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, "joker")
            else:                                           #sinon, on essaye de piocher une couleur qu'on a deja beaucoup
                return tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, "gris")


    elif ia==4:
        prio = fonctions.prio2(joueurs,j,plateau)
        prio_c = {}
        for d in prio:
            for a in prio[d]:
                for chemin in plateau[d][a]:
                    couleur = chemin["couleur"]
                    if couleur not in prio_c:
                        prio_c[couleur] = prio[d][a] + chemin["taille"]
                    else:
                        prio_c[couleur] += prio[d][a] + chemin["taille"]   #du coup les couleurs de la grande mission vont éclater les autres, mais on pourra changer plus tard

        couleur = fonctions.maximum(prio_c)
        d = fonctions.compte(marche)
        tirees = 0
        while tirees < 2:
            if couleur == None:                     #si il n'y a plus de couleur, on complète au hasard
                for i in range(2 - tirees):
                    tirage_wagon_hasard(j,joueurs,cartes_wagon,marche,defausse)
                tirees = 2
            elif couleur != "gris" and couleur[0] !="1" and couleur[0] !="2":                     #si la couleur voulue n'est pas gris ou joker
                if couleur not in marche:               #si aucune bonne carte on passe à la couleur suivante
                    del prio_c[couleur]
                    couleur = fonctions.maximum(prio_c)
                else:
                    joueurs[j]['couleurs'].append(couleur)
                    marche.remove(couleur)
                    marche.append(cartes_wagon.pop(0))
                    verif(marche, cartes_wagon,joueurs,defausse)
                    tirees += 1

            elif couleur == "gris":
                couleurs_tri = {}
                for e in joueurs[j]['couleurs']:
                    if e not in couleurs_tri:
                        couleurs_tri[e] = 1
                    else :
                        couleurs_tri[e] += 1
                couleur = fonctions.maximum(couleurs_tri)           #si c'est gris, on essaye de piocher une couleur qu'on a deja beaucoup
            elif couleur[0] !="1" or couleur[0] !="2":              #si on a besoin de jokers
                nb_joker = 0
                for e in joueurs[j]["couleurs"]:
                    if e == "joker":
                        nb_joker += 1
                if nb_joker < int(couleur[0]):                  #si on en a pas assez, on en pioche
                    couleur = "joker"
                else:                                           #sinon, on essaye de piocher une couleur qu'on a deja beaucoup
                    couleur = "gris"

    elif ia>4:
        print("ia tirage hors limite")