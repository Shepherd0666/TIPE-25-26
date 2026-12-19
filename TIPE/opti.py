import fonctions
import objets
import map
import turtle as tl



def acpm_ref(j, joueurs, plateau=objets.plateau()):

    villes = []
    G = []
    for mission in joueurs[j]['destination']:
        villes.append(mission[0])
        villes.append(mission[1])

    for i in range(len(villes)-1):
        for k in range(i+1,len(villes)):
            if villes[i] != villes[k]:
                c = fonctions.pcc(j,plateau,villes[i],villes[k])
                poid = 0
                for m in range(len(c)-1):
                    poid += plateau[c[m]][c[m+1]][0]['taille']
                G.append([villes[i], villes[k],poid])
                # graphe complet des villes des missions represente par les aretes [d,a,p]

    #tri des poids où on fait i<-->j
    for i in range(len(G)-1):
        for k in range(i+1,len(G)):
            if G[i][2] > G [k][2]:
                G[i],G[k]=G[k],G[i]

    acpm={} #Graphe des aretes a construire
    for arete in G:

        d,a= arete[0],arete[1]

        if d not in acpm:
            acpm[d]={}
        if a not in acpm:
            acpm[a]={}
        if fonctions.pcc(j,acpm,d,a) == []:
            if a not in acpm[d]:
                acpm[d][a] = [{'taille':arete[2],'joueur':None, 'couleur':'vert'}] # histoire d'etre compatible avec pcc
                acpm[a][d] = [{'taille':arete[2],'joueur':None, 'couleur':'vert'}]
            else:
                acpm[d][a].append({'taille':arete[2],'joueur':None, 'couleur':'vert'}) # histoire d'etre compatible avec pcc
                acpm[a][d].append({'taille':arete[2],'joueur':None, 'couleur':'vert'})

    D = {}
    for d in acpm:
        D[d] = {}

        for a in acpm[d]:

            c= fonctions.pcc(j, plateau, d, a)
            if c==[] :
                return {}
            if c[1] not in D[d]:
                D[d][c[1]] = {}

            if c[1] not in D:
                D[c[1]] ={d : {} }
            D[c[1]][d]=plateau[c[1]][d]
            D[d][c[1]]=plateau[d][c[1]]
            for i in range(1,len(c)-1):

                if c[i] not in D:
                    D[c[i]]= {c[i+1] : {}}
                if c[i+1] not in D:
                    D[c[i+1]]= {c[i] : {}}
                D[c[i]][c[i+1]]=plateau[c[i]][c[i+1]]
                D[c[i+1]][c[i]]=plateau[c[i+1]][c[i]]
    return D

def long_acpm(j, joueurs,plateau):
    acpm = acpm_ref(j, joueurs,plateau)
    l=0
    for d in acpm:
        for a in acpm[d]:
            l+=acpm[d][a][0]['taille']
    l=l/2
    return l


def fin_possible(j, joueurs,plateau):
    l = long_acpm(j, joueurs,plateau)
    if l<=joueurs[j]['wagons']-1:
        return True
    else :
        return False

def plc(joueurs,plateau):
    taille = [] # taille du plus long chemin par joueur
    for j in joueurs:

        l = [] # listes des villes d'où part UN chemin
        for ville in plateau:
            n=0
            for vois in plateau[ville]:
                if fonctions.appartient(plateau,ville,vois,j):
                    n+=1
            if n==1:
                l.append(ville)

        chemins =[] #liste sous forme de destination des chemins
        for d in l:
            for a in l:
                if a != d:
                    chemin = fonctions.pcc3(j,plateau, d, a)
                    if chemin != None:
                        t = 0
                        for i in range(len(chemin)-1):
                            t += plateau[chemin[i]][chemin[i+1]][0]['taille']
                        chemins.append([d,a,t])


        m = 0
        i = 0
        for k in range(len(chemins)):
            if chemins[k][2]>m:
                m=chemins[k][2]
                i=k

        taille.append(m)

    M = 0
    i = 0
    for k in range(len(taille)):
        if taille[k]>M:
            M=taille[k]
            i=k

    return i

def chemin(j,joueurs,plateau):
    chemin={}
    v = []
    for d in plateau:
        for a in plateau[d]:
            if fonctions.appartient(plateau,d,a,j):
                if d not in v:
                    v.append(d)
                if a not in v:
                    v.append(a)

    for mission in joueurs[j]['destination']:
        d=mission[0]
        a=mission[1]
        l=lpcc(j,plateau,d,a)
        if d not in v:
            L=[]
            for ville in v:
                long = lpcc(j,plateau,d,ville)
                if long<=l:
                    l=long














