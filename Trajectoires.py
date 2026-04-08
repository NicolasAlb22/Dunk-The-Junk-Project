import pygame
from pygame.locals import *
import math

# --- INITIALISATION ---
pygame.init()
horloge = pygame.time.Clock()
fps = 60
fenetre = pygame.display.set_mode((1920, 1080), pygame.FULLSCREEN)
largeur, hauteur = fenetre.get_size()

# --- PARAMÈTRES ---
POINT_ORIGINE = (largeur // 2, hauteur - 200)

dechet = {
    'x': POINT_ORIGINE[0], 'y': POINT_ORIGINE[1],
    'vx': 0, 'vy': 0, 'distance': 0, 'echelle': 1.0, 'en_vol': False
}

is_dragging = False

# --- DÉFINITION DES ZONES (Hitboxes) ---
# Ajoute ici tous les objets de l'image de Nicola
zones_interactives = [
    {"nom": "poubelle_verte", "rect": pygame.Rect(495, 620, 160, 200), "prof": 0.50, "score": True},
    {"nom": "poubelle_jaune", "rect": pygame.Rect(915, 660, 200, 250), "prof": 0.45, "score": True},
    {"nom": "tele_mousse",    "rect": pygame.Rect(875, 475, 170, 150), "prof": 0.35, "score": False} # Obstacle derrière
]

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

def reset_balle(obj):
    obj['en_vol'] = False
    obj['x'], obj['y'] = POINT_ORIGINE
    obj['vx'], obj['vy'] = 0, 0
    obj['distance'], obj['echelle'] = 0, 1.0
    return obj

def actualiser_physique(obj, dt, h_limite):
    if obj['en_vol']:
        g, k = 800, 0.0012
        obj['vx'] -= (k * obj['vx'] * abs(obj['vx'])) * dt
        obj['vy'] -= (k * obj['vy'] * abs(obj['vy'])) * dt
        obj['vy'] += g * dt
        obj['x'] += obj['vx'] * dt
        obj['y'] += obj['vy'] * dt
        obj['distance'] += 2.5 * dt
        obj['echelle'] = 1.0 / (1.0 + obj['distance'] * 0.4)
        if (obj['y'] > h_limite + 100 and obj['vy'] > 0) or obj['echelle'] < 0.15:
            return reset_balle(obj)
    return obj

def verifier_tous_les_impacts(obj_balle, liste_des_objets):
    if not obj_balle['en_vol']: return None
    balle_rect = pygame.Rect(obj_balle['x'] - 8, obj_balle['y'] - 8, 16, 16)
    for zone in liste_des_objets:
        if zone['rect'].colliderect(balle_rect):
            # On vérifie si la balle est à la bonne profondeur (marge de 0.04)
            if abs(obj_balle['echelle'] - zone['prof']) < 0.04:
                return zone
    return None


# --- BOUCLE PRINCIPALE ---
continuer = True
while continuer:
    dt = horloge.tick(fps) / 1000.0
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
            continuer = False
        if event.type == MOUSEBUTTONDOWN:
            if not dechet['en_vol'] and math.hypot(event.pos[0] - dechet['x'], event.pos[1] - dechet['y']) < 60:
                is_dragging = True
        if event.type == MOUSEBUTTONUP and is_dragging:
            is_dragging = False
            dx_tens, dy_tens = dechet['x'] - POINT_ORIGINE[0], dechet['y'] - POINT_ORIGINE[1]
            if math.hypot(dx_tens, dy_tens) > 20:
                puissance = 16
                dechet['vx'], dechet['vy'], dechet['en_vol'] = -dx_tens * puissance, -dy_tens * puissance, True
            else: dechet = reset_balle(dechet)

    if is_dragging:
        dx_m, dy_m = mouse_pos[0] - POINT_ORIGINE[0], mouse_pos[1] - POINT_ORIGINE[1]
        dist_souris = math.hypot(dx_m, dy_m)
        if dist_souris > 0:
            tension_max, dist_visuelle = 160, math.sqrt(dist_souris) * 12
            dist_visuelle = min(dist_visuelle, tension_max)
            angle = math.atan2(dy_m, dx_m)
            dechet['x'] = POINT_ORIGINE[0] + math.cos(angle) * dist_visuelle
            dechet['y'] = POINT_ORIGINE[1] + math.sin(angle) * dist_visuelle

    dechet = actualiser_physique(dechet, dt, hauteur)

    # --- LOGIQUE D'IMPACT AMÉLIORÉE ---
    impact = verifier_tous_les_impacts(dechet, zones_interactives)

    if impact:
        if impact['score'] and dechet['vy'] > 0:
            print(f"SCORE ! Dans la {impact['nom']}")
            dechet = reset_balle(dechet)
        else:
            # --- CALCUL DU REBOND (HAUT + CÔTÉ) ---
            print(f"BONG ! Rebond sur {impact['nom']}")

            # 1. On l'envoie vers le haut (vy négatif)
            dechet['vy'] = -300

            # 2. On détermine si on l'envoie à gauche ou à droite
            # Si le centre de la balle est à gauche du centre de l'obstacle -> Repart à gauche
            if dechet['x'] < impact['rect'].centerx:
                dechet['vx'] = -200  # Vers la gauche
            else:
                dechet['vx'] = 200  # Vers la droite

            # 3. On réduit l'échelle pour simuler qu'elle est projetée un peu vers nous
            dechet['distance'] -= 0.2

            # 4. On désactive temporairement la détection pour éviter que la balle
            # ne retouche l'objet instantanément (le bug du "bloqué")
            dechet['y'] -= 20
    # --- DESSIN ---
    fenetre.fill((50, 80, 120)) # Remplace par ton image de fond : fenetre.blit(image_fond, (0,0))

    # Dessin des hitboxes (pour t'aider à caler, à enlever à la fin)
    for z in zones_interactives:
        couleur_box = (0, 255, 0) if z['score'] else (255, 0, 0)
        pygame.draw.rect(fenetre, couleur_box, z['rect'], 2)

    # Dessin de la balle avec gestion simple de profondeur
    taille = max(int(30 * dechet['echelle']), 4)
    pygame.draw.circle(fenetre, (100, 255, 100), (int(dechet['x']), int(dechet['y'])), taille)

    if is_dragging:
        pygame.draw.line(fenetre, (255, 255, 255), POINT_ORIGINE, (int(dechet['x']), int(dechet['y'])), 2)
        dessiner_visee_pointillee(fenetre, (255, 255, 255), POINT_ORIGINE, (POINT_ORIGINE[0]-dechet['x'])*16, (POINT_ORIGINE[1]-dechet['y'])*16)

    pygame.display.flip()

pygame.quit()
