


import pygame

# --- INITIALISATION --
# --- PARAMÈTRES ---
T_ecran = (1920, 1080)

# is_dragging = False
def coefres (T_ecran : tuple, resact : tuple, score : bool) :
    return pygame.Rect((resact[0]/800)*T_ecran[0], (resact[1]/535)*T_ecran[1], (resact[2]/800)*T_ecran[0], (resact[3]*T_ecran[1]/(600*(3* score+1))))

z1 = [
    {"nom": "jaune", "rect": coefres(T_ecran,(390, 420, 50, 15),True), "prof": 0.75, "score": True},#0
    {"nom": "verte", "rect": coefres(T_ecran,(210, 394, 50, 15),True), "prof": 0.75, "score": True},#1
    {"nom": "noire",   "rect": coefres(T_ecran,(560, 391, 50, 15),True) , "prof": 0.75, "score": True}, #2
    {"nom": "tele",    "rect": coefres(T_ecran,(365, 290, 70, 70),False) , "prof": 0.75, "score": False},#3
    {"nom": "cube_bleu",    "rect": coefres(T_ecran,(0, 210, 80, 130),False) , "prof": 0.75, "score": False},#4
    {"nom": "cube_gris",    "rect": coefres(T_ecran,(0, 340, 140, 260),False) , "prof": 0.75, "score": False},#5
    {"nom": "objet_marron",    "rect": coefres(T_ecran,(633, 402, 170, 50) , False) , "prof": 0.75, "score": False},#6
    {"nom": "sol1", "rect": coefres(T_ecran,(0, 500, T_ecran[0], 100),False), "prof": 0.75, "score": False},#7
    {"nom": "sol3", "rect": coefres(T_ecran,(0, 450, T_ecran[0], 100),False), "prof": 0.74, "score": False},#8
    {"nom": "sol2", "rect": coefres(T_ecran,(0, 470, T_ecran[0], 100),False), "prof": 0.75, "score": False},#9
    {"nom": "coin_vertdroit", "rect": coefres(T_ecran,(200, 390, 10, 100),False), "prof": 0.75, "score": False},#10
    {"nom": "coin_vertdroit", "rect": coefres(T_ecran,(260, 390, 10, 100),False), "prof": 0.75, "score": False},#11
    {"nom": "coin_verttop", "rect": coefres(T_ecran,(200, 330, 155,10 ),False), "prof": 0.75, "score": False},#12
    {"nom": "coin_noirgauche", "rect": coefres(T_ecran,(550, 391, 10, 100),False), "prof": 0.75, "score": False},#13
    {"nom": "coin_noirdroit", "rect": coefres(T_ecran,(610, 391, 10, 100),False), "prof": 0.75, "score": False},#14
    {"nom": "coin_noirtop", "rect": coefres(T_ecran,(550, 380, 70, 10),False), "prof": 0.75, "score": False},#15
    {"nom": "coin_jaunegauche", "rect": coefres(T_ecran,(380, 420, 10, 100),False), "prof": 0.75, "score": False},#16
    {"nom": "coin_jaunedroit", "rect": coefres(T_ecran,(450, 420, 10, 100),False), "prof": 0.75, "score": False},#17
    {"nom": "pizza", "rect": coefres(T_ecran,(280, 305, 40, 30),False), "prof": 0.75, "score": False}#18



]
plan1 = [[z1[0],  z1[4], z1[5], z1[7]], [z1[1], z1[2],z1[9], z1[10],z1[11],z1[4], z1[5], z1[13],z1[14],z1[16],z1[17]], [z1[3],z1[6],z1[8],z1[4], z1[5],z1[12], z1[9], z1[10],z1[13],z1[14],z1[15],z1[16],z1[17],z1[18]]]


z2=[
    {"nom": "verte", "rect": coefres(T_ecran,(425, 400, 40, 70),True), "prof": 0.75, "score": True},
    {"nom": "jaune", "rect": coefres(T_ecran,(210, 380, 40, 60),True), "prof": 0.75, "score": True},
    {"nom": "noir", "rect": coefres(T_ecran,(570, 370, 30, 60),True), "prof": 0.75, "score": True},
    {"nom": "cube_bleu", "rect": coefres(T_ecran,(1, 202, 82, 130),False), "prof": 0.75, "score": False},
    {"nom": "cube_gris", "rect": coefres(T_ecran,(1, 340, 140, 250),False), "prof": 0.75, "score": False},
    {"nom": "sol1", "rect": coefres(T_ecran,(0, 500, T_ecran[0], 100),False), "prof": 0.75, "score": False},
    {"nom": "sol3", "rect": coefres(T_ecran,(0, 400, T_ecran[0], 50),False), "prof": 0.75, "score": False},
    {"nom": "sol2", "rect": coefres(T_ecran,(0, 450, T_ecran[0], 50),False), "prof": 0.75, "score": False}
]
plan2=[[z2[3],z2[4],z2[5]],[z2[0],z2[7]],[z2[1],z2[2],z2[6]]]

z3=[
        {"nom": "verte", "rect": coefres(T_ecran,(151, 352, 60, 80),True), "prof": 0.75, "score": True},
        {"nom": "poubelle_verte_bordure", "rect": coefres(T_ecran,(150, 355, 63, 77),False), "prof": 0.75, "score": False},
        {"nom": "jaune", "rect": coefres(T_ecran,(546, 270, 55, 80),True), "prof": 0.75, "score": True},
        {"nom": "poubelle_jaune_bordure", "rect": coefres(T_ecran,(543, 273, 61, 77),False), "prof": 0.75, "score": False},
        {"nom": "noir", "rect": coefres(T_ecran,(335, 340, 30, 60),True), "prof": 0.75, "score": True},
        {"nom": "poubelle_noir_bordure", "rect": coefres(T_ecran,(329, 343, 42, 57),False), "prof": 0.75, "score": False},
        {"nom": "cube_bleu", "rect": coefres(T_ecran,(1, 130, 30, 120),False), "prof": 0.75, "score": False},
        {"nom": "cube_gris", "rect": coefres(T_ecran,(1, 251, 95, 350),False), "prof": 0.75, "score": False},
        # {"nom": "sol1", "rect": coefres(T_ecran,(0, 480, T_ecran[0], 120),False), "prof": 0.75, "score": False},
        {"nom": "sol3", "rect": coefres(T_ecran,(0, 400, T_ecran[0], 30),False), "prof": 0.75, "score": False},
        {"nom": "sol2", "rect": coefres(T_ecran,(0, 450, T_ecran[0], 50),False), "prof": 0.75, "score": False},
        {"nom": "table_poubelle_jaune", "rect": coefres(T_ecran,(470, 350, 130, 10),False), "prof": 0.75, "score": False},
        {"nom": "table_cote_noir", "rect": coefres(T_ecran,(190, 310, 140, 10),False), "prof": 0.75, "score": False}

  ]
plan3 = [ [z3[6],z3[7]] , [z3[0],z3[9],z3[1]] , [z3[4],z3[11],z3[8],z3[10],z3[2],z3[3],z3[5]] ]

def charg_donne_map(adresse_img):
    if adresse_img == "Image/mapLevel1.png":
        return plan1
    elif adresse_img == "Image/mapLevel2.png":
        return plan2
    elif adresse_img == "Image/mapLevel3.png":
        return plan3
