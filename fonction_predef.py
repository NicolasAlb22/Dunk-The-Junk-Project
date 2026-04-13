import pygame, random, time


def jeu():
    pygame.init()
    screen = pygame.display.set_mode((750, 750))
    menu = Menu(screen)
    boutique = Boutique(screen)
    etat = "menu"
    image_menu = pygame.image.load("Images/dechet.png").convert()
    image_boutique = pygame.image.load("Images/magasin.png").convert()
    screen.blit(image_menu, (0, 0))
    while True:
        hit_box_souris = pygame.Rect(pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1], 10, 15)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if etat == "menu":
                    for bouton in menu.boutons:
                        if bouton.est_dessus(hit_box_souris):
                            etat = bouton.nom
                elif etat == "boutique":
                    for bouton in boutique.boutons:
                        if bouton.est_dessus(hit_box_souris):
                            if bouton.nom == "melange":
                                boutique.changer_articles()
                            else:
                                etat = bouton.nom

            if etat == "menu":
                for bouton in menu.boutons:
                    bouton.est_dessus(hit_box_souris)
                screen.blit(image_menu, (0, 0))
                for bouton in menu.boutons:
                    bouton.afficher()
            elif etat == "boutique":
                for bouton in boutique.boutons:
                    bouton.est_dessus(hit_box_souris)
                screen.blit(image_boutique, (0, 0))
                for bouton in boutique.boutons:
                    bouton.afficher()
            elif etat == "":
                info = Information(screen)
        pygame.display.flip()


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.bouton_monde = Bouton(screen, pygame.image.load("Images/poubelle_jaune.png").convert(), "monde", (50, 300), 150,
                                   180)  # bas gauche
        self.bouton_personnaliser = Bouton(screen, pygame.image.load("Images/poubelle_noire.png").convert(), "skin",
                                           (190, 300), 150, 180)  # bas milieu
        self.bouton_magasin = Bouton(screen, pygame.image.load("Images/poubelle_verte.png").convert(), "boutique", (330, 300),
                                     150, 180)  # bas droit
        image_vendu = pygame.image.load("Images/reglage.png").convert()
        self.bouton_reglage = Bouton(screen, image_vendu, "réglage", (640, 25), 80, 80)  # haut droit
        self.boutons = [self.bouton_monde, self.bouton_personnaliser, self.bouton_magasin, self.bouton_reglage]

    def draw_rec(self, couleur, tab):
        pygame.draw.rect(self.screen, couleur, tab)


class Boutique:
    def __init__(self, screen):
        self.screen = screen
        self.bouton_menu = 0  # prendre l'image
        self.bouton_reglage = Bouton(screen, pygame.image.load("Images/reglage.png").convert(), "", (640, 25), 80,
                                     80)  # haut droit
        self.bouton_achat = [
            Bouton(screen, pygame.image.load("Images/vendu.png").convert(), "", (i * 97 + 33, j * 106 + 52), 80, 80) for i in
            range(1, 5) for j in range(1, 3)]
        self.boutons = [self.bouton_reglage] + self.bouton_achat[0:4] + [
            Bouton(screen, pygame.image.load("Images/d_rouge.png").convert(), "", (3 * 97 + 33, 106 + 52), 80,
                   80)] + self.bouton_achat[5:-1] + [
                           Bouton(screen, pygame.image.load("Images/p_luxe.png").convert(), "", (4 * 97 + 33, 2 * 106 + 52),
                                  80, 80)]


class Information:
    def __init__(self, screen):
        pygame.draw.rect(screen, (0, 0, 0), [0, 0, 750, 750])
        Bouton(screen, pygame.image.load("Images/d_rouge.png").convert(), "", (50, 50), 180, 180).afficher()
        police = pygame.font.SysFont('Verdana', 20, 7)
        texte = police.render(f" {'Prix : 1 000'}", 1, (255, 255, 255))
        screen.blit(texte, [250, 60])
        texte = police.render(f" {'Apparence de déchet rouge rare'}", 1, (255, 255, 255))
        screen.blit(texte, [250, 160])
        texte = police.render(f" {'> 10% des déchets seront rouges'}", 1, (255, 255, 255))
        screen.blit(texte, [250, 260])
        texte = police.render(f" {'> +10% de revenu de ces déchets'}", 1, (255, 255, 255))
        screen.blit(texte, [250, 360])

class Bouton:
    def __init__(self, screen, image, nom: str, pos: tuple, larg: int, long: int):
        self.screen = screen
        self.nom = nom
        self.image = pygame.transform.scale(image, (larg, long))
        self.pos = pos
        self.image_gros = pygame.transform.scale(image, (larg + 20, long + 20))
        self.pos_gros = (pos[0] - 10, pos[1] - 10)
        self.rec = pygame.Rect(pos[0], pos[1], larg, long)  # pour faire coli de rectangle
        self.dessus = False
        self.pos_nom = self.calculer_pos_texte(larg)
        self.couleur = (0, 255, 0)

    def calculer_pos_texte(self, larg_image):
        largeur_texte = len(self.nom) * 30
        return (self.pos[0] + larg_image / 2 - largeur_texte / 2, self.pos[1] - 50)

    def afficher_texte(self):
        police = pygame.font.SysFont('Verdana', 30, 10)
        texte = police.render(f" {self.nom}", 1, self.couleur)
        self.screen.blit(texte, self.pos_nom)

    def afficher(self):
        self.afficher_texte()
        if self.dessus == True:
            self.screen.blit(self.image_gros, self.pos_gros)
        else:
            self.screen.blit(self.image, self.pos)

    def est_dessus(self, hit_box_souris):
        if self.rec.colliderect(hit_box_souris):
            self.dessus = True
            self.couleur = (255, 0, 0)
        else:
            self.dessus = False
            self.couleur = (0, 255, 0)
        return self.dessus

def repere():
    pygame.init()
    screen = pygame.display.set_mode((1920,1080))
    img = pygame.image.load("Images/magasin.png").convert()
    img=pygame.transform.scale(img, screen.get_size())
    screen.blit(img, [0, 0])
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                print(pygame.mouse.get_pos())
        pygame.display.flip()

repere()

