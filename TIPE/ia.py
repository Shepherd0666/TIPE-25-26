import objets
import fonctions
import random as rd
import construction
import tirage
import points
import map
import opti
import copy
import choix

def action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse,destination_courte=[]):

    """ 1 : ia hasard
        2 : hasard augmenté pour plus long chemi
        3 : directe
        4 : krugstall pour trouver un apcm reliant ses missions si possible
        5 : file prio
        """

    if joueurs[j]["ia_action"] == 1:
        x = rd.randint(0,1)
        if x == 0:
            if len(cartes_wagon) < 2:
                x = 1
            else:

                #print('le joueur', j , 'pioche, main de depart : ' , joueurs[j]['couleurs'])
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
                #print('main après la pioche :' ,joueurs[j]['couleurs'])
        elif x == 1:
            d = rd.choice(objets.villes)
            construit = False
            n_joker = 0
            for e in joueurs[j]['couleurs']:
                if e=='joker':
                    n_joker += 1
            for a in plateau[d]:
                for i in range(n_joker + 1):
                    if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:
                        #print('le joueur ', j, 'construit de',d,'vers',a, plateau[d][a], 'avec', i, 'jokers et sa main :', joueurs[j]['couleurs'])
                        finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                        #print(d,a,finpartie,joueurs[j]["ia_action"])
                        construit = True
            if construit == False:

                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
                #print('main après la pioche :' ,joueurs[j]['couleurs'])
        return finpartie


    elif joueurs[j]["ia_action"] == 2 :
        construit = False # si il y a deja des chemin de construit pas le joueur
        l = [] # listes des villes d'où part UN chemin
        lp =[] # liste des villes d'où part un/des chemins
        for ville in plateau:
            n=0
            for vois in plateau[ville]:
                if fonctions.appartient(plateau,ville,vois,j):
                    n+=1
                    construit = True
            if ville not in lp and n>0:
                lp.append(ville)
            if ville not in l and n==1:
                l.append(ville)

        n_joker = 0
        for e in joueurs[j]['couleurs']:
            if e=='joker':
                n_joker += 1

        if construit:
            possible = [] # liste des villes tq construire donne pas de cycle
            for ville in l:
                for vois in plateau[ville]:
                    if fonctions.appartient(plateau,ville,vois,None) and vois not in lp and [ville,vois] not in possible:
                        possible.append([ville,vois])
            #print(possible)
            const = False

            for i in range(n_joker +1):
                for [d,a] in possible:
                    if construction.possible_construire(j,joueurs,d,a,plateau,i) and not const:
                        #print('le joueur ', j, 'construit de',d,'vers',a, plateau[d][a], 'avec', i, 'jokers et sa main :', joueurs[j]['couleurs'])
                        #print('construction')
                        finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                        #print(d,a,finpartie,joueurs[j]["ia_action"])
                        const = True
            if not const and len(joueurs[j]['couleurs'])>=90/len(joueurs):
                for i in range(n_joker +1):
                    for d in plateau:
                        for a in plateau[d]:
                            if construction.possible_construire(j,joueurs,d,a,plateau,i) and not const:
                                #print('le joueur ', j, 'construit de',d,'vers',a, plateau[d][a], 'avec', i, 'jokers et sa main :', joueurs[j]['couleurs'])
                                #print('construction')
                                finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                                #print(d,a,finpartie,joueurs[j]["ia_action"])
                                const = True

            elif not const:
                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                #print('tirage')
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
                #print('main après : ', joueurs[j]['couleurs'])

        else :
            # n'est pas censé arrivé c'est une ia a utilisé quand on a presque fini
            const = False
            for i in range(n_joker +1):
                for d in plateau:
                    for a in plateau[d]:
                        if construction.possible_construire(j,joueurs,d,a,plateau,i) and not const:
                            #print('le joueur ', j, 'construit de',d,'vers',a, plateau[d][a], 'avec', i, 'jokers et sa main :', joueurs[j]['couleurs'])
                            #print('construction')
                            finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                            #print(d,a,finpartie,joueurs[j]["ia_action"])
                            const = True

            if not const:
                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                #print('tirage')
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, plateau[d][a][0]["couleur"])
                #print('main après : ', joueurs[j]['couleurs'])


    #ia directe
    #en_cours stocke dans le dico j l'indice de la mission en train d'être realisee
    elif joueurs[j]["ia_action"] == 3:
        if "en_cours" not in joueurs[j]:          #s'il n'a pas de mission en cours (debut du jeu), on prend la premiere mission
            joueurs[j]["en_cours"] = 0
        if joueurs[j]["en_cours"] < len(joueurs[j]["destination"]):
            mission = joueurs[j]["destination"][joueurs[j]["en_cours"]]
            pcc = fonctions.pcc(j,plateau, mission[0], mission[1])
            i = 0
            while i < len(pcc) - 2 and fonctions.appartient(plateau,pcc[i],pcc[i+1],j):
                i += 1
            if pcc == []:             #s'il n'y a pas de chemin libre du depart à l'arrivee

                if joueurs[j]["en_cours"] < len(joueurs[j]["destination"]) - 1 :
#on prend la mission suivante et on ramène la ville à celle du debut de la nouvelle mission
                        joueurs[j]["en_cours"] += 1
                else:    #si on a finit toutes les missions l'ia se transforme en ia au hasard ou en reprend
                    if joueurs[j]["wagons"] > 10 and len(destination_courte) >= 3:
                        choix.prendre_missions(j, joueurs, plateau, destination_courte)
                    else:
                        #print("__________________changement vers hasard_______________________")
                        joueurs[j]["ia_action"] = 5
                        tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)

            else:
                d = pcc[i]
                a = pcc[i+1]
                construit = False
                n_joker = 0
                for e in joueurs[j]['couleurs']:
                    if e=='joker':
                        n_joker += 1
                for i in range(n_joker + 1):
                    if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:

                        #print('le joueur ', j, 'construit de',d,'vers',a, plateau[d][a], 'avec', i, 'jokers et sa main :', joueurs[j]['couleurs'])
                        #print('construction')
                        finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                        #print(d,a,finpartie,joueurs[j]["ia_action"])
                        construit = True
                if construit == True:
                    if a == mission[1]:
                        if joueurs[j]["en_cours"] < len(joueurs[j]["destination"]) - 1:
#si la mission est finie, on prend la mission suivante et on ramène la ville à celle du debut de la nouvelle mission
                            joueurs[j]["en_cours"] += 1
                        else:    #si on a finit toutes les missions l'ia se transforme en ia au hasard
                            joueurs[j]["ia_action"] = 1

                    else:
                        joueurs[j]["ville"] = a
                else:
                    if plateau[d][a][0]["joueur"] == None:
                        couleur = plateau[d][a][0]["couleur"]
                    elif len(plateau[d][a]) == 2:
                        couleur = plateau[d][a][1]["couleur"]
                    else:
                        couleur = None
                    dico = fonctions.dispo(cartes_wagon, defausse, marche)
                    if (couleur in dico) and (dico[couleur] < plateau[d][a][0]["taille"]) :
                        joueurs[j]["ia_action"] = 1
                    #print('le joueur', j , 'pioche, main de depart : ' , joueurs[j]['couleurs'])
                    #print('tirage')
                    tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, couleur)
                    #print('main après la pioche :' ,joueurs[j]['couleurs'])
        else:    #si on a finit toutes les missions l'ia se transforme en ia au hasard
            joueurs[j]["ia_action"] = 1

        return finpartie





    elif joueurs[j]["ia_action"] == 4:
        l = opti.acpm_ref(j, joueurs, plateau)
        construit = False
        toutconstruit = True
        if l != {}:
            n_joker = 0
            for e in joueurs[j]['couleurs']:
                if e=='joker':
                    n_joker += 1
            for i in range(n_joker + 1):

                for d in l: #depart
                    for a in l[d]: # arrivee
                        if not fonctions.appartient(plateau,d,a,j):
                            toutconstruit = False
                        if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:
                            #print('le joueur ', j, 'construit de',d,'vers',a, plateau[d][a], 'avec', i, 'jokers et sa main :', joueurs[j]['couleurs'])
                            #print('construction')
                            finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                            #print(d,a,finpartie,joueurs[j]["ia_action"])

                            construit = True

            if toutconstruit == True:
                if joueurs[j]["wagons"] > 10 and len(destination_courte) >= 3:
                    choix.prendre_missions(j, joueurs, plateau, destination_courte)
                else:
                    #print("__________________changement vers hasard_______________________")
                    joueurs[j]["ia_action"] = 1
                    tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)

            if construit == False:

                #print('le joueur', j , 'pioche, main de depart : ' , joueurs[j]['couleurs'])
                #print('tirage')
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
                #print('main après : ', joueurs[j]['couleurs'])

        else : # impossible de relier toutes les destinations faut trouver qqch...
            joueurs[j]["ia_action"] = 1
            return action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
        return finpartie





    elif joueurs[j]["ia_action"] == 5:
        joueurs[j]["prio"] = fonctions.prio1(joueurs, j, plateau)

        d,a = fonctions.max2(joueurs[j]["prio"])
        #print(d, a)
        if d == None: #si aucun chemin n'est prioritaire (missions finies), on bascule sur hasard
            if joueurs[j]["wagons"] > 10 and len(destination_courte) > 2:
                #print("mission avant :", joueurs[j]["destination"])
                choix.prendre_missions(j, joueurs, plateau, destination_courte)
                #print("mission après :", joueurs[j]["destination"])
            else:
                #print("__________________changement vers hasard_______________________")
                joueurs[j]["ia_action"] = 1
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
            return action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
        else:
            construit = False
            n_joker = 0
            for e in joueurs[j]['couleurs']:
                if e=='joker':
                    n_joker += 1
            for i in range(n_joker + 1):
                if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:
                    finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                    #print(d,a,finpartie,joueurs[j]["ia_action"])
                    construit = True
            if construit == False:
                if plateau[d][a][0]["joueur"] == None:
                    couleur = plateau[d][a][0]["couleur"]
                else:
                    couleur = plateau[d][a][1]["couleur"]
                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, couleur)

    elif joueurs[j]["ia_action"] == 6:
        joueurs[j]["prio"] = fonctions.prio2(joueurs, j, plateau)

        d,a = fonctions.max2(joueurs[j]["prio"])
        #print(d, a)
        if d == None: #si aucun chemin n'est prioritaire (missions finies), on bascule sur hasard
            if joueurs[j]["wagons"] > 10 and len(destination_courte) > 2:
                #print("mission avant :", joueurs[j]["destination"])
                choix.prendre_missions(j, joueurs, plateau, destination_courte)
                #print("mission après :", joueurs[j]["destination"])
            else:
                #print("__________________changement vers hasard_______________________")
                joueurs[j]["ia_action"] = 1
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
            return action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
        else:
            construit = False
            n_joker = 0
            for e in joueurs[j]['couleurs']:
                if e=='joker':
                    n_joker += 1
            for i in range(n_joker + 1):
                if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:
                    finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                    #print(d,a,finpartie,joueurs[j]["ia_action"])
                    construit = True
            if construit == False:
                if plateau[d][a][0]["joueur"] == None:
                    couleur = plateau[d][a][0]["couleur"]
                else:
                    couleur = plateau[d][a][1]["couleur"]
                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, couleur)

    elif joueurs[j]["ia_action"] == 7:
        joueurs[j]["prio"] = fonctions.prio3(joueurs, j, plateau)

        d,a = fonctions.max2(joueurs[j]["prio"])
        #print(d, a)
        if d == None: #si aucun chemin n'est prioritaire (missions finies), on bascule sur hasard
            if joueurs[j]["wagons"] > 10 and len(destination_courte) > 2:
                #print("mission avant :", joueurs[j]["destination"])
                choix.prendre_missions(j, joueurs, plateau, destination_courte)
                #print("mission après :", joueurs[j]["destination"])
            else:
                #print("__________________changement vers hasard_______________________")
                joueurs[j]["ia_action"] = 1
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
            return action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
        else:
            construit = False
            n_joker = 0
            for e in joueurs[j]['couleurs']:
                if e=='joker':
                    n_joker += 1
            for i in range(n_joker + 1):
                if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:
                    finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                    #print(d,a,finpartie,joueurs[j]["ia_action"])
                    construit = True
            if construit == False:
                if plateau[d][a][0]["joueur"] == None:
                    couleur = plateau[d][a][0]["couleur"]
                else:
                    couleur = plateau[d][a][1]["couleur"]
                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, couleur)


    elif joueurs[j]["ia_action"] == 8:
        joueurs[j]["prio"] = fonctions.prio4(joueurs, j, plateau)

        d,a = fonctions.max2(joueurs[j]["prio"])
        #print(d, a)
        if d == None: #si aucun chemin n'est prioritaire (missions finies), on bascule sur hasard
            if joueurs[j]["wagons"] > 10 and len(destination_courte) > 2:
                #print("mission avant :", joueurs[j]["destination"])
                choix.prendre_missions(j, joueurs, plateau, destination_courte)
                #print("mission après :", joueurs[j]["destination"])
            else:
                #print("__________________changement vers hasard_______________________")
                joueurs[j]["ia_action"] = 1
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse)
            return action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
        else:
            construit = False
            n_joker = 0
            for e in joueurs[j]['couleurs']:
                if e=='joker':
                    n_joker += 1
            for i in range(n_joker + 1):
                if construction.possible_construire(j, joueurs, d, a,plateau,i) and not construit:
                    finpartie = construction.construire(j, joueurs, d, a, plateau, finpartie, i,defausse,cartes_wagon,marche)
                    #print(d,a,finpartie,joueurs[j]["ia_action"])
                    construit = True
            if construit == False:
                if plateau[d][a][0]["joueur"] == None:
                    couleur = plateau[d][a][0]["couleur"]
                else:
                    couleur = plateau[d][a][1]["couleur"]
                #print('le joueur ',j, 'pioche, main de depart :', joueurs[j]['couleurs'])
                tirage.tirage_wagon_marche(j,joueurs,marche,cartes_wagon,plateau,defausse, couleur)

    elif joueurs[j]["ia_action"] > 8:
        print("ia_action hors limite")

    return finpartie