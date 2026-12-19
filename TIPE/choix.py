import objets
import mep
import random as rd
import opti
from copy import copy
import fonctions


def mep_choix(j,joueurs,plateau): # choix des destination gardees
    """differents choix en fonctions de l'ia implementee :
        1 : hazard : gardera entre 2 et 4 cartes aleatoires
        2 : risque : garde tout
        3 : acpm : retire la mission avec le plus long detour si tout n'est pas possible
        4 : retire les missions qui ajoutent un nb de wagons > à un paramètre"""


    ia = joueurs[j]['ia_choix']

    if ia==1: # cad hazard
        cartes = copy(joueurs[j]['destination'])
        rd.shuffle(cartes)
        for i in range( rd.randint(0,2)):
            cartes.pop(0)
        joueurs[j]['destination']=cartes

    # ia 2 garde tout

    elif ia == 3 :

        if not opti.fin_possible(j, joueurs,plateau):

            possible = [[1,2],[1,3],[2,3]]
            d=[]
            for [a,b] in possible:
                temp = {j:{'destination':[]}}

                temp[j]['destination'] = [joueurs[j]['destination'][0],joueurs[j]['destination'][a],joueurs[j]['destination'][b]]
                d.append(opti.long_acpm(j,temp,plateau))

            m=0
            i=0
            for k in range(3):
                if d[k]<m:
                    i=k
                    m=d[k]

            l=possible[i]
            for k in range(1,4):
                if k not in l:

                    joueurs[j]['destination'].pop(k)

    elif ia == 4:
        prio = {ville:{} for ville in objets.villes}
        mission = joueurs[j]["destination"][0]
        c = fonctions.pcc(j,plateau, mission[0], mission[1])      #on ajoute la gd mission à la file
        i = 0
        while i <= len(c) - 2:
            if not fonctions.appartient(plateau,c[i],c[i+1],j):
                prio[c[i]][c[i+1]] = mission[2]
            i += 1
        for mission in joueurs[j]["destination"][1:]:
            c = fonctions.pcc2(j,plateau, mission[0], mission[1], prio)
            if fonctions.lpcc2(j,plateau, mission[0], mission[1], prio) < 6: #si le détour n'est pas trop long, ok
                i = 0
                while i <= len(c) - 2:
                    if not fonctions.appartient(plateau,c[i],c[i+1],j):
                        prio[c[i]][c[i+1]] = mission[2]
                    i += 1
            else:           #sinon, on vire la mission
                joueurs[j]["destination"].remove(mission)

    return joueurs

def prendre_missions(j, joueurs, plateau, destination_courte):
    """differents choix en fonctions de l'ia implementee :
        1 : hazard : gardera entre 2 et 4 cartes aleatoires
        2 : risque : garde tout
        3 : acpm : retire la mission avec le plus long detour si tout n'est pas possible
        4 : retire les missions qui ajoutent un nb de wagons > à un paramètre"""

    ia = joueurs[j]['ia_choix']
    possible = []
    for i in range(3):
        possible.append(destination_courte.pop(0))

    if ia==1:
        possible.pop()
        joueurs[j]["destination"] = joueurs[j]["destination"] + possible

    # ia 2 garde tout

    elif ia == 3:

        choix_possible = []
        for i in range(3):
            temp={j:{'wagons':joueurs[j]['wagons'], 'destination':[]}}
            temp[j]['destination'].append(possible[i])
            if opti.fin_possible(j,temp,plateau):
                choix_possible.append(possible[i])

        if choix_possible != []:
            m=0
            k=0
            for i in range(len(choix_possible)):
                if choix_possible[i][2]>=m:
                    m=choix_possible[i][2]
                    k=i
            joueurs[j]['destination'].append(choix_possible[k])

    elif ia == 4:
        prio = {ville:{} for ville in objets.villes}
        for mission in possible:
            c = fonctions.pcc2(j,plateau, mission[0], mission[1], prio)
            if fonctions.lpcc2(j,plateau, mission[0], mission[1], prio) < 6: #si le détour n'est pas trop long, ok
                i = 0
                while i <= len(c) - 2:
                    if not fonctions.appartient(plateau,c[i],c[i+1],j):
                        prio[c[i]][c[i+1]] = mission[2]
                    i += 1
            else:
                if len(possible) > 1:
                    possible.remove(mission)
        joueurs[j]['destination'] = joueurs[j]['destination'] + possible
