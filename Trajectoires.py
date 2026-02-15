import pygame
from pygame.locals import *
import math

# --- INITIALISATION ---
pygame.init()
horloge = pygame.time.Clock()
fps = 60

# (0,0) s'adapte à ton écran, sans bloquer tout l'affichage
fenetre = pygame.display.set_mode((0, 0))
largeur, hauteur = fenetre.get_size()
pygame.display.set_caption("Jeu de Tri : Adaptatif")

# --- PARAMÈTRES ---
# On positionne tout par rapport à 'largeur' et 'hauteur' détectées
POINT_ORIGINE = (largeur // 2, hauteur - 250)

dechet = {
    'x': POINT_ORIGINE[0],
    'y': POINT_ORIGINE[1],
    'vx': 0,
    'vy': 0,
    'masse': 1.5,
    'distance': 0,
    'echelle': 1.0,
    'en_vol': False
}

is_dragging = False


# --- FONCTIONS ---

def dessiner_visee_fleche(surface, couleur, origine, cible):
    distance = math.hypot(cible[0] - origine[0], cible[1] - origine[1])
    if distance < 10: return
    nb_segments = int(distance / 10)
    for i in range(nb_segments):
        f_start = i / nb_segments
        f_end = (i + 0.5) / nb_segments
        start = (origine[0] + (cible[0] - origine[0]) * f_start, origine[1] + (cible[1] - origine[1]) * f_start)
        end = (origine[0] + (cible[0] - origine[0]) * f_end, origine[1] + (cible[1] - origine[1]) * f_end)
        pygame.draw.line(surface, couleur, start, end, 2)

    angle = math.atan2(cible[1] - origine[1], cible[0] - origine[0])
    t_p = 15
    p1 = (cible[0] - t_p * math.cos(angle - 0.5), cible[1] - t_p * math.sin(angle - 0.5))
    p2 = (cible[0] - t_p * math.cos(angle + 0.5), cible[1] - t_p * math.sin(angle + 0.5))
    pygame.draw.polygon(surface, couleur, [cible, p1, p2])


def actualiser_physique(obj, dt, h_limite):
    if obj['en_vol']:
        g = 700
        k = 0.001  # Facteur de frottement (traînée)

        # Application du frottement (proportionnel au carré de la vitesse)
        obj['vx'] -= (k * obj['vx'] * abs(obj['vx'])) * dt
        obj['vy'] -= (k * obj['vy'] * abs(obj['vy'])) * dt
        obj['vy'] += g * dt

        obj['x'] += obj['vx'] * dt
        obj['y'] += obj['vy'] * dt

        obj['distance'] += 2 * dt
        obj['echelle'] = 1.0 / (1.0 + obj['distance'] * 0.5)

        # RESET : On utilise h_limite (la vraie hauteur de ta fenêtre)
        # La balle ne revient que si elle tombe (vy > 0) sous le bord de l'écran
        if (obj['y'] > h_limite + 100 and obj['vy'] > 0) or obj['echelle'] < 0.12:
            obj['en_vol'] = False
            obj['x'], obj['y'] = POINT_ORIGINE
            obj['vx'], obj['vy'] = 0, 0
            obj['distance'] = 0
            obj['echelle'] = 1.0
    return obj


# --- BOUCLE PRINCIPALE ---
continuer = True
while continuer:
    dt = horloge.tick(fps) / 1000.0
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == QUIT:
            continuer = False

        if event.type == MOUSEBUTTONDOWN:
            if not dechet['en_vol']:
                dist_clic = math.hypot(event.pos[0] - dechet['x'], event.pos[1] - dechet['y'])
                if dist_clic < 60:
                    is_dragging = True

        if event.type == MOUSEBUTTONUP:
            if is_dragging:
                is_dragging = False
                dx_tens = dechet['x'] - POINT_ORIGINE[0]
                dy_tens = dechet['y'] - POINT_ORIGINE[1]

                if math.hypot(dx_tens, dy_tens) < 20:
                    dechet['x'], dechet['y'] = POINT_ORIGINE
                else:
                    puissance = 10
                    dechet['vx'] = -dx_tens * puissance
                    dechet['vy'] = -dy_tens * puissance
                    dechet['en_vol'] = True

    if is_dragging:
        dechet['x'], dechet['y'] = mouse_pos

    dechet = actualiser_physique(dechet, dt, hauteur)

    # --- DESSIN ---
    fenetre.fill((90, 130, 190))

    # Socle
    pygame.draw.circle(fenetre, (130, 130, 130), POINT_ORIGINE, 10, 2)

    # Poubelle (placée à 1/3 de la hauteur de ton écran)
    pygame.draw.rect(fenetre, (40, 40, 40), (largeur // 2 - 50, hauteur // 3, 100, 100))

    # Visée inverse
    if is_dragging:
        dx_v = POINT_ORIGINE[0] - dechet['x']
        dy_v = POINT_ORIGINE[1] - dechet['y']
        p_visee = (POINT_ORIGINE[0] + dx_v, POINT_ORIGINE[1] + dy_v)
        dessiner_visee_fleche(fenetre, (255, 255, 255), POINT_ORIGINE, p_visee)

    # Balle
    taille = int(35 * dechet['echelle'])
    pygame.draw.circle(fenetre, (60, 230, 60), (int(dechet['x']), int(dechet['y'])), taille)

    pygame.display.flip()

pygame.quit()