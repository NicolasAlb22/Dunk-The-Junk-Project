import pygame, random
from pygame.locals import *
import math
import choix_plan
from pygame import mixer


# def coefres (T_ecran : tuple, resact : tuple, score : bool) :
#     return pygame.Rect((resact[0]/1000)*T_ecran[0], (resact[1]/750)*T_ecran[1], (resact[2]/1000)*T_ecran[0], (resact[3]*T_ecran[1]/(750*(3* score+1))))


# --- DÉFINITION DES ZONES (Hitboxes) ---
# Ajoute ici tous les objets de l'image de Nicola


# z1 = [
#     {"nom": "jaune", "rect": coefres(T_ecran,(390, 420, 50, 15),True), "prof": 0.75, "score": True},#0
#     {"nom": "verte", "rect": coefres(T_ecran,(210, 394, 50, 15),True), "prof": 0.75, "score": True},#1
#     {"nom": "noire",   "rect": coefres(T_ecran,(560, 391, 50, 15),True) , "prof": 0.75, "score": True}, #2
#     {"nom": "tele",    "rect": coefres(T_ecran,(365, 290, 70, 70),False) , "prof": 0.75, "score": False},#3
#     {"nom": "cube_bleu",    "rect": coefres(T_ecran,(0, 210, 80, 130),False) , "prof": 0.75, "score": False},#4
#     {"nom": "cube_gris",    "rect": coefres(T_ecran,(0, 340, 140, 260),False) , "prof": 0.75, "score": False},#5
#     {"nom": "objet_marron",    "rect": coefres(T_ecran,(633, 402, 170, 50) , False) , "prof": 0.75, "score": False},#6
#     {"nom": "sol1", "rect": coefres(T_ecran,(0, 500, T_ecran[0], 100),False), "prof": 0.75, "score": False},#7
#     {"nom": "sol3", "rect": coefres(T_ecran,(0, 450, T_ecran[0], 100),False), "prof": 0.74, "score": False},#8
#     {"nom": "sol2", "rect": coefres(T_ecran,(0, 470, T_ecran[0], 100),False), "prof": 0.75, "score": False},#9
#     {"nom": "coin_vertdroit", "rect": coefres(T_ecran,(200, 390, 10, 100),False), "prof": 0.75, "score": False},#10
#     {"nom": "coin_vertdroit", "rect": coefres(T_ecran,(260, 390, 10, 100),False), "prof": 0.75, "score": False},#11
#     {"nom": "coin_verttop", "rect": coefres(T_ecran,(200, 330, 155,10 ),False), "prof": 0.75, "score": False},#12
#     {"nom": "coin_noirgauche", "rect": coefres(T_ecran,(550, 391, 10, 100),False), "prof": 0.75, "score": False},#13
#     {"nom": "coin_noirdroit", "rect": coefres(T_ecran,(610, 391, 10, 100),False), "prof": 0.75, "score": False},#14
#     {"nom": "coin_noirtop", "rect": coefres(T_ecran,(550, 380, 70, 10),False), "prof": 0.75, "score": False},#15
#     {"nom": "coin_jaunegauche", "rect": coefres(T_ecran,(380, 420, 10, 100),False), "prof": 0.75, "score": False},#16
#     {"nom": "coin_jaunedroit", "rect": coefres(T_ecran,(450, 420, 10, 100),False), "prof": 0.75, "score": False},#17
#     {"nom": "pizza", "rect": coefres(T_ecran,(280, 305, 40, 30),False), "prof": 0.75, "score": False}#18
#
#
#
# ]
# plan1 = [[z1[0],  z1[4], z1[5], z1[7]], [z1[1], z1[2],z1[9], z1[10],z1[11],z1[4], z1[5], z1[13],z1[14],z1[16],z1[17]], [z1[3],z1[6],z1[8],z1[4], z1[5],z1[12], z1[9], z1[10],z1[13],z1[14],z1[15],z1[16],z1[17],z1[18]]]


# z2=[
#     {"nom": "verte", "rect": coefres(T_ecran,(425, 400, 40, 70),True), "prof": 0.75, "score": True},
#     {"nom": "jaune", "rect": coefres(T_ecran,(210, 380, 40, 60),True), "prof": 0.75, "score": True},
#     {"nom": "noir", "rect": coefres(T_ecran,(570, 370, 30, 60),True), "prof": 0.75, "score": True},
#     {"nom": "cube_bleu", "rect": coefres(T_ecran,(1, 202, 82, 130),False), "prof": 0.75, "score": False},
#     {"nom": "cube_gris", "rect": coefres(T_ecran,(1, 340, 140, 250),False), "prof": 0.75, "score": False},
#     {"nom": "sol1", "rect": coefres(T_ecran,(0, 500, T_ecran[0], 100),False), "prof": 0.75, "score": False},
#     {"nom": "sol3", "rect": coefres(T_ecran,(0, 400, T_ecran[0], 50),False), "prof": 0.75, "score": False},
#     {"nom": "sol2", "rect": coefres(T_ecran,(0, 450, T_ecran[0], 50),False), "prof": 0.75, "score": False}
# ]
# plan2=[[z2[3],z2[4],z2[5]],[z2[0],z2[7]],[z2[1],z2[2],z2[6]]]

# z3=[
#         {"nom": "verte", "rect": coefres(T_ecran,(151, 352, 60, 80),True), "prof": 0.75, "score": True},
#         {"nom": "poubelle_verte_bordure", "rect": coefres(T_ecran,(150, 355, 63, 77),False), "prof": 0.75, "score": False},
#         {"nom": "jaune", "rect": coefres(T_ecran,(546, 270, 55, 80),True), "prof": 0.75, "score": True},
#         {"nom": "poubelle_jaune_bordure", "rect": coefres(T_ecran,(543, 273, 61, 77),False), "prof": 0.75, "score": False},
#         {"nom": "noir", "rect": coefres(T_ecran,(335, 340, 30, 60),True), "prof": 0.75, "score": True},
#         {"nom": "poubelle_noir_bordure", "rect": coefres(T_ecran,(329, 343, 42, 57),False), "prof": 0.75, "score": False},
#         {"nom": "cube_bleu", "rect": coefres(T_ecran,(1, 130, 30, 120),False), "prof": 0.75, "score": False},
#         {"nom": "cube_gris", "rect": coefres(T_ecran,(1, 251, 95, 350),False), "prof": 0.75, "score": False},
#         # {"nom": "sol1", "rect": coefres(T_ecran,(0, 480, T_ecran[0], 120),False), "prof": 0.75, "score": False},
#         {"nom": "sol3", "rect": coefres(T_ecran,(0, 400, T_ecran[0], 30),False), "prof": 0.75, "score": False},
#         {"nom": "sol2", "rect": coefres(T_ecran,(0, 450, T_ecran[0], 50),False), "prof": 0.75, "score": False},
#         {"nom": "table_poubelle_jaune", "rect": coefres(T_ecran,(470, 350, 130, 10),False), "prof": 0.75, "score": False},
#         {"nom": "table_cote_noir", "rect": coefres(T_ecran,(190, 310, 140, 10),False), "prof": 0.75, "score": False}
#
#   ]
# plan3 = [ [z3[6],z3[7]] , [z3[0],z3[9],z3[1]] , [z3[4],z3[11],z3[8],z3[10],z3[2],z3[3],z3[5]] ]

#Les bruitages
pygame.mixer.init()
v_sound = mixer.Sound("Music/csh.mp3")
v_sound.set_volume(1)
f_sound = mixer.Sound("Music/wrong.mp3")
f_sound.set_volume(1)
#---POUR ARGENT---#
class ArgentAnime:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.cible_x, self.cible_y = 1410, 45 # Coin haut-droite
        self.vitesse = 1000
        self.termine = False

    def update(self, dt):
        dx = self.cible_x - self.x
        dy = self.cible_y - self.y
        dist = math.hypot(dx, dy)
        if dist < 20: self.termine = True
        else:
            self.x += (dx/dist) * self.vitesse * dt
            self.y += (dy/dist) * self.vitesse * dt

# --- FONCTIONS ---


def dessiner_visee_pointillee(surface, couleur, origine, vx_init, vy_init):
    temp_x, temp_y = origine[0], origine[1]
    temp_vx, temp_vy = vx_init, vy_init
    dt_sim, g = 0.05, 800
    for i in range(12):
        temp_vx -= (0.0012 * temp_vx * abs(temp_vx)) * dt_sim
        temp_vy -= (0.0012 * temp_vy * abs(temp_vy)) * dt_sim
        temp_vy += g * dt_sim
        temp_x += temp_vx * dt_sim
        temp_y += temp_vy * dt_sim
        pygame.draw.circle(surface, couleur, (int(temp_x), int(temp_y)), 3)

def reset_balle(obj, POINT_ORIGINE):
    obj['en_vol'] = False
    obj['x'], obj['y'] = POINT_ORIGINE
    obj['vx'], obj['vy'] = 0, 0
    obj['distance'], obj['echelle'] = 0, 1.0
    return obj

def actualiser_physique(obj, dt, h_limite, POINT_ORIGINE):
    if obj['en_vol']:
        g, k = 800, 0.0012
        obj['vx'] -= (k * obj['vx'] * abs(obj['vx'])) * dt
        obj['vy'] -= (k * obj['vy'] * abs(obj['vy'])) * dt
        obj['vy'] += g * dt
        obj['x'] += obj['vx'] * dt
        obj['y'] += obj['vy'] * dt
        obj['distance'] += 2.5 * dt
        obj['echelle'] = 1.0 / (1.0 + obj['distance'] * 0.2)
        #if (obj['y'] > h_limite + 100 and obj['vy'] > 0) or obj['echelle'] < 0.15:
        #    obj = reset_balle(obj, POINT_ORIGINE)
    return obj


def verifier_tous_les_impacts(obj_balle, liste_des_objets):
    if not obj_balle['en_vol']: return None

    # On crée un rect autour de la position actuelle de la balle
    balle_rect = pygame.Rect(obj_balle['x'] - 10, obj_balle['y'] - 10, 20, 20)

    for zone in liste_des_objets:
        if zone['rect'].colliderect(balle_rect):
            # IMPORTANT : On vérifie si la balle a atteint OU dépassé la profondeur de l'objet
            # Au lieu de chercher l'égalité parfaite, on regarde si elle est "plus loin"
            if obj_balle['echelle'] <= zone['prof']+0.05:
                return zone
    return None


# --- BOUCLE PRINCIPALE ---
def lancer(fenetre, dico, plan, image, argent, boutons):
    largeur, hauteur = fenetre.get_size()
    POINT_ORIGINE = (largeur // 2, hauteur - 200)
    is_dragging = False
    dechet = initialiser_dechet(dico, POINT_ORIGINE)
    img = pygame.image.load(image).convert_alpha()
    horloge = pygame.time.Clock()
    fps = 60
    img = pygame.transform.scale(img, (largeur,hauteur))
    animations = []
    police = pygame.font.SysFont("Arial", 40, bold=True)
    temps_vol = 0
    while True:
        fenetre.blit(img, [0, 0])
        dt = horloge.tick(fps) / 1000.0
        mouse_pos = pygame.mouse.get_pos()
        hit_box_souris = pygame.Rect(pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1], 10, 15)
        for event in pygame.event.get():
            for bouton in boutons:
                bouton.est_dessus(hit_box_souris)
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
            if event.type == MOUSEBUTTONDOWN:
                for bouton in boutons:
                    if bouton.dessus:
                        if bouton.nom == 'menu':
                            return "menu"
                        else:
                            return "reglage"
                if not dechet['en_vol'] and math.hypot(event.pos[0] - dechet['x'], event.pos[1] - dechet['y']) < 60:
                    is_dragging = True
            if event.type == MOUSEBUTTONUP and is_dragging:
                is_dragging = False
                dx_tens, dy_tens = dechet['x'] - POINT_ORIGINE[0], dechet['y'] - POINT_ORIGINE[1]
                if math.hypot(dx_tens, dy_tens) > 20:
                    puissance = 18
                    dechet['vx'], dechet['vy'], dechet['en_vol'] = -dx_tens * puissance, -dy_tens * puissance, True
                    print(dy_tens)
                    if dy_tens <=65:
                        lst=plan[0]
                    elif dy_tens <=110:
                        lst=plan[1]
                    else:
                        lst=plan[2]

                else:
                    ArgentAnime(dechet['x'], dechet['y'].update(dt))
                    txt_gain = police.render("-3€", True, (255, 215, 0))
                    fenetre.blit(txt_gain, (anim.x, anim.y))
                    if anim.termine: animations.remove(anim)
                    reset_balle(dechet, POINT_ORIGINE)
                    dechet = initialiser_dechet(dico, POINT_ORIGINE)

        if is_dragging:
            dx_m, dy_m = mouse_pos[0] - POINT_ORIGINE[0], mouse_pos[1] - POINT_ORIGINE[1]
            dist_souris = math.hypot(dx_m, dy_m)
            if dist_souris > 0:
                tension_max, dist_visuelle = 160, math.sqrt(dist_souris) * 12
                dist_visuelle = min(dist_visuelle, tension_max)
                angle = math.atan2(dy_m, dx_m)
                dechet['x'] = POINT_ORIGINE[0] + math.cos(angle) * dist_visuelle
                dechet['y'] = POINT_ORIGINE[1] + math.sin(angle) * dist_visuelle

        dechet = actualiser_physique(dechet, dt, hauteur, POINT_ORIGINE)
        # Si la balle est en vol, on augmente le compteur de temps
        if dechet['en_vol']:
            temps_vol += dt
            # Si plus de 8 secondes, on reset
            if (temps_vol > 4) or (dechet['y'] > hauteur + 100 and dechet['vy'] > 0) or dechet['echelle'] < 0.15:
                argent.ajoute_argent(-3)
                temps_vol = 0
                reset_balle(dechet, POINT_ORIGINE)
                dechet = initialiser_dechet(dico, POINT_ORIGINE)


        else:
            # Si la balle n'est pas en vol (au repos), on remet le compteur à zéro
            temps_vol = 0
        # --- LOGIQUE D'IMPACT ---
        if dechet['en_vol']:
            impact = verifier_tous_les_impacts(dechet, lst)

            if impact:
                if impact['score'] and dechet['vy'] > 0:
                    if dechet['type']== impact['nom'] :
                        ajout = 10
                    else:
                        ajout = -5
                    reset_balle(dechet, POINT_ORIGINE)
                    dechet = initialiser_dechet(dico, POINT_ORIGINE)
                    animations.append(ArgentAnime(dechet['x'], dechet['y']))

                else :
                    # --- REBOND FLUIDE ET PHSIQUE ---

                    # # 1. Calcul de l'angle d'éjection (Horizontal)
                    # centre_objet = impact['rect'].centerx
                    # ecart = dechet['x'] - centre_objet
                    # # On modifie la vitesse X progressivement au lieu de la fixer
                    # dechet['vx'] += ecart * 5  # Force latérale

                    # 2. Rebond Vertical (Vertical)
                    # On inverse le VY seulement si la balle descend (évite les doubles rebonds)
                    if dechet['y'] < impact['rect'].y:

                        if dechet['vy'] > 0:
                            dechet['vy'] = -dechet['vy'] * 0.6  # Garde 60% de l'élan
                            dechet['vy'] -= 100  # Un petit "pop" vers le haut
                    else:
                        dechet['vx'] = -dechet['vx']

                    # 3. AU LIEU DE TÉLÉPORTER : On pousse juste la balle hors du rectangle
                    # pour qu'elle ne soit plus en collision à la frame suivante
                    # if dechet['y'] < impact['rect'].centery:
                    #     while impact['rect'].collidepoint(dechet['x'], dechet['y']):
                    #         dechet['y'] -= 1  # On remonte pixel par pixel jusqu'à sortir
                    #
                    # # 4. On ralentit un peu la prise de distance (effet d'impact)
                    # dechet['distance'] = max(0, dechet['distance'] - 0.1)

                print(f"Impact fluide sur {impact['nom']} | VX: {int(dechet['vx'])}")
        # --- DESSIN ---
        # fenetre.fill((50, 80, 120)) # Remplace par ton image de fond : fenetre.blit(image_fond, (0,0))

        # Dessin des hitboxes
        # for tab in plan:
        #     for obj in tab:
        #         couleur_box = (0, 255, 0) if obj['score'] else (255, 0, 0)
        #         pygame.draw.rect(fenetre, couleur_box, obj['rect'], 2)

        # Dessin de la balle avec gestion simple de profondeur
        # 1. On calcule la taille (diamètre)
        taille = max(int(80 * dechet['echelle']), 8)

        # 2. On CRÉE la nouvelle image redimensionnée et on la stocke dans une variable
        skin_redim = pygame.transform.scale(dechet['image'], (taille, taille))

        # 3. On affiche la nouvelle image (skin_redim) en la centrant
        fenetre.blit(skin_redim, (int(dechet['x'] - taille // 2), int(dechet['y'] - taille // 2)))
        # pygame.draw.circle(fenetre, (100, 255, 100), (int(dechet['x']), int(dechet['y'])), taille)

        if is_dragging:
            pygame.draw.line(fenetre, (255, 255, 255), POINT_ORIGINE, (int(dechet['x']), int(dechet['y'])), 2)
            dessiner_visee_pointillee(fenetre, (255, 255, 255), POINT_ORIGINE, (POINT_ORIGINE[0]-dechet['x'])*16, (POINT_ORIGINE[1]-dechet['y'])*16)
        for anim in animations[:]:
            anim.update(dt)
            if ajout == 10:
                txt = "+10€"
            else:
                txt = "-5€"
            txt_gain = police.render(txt, True, (255, 215, 0))
            fenetre.blit(txt_gain, (anim.x, anim.y))
            if anim.termine:
                animations.remove(anim)
                if ajout == 10:
                    argent.ajoute_argent(10)
                    v_sound.play(1,3)
                else:
                    f_sound.play(1,4)
                    argent.ajoute_argent(-5)

            # Affichage du score total fixe
        txt_total = police.render(f"Argent: {argent.somme}€", True, (255, 215, 0))
        fenetre.blit(txt_total, (1300, 50))
        for bouton in boutons:
            bouton.afficher()
        pygame.display.flip()


def initialiser_dechet(dico, POINT_ORIGINE):
    ordure = chosir_dechet(dico)
    return {
        'x': POINT_ORIGINE[0], 'y': POINT_ORIGINE[1],
        'vx': 0, 'vy': 0, 'distance': 0, 'echelle': 1.0, 'en_vol': False,
        'type': ordure['type'],
        'image': pygame.transform.scale(pygame.image.load(ordure['image']).convert_alpha(), (60, 60)),
    }

def transition(image, argent, boutons, dico, fenetre):
    plan = choix_plan.charg_donne_map(image)
    return lancer(fenetre, dico, plan, image, argent, boutons)

def chosir_dechet(dico):
    tab = ["verte","jaune","noire"]
    a = random.randint(0, 2)
    choisi = dico[tab[a]]
    b = random.randint(0, len(choisi)-1)
    return choisi[b]

# lancer(T_ecran, ordure, plan1,"Images/mapLevel1.png" )