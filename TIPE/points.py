## fonctions relatives aux points, score final...
import objets
import numpy as np
import opti
import fonctions

plateau=objets.plateau

def chemin(p,d,a,j):
    f=[d]
    cc={s:False for s in objets.villes}   #si tu veux retourner l'existence d'un chemin, il faut les initialiser à false'
    cc[d] = True
    while f!=[]:
        s=f.pop(0)
        for v in p[s]:
            if fonctions.appartient(p,s,v,j) and not cc[v]:
                f.append(v)
                cc[v]=True
    return cc[a]

def points_m(joueurs, j, plateau):
    destination= joueurs[j]['destination']
    points=0
    for mission in destination:
        if chemin(plateau,mission[0],mission[1],j):
            points += mission[2]
        else:
            points -= mission[2]
    return points

def transfert(x):
    if  x==1 or x==2:
        return x
    elif x==3 :
        return 4
    elif x==4 :
        return 7
    elif x==6 :
        return 15
    else :
        return 21

def compter_points(joueurs, plateau):

    l = [joueurs[j]['points'] for j in joueurs]
    for j in joueurs:
         l[j] += points_m(joueurs, j, plateau)

    i = opti.plc(joueurs,plateau) # faire que si ia = acpm ( 3 ou 6 )
    #print(i)
    l[i] += 10
    return l
