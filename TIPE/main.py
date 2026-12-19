##fonction principale, on devra y lancer les parties sans toucher aux autres

import time
import objets
import mep
import choix
import map
import tirage
import construction
import fonctions
import opti
import points
import ia
import turtle as tl
import matplotlib.pyplot as plt
import random as rnd
import numpy as np


def main(parametres):
    #parametres = [(6,4,8,1,5),(6,4,8,1,5)] # ce qui semble etre le mieux
    joueurs = mep.creer_joueurs(parametres)
    joueurs,marche,cartes_wagon,destination_courte = mep.mep_game(joueurs)
    plateau = objets.plateau()
    for j in joueurs:
        joueurs = choix.mep_choix(j,joueurs,plateau)
    nb_tour = 0
    finpartie = False
    defausse = {"rouge":0, "bleu":0,"jaune":0,"vert":0,"orange":0,"violet":0,"noir":0,"blanc":0,"joker":0}
    while not finpartie:
        nb_tour = nb_tour + 1

        if nb_tour == 100 :


            print("_______________ partie abandonnée _______________")
            return main(parametres) # on recommence la simulation

        for j in joueurs:
            if not finpartie:

                k=j #joueur ayant fini
                finpartie = ia.action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse,destination_courte)

            else :

                finpartie = ia.action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
                finpartie = True

    nb_tour += 1 #dernier tour
    #print(k)

    for j in range(k+1):
       finpartie = ia.action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
    """for j in joueurs:
        print(joueurs[j]["destination"])
        print(joueurs[j]["prio"])
    print(k)
    map.afficher(plateau, marche)"""
    stats =points.compter_points(joueurs, plateau)
    return nb_tour, stats



def games(x):
    import time
    st = time.perf_counter()

    tours_moy=0
    points0=0
    points1=0
    for parties in range(x):

        print('partie :',parties+1)
        nb_tour,(a,b) = __main__()
        points0+=a
        points1+=b
        tours_moy+=nb_tour
    points0=points0/x
    points1=points1/x
    pm = points0/2+points1/2
    tours_moy=tours_moy/x

    et = time.perf_counter()
    t= et-st
    print(x, ' parties ont durées :' , t ,'secondes')
    print('en une moyenne de ', tours_moy, 'tours les joueurs ont marqués en moyenne',pm, 'points')

    return pm

def moy_2_joueurs(bot,n):
    l = []
    tot = 0
    for ia in range(1,9):
        for ia_constru in range(1,4):
            for ia_tirage in range(1,5):
                for ia_choix in range(1,5):
                    for i in range(n):
                        tot += 1
                        lj = [bot]
                        lj.append([ia,2,ia_tirage,2])
                        res = main(lj)[1]
                        l.append(res[0])
    print(bot,np.mean(l), tot)
    return (np.mean(l),np.std(l))

def moy(bot,n,nb_j):
    l = []
    tot = 0
    for k in range(n):
        lj = [bot]
        for j in range (nb_j - 1):
            lj.append([rnd.randint(1,8),rnd.randint(1,3),rnd.randint(1,4),rnd.randint(1,4)])
        l.append(main(lj)[1][0])
    return (np.mean(l),np.std(l))



def graphe(n,nb_j):
    x = []
    l = []
    uy=[]
    for ia in range(4,9):
        for ia_tirage in range(1,5):
            for ia_choix in range(1,5):
                bot = [ia,1,ia_tirage,ia_choix]
                x.append(str(ia) + " " + str(ia_tirage) + " " + str(ia_choix))
                a,b = moy(bot,n,nb_j)
                print(a,b)
                l.append(a)
                uy.append(b)
    #plt.hist(x, bins = 2*len(x) - 1, weights = l)
    plt.bar(x,l,yerr=uy)
    plt.show()

def param(n, k, bot):       #lance des partie en faisant varier un parametre entier de 0 à n moyenne sur k
    x = []
    l = []
    for i in range (n+1):
        x.append(i)
        l.append(moy(bot, k))
    plt.hist(x, bins = 2*len(x) - 1, wheights = l)

def tour_final(n):
    plt.close()
    for a in range(1,6):
        print(a)
        bot = [a,1,7,6]
        x = [i for i in range(30,65)]
        res = [0 for i in range(30,65)]
        for _ in range(n):
            for iap in range(1,5):
                for ia_tirage in range(4,11):
                    parametres = [bot,[iap,2,ia_tirage,2]]
                    parties(parametres,res)

        plt.plot(x, res)
    plt.legend([ia for ia in range (1,6)])
    plt.xlabel("nombre de tours")
    plt.ylabel("nombre de final parmi " + str(28*n) + " parties")
    plt.show()

def parties(parametres,res):
    joueurs = mep.creer_joueurs(parametres)
    joueurs,marche,cartes_wagon,destination_courte = mep.mep_game(joueurs)
    plateau = objets.plateau()
    for j in joueurs:
        joueurs = choix.mep_choix(j,joueurs,plateau)
    nb_tour = 0
    finpartie = False
    defausse = {"rouge":0, "bleu":0,"jaune":0,"vert":0,"orange":0,"violet":0,"noir":0,"blanc":0,"joker":0}
    while not finpartie:
        nb_tour = nb_tour + 1

        if nb_tour == 65 :


            print("_______________ partie abandonnée _______________")
            parties(parametres,res)

        for j in joueurs:
            if not finpartie:

                k=j #joueur ayant fini
                finpartie = ia.action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse,destination_courte)
            else :
                finpartie = ia.action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
                finpartie = True

    nb_tour += 1 #dernier tour
            #print(k)

    for j in range(k+1):
        finpartie = ia.action(j, joueurs, cartes_wagon, plateau, finpartie, marche,defausse)
    stats =points.compter_points(joueurs, plateau)
    res[nb_tour - 30] += 1


def caracteristiques(bot, n):
    x = []
    l = []
    uy = []
    for ia in range(1,7):
        for ia_tirage in range(6,11):
            x.append(str(ia) + str(ia_tirage))
            s = []
            for k in range(n):
                res = main([bot,[ia,1,ia_tirage,6]])
                s.append(res[1][0])
            l.append(np.mean(s))
            uy.append(np.std(s))
            print(ia,ia_tirage)
    #plt.hist(x, bins = 2*len(x) - 1, weights = l)
    plt.errorbar(x,l,uy)
    plt.show()

def joueurs(bot,n):
    x = []
    l = []
    for nb in range(5):
        x.append(nb)
        l.append(probas(bot,n))
    plt.hist(x, bins = 2*len(x) - 1, weights = l)
    #plt.plot(x,l)
    plt.show()

def ia_nb_joueurs(debut,fin,n):
    plt.close()
    x = np.array([k for k in range(2,6)])
    for ia in range(debut,fin+1):
        if ia != 2:
            y = []
            for nb_j in range(1,5):     #toujours le nb de joueurs supplémentaires
                s = 0
                tot = 0
                for ia_const in range(1,4):
                    for ia_tirage in range(1,5):
                        for ia_choix in range(1,5):
                            for i in range(n):
                                tot += 1
                                l = [[ia,ia_const,ia_tirage,ia_choix]]
                                for j in range (nb_j):
                                    l.append([rnd.randint(1,8),rnd.randint(1,3),rnd.randint(1,4),rnd.randint(1,4)])
                                print(l)
                                scores = main(l)[1]
                                s += scores[0]
                print(ia, nb_j, s, tot, s/tot)
                y.append(s/tot)
            plt.plot(x, y)
    plt.legend(["apcm","1 pour toutes missions", "nb points de la mission", "nb points / longueur", "psychologique"])
    plt.xlabel("nb de joueurs")
    plt.ylabel("nb de points moyen sur " + str(tot) + " parties")
    plt.show()

def probas(bot,n,nb_j=1):       #nb_j est le nb de joueur EN PLUS de celui dont on veut faire la moyenne
    s = 0
    tot = 0
    for ia in range(1,5):
        for ia_tirage in range(1,5):
            for i in range(n):
                tot += 1
                l = [bot]
                for j in range (nb_j):
                    l.append([ia,2,ia_tirage,2])
                    scores = main(l)[1]
                    gagne = True
                    for i in range(len(scores)):
                        if scores[i] > scores[0]:
                            gagne = False
                    if gagne:
                        s += 1
    print(bot, s, s/tot)
    return s/(tot)
