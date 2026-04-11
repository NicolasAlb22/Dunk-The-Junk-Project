import pygame, random, time


def jeu():
    pygame.init()
    screen = pygame.display.set_mode((750, 750))
    jouer = Jouer(screen)
    menu = Menu(screen)
    boutique = Boutique(screen)
    monde = Monde(screen)
    skin = Skin(screen)
    reglage = Reglage(screen)
    boutons = menu.boutons
    image_menu = pygame.image.load("dechet.png").convert()
    image_boutique = pygame.image.load("magasin.png").convert()

    image_reglage = pygame.image.load("dechet.png").convert()
    image_skin = pygame.image.load("dechet.png").convert()
    image_monde = pygame.image.load("dechet.png").convert()
    image_article = pygame.image.load("dechet.png").convert()
    image_m1 = pygame.image.load("dechet.png").convert()
    image_m2 = pygame.image.load("dechet.png").convert()
    image_m3 = pygame.image.load("dechet.png").convert()

    background = image_menu
    screen.blit(image_menu, (0, 0))
    while True:
        hit_box_souris = pygame.Rect(pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1], 10, 15)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            for bouton in boutons:
                bouton.est_dessus(hit_box_souris)
            if event.type == pygame.MOUSEBUTTONDOWN:
                for i in range(len(boutons)):
                    bouton = boutons[i]
                    if bouton.dessus:
                        if bouton.nom == 'menu':
                            new_boutons = menu.boutons
                            background = image_menu

                        elif bouton.nom == 'boutique':
                            new_boutons = boutique.boutons
                            background = image_boutique
                        elif bouton.nom == 'melange':
                            boutique.changer_articles()
                        elif bouton.nom == 'acheter':
                            new_boutons = boutique.boutons
                            background = image_boutique
                            # acheter
                        elif bouton.nom == 'article':
                            new_boutons = boutique.articles[i - 3].boutons  # -2 car reglage et melange
                            background = image_article

                        elif bouton.nom == 'reglage':
                            new_boutons = reglage.boutons
                            background = image_reglage

                        elif bouton.nom == 'skin':
                            new_boutons = skin.boutons
                            background = image_skin

                        elif bouton.nom == 'monde':
                            new_boutons = monde.boutons
                            background = image_monde

                        elif bouton.nom == 'm1' or bouton.nom == 'm2' or bouton.nom == 'm3':
                            if bouton.nom == 'm1':
                                background = image_m1
                            elif bouton.nom == 'm2':
                                background = image_m2
                            else:
                                background = image_m3
                            new_boutons = jouer.boutons

                boutons = new_boutons

            screen.blit(background, (0, 0))
            for bouton in boutons:
                bouton.afficher()
        pygame.display.flip()

        # if etat == "menu":
        #     for bouton in menu.boutons:
        #         if bouton.est_dessus(hit_box_souris):
        #             etat = bouton.nom
        # elif etat == "boutique":
        #     for bouton in boutique.boutons:
        #         if bouton.dessus:
        #             if bouton.nom == "melange":
        #                 boutique.changer_articles()
        #             else:
        #                 etat = bouton.nom
        #                 retour.append("boutique")
        #     for art in boutique.articles:
        #         if art.bouton.dessus:
        #                 etat = bouton.nom
        #                 pygame.draw.rect(screen, (0,0,0), [0,0,750,750])
        #                 art.bouton.dessus = False
        #                 art.info()
        #                 retour.append("boutique")
        #                 if art.bouton_magasin.est_dessus(hit_box_souris):
        #                     point = art.bouton_magasin
        #                 elif art.bouton_acheter.est_dessus(hit_box_souris):
        #                     point = art.bouton_acheter
        #
        # elif etat != "menu" and etat != "boutique":
        #     if point.est_dessus(hit_box_souris):
        #         etat = point.nom
        #         retour = retour[:-1]
        # if etat == "menu":
        #     screen.blit(image_menu,(0,0))
        #     for bouton in menu.boutons:
        #         bouton.est_dessus(hit_box_souris)
        #         bouton.afficher()
        # elif etat == "boutique":
        #     screen.blit(image_boutique,(0,0))
        #     for bouton in boutique.boutons:
        #         bouton.est_dessus(hit_box_souris)
        #         bouton.afficher()
        #     for art in boutique.articles[:8]:
        #         art.bouton.est_dessus(hit_box_souris)
        #         art.bouton.afficher()


class Jouer:
    def __init__(self, screen):
        # self.screen = screen
        self.bouton_menu = Bouton(screen, pygame.image.load("maison.png").convert(), "menu", (660, 20), 30, 30, False,
                                  True)
        self.bouton_reglage = Bouton(screen, pygame.image.load("reglage.png").convert(), "reglage", (700, 20), 30, 30,
                                     False, True)
        self.boutons = [self.bouton_menu, self.bouton_reglage, self.bouton_menu]


class Menu:
    def __init__(self, screen):
        # self.screen = screen
        self.bouton_monde = Bouton(screen, pygame.image.load("poubelle_jaune.png").convert(), "monde", (50, 300), 150,
                                   180)  # bas gauche
        self.bouton_skin = Bouton(screen, pygame.image.load("poubelle_noire.png").convert(), "skin", (190, 300), 150,
                                  180)  # bas milieu
        self.bouton_magasin = Bouton(screen, pygame.image.load("poubelle_verte.png").convert(), "boutique", (330, 300),
                                     150, 180)  # bas droit
        self.bouton_reglage = Bouton(screen, pygame.image.load("reglage.png").convert(), "reglage", (700, 20), 30, 30,
                                     False, True)  # haut droit
        self.boutons = [self.bouton_monde, self.bouton_skin, self.bouton_magasin, self.bouton_reglage]


class Monde:
    def __init__(self, screen):
        # self.screen = screen
        self.bouton_menu = Bouton(screen, pygame.image.load("maison.png").convert(), "menu", (660, 20), 30, 30, False,
                                  True)
        self.bouton_reglage = Bouton(screen, pygame.image.load("reglage.png").convert(), "reglage", (700, 20), 30, 30,
                                     False, True)
        self.bouton_1 = 0
        self.bouton_2 = 0
        self.bouton_3 = 0
        self.boutons = [self.bouton_menu, self.bouton_reglage, self.bouton_menu, self.bouton_1, self.bouton_2,
                        self.bouton_3]


class Skin:
    def __init__(self, screen):
        # self.screen = screen
        self.bouton_menu = Bouton(screen, pygame.image.load("maison.png").convert(), "menu", (660, 20), 30, 30, False,
                                  True)
        self.bouton_reglage = Bouton(screen, pygame.image.load("reglage.png").convert(), "reglage", (700, 20), 30, 30,
                                     False, True)
        self.boutons = [self.bouton_menu, self.bouton_reglage]


class Reglage:
    def __init__(self, screen):
        # self.screen = screen
        self.bouton_menu = Bouton(screen, pygame.image.load("maison.png").convert(), "menu", (660, 20), 30, 30, False,
                                  True)
        self.boutons = [self.bouton_menu]


class Boutique:
    def __init__(self, screen):
        # self.screen = screen
        self.bouton_menu = Bouton(screen, pygame.image.load("maison.png").convert(), "menu", (660, 20), 30, 30, False,
                                  True)
        self.bouton_reglage = Bouton(screen, pygame.image.load("reglage.png").convert(), "reglage", (700, 20), 30, 30,
                                     False, True)  # haut droit
        self.bouton_melange = Bouton(screen, pygame.image.load("actualiser.png").convert(), "melange", (440, 55), 40,
                                     40, False, True)  # haut droit

        # faire comme dans harry potter
        bis = [
            {"nom": "Canette compressée", "image": pygame.image.load("canette_compressée.png").convert(),
             "pos": [50, 50], "prix": 50, "descr": "Une canette écrasée après un long combat contre la soif.",
             "proba": 30, "bonus": 10, "type": "jaune"},

            {"nom": "Bouteille en verre", "image": pygame.image.load("bouteille_en_verre.png").convert(),
             "pos": [50, 50], "prix": 80, "descr": "Ancienne bouteille, encore prête à voler en éclats.", "proba": 25,
             "bonus": 15, "type": "vert"},

            {"nom": "Sac poubelle", "image": pygame.image.load("sac_poubelle.png").convert(), "pos": [50, 50],
             "prix": 40, "descr": "Rempli de mystères… et d’odeurs douteuses.", "proba": 35, "bonus": 8,
             "type": "noir"},

            {"nom": "Brique de lait", "image": pygame.image.load("brique_de_lait.png").convert(), "pos": [50, 50],
             "prix": 100, "descr": "Vide, mais encore utile pour un bon tir.", "proba": 20, "bonus": 20,
             "type": "jaune"},

            {"nom": "Flacon toxique", "image": pygame.image.load("flacon_toxique.png").convert(), "pos": [50, 50],
             "prix": 150, "descr": "Un liquide louche bouillonne à l’intérieur.", "proba": 15, "bonus": 30,
             "type": "noir"},

            {"nom": "Bocal ancien", "image": pygame.image.load("bocal_ancien.png").convert(), "pos": [50, 50],
             "prix": 200, "descr": "Un vieux bocal solide, témoin d’un autre temps.", "proba": 12, "bonus": 40,
             "type": "vert"},

            {"nom": "Journal roulé", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50], "prix": 90,
             "descr": "Les nouvelles d’hier, prêtes à être recyclées.", "proba": 22, "bonus": 18, "type": "jaune"},

            {"nom": "Déchet compacté", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50], "prix": 130,
             "descr": "Un bloc dense de déchets indéfinissables.", "proba": 18, "bonus": 22, "type": "noir"},

            {"nom": "Verre fragile", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50], "prix": 250,
             "descr": "Magnifique mais prêt à se briser au moindre choc.", "proba": 10, "bonus": 50, "type": "vert"},

            {"nom": "Pack recyclage ultime", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50],
             "prix": 400, "descr": "Un assemblage parfait de recyclage maîtrisé.", "proba": 5, "bonus": 60,
             "type": "multi"},

            {"nom": "Boîte de conserve cabossée", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50],
             "prix": 70, "descr": "Elle a vécu… mais elle vole encore droit.", "proba": 28, "bonus": 12,
             "type": "jaune"},

            {"nom": "Verre fissuré", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50], "prix": 140,
             "descr": "Une simple erreur et il explose en morceaux.", "proba": 17, "bonus": 28, "type": "vert"},

            {"nom": "Restes alimentaires", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50],
             "prix": 60, "descr": "Ça sent mauvais… mais c’est efficace.", "proba": 32, "bonus": 9, "type": "noir"},

            {"nom": "Carton plié", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50], "prix": 110,
             "descr": "Léger, précis, parfait pour viser loin.", "proba": 21, "bonus": 19, "type": "jaune"},

            {"nom": "Bouteille cassée", "image": pygame.image.load("vendu.png").convert(), "pos": [50, 50], "prix": 300,
             "descr": "Dangereuse, mais redoutablement efficace.", "proba": 9, "bonus": 55, "type": "vert"}
        ]
        self.articles = [Article(screen, bis[i]) for i in range(len(bis))]
        self.changer_articles()

    def changer_articles(self):
        self.boutons = [self.bouton_reglage, self.bouton_melange, self.bouton_menu]
        random.shuffle(self.articles)
        for i in range(8):
            self.articles[i].bouton.changer_pos([(i % 4 + 1) * 97 + 33, (i // 4 + 1) * 106 + 52])
            self.boutons.append(self.articles[i].bouton)
        # for i in range(8, len(self.articles)):
        #     self.articles[i].bouton.changer_pos([None, None])


class Bouton:
    def __init__(self, screen, image, nom: str, pos: tuple, larg: int, long: int, montrer_nom=True, entoure=False,
                 g1=20, g2=20):
        self.screen = screen
        self.nom = nom
        self.image = pygame.transform.scale(image, (larg, long))
        self.pos = pos
        self.image_gros = pygame.transform.scale(image, (larg + g1, long + g2))
        self.pos_gros = (pos[0] - g1 / 2, pos[1] - g2 / 2)
        self.rec = pygame.Rect(pos[0], pos[1], larg, long)  # pour faire coli de rectangle
        self.dessus = False
        self.montrer_nom = montrer_nom
        self.entoure = entoure
        self.larg = larg
        self.long = long
        self.g1 = g1
        self.g2 = g2
        self.couleur = (0, 255, 0)

    def afficher_texte(self):
        if self.montrer_nom:
            police = pygame.font.SysFont('Verdana', 30, 10)
            texte = police.render(f" {self.nom}", 1, self.couleur)
            rect_texte = texte.get_rect()
            rect_texte.center = (self.pos[0] + self.larg / 2 - 5, self.pos[1] - 20 - 10 * self.dessus)
            self.screen.blit(texte, rect_texte)

    def afficher(self):
        self.afficher_texte()
        if self.dessus == True:
            if not self.entoure:
                self.screen.blit(self.image_gros, self.pos_gros)
            else:
                pygame.draw.rect(self.screen, (255, 0, 0),
                                 [self.pos[0] - 3, self.pos[1] - 3, self.larg + 6, self.long + 6])
                self.screen.blit(self.image, self.pos)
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

    def changer_pos(self, pos):
        self.pos = pos
        if pos != [None, None]:
            self.rec = pygame.Rect(self.pos[0], self.pos[1], self.larg, self.long)
            self.pos_gros = [pos[0] - self.g1 / 2, pos[1] - self.g2 / 2]
        else:
            self.pos_gros = [None, None]

    def change_taille(self, larg, long):
        self.change_larg(larg)
        self.change_long(long)
        self.image = pygame.transform.scale(self.image, (self.larg, self.long))
        self.image_gros = pygame.transform.scale(self.image, (self.larg + self.g1, self.long + self.g2))

    def change_grossissement(self, g1, g2):
        self.change_g1(g1)
        self.change_g2(g2)
        self.image_gros = pygame.transform.scale(self.image, (self.larg + g1, self.long + g2))
        self.pos_gros = [self.pos[0] - g1 / 2, self.pos[1] - g2 / 2]

    def change_larg(self, larg):
        self.larg = larg

    def change_long(self, long):
        self.long = long

    def change_g1(self, g1):
        self.g1 = g1

    def change_g2(self, g2):
        self.g2 = g2


class Article():
    def __init__(self, screen, dico: dict):
        """
        {"nom" : nom, "image" : image, "pos" : pos, "prix" : prix, "descr" : descr, "proba" : proba, "bonus" : bonus, "type" : type}
        """
        self.bouton = Bouton(screen, dico['image'], 'article', dico['pos'], 80, 80, False, True)
        self.screen = screen
        self.nom = dico['nom']
        self.prix = dico['prix']
        self.descr = dico['descr']
        self.proba = dico['proba']
        self.bonus = dico['bonus']
        self.type = dico['type']
        self.bouton_acheter = Bouton(screen, pygame.image.load("vendu.png").convert(), "acheter", [260, 570], 230, 50,
                                     False, True)
        self.bouton_boutique = Bouton(screen, pygame.image.load("magasin.png").convert(), "boutique", [195, 630], 360,
                                      70, False, True)
        self.boutons = [self.bouton_acheter, self.bouton_boutique,
                        self]  # car quand on va faire self.afficher ça va appeler la fonction même si à la base on veut juste afficher les boutons
        self.dessus = False  # bait

    def afficher(self):
        police = pygame.font.SysFont('Verdana', 16, 6)
        self.screen.blit(pygame.transform.scale(self.bouton.image, (200, 200)), [275, 50])
        self.screen.blit(police.render(f" {'Prix : ' + str(self.prix)}", 1, (255, 255, 255)), [50, 300])
        self.screen.blit(police.render(f" {'Description : ' + str(self.descr)}", 1, (255, 255, 255)), [50, 350])
        self.screen.blit(police.render(f" {'Probabilité d apparition : ' + str(self.proba) + '%'}", 1, (255, 255, 255)),
                         [50, 400])
        self.screen.blit(police.render(
            f" {'Amélioration : Les profits du ' + str(self.nom) + ' rapportent ' + str(self.bonus) + '% plus d argent'}",
            1, (255, 255, 255)), [50, 450])
        self.screen.blit(police.render(f" {'Type de poubelle : ' + self.type}", 1, (255, 255, 255)), [50, 500])

    def est_dessus(self, h):  # bait
        return False

jeu()