import pygame
from pygame.locals import *
import math

# --- INITIALISATION ---
pygame.init()
horloge = pygame.time.Clock()
fps = 60

largeur, hauteur = 0, 0
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Jeu de Tri : Lance-Pierre Pro")

# --- PARAMÈTRES ---
POINT_ORIGINE = (400, 500)  # La base du lance-pierre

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


# --- FONCTIONS UTILITAIRES ---

def dessiner_visee_fleche(surface, couleur, origine, cible):
    """Dessine une ligne en pointillés avec une flèche au bout"""
    distance = math.hypot(cible[0] - origine[0], cible[1] - origine[1])
    if distance < 10: return

    # 1. Dessin des pointillés
    nb_segments = int(distance / 10)
    for i in range(nb_segments):
        f_start = i / nb_segments
        f_end = (i + 0.5) / nb_segments
        start = (origine[0] + (cible[0] - origine[0]) * f_start,
                 origine[1] + (cible[1] - origine[1]) * f_start)
        end = (origine[0] + (cible[0] - origine[0]) * f_end,
               origine[1] + (cible[1] - origine[1]) * f_end)
        pygame.draw.line(surface, couleur, start, end, 2)

    # 2. Dessin de la pointe de la flèche
    angle = math.atan2(cible[1] - origine[1], cible[0] - origine[0])
    taille_pointe = 12
    p1 = (cible[0] - taille_pointe * math.cos(angle - 0.5),
          cible[1] - taille_pointe * math.sin(angle - 0.5))
    p2 = (cible[0] - taille_pointe * math.cos(angle + 0.5),
          cible[1] - taille_pointe * math.sin(angle + 0.5))
    pygame.draw.polygon(surface, couleur, [cible, p1, p2])


def actualiser_physique(obj, dt):
    """Calcule le mouvement du déchet une fois lancé"""
    if obj['en_vol']:
        g = 600  # Pesanteur
        k = 0.002  # Coefficient de frottement air

        # Application des forces (Euler)
        obj['vx'] -= (k * obj['vx'] * abs(obj['vx'])) * dt
        obj['vy'] -= (k * obj['vy'] * abs(obj['vy'])) * dt
        obj['vy'] += g * dt

        # Mise à jour position
        obj['x'] += obj['vx'] * dt
        obj['y'] += obj['vy'] * dt

        # Simulation de la profondeur
        obj['distance'] += 2.5 * dt
        obj['echelle'] = 1.0 / (1.0 + obj['distance'] * 0.5)

        # Conditions d'arrêt (reset)
        if obj['y'] > 650 or obj['echelle'] < 0.2:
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
                # On attrape la balle si on clique dessus
                dist = math.hypot(event.pos[0] - dechet['x'], event.pos[1] - dechet['y'])
                if dist < 40:
                    is_dragging = True

        if event.type == MOUSEBUTTONUP:
            if is_dragging:
                is_dragging = False

                # 1. Calcul de la tension (distance entre la balle étirée et l'origine)
                dx_tens = dechet['x'] - POINT_ORIGINE[0]
                dy_tens = dechet['y'] - POINT_ORIGINE[1]
                dist_tens = math.hypot(dx_tens, dy_tens)

                # 2. Condition d'annulation : si on relâche trop près du centre
                if dist_tens < 20:
                    dechet['x'], dechet['y'] = POINT_ORIGINE

                # 3. LANCER : Dans tous les autres cas (peu importe la direction ou la force)
                else:
                    puissance = 10  # Ta puissance choisie
                    dechet['vx'] = -dx_tens * puissance
                    dechet['vy'] = -dy_tens * puissance
                    dechet['en_vol'] = True

            # --- HORS DE LA BOUCLE DES ÉVÉNEMENTS ---
            # La balle suit la souris tant qu'on maintient le clic
        if is_dragging:
            dechet['x'], dechet['y'] = mouse_pos
    # Mise à jour physique
    dechet = actualiser_physique(dechet, dt)

    # --- DESSIN ---
    fenetre.fill((100, 150, 200))  # Fond bleu

    # Point de repos (socle)
    pygame.draw.circle(fenetre, (180, 180, 180), POINT_ORIGINE, 10, 2)

    # Poubelle (cible)
    pygame.draw.rect(fenetre, (50, 50, 50), (350, 150, 100, 100))

    # Dessin de la visée inverse (seulement quand on tire)
    if is_dragging:
        dx_v = POINT_ORIGINE[0] - dechet['x']
        dy_v = POINT_ORIGINE[1] - dechet['y']
        point_visee = (POINT_ORIGINE[0] + dx_v, POINT_ORIGINE[1] + dy_v)
        dessiner_visee_fleche(fenetre, (255, 255, 255), POINT_ORIGINE, point_visee)

    # Dessin du déchet (balle verte)
    taille_balle = int(30 * dechet['echelle'])
    pygame.draw.circle(fenetre, (0, 255, 0), (int(dechet['x']), int(dechet['y'])), taille_balle)

    pygame.display.flip()

pygame.quit()