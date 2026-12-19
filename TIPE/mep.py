## categorie 'preparation du jeu' des regles
import objets
import random as rd
import fonctions
import copy as c

def creer_joueurs(parametres):
    """a partir des 'parametres' cree un dictionnaire pour chacun des joueurs"""
    bots = len(parametres)
    if bots>5 :

        print(bots,'problème sur le nombre de joueurs')


    joueurs={i:{'points':0,
                'wagons':45,
                'couleurs':[],
                'destination':[],
                'ia_action':parametres[i][0],
                'ia_construction' : parametres[i][1],
                'ia_tirage':parametres[i][2],
                'ia_choix':parametres[i][3]}
                for i in range(bots)}

    return joueurs


def mep_game(joueurs):
    """section 'preparation du jeu' : on melange, on distribue.
    attention, b[1] = marche et pas joueur 2"""

    cartes_wagon=objets.cartes_wagon()
    destination_longue=objets.destination_longue()
    destination_courte=objets.destination_courte()
    rd.shuffle(cartes_wagon)              #cartes_wagon = fonctions.melanger(cartes_wagon)
    rd.shuffle(destination_longue)                #destination_longue = fonctions.melanger(destination_longue)
    rd.shuffle(destination_courte)                #destination_courte = fonctions.melanger(destination_courte)
    n=len(joueurs)
    marche = []

    for k in range(5): # on place les 5 cartes marche
        marche.append(cartes_wagon.pop(0))

    for k in range(4): # on distribue 4 cartes wagon chacun
        for i in range(n):
            joueurs[i]['couleurs'].append(cartes_wagon.pop(0))

    for i in range(n): # on distribue 1 carte destination longue chacun
        joueurs[i]['destination'].append(destination_longue.pop(0))

    for k in range(3): # on distribue 3 cartes destination courte chacun
        for i in range(n):
            joueurs[i]['destination'].append(destination_courte.pop(0))


    return joueurs,marche,cartes_wagon,destination_courte

