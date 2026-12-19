## carte du plateau intimement reliee aux coordonees à la fin de objets
import objets
import turtle as tl


def colo(couleur):
    if couleur == 'bleu': return 'cyan'
    elif couleur == 'rouge': return 'red'
    elif couleur == 'noir': return 'brown'
    elif couleur == 'gris': return 'grey'
    elif couleur == 'vert': return 'green'
    elif couleur == 'jaune': return 'yellow'
    elif couleur == 'orange' : return 'orange'
    elif couleur == 'violet' : return 'magenta'
    elif couleur == 'blanc' : return 'pink'
    else: return 'grey'

def colo_carte(carte):
    tl.width(6)
    if carte != 'joker':
        couleur = colo(carte)
        tl.begin_fill()
        tl.pendown()
        tl.color(couleur)
        tl.forward(62)
        tl.left(90)
        tl.forward(88)
        tl.left(90)
        tl.forward(62)
        tl.left(90)
        tl.forward(88)
        tl.left(90)
        tl.penup()
        tl.end_fill()
    else :
        couleur = 'black'
        tl.pendown()
        tl.color(couleur)
        tl.forward(62)
        tl.left(90)
        tl.forward(88)
        tl.left(90)
        tl.forward(62)
        tl.left(90)
        tl.forward(88)
        tl.left(90)
        tl.penup()

def avancement_map(plateau):
    tl.speed(0)
    tl.delay(0)
    tl.penup()

    for e in plateau:
        tl.color('black')
        tl.goto(coordonnee[e])
        tl.write(e, align='center')

        for v in plateau[e]:
            if v!= 'gare':
                couleur = colo(plateau[e][v][0]['couleur'])
                depart_x = 4/5*coordonnee[e][0] + 1/5*coordonnee[v][0]
                depart_y = 4/5*coordonnee[e][1] + 1/5*coordonnee[v][1]
                arrivee_x = 4/5*coordonnee[v][0] + 1/5*coordonnee[e][0]
                arrivee_y = 4/5*coordonnee[v][1] + 1/5*coordonnee[e][1]
                milieu_x = 1/2 * (coordonnee[e][0] + coordonnee[v][0])
                milieu_y = 1/2 * (coordonnee[e][1] + coordonnee[v][1])

                x = [plateau[e][v][0]['joueur']]
                if len(plateau[e][v]) == 2:
                    x.append(plateau[e][v][1]['joueur'])
                if x == [None,None] or x == [None]:
                    tl.width(3)
                    tl.color(couleur)
                    tl.goto(depart_x,depart_y)
                    tl.pendown()
                    tl.goto(arrivee_x,arrivee_y)
                    tl.penup()
                else :
                    tl.width(10)
                    tl.color(couleur)
                    tl.penup()
                    tl.goto(depart_x,depart_y)
                    tl.pendown()
                    tl.goto(arrivee_x,arrivee_y)
                    tl.penup()
                    tl.color('black')
                    tl.goto(milieu_x,milieu_y)
                    tl.write(x, align='center')



    tl.goto(-400,-350)
    tl.color('red')
    tl.width(8)
    tl.pendown()
    tl.goto(400,-350)
    tl.goto(400,350)
    tl.goto(-400,350)
    tl.goto(-400,-350)
    tl.penup()
    tl.goto(0,-400)
    tl.write('Les Aventuriers du rail', align='center', font=('Comic Sans MS', 30, 'normal'))

def marchet(marche):
    tl.penup()
    tl.goto(-279,379)
    for carte in marche:
        colo_carte(carte)
        tl.forward(124)

def afficher(plateau,marche):
    screen = tl.Screen()
    avancement_map(plateau)
    marchet(marche)
    screen.exitonclick()

def testplat(plateau): # renvoie le nombre de places de wagons de couleur du plateau
    D={couleur:0 for couleur in objets.couleurs()}
    for e in plateau:
        for v in plateau[e]:
            if v != 'gare':
                c=plateau[e][v][0]['couleur']
                if c[1] != '_' and c != 'gris':
                    if plateau[e][v][0]['joueur']==None:
                        D[c] = plateau[e][v][0]['taille']
                if len(plateau[e][v]) > 1:
                    c=plateau[e][v][1]['couleur']
                    if c[1] != '_' and c != 'gris':
                        if plateau[e][v][1]['joueur']==None:
                            D[c] = plateau[e][v][0]['taille']
    return D



coordonnee = {
'edimbourg' : (-350,300),
'londres' : (-350,200),
'dieppe' :(-350,100),
'brest': (-350,0),
'pampelune':(-350,-100),
'madrid' : (-350,-200),
'lisbonne' : (-350,-300),
'amsterdam' : (-250,200),
'bruxelles' : (-250,100),
'paris' : (-250,0),
'marseille' : (-250,-100),
'barcelone' : (-250,-200),
'cadix' : (-250,-300),
'essen' : (-150,200),
'francfort' : (-150,100),
'zurich' : (-150,0),
'venise' :(-150,-100),
'rome' : (-150,-200),
'palerme' : (-150,-300),
'copenhague' : (-50,300),
'dantzig' :(-50,200),
'berlin' : (-50,100),
'munich' : (-50,0),
'zagreb' : (-50,-100),
'brindisi' : (-50,-200),
'stockholm' : (50,300),
'riga' : (50,200),
'varsovie' : (50,100),
'vienne' : (50,0),
'budapest' : (50,-100),
'sarajevo' : (50,-200),
'athenes' :(50,-300),
'petrograd' : (150,200),
'vilnius' : (150,100),
'kiev' : (150,0),
'bucarest' : (150,-100),
'sofia' : (150,-200),
'smyrne' : (150,-300),
'moscou' : (350,300),
'smolensk' : (250,200),
'kharkiv' : (250,100),
'rostov' : (250,0),
'sebastopol' : (250,-100),
'constantinople' : (250,-200),
'ankara' : (250,-300),
'sotchi' : (350,-100),
'erzurum' : (350,-200)
}

