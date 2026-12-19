## objets: cartes, plateau, pas de fonctions!

def cartes_wagon():    
    return 12*["rouge"] + 12*["bleu"] + 12*["jaune"] + 12*["vert"] + 12*["orange"] + 12*["violet"] + 12*["noir"] + 12*["blanc"] + 14*["joker"]

def destination_longue():
    return [
["cadix","stockholm",21],
["lisbonne","dantzig",20],
["brest","petrograd",20],
["edimbourg","athenes",21],
["palerme","moscou",20],
["copenhague","erzurum",21]
]

def destination_courte():
    return [
    ['madrid','zurich',8],
    ['brest','venise',8],
    ['zurich','brindisi',6],
    ['londres','berlin',7],
    ['amsterdam','pampelune',7],
    ['berlin','rome',9],
    ['berlin','moscou',12],
    ['bruxelles','dantzig',9],
    ['zagreb','brindisi',6],
    ['rostov','erzurum',5],
    ['zurich','budapest',6],
    ['kiev','petrograd',6],
    ['sarajevo','sebastopol',8],
    ['londres','vienne',10],
    ['barcelone','munich',8],
    ['marseille','essen',8],
    ['brest','marseille',7],
    ['essen','kiev',10],
    ['francfort','smolensk',13],
    ['paris','zagreb',7],
    ['venise','constantinople',10],
    ['varsovie','smolensk',6],
    ['rome','smyrne',8],
    ['ankara','kharkiv',10],
    ['edimbourg','paris',7],
    ['palerme','constantinople',8],
    ['francfort','copenhague',5],
    ['madrid','dieppe',8],
    ['budapest','sofia',5],
    ['athenes','ankara',5],
    ['athenes','vilnius',11],
    ['smolensk','rostov',8],
    ['kiev','sotchi',8],
    ['barcelone','bruxelles',8],
    ['riga','bucarest',10],
    ['sofia','smyrne',5],
    ['berlin','bucarest',8],
    ['amsterdam','vilnius',12]]

def plateau():
    return {

'lisbonne': {
    'cadix':[{'taille':2,'couleur':'bleu','joueur':None}],
    'madrid':[{'taille':3,'couleur':'violet','joueur':None}]},

'cadix': {
    'lisbonne':[{'taille':2,'couleur':'bleu','joueur':None}],
    'madrid':[{'taille':3,'couleur':'orange','joueur':None}]},

'madrid': {
    'lisbonne':[{'taille':3,'couleur':'violet','joueur':None}],
    'cadix':[{'taille':3,'couleur':'orange','joueur':None}],
    'pampelune':[{'taille':3,'couleur':'noir','joueur':None},{'taille':3,'couleur':'blanc','joueur':None}],
    'barcelone':[{'taille':2,'couleur':'jaune','joueur':None}]},

'pampelune': {
    'madrid':[{'taille':3,'couleur':'noir','joueur':None},{'taille':3,'couleur':'blanc','joueur':None}],
    'barcelone':[{'taille':2,'couleur':'gris','joueur':None}],
    'brest':[{'taille':4,'couleur':'violet','joueur':None}],
    'paris':[{'taille':4,'couleur':'bleu','joueur':None},{'taille':4,'couleur':'vert','joueur':None}],
    'marseille':[{'taille':4,'couleur':'rouge','joueur':None}]},

'barcelone': {
    'madrid':[{'taille':2,'couleur':'jaune','joueur':None}],
    'pampelune':[{'taille':2,'couleur':'gris','joueur':None}],
    'marseille':[{'taille':4,'couleur':'gris','joueur':None}]},

'brest': {
    'dieppe':[{'taille':2,'couleur':'orange','joueur':None}],
    'paris':[{'taille':3,'couleur':'noir','joueur':None}],
    'pampelune':[{'taille':4,'couleur':'violet','joueur':None}]},

'paris': {
    'pampelune':[{'taille':4,'couleur':'bleu','joueur':None},{'taille':4,'couleur':'vert','joueur':None}],
    'brest':[{'taille':4,'couleur':'noir','joueur':None}],
    'dieppe':[{'taille':1,'couleur':'violet','joueur':None}],
    'bruxelles':[{'taille':2,'couleur':'jaune','joueur':None},{'taille':2,'couleur':'rouge','joueur':None}],
    'francfort':[{'taille':3,'couleur':'blanc','joueur':None},{'taille':3,'couleur':'orange','joueur':None}], 
    'zurich':[{'taille':3,'couleur':'gris','joueur':None}], 
    'marseille':[{'taille':4,'couleur':'gris','joueur':None}]},

'marseille': {
    'barcelone':[{'taille':4,'couleur':'gris','joueur':None}],
    'pampelune':[{'taille':4,'couleur':'rouge','joueur':None}],
    'paris':[{'taille':4,'couleur':'gris','joueur':None}],
    'zurich':[{'taille':2,'couleur':'violet','joueur':None}],
    'rome':[{'taille':4,'couleur':'gris','joueur':None}]},
    
'dieppe': {
    'brest':[{'taille':2,'couleur':'orange','joueur':None}],
    'londres':[{'taille':2,'couleur':'1_joker','joueur':None},{'taille':2,'couleur':'1_joker','joueur':None}],
    'bruxelles':[{'taille':2,'couleur':'vert','joueur':None}],
    'paris':[{'taille':1,'couleur':'violet','joueur':None}]},

'bruxelles': {
    'paris':[{'taille':2,'couleur':'jaune','joueur':None},{'taille':2,'couleur':'rouge','joueur':None}],
    'dieppe':[{'taille':2,'couleur':'vert','joueur':None}],
    'amsterdam':[{'taille':1,'couleur':'noir','joueur':None}],
    'francfort':[{'taille':2,'couleur':'bleu','joueur':None}]},

'francfort': {
    'paris':[{'taille':3,'couleur':'blanc','joueur':None},{'taille':3,'couleur':'orange','joueur':None}],
    'bruxelles':[{'taille':2,'couleur':'bleu','joueur':None}],
    'amsterdam':[{'taille':2,'couleur':'blanc','joueur':None}],
    'essen':[{'taille':2,'couleur':'vert','joueur':None}],
    'berlin':[{'taille':3,'couleur':'noir','joueur':None},{'taille':3,'couleur':'rouge','joueur':None}],
    'munich':[{'taille':2,'couleur':'violet','joueur':None}]},
    
'zurich': {
    'marseille':[{'taille':2,'couleur':'violet','joueur':None}],
    'paris':[{'taille':3,'couleur':'gris','joueur':None}],
    'munich':[{'taille':2,'couleur':'jaune','joueur':None}],
    'venise':[{'taille':2,'couleur':'vert','joueur':None}]},
    
'rome': {
    'marseille':[{'taille':4,'couleur':'gris','joueur':None}],
    'venise':[{'taille':2,'couleur':'noir','joueur':None}],
    'brindisi':[{'taille':2,'couleur':'blanc','joueur':None}],
    'palerme':[{'taille':4,'couleur':'1_joker','joueur':None}]},
    
'londres': {
    'dieppe':[{'taille':2,'couleur':'1_joker','joueur':None},{'taille':2,'couleur':'1_joker','joueur':None}],
    'edimbourg':[{'taille':4,'couleur':'noir','joueur':None}, {'taille':4,'couleur':'orange','joueur':None}],
    'amsterdam':[{'taille':2,'couleur':'2_joker','joueur':None}]},

'amsterdam': {
    'bruxelles':[{'taille':1,'couleur':'noir','joueur':None}],
    'londres':[{'taille':2,'couleur':'2_joker','joueur':None}],
    'essen':[{'taille':3,'couleur':'jaune','joueur':None}],
    'francfort':[{'taille':2,'couleur':'blanc','joueur':None}]},

'essen': {
    'francfort':[{'taille':2,'couleur':'vert','joueur':None}],
    'amsterdam':[{'taille':3,'couleur':'jaune','joueur':None}],
    'copenhague':[{'taille':3,'couleur':'1_joker','joueur':None},{'taille':3,'couleur':'1_joker','joueur':None}],
    'berlin':[{'taille':2,'couleur':'bleu','joueur':None}]},
    
'berlin': {
    'francfort':[{'taille':3,'couleur':'noir','joueur':None},{'taille':3,'couleur':'rouge','joueur':None}],
    'essen':[{'taille':2,'couleur':'bleu','joueur':None}],
    'dantzig':[{'taille':4,'couleur':'gris','joueur':None}],
    'varsovie':[{'taille':4,'couleur':'violet','joueur':None},{'taille':4,'couleur':'jaune','joueur':None}],
    'vienne':[{'taille':3,'couleur':'vert','joueur':None}]},

'munich': {
    'zurich':[{'taille':2,'couleur':'jaune','joueur':None}],
    'francfort':[{'taille':2,'couleur':'violet','joueur':None}],
    'vienne':[{'taille':3,'couleur':'orange','joueur':None}],
    'venise':[{'taille':2,'couleur':'bleu','joueur':None}]},

'venise': {
    'zurich':[{'taille':2,'couleur':'vert','joueur':None}],
    'munich':[{'taille':2,'couleur':'bleu','joueur':None}],
    'rome':[{'taille':2,'couleur':'noir','joueur':None}],
    'zagreb':[{'taille':2,'couleur':'gris','joueur':None}]},

'brindisi': {
    'palerme':[{'taille':3,'couleur':'1_joker','joueur':None}],
    'rome':[{'taille':2,'couleur':'blanc','joueur':None}],
    'athenes':[{'taille':4,'couleur':'1_joker','joueur':None}]},
    
'palerme': {
    'rome':[{'taille':4,'couleur':'1_joker','joueur':None}],
    'brindisi':[{'taille':3,'couleur':'1_joker','joueur':None}],
    'smyrne':[{'taille':6,'couleur':'2_joker','joueur':None}]}, 

'edimbourg': {
    'londres':[{'taille':4,'couleur':'noir','joueur':None},{'taille':4,'couleur':'orange','joueur':None}]},
    
'copenhague': {
    'essen':[{'taille':3,'couleur':'1_joker','joueur':None},{'taille':3,'couleur':'1_joker','joueur':None}],
    'stockholm':[{'taille':3,'couleur':'jaune','joueur':None},{'taille':3,'couleur':'blanc','joueur':None}]}, 

'dantzig': {
    'berlin':[{'taille':4,'couleur':'gris','joueur':None}],
    'riga':[{'taille':3,'couleur':'noir','joueur':None}], 
    'varsovie':[{'taille':2,'couleur':'gris','joueur':None}]},
    
'varsovie': {
    'vienne':[{'taille':4,'couleur':'bleu','joueur':None}],
    'berlin':[{'taille':4,'couleur':'violet','joueur':None},{'taille':4,'couleur':'jaune','joueur':None}],
    'dantzig':[{'taille':2,'couleur':'gris','joueur':None}],
    'vilnius':[{'taille':3,'couleur':'rouge','joueur':None}],
    'kiev':[{'taille':4,'couleur':'gris','joueur':None}]},
    
'vienne': {
    'zagreb':[{'taille':2,'couleur':'gris','joueur':None}],
    'munich':[{'taille':3,'couleur':'orange','joueur':None}],
    'berlin':[{'taille':3,'couleur':'vert','joueur':None}],
    'varsovie':[{'taille':4,'couleur':'bleu','joueur':None}],
    'budapest':[{'taille':1,'couleur':'rouge','joueur':None},{'taille':1,'couleur':'blanc','joueur':None}]}, 

'zagreb': {
    'venise':[{'taille':2,'couleur':'gris','joueur':None}],
    'vienne':[{'taille':2,'couleur':'gris','joueur':None}],
    'budapest':[{'taille':2,'couleur':'orange','joueur':None}],
    'sarajevo':[{'taille':3,'couleur':'rouge','joueur':None}]}, 

'athenes': {
    'brindisi':[{'taille':4,'couleur':'1_joker','joueur':None}],
    'sarajevo':[{'taille':4,'couleur':'vert','joueur':None}],
    'sofia':[{'taille':3,'couleur':'violet','joueur':None}], 
    'smyrne':[{'taille':2,'couleur':'1_joker','joueur':None}]},
    
'smyrne': {
    'athenes':[{'taille':2,'couleur':'1_joker','joueur':None}],
    'palerme':[{'taille':6,'couleur':'2_joker','joueur':None}],
    'constantinople':[{'taille':2,'couleur':'gris','joueur':None}], 
    'ankara':[{'taille':3,'couleur':'orange','joueur':None}]}, 
    
'stockholm': {
    'petrograd':[{'taille':8,'couleur':'gris','joueur':None}],
    'copenhague':[{'taille':3,'couleur':'jaune','joueur':None},{'taille':3,'couleur':'blanc','joueur':None}]},
    
'riga': {
    'dantzig':[{'taille':3,'couleur':'noir','joueur':None}],
    'vilnius':[{'taille':4,'couleur':'vert','joueur':None}],
    'petrograd':[{'taille':4,'couleur':'gris','joueur':None}]},
    
'vilnius': {
    'varsovie':[{'taille':3,'couleur':'rouge','joueur':None}],
    'riga':[{'taille':4,'couleur':'vert','joueur':None}],
    'petrograd':[{'taille':4,'couleur':'bleu','joueur':None}],
    'smolensk':[{'taille':3,'couleur':'jaune','joueur':None}], 
    'kiev':[{'taille':2,'couleur':'gris','joueur':None}]},

'kiev': {
    'bucarest':[{'taille':4,'couleur':'gris','joueur':None}], 
    'budapest':[{'taille':6,'couleur':'gris','joueur':None}],
    'varsovie':[{'taille':4,'couleur':'gris','joueur':None}],
    'vilnius':[{'taille':2,'couleur':'gris','joueur':None}],
    'smolensk':[{'taille':3,'couleur':'rouge','joueur':None}],
    'kharkiv':[{'taille':4,'couleur':'gris','joueur':None}]},

'budapest': {
    'zagreb':[{'taille':2,'couleur':'orange','joueur':None}],
    'vienne':[{'taille':1,'couleur':'rouge','joueur':None},{'taille':1,'couleur':'blanc','joueur':None}],
    'kiev':[{'taille':6,'couleur':'gris','joueur':None}],
    'bucarest':[{'taille':4,'couleur':'gris','joueur':None}],
    'sarajevo':[{'taille':3,'couleur':'violet','joueur':None}]},

'sarajevo': {
    'athenes':[{'taille':4,'couleur':'vert','joueur':None}],
    'zagreb':[{'taille':3,'couleur':'rouge','joueur':None}],
    'budapest':[{'taille':3,'couleur':'violet','joueur':None}],
    'sofia':[{'taille':2,'couleur':'gris','joueur':None}]},

'sofia': {
    'athenes':[{'taille':3,'couleur':'violet','joueur':None}],
    'sarajevo':[{'taille':2,'couleur':'gris','joueur':None}],
    'bucarest':[{'taille':2,'couleur':'gris','joueur':None}],
    'constantinople':[{'taille':3,'couleur':'bleu','joueur':None}]},

'constantinople': {
    'smyrne':[{'taille':2,'couleur':'gris','joueur':None}],
    'sofia':[{'taille':3,'couleur':'bleu','joueur':None}],
    'bucarest':[{'taille':3,'couleur':'jaune','joueur':None}],
    'sebastopol':[{'taille':4,'couleur':'2_joker','joueur':None}],
    'ankara':[{'taille':2,'couleur':'gris','joueur':None}]},
    
'ankara': {
    'smyrne':[{'taille':3,'couleur':'orange','joueur':None}],
    'constantinople':[{'taille':2,'couleur':'gris','joueur':None}],
    'erzurum':[{'taille':3,'couleur':'noir','joueur':None}]},

'petrograd': {
    'stockholm':[{'taille':8,'couleur':'gris','joueur':None}],
    'riga':[{'taille':4,'couleur':'gris','joueur':None}],
    'vilnius':[{'taille':4,'couleur':'bleu','joueur':None}],
    'moscou':[{'taille':4,'couleur':'blanc','joueur':None}]},

'smolensk': {
    'vilnius':[{'taille':3,'couleur':'jaune','joueur':None}],
    'moscou':[{'taille':2,'couleur':'orange','joueur':None}],
    'kiev':[{'taille':3,'couleur':'rouge','joueur':None}]},

'bucarest': {
    'sofia':[{'taille':2,'couleur':'gris','joueur':None}],
    'budapest':[{'taille':4,'couleur':'gris','joueur':None}],
    'kiev':[{'taille':4,'couleur':'gris','joueur':None}],
    'sebastopol':[{'taille':4,'couleur':'blanc','joueur':None}],
    'constantinople':[{'taille':3,'couleur':'jaune','joueur':None}]},

'kharkiv': {
    'kiev':[{'taille':4,'couleur':'gris','joueur':None}],
    'moscou':[{'taille':4,'couleur':'gris','joueur':None}],
    'rostov':[{'taille':2,'couleur':'vert','joueur':None}]},
    
'sebastopol': {
    'bucarest':[{'taille':4,'couleur':'blanc','joueur':None}],
    'rostov':[{'taille':4,'couleur':'gris','joueur':None}],
    'sotchi':[{'taille':2,'couleur':'1_joker','joueur':None}],
    'erzurum':[{'taille':4,'couleur':'2_joker','joueur':None}],
    'constantinople':[{'taille':4,'couleur':'2_joker','joueur':None}]},
    
'erzurum': {    
    'ankara':[{'taille':3,'couleur':'noir','joueur':None}],
    'sebastopol':[{'taille':4,'couleur':'2_joker','joueur':None}],
    'sotchi':[{'taille':3,'couleur':'rouge','joueur':None}]},
    
'moscou': {
    'kharkiv':[{'taille':4,'couleur':'gris','joueur':None}],
    'smolensk':[{'taille':2,'couleur':'orange','joueur':None}],
    'petrograd':[{'taille':4,'couleur':'blanc','joueur':None}]},

'rostov': {
    'sotchi':[{'taille':2,'couleur':'gris','joueur':None}],
    'sebastopol':[{'taille':4,'couleur':'gris','joueur':None}],
    'kharkiv':[{'taille':2,'couleur':'vert','joueur':None}]},
    
'sotchi': {
    'erzurum':[{'taille':3,'couleur':'rouge','joueur':None}],
    'sebastopol':[{'taille':2,'couleur':'1_joker','joueur':None}],
    'rostov':[{'taille':2,'couleur':'gris','joueur':None}]}
    
    }
 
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

villes = [
'edimbourg',
'londres' ,
'dieppe',
'brest',
'pampelune',
'madrid',
'lisbonne' ,
'amsterdam',
'bruxelles',
'paris' ,
'marseille',
'barcelone',
'cadix',
'essen',
'francfort' ,
'zurich' ,
'venise' ,
'rome' ,
'palerme',  
'copenhague' ,
'dantzig' ,
'berlin' ,
'munich',
'zagreb' ,
'brindisi' ,
'stockholm' ,
'riga' ,
'varsovie',
'vienne' ,
'budapest' ,
'sarajevo',
'athenes' ,
'petrograd' ,
'vilnius',
'kiev' ,
'bucarest',
'sofia' ,
'smyrne' ,
'moscou',
'smolensk',
'kharkiv',
'rostov',
'sebastopol',
'constantinople',
'ankara',
'sotchi',
'erzurum',
]

def couleurs():
    return ["rouge","bleu","jaune","vert","orange","violet","noir","blanc"]