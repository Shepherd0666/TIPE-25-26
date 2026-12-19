# Action d'un tour de jeu classique : Construire une route
import points
import objets
import random as rd
import map
import opti
import fonctions


def possible_construire(j, joueurs, depart, arrivee, plateau, loco=0): 
    """dit s'il est possible pour le joueur de construire le chemin indique (une des deux versions si chemin double) avec x loco essentielles ou non
    dans les 2 fonctions j'ai ordonne tq:
            - s'il n'y a pas d'ambiguïte
            - si gris
                si ia = ...
            - si 1 joker
                si ia = ...
            - si 2 joker
                si ia = ...
    """
    for i in range(len(plateau[depart][arrivee])):
        if possible_construire2(j, joueurs, depart, arrivee, plateau, i, loco):
            return True
    return False
    
    
def possible_construire2(j, joueurs, depart, arrivee, plateau, i, loco=0): 
    """dit s'il est possible pour le joueur de construire le chemin en version i
    """
    
    couleur = plateau[depart][arrivee][i]['couleur']
    taille = plateau[depart][arrivee][i]['taille']
    couleurs_tri = {}
    # denombre les couleurs possedees
    for carte in joueurs[j]['couleurs']:
        if carte not in couleurs_tri:
            couleurs_tri[carte] = 1
        else :
            couleurs_tri[carte] += 1
    
    if plateau[depart][arrivee][i]['joueur'] != None :
        # si le chemin est pris
        return False
    if joueurs[j]['wagons'] < taille: 
        # si on a pas suffisament de wagons dispo
        return False
    
    
    if couleur[1] != '_' and couleur != 'gris': 
        # caracteristique ' 1_joker' et '2_joker'
        if couleur in couleurs_tri and couleurs_tri[couleur] >= taille - loco:
            return True
        else:
            return False
        
        
    elif couleur == 'gris':
        for e in couleurs_tri:
            if e!= 'joker' and couleurs_tri[e]>= taille - loco:
                return True
        return False

    elif couleur[0] == '1':
        if 'joker' not in couleurs_tri:
            return False
        elif loco != 0: # on ne peut pas construire ce chemin avec 0 loco
            for e in couleurs_tri:
                if e != 'joker' and couleurs_tri[e]>= taille - loco:
                    return True
        return False
        
    elif couleur[0] == '2':
        if 'joker' not in couleurs_tri or couleurs_tri['joker']<2:
            return False
        elif loco > 1: # on ne peut pas construire ce chemin avec 0 ou 1 loco
            for e in couleurs_tri:
                if e != 'joker' and couleurs_tri[e]>= taille - loco:
                    return True
        return False

def construire(j,joueurs, depart, arrivee, plateau, finpartie, loco,defausse,cartes_wagon,marche):
    """ia en cas de chemin avec joker : elles seront pas très importantes imo
        1 : hasard : prends une couleur avec laquelle il peut construire au hasard
        2 : intuitif : prends la couleur qu'il a le plus
        3 : geographe : choisi la couleur dont le plateau a le moins besoin ( si tous les chemins bleu sont pris, le bleu devient inutile, il s'en sert)
        4 : apcm : ia 3 mais travaille sur son acpm au lieu de plateau entier
        """
    #print("construction")
    v = 0
    if not possible_construire2(j, joueurs, depart, arrivee, plateau, 0, loco):
        v = 1
    if v == 1 and not possible_construire2(j, joueurs, depart, arrivee, plateau, 1, loco):
        print("problème")
    
    taille = plateau[depart][arrivee][0]['taille']
    nb_restant = taille - loco
    couleur = plateau[depart][arrivee][v]['couleur']
    ia= joueurs[j]['ia_construction']
    defausse['joker']+=loco
    
    
    if couleur[1] != '_' and couleur != 'gris':
        defausse[couleur]+=nb_restant
        for i in range(nb_restant):
            joueurs[j]['couleurs'].remove(couleur)
        for i in range(loco):
            joueurs[j]['couleurs'].remove('joker')
        plateau[depart][arrivee][v]['joueur'] = j
        plateau[arrivee][depart][v]['joueur'] = j
        joueurs[j]['points'] += points.transfert(taille)
        joueurs[j]['wagons'] -= taille

        if joueurs[j]['wagons'] < 3:
            return True
        else:
            return False


    
    couleurs_tri = {}
    for e in joueurs[j]['couleurs']:
        if e not in couleurs_tri:
            couleurs_tri[e] = 1
        else :
            couleurs_tri[e] += 1
            
  
  
    else :
        if ia==1:
            couleurs_possible = []
            for e in couleurs_tri:
                if e != 'joker' and couleurs_tri[e] >= nb_restant :
                    couleurs_possible.append(e)
            k = rd.randint(0,len(couleurs_possible)-1)
            c = couleurs_possible[k] # couleur choisie
            defausse[c]+=nb_restant

            #copie cole du cas sans joker avec le couleur choisie
            
            for i in range(nb_restant):
                joueurs[j]['couleurs'].remove(c)
            for i in range(loco):
                joueurs[j]['couleurs'].remove('joker')
            plateau[depart][arrivee][v]['joueur'] = j
            plateau[arrivee][depart][v]['joueur'] = j
            joueurs[j]['points'] += points.transfert(taille)
            joueurs[j]['wagons'] -= taille

            if joueurs[j]['wagons'] < 3:
                return True
            else:
                return False



        elif ia == 2:
            m=0
            c=''
            for e in couleurs_tri:
                if couleurs_tri[e]>m and e != "joker":
                    c=e
                    m=couleurs_tri[e]
            defausse[c]+=nb_restant
            
            #copie cole du cas sans joker avec le couleur choisie, jai même copie le commentaire lol
            for i in range(nb_restant):
                joueurs[j]['couleurs'].remove(c)
            
            for i in range(loco):
                joueurs[j]['couleurs'].remove('joker')
            plateau[depart][arrivee][v]['joueur'] = j
            plateau[arrivee][depart][v]['joueur'] = j
            joueurs[j]['points'] += points.transfert(taille)
            joueurs[j]['wagons'] -= taille

            if joueurs[j]['wagons'] < 3:
                return True
            else:
                return False



        elif ia==3:
            D=map.testplat(plateau)
            #print(D)
            couleurs_possible = []
            for e in couleurs_tri:
                if e != 'joker' and couleurs_tri[e]>= nb_restant:
                    couleurs_possible.append(e)
            c=couleurs_possible[0]
            min=D[c]
            for e in D:
                if e in couleurs_possible and D[e]<min:
                    min=D[e]
                    c=e
            #print(c)
            defausse[c]+=nb_restant
            
            for i in range(nb_restant):
                joueurs[j]['couleurs'].remove(c)
            for i in range(loco):
                joueurs[j]['couleurs'].remove('joker')
            plateau[depart][arrivee][v]['joueur'] = j
            plateau[arrivee][depart][v]['joueur'] = j
            joueurs[j]['points'] += points.transfert(taille)
            joueurs[j]['wagons'] -= taille

            if joueurs[j]['wagons'] < 3:
                return True
            else:
                return False
        
        
        
        elif ia == 4:
            D=map.testplat(opti.acpm_ref(j,joueurs,plateau))
            # et c'est comme ia 3 maintenant
            couleurs_possible = []
            for e in couleurs_tri:
                if e != 'joker' and couleurs_tri[e]>= nb_restant:
                    
                    couleurs_possible.append(e)
            c=couleurs_possible[0]
            m=50
            for e in D:
                if e in couleurs_possible and D[e]<m:
                    m=D[e]
                    c=e
            
            defausse[c]+=nb_restant
            
            for i in range(nb_restant):
                joueurs[j]['couleurs'].remove(c)
            for i in range(loco):
                joueurs[j]['couleurs'].remove('joker')
            plateau[depart][arrivee][v]['joueur'] = j
            plateau[arrivee][depart][v]['joueur'] = j
            joueurs[j]['points'] += points.transfert(taille)
            joueurs[j]['wagons'] -= taille

            if joueurs[j]['wagons'] < 3:
                return True
            else:
                return False
    
        elif ia > 4:
            print("ia_constru hors limite")