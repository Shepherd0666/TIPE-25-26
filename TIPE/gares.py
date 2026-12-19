## construction des gares: pour l'instant c'est que de la deco

def possible_ajouter_gare(j,joueurs,ville,plateau):
    if 'gare' in plateau[ville]:
        return False
    else :
        n_gares=0
        for e in plateau:
            if 'gare' in e:
                if e['gare'] == j:
                    n_gares += 1
        if n_gares >= 3:
            return False
        couleurs_tri = {}
        for e in joueurs[j]['couleurs']:
            if e not in couleurs_tri:
                couleurs_tri[e] = 1
            else :
                couleurs_tri[e] += 1
        for e in couleurs_tri:
            if couleurs_tri[e]>= n_gares + 1:
                return True
        return False


def ajouter_gare(j,joueurs,ville,plateau):
    """ia :
        1 : construit la gare avec les carte qu'il  a le plus
        2 : construit avec la couleur la moins utile
        """

    ia = joueurs[j]['ia_gares']
    n_gares=0
    for e in plateau:
        if 'gare' in e:
            if e['gare'] == j:
                n_gares += 1

    couleurs_tri = {}
    for e in joueurs[j]['couleurs']:
        if e not in couleurs_tri:
            couleurs_tri[e] = 1
        else :
            couleurs_tri[e] += 1

    if ia==1:
        m=0
        c=''
        for e in couleurs_tri:
            if couleurs_tri[e]>m:
                c=e
                m=couleurs_tri[e]

        while nb_gares >= 0:
            for carte in joueurs[j]['couleurs']:
                if carte == c:
                    joueurs[j]['couleurs'].remove(carte)
                    nb_gares -= 1
        plateau[ville]['gare'] = j



    elif ia == 2 :
        D={}
        for e in plateau:
            for v in plateau[e]:
                if v != 'gare':
                    c=plateau[e][v]['couleur']
                    if c[1] != '_' and c != 'gris' and plateau[e][v]['joueur']==None:
                        if c not in D:
                            D[c] = plateau[e][v]['taille']
                        else:
                            D[c] += plateau[e][v]['taille']

        couleurs_possible = []
        for e in couleurs_tri:
            if couleurs_tri[e]>= n_gares +1:
                couleurs_possible.append(e)

        c=couleurs_possible[0]
        m=D[c]
        for e in D:
            if e in couleurs_possible and D[e]<m:
                m=D[e]
                c=e

        while nb_gares >= 0:
            for carte in joueurs[j]['couleurs']:
                if carte == c:
                    joueurs[j]['couleurs'].remove(carte)
                    nb_gares -= 1
            plateau[ville]['gare']=j

    return joueurs,plateau
