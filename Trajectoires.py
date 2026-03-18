import pygame
from pygame.locals import *
import math

# --- INITIALISATION ---
pygame.init()
horloge = pygame.time.Clock()
fps = 60
# Mode plein écran pour une meilleure immersion
fenetre = pygame.display.set_mode((1920, 1080), pygame.FULLSCREEN)
largeur, hauteur = fenetre.get_size()
pygame.display.set_caption("Lancer de Déchet : Physique et Tension")

# --- PARAMÈTRES ---
POINT_ORIGINE = (largeur // 2, hauteur - 200)

dechet = {
    'x': POINT_ORIGINE[0],
    'y': POINT_ORIGINE[1],
    'vx': 0,
    'vy': 0,
    'distance': 0,
    'echelle': 1.0,
    'en_vol': False
}

is_dragging = False


# --- FONCTIONS ---

def dessiner_visee_pointillee(surface, couleur, origine, vx_init, vy_init):
    """ Calcule et affiche la courbe de trajectoire réelle en pointillés """
    temp_x, temp_y = origine[0], origine[1]
    temp_vx, temp_vy = vx_init, vy_init
    dt_sim = 0.05
    g = 800

    # On simule 12 points dans le futur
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
    obj['distance'] = 0
    obj['echelle'] = 1.0
    return obj


def actualiser_physique(obj, dt, h_limite):
    if obj['en_vol']:
        g = 800
        k = 0.0012  # Résistance de l'air

        obj['vx'] -= (k * obj['vx'] * abs(obj['vx'])) * dt
        obj['vy'] -= (k * obj['vy'] * abs(obj['vy'])) * dt
        obj['vy'] += g * dt

        obj['x'] += obj['vx'] * dt
        obj['y'] += obj['vy'] * dt

        # Effet de profondeur : la balle rétrécit
        obj['distance'] += 2.5 * dt
        obj['echelle'] = 1.0 / (1.0 + obj['distance'] * 0.4)

        # Reset si hors écran ou trop loin
        if (obj['y'] > h_limite + 100 and obj['vy'] > 0) or obj['echelle'] < 0.15:
            return reset_balle(obj)
    return obj


def verifier_collision(obj, rect_poubelle,taille_min, taille_max):
    if not obj['en_vol']: return False
    balle_rect = pygame.Rect(obj['x'] - 8, obj['y'] - 8, 16, 16)
    # Collision valide seulement si l'échelle est entre 0.32 et 0.48 (profondeur)
    if rect_poubelle.colliderect(balle_rect):
        if taille_min<= obj['echelle'] <= taille_max and obj['vy'] > 0:
            return True
    return False


# --- BOUCLE PRINCIPALE ---
continuer = True
while continuer:
    dt = horloge.tick(fps) / 1000.0
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
            continuer = False

        if event.type == MOUSEBUTTONDOWN:
            if not dechet['en_vol']:
                if math.hypot(event.pos[0] - dechet['x'], event.pos[1] - dechet['y']) < 60:
                    is_dragging = True

        if event.type == MOUSEBUTTONUP:
            if is_dragging:
                is_dragging = False
                dx_tens = dechet['x'] - POINT_ORIGINE[0]
                dy_tens = dechet['y'] - POINT_ORIGINE[1]

                if math.hypot(dx_tens, dy_tens) > 20:
                    puissance = 12
                    dechet['vx'] = -dx_tens * puissance
                    dechet['vy'] = -dy_tens * puissance
                    dechet['en_vol'] = True
                else:
                    dechet = reset_balle(dechet)

    # --- LOGIQUE DE TENSION PROGRESSIVE ---
    if is_dragging:
        # Distance entre la souris et le centre
        dx_m = mouse_pos[0] - POINT_ORIGINE[0]
        dy_m = mouse_pos[1] - POINT_ORIGINE[1]
        dist_souris = math.hypot(dx_m, dy_m)

        if dist_souris > 0:
            # EFFET DE RÉSISTANCE : La balle parcourt moins de distance que la souris
            # Plus la souris s'éloigne, plus la balle "résiste"
            tension_max = 160
            # Formule mathématique pour durcir le mouvement (racine carrée)
            dist_visuelle = math.sqrt(dist_souris) * 12

            if dist_visuelle > tension_max:
                dist_visuelle = tension_max

            angle = math.atan2(dy_m, dx_m)
            dechet['x'] = POINT_ORIGINE[0] + math.cos(angle) * dist_visuelle
            dechet['y'] = POINT_ORIGINE[1] + math.sin(angle) * dist_visuelle

    dechet = actualiser_physique(dechet, dt, hauteur)
    poub_rect = pygame.Rect(largeur // 2 - 60, hauteur // 3.5, 120, 100)

    if verifier_collision(dechet, poub_rect,0.38,0.4):
        print("SCORE !")
        dechet = reset_balle(dechet)

    # --- DESSIN ---
    fenetre.fill((50, 80, 120))  # Fond

    # Variable métier : le seuil de profondeur de la poubelle
    seuil_fond_poubelle = 0.38

    # 1. Si la balle est "loin" (derrière la poubelle), on la dessine AVANT
    if dechet['echelle'] < seuil_fond_poubelle:
        taille = max(int(30 * dechet['echelle']), 4)
        pygame.draw.circle(fenetre, (100, 255, 100), (int(dechet['x']), int(dechet['y'])), taille)

    # 2. On dessine la poubelle (le rectangle)
    pygame.draw.rect(fenetre, (30, 30, 30), poub_rect)
    pygame.draw.rect(fenetre, (200, 200, 200), poub_rect, 2)

    # 3. Si la balle est "proche" (devant la poubelle ou en main), on la dessine APRÈS
    if dechet['echelle'] >= seuil_fond_poubelle:
        taille = max(int(30 * dechet['echelle']), 4)
        pygame.draw.circle(fenetre, (100, 255, 100), (int(dechet['x']), int(dechet['y'])), taille)

        # On dessine l'élastique seulement si on gratte la balle devant
        if is_dragging:
            pygame.draw.line(fenetre, (255, 255, 255), POINT_ORIGINE, (int(dechet['x']), int(dechet['y'])), 2)

    if is_dragging:
        # Ligne d'élastique
        pygame.draw.line(fenetre, (255, 255, 255), POINT_ORIGINE, (int(dechet['x']), int(dechet['y'])), 2)

        # Projection de la trajectoire
        dx_v = POINT_ORIGINE[0] - dechet['x']
        dy_v = POINT_ORIGINE[1] - dechet['y']
        dessiner_visee_pointillee(fenetre, (255, 255, 255), POINT_ORIGINE, dx_v * 12, dy_v * 12)

    pygame.display.flip()

pygame.quit()
#kk