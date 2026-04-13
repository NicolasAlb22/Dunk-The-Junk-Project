import pygame, random, time, Trajectoires_windows
from pygame import mixer
T_ecran = (1920,1080)

def jeu():
    pygame.init()
    screen = pygame.display.set_mode(T_ecran, pygame.FULLSCREEN)
    argent = Argent(screen)
    menu = Menu(screen)
    boutique = Boutique(screen, argent)
    monde = Monde(screen)
    skin = Skin(screen)
    reglage = Reglage(screen)
    aide = Aide(screen)
    liste_objets = {"verte" : [{"nom" : "Bouteille en verre", "image" : "Images/bouteille_en_verre.png", "type" : "verte"}],
                    "jaune" : [{"nom" : "Canette compressée", "image" : "Images/canette_compressée.png", "type" : "jaune"}],
                    "noire" : [{"nom" : "d_rouge", "image" : "Images/d_rouge.png", "type" : "noire"}]}
    boutons = menu.boutons
    image_menu = pygame.transform.scale(pygame.image.load("Images/Menu.dtk.jpeg"), screen.get_size())
    image_boutique = pygame.transform.scale(pygame.image.load("Images/magasin.png"), screen.get_size())
    image_skin = pygame.transform.scale(pygame.image.load("Images/magasin.png").convert(), screen.get_size())
    image_article = pygame.transform.scale(pygame.image.load("Images/fond_art.png").convert(), screen.get_size())
    image_m1 = "Images/mapLevel1.png"
    image_m2 = "Images/mapLevel2.png"
    image_m3 = "Images/mapLevel3.png"
    mixer.music.load("Music/dl.mp3")
    background = image_menu
    screen.blit(image_menu, (0, 0))
    s = 0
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
                            new_boutons = boutique.boutons
                        elif bouton.nom == 'acheter':
                            if art.prix <= argent.somme:
                                argent.ajoute_argent(-art.prix)
                                if art.type == "multi" :
                                    liste_objets["jaune"].append(
                                        {"nom": art.nom, "image": art.img_txt, "type": "jaune"})
                                    liste_objets["noire"].append(
                                        {"nom": art.nom, "image": art.img_txt, "type": "noire"})
                                    liste_objets["verte"].append(
                                        {"nom": art.nom, "image": art.img_txt, "type": "verte"})
                                else:
                                    liste_objets[art.type].append({"nom" : art.nom, "image" : art.img_txt, "type" : art.type})
                            boutique.articles.remove(art)
                            boutique.changer_articles()
                            print(liste_objets)
                            new_boutons = boutique.boutons
                            background = image_boutique
                        elif bouton.nom == 'article':
                            art = boutique.articles[i - 4] # -4 car reglage, melange et menu et argent
                            new_boutons = art.boutons
                            background = image_article

                        elif bouton.nom == 'reglage':
                            new_boutons = reglage.boutons
                            background = image_menu
                        elif bouton.nom == 'son':
                            s += 1
                            if s%2 == 0:
                                mixer.music.set_volume(0)
                                bouton.image.set_alpha(128)
                            else:
                                mixer.music.set_volume(0.7)
                                bouton.image.set_alpha(255)

                        elif bouton.nom == 'skin':
                            new_boutons = skin.boutons
                            background = image_skin

                        elif bouton.nom == 'monde':
                            new_boutons = monde.boutons
                            background = image_menu

                        elif bouton.nom == 'quitter':
                            pygame.quit()

                        elif bouton.nom == 'aide':
                            new_boutons = aide.boutons
                            background = image_menu

                        elif bouton.nom == 'm1' or bouton.nom == 'm2' or bouton.nom == 'm3':
                            mixer.music.play()
                            if bouton.nom == 'm1':
                                background = image_m1
                            elif bouton.nom == 'm2':
                                background = image_m2
                            else:
                                background = image_m3
                            monde.bouton_menu.changer_pos([monde.bouton_menu.pos[0],monde.bouton_menu.pos[1] + 200])
                            monde.bouton_reglage.changer_pos([monde.bouton_reglage.pos[0], monde.bouton_reglage.pos[1] + 200])
                            presse = Trajectoires_windows.transition(background, argent, [monde.bouton_menu, monde.bouton_reglage], liste_objets, screen)
                            monde.bouton_menu.changer_pos([monde.bouton_menu.pos[0], monde.bouton_menu.pos[1] - 200])
                            monde.bouton_reglage.changer_pos([monde.bouton_reglage.pos[0], monde.bouton_reglage.pos[1] - 200])
                            if presse == "menu":
                                mixer.music.stop()
                                new_boutons = menu.boutons
                            else:
                                new_boutons = reglage.boutons
                            background = image_menu

                boutons = new_boutons
            screen.blit(background, (0, 0))
            for bouton in boutons:
                bouton.afficher()
        pygame.display.flip()


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.place = pygame.Rect(self.screen.get_rect())
        self.bouton_monde = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/play.png"), (200, 65), ),"monde",(self.place.center[0] - 200//2, self.place.center[1]-100), 200,
                                   65, False)  # bas gauche
        self.bouton_personnaliser = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/sk.png"), (200, 65), ),"skin",(self.place.center[0] - 200//2, self.place.center[1]-20), 200,
                                   65, False) # bas milieu
        self.bouton_magasin = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/boutique.png"), (200, 65), ),"boutique",(self.place.center[0] - 200//2, self.place.center[1]+60), 200,
                                   65, False) # bas droit
        image_vendu = pygame.image.load("Images/reglage.png").convert()
        self.bouton_reglage = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/paramètres.png"), (200, 65), ),"reglage",(self.place.topright[0] - 250, self.place.topright[1]+35), 200,
                                   65, False) # haut droit
        self.bouton_quitter = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/quitter.png"), (200,65)), "quitter", (self.place.center[0] - 200//2, self.place.center[1]+140),
                                     200, 65, False)
        self.bouton_aide = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/Aide.png"), (200, 65), ),
                                     "aide", (self.place.topright[0] - 250, self.place.topright[1] + 115), 200,
                                     65, False)
        self.boutons = [self.bouton_monde, self.bouton_personnaliser, self.bouton_magasin, self.bouton_reglage, self.bouton_quitter, self.bouton_aide]


class Aide:
    def __init__(self, screen):
        self.place = pygame.Rect(screen.get_rect())
        self.bouton_reglage = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/paramètres.png"), (200, 65), ),"reglage", (self.place.topright[0] - 250, self.place.topright[1] + 35), 200,
                                     65, False)
        self.bouton_menu = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/me.png"), (200, 65), ),"menu",(self.place.topright[0] - 250, self.place.topright[1]+115), 200,
                                   65, False)
        self.boutons = [self.bouton_menu, self.bouton_reglage]


class Monde:
    def __init__(self, screen):
        # self.screen = screen
        self.place = pygame.Rect(screen.get_rect())
        self.bouton_reglage = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/paramètres.png"), (200, 65), ),"reglage",(self.place.topright[0] - 250, self.place.topright[1]+35), 200,
                                   65, False)
        self.bouton_menu = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/me.png"), (200, 65), ),"menu",(self.place.topright[0] - 250, self.place.topright[1]+115), 200,
                                   65, False)
        self.bouton_aide = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/Aide.png"), (200, 65), ),"aide", (self.place.topright[0] - 250, self.place.topright[1] + 185), 200,
                                     65, False)
        self.bouton_1 = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/m1.png"), (200, 65), ),"m1",(self.place.center[0] - 200//2, self.place.center[1]-100), 200,
                                   65, False)
        self.bouton_2 = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/m2.png"), (200, 65), ),"m2",(self.place.center[0] - 200//2, self.place.center[1]-20), 200,
                                   65, False)
        self.bouton_3 = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/m3.png"), (200, 65), ),"m3",(self.place.center[0] - 200//2, self.place.center[1]+60), 200,
                                   65, False)
        self.boutons = [self.bouton_menu, self.bouton_reglage, self.bouton_menu, self.bouton_1,self.bouton_2,self.bouton_3,self.bouton_aide]


class Skin:
    def __init__(self, screen):
        # self.screen = screen
        self.place = pygame.Rect(screen.get_rect())
        self.bouton_menu = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/me.png"), (200, 65), ),"menu",(self.place.topright[0] - 250, self.place.topright[1]+115), 200,
                                   65, False)
        self.bouton_reglage = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/paramètres.png"), (200, 65), ),"reglage",(self.place.topright[0] - 250, self.place.topright[1]+35), 200,
                                   65, False)
        self.boutons = [self.bouton_menu, self.bouton_reglage]


class Reglage:
    def __init__(self, screen):
        # self.screen = screen
        self.place = pygame.Rect(screen.get_rect())
        self.bouton_menu = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/me.png"), (200, 65), ),"menu",(self.place.topright[0] - 250, self.place.topright[1]+35), 200,
                                   65, False)
        self.bouton_son = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/mus.png").convert_alpha(), (284, 201), ),"son",(self.place.center[0] - 284//2, self.place.center[1]-100), 284,
                                   201, False)
        self.boutons = [self.bouton_menu, self.bouton_son]


class Boutique:
    def __init__(self, screen, argent):
        # self.screen = screen
        self.place = pygame.Rect(screen.get_rect())
        self.bouton_menu = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/me.png"), (200, 65), ),"menu",(self.place.topright[0] - 250, self.place.topright[1]+160), 200,
                                   65, False)
        self.bouton_reglage = Bouton(screen, pygame.transform.scale(pygame.image.load("Images/paramètres.png"), (200, 65), ),"reglage",(self.place.topright[0] - 250, self.place.topright[1]+85), 200,
                                   65, False)  # haut droit
        self.bouton_melange = Bouton(screen, pygame.image.load("Images/actualiser.png").convert_alpha(), "melange", (self.place.center[0]-46, self.place.center[1]+284), 92,
                                     68, False)  # haut droit
        self.argent = argent
        # faire comme dans harry potter
        bis = [
            {"nom": "Canette compressée", "image": pygame.image.load("Images/canette_compressée.png").convert_alpha(),
             "pos": [50, 50], "prix": 50, "descr": "Une canette écrasée après un long combat contre la soif.",
             "proba": 30, "bonus": 10, "type": "jaune", "img_txt" : "Images/canette_compressée.png"},

            {"nom": "Bouteille en verre", "image": pygame.image.load("Images/bouteille_en_verre.png").convert_alpha(),
             "pos": [50, 50], "prix": 80, "descr": "Ancienne bouteille, encore prête à voler en éclats.", "proba": 25,
             "bonus": 15, "type": "verte", "img_txt" : "Images/bouteille_en_verre.png"},

            {"nom": "Sac poubelle", "image": pygame.image.load("Images/sac_poubelle.png").convert_alpha(), "pos": [50, 50],
             "prix": 0, "descr": "Rempli de mystères… et d’odeurs douteuses.", "proba": 35, "bonus": 8,
             "type": "noire", "img_txt" : "Images/sac_poubelle.png"},

            {"nom": "Brique de lait", "image": pygame.image.load("Images/brique_de_lait.png").convert_alpha(), "pos": [50, 50],
             "prix": 100, "descr": "Vide, mais encore utile pour un bon tir.", "proba": 20, "bonus": 20,
             "type": "jaune", "img_txt" : "brique_de_lait.png"},

            {"nom": "Flacon toxique", "image": pygame.image.load("Images/flacon_toxique.png").convert_alpha(), "pos": [50, 50],
             "prix": 150, "descr": "Un liquide louche bouillonne à l’intérieur.", "proba": 15, "bonus": 30,
             "type": "noire", "img_txt" : "Images/flacon_toxique.png"},

            {"nom": "Bocal ancien", "image": pygame.image.load("Images/bocal_ancien.png").convert_alpha(), "pos": [50, 50],
             "prix": 200, "descr": "Un vieux bocal solide, témoin d’un autre temps.", "proba": 12, "bonus": 40,
             "type": "verte", "img_txt" : "Images/bocal_ancien.png"},

            {"nom": "Journal roulé", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50], "prix": 90,
             "descr": "Les nouvelles d’hier, prêtes à être recyclées.", "proba": 22, "bonus": 18, "type": "jaune", "img_txt" : "Images/vendu.png"},

            {"nom": "Déchet compacté", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50], "prix": 130,
             "descr": "Un bloc dense de déchets indéfinissables.", "proba": 18, "bonus": 22, "type": "noire", "img_txt" : "Images/vendu.png"},

            {"nom": "Verre fragile", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50], "prix": 250,
             "descr": "Magnifique mais prêt à se briser au moindre choc.", "proba": 10, "bonus": 50, "type": "verte", "img_txt" : "Images/vendu.png"}

            # {"nom": "Pack recyclage ultime", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50],
            #  "prix": 400, "descr": "Un assemblage parfait de recyclage qui peut correspondre à n'importe quelle poubelle .", "proba": 5, "bonus": 60,
            #  "type": "multi", "img_txt" : "Images/vendu.png"},
            #
            # {"nom": "Boîte de conserve cabossée", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50],
            #  "prix": 70, "descr": "Elle a vécu… mais elle vole encore droit.", "proba": 28, "bonus": 12,
            #  "type": "jaune", "img_txt" : "Images/vendu.png"},
            #
            # {"nom": "Verre fissuré", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50], "prix": 140,
            #  "descr": "Une simple erreur et il explose en morceaux.", "proba": 17, "bonus": 28, "type": "verte", "img_txt" : "Images/vendu.png"},
            #
            # {"nom": "Restes alimentaires", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50],
            #  "prix": 60, "descr": "Ça sent mauvais… mais c’est efficace.", "proba": 32, "bonus": 9, "type": "noire", "img_txt" : "Images/vendu.png"},
            #
            # {"nom": "Carton plié", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50], "prix": 110,
            #  "descr": "Léger, précis, parfait pour viser loin.", "proba": 21, "bonus": 19, "type": "jaune", "img_txt" : "Images/vendu.png"},
            #
            # {"nom": "Bouteille cassée", "image": pygame.image.load("Images/vendu.png").convert_alpha(), "pos": [50, 50], "prix": 300,
            #  "descr": "Dangereuse, mais redoutablement efficace.", "proba": 9, "bonus": 55, "type": "verte", "img_txt" : "Images/vendu.png"}
        ]
        self.articles = [Article(screen, bis[i], argent) for i in range(len(bis))]
        self.changer_articles()

    def changer_articles(self):
        self.boutons = [self.bouton_reglage, self.bouton_melange, self.bouton_menu, self.argent]
        random.shuffle(self.articles)
        for i in range(8):
            self.articles[i].bouton.changer_pos([(i % 4 + 1) * 248 + 52, (i // 4 + 1) * 215 + 80])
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
    def __init__(self, screen, dico: dict, argent):
        """
        {"nom" : nom, "image" : image, "pos" : pos, "prix" : prix, "descr" : descr, "proba" : proba, "bonus" : bonus, "type" : type}
        """
        self.bouton = Bouton(screen, dico['image'], 'article', dico['pos'], 190, 170, False)
        self.screen = screen
        self.nom = dico['nom']
        self.img_txt = dico["img_txt"]
        self.prix = dico['prix']
        self.descr = dico['descr']
        self.proba = dico['proba']
        self.bonus = dico['bonus']
        self.type = dico['type']
        self.argent = argent
        self.bouton_acheter = Bouton(screen, pygame.image.load("Images/buy.png").convert_alpha(), "acheter", [660, 570], 300, 100,
                                     False)
        self.bouton_boutique = Bouton(screen, pygame.image.load("Images/boutique.png").convert_alpha(), "boutique", [600, 700], 400,
                                      110, False)
        self.boutons = [self.bouton_acheter, self.bouton_boutique, self.argent, self]  # car quand on va faire self.afficher ça va appeler la fonction même si à la base on veut juste afficher les boutons
        self.dessus = False  # bait

    def afficher(self):
        police = pygame.font.SysFont('Verdana', 30, 6)
        self.screen.blit(pygame.transform.scale(self.bouton.image, (300, 300)), [650, 50])
        self.screen.blit(police.render(f" {'Prix : ' + str(self.prix)}", 1, (0,0,0)), [350, 370])
        self.screen.blit(police.render(f" {'Description : ' + str(self.descr)}", 1, (0,0,0)), [350, 420])
        self.screen.blit(police.render(f" {'Type de poubelle : ' + self.type}", 1, (0,0,0)), [350, 470])

    def est_dessus(self, h):  # bait
        return False

class Argent:
    def __init__(self, screen):
        self.place = pygame.Rect(screen.get_rect())
        self.pos = [self.place.topright[0] - 240, self.place.topright[1] + 20]
        self.screen = screen
        self.dessus = False
        self.initialiser_argent()

    def initialiser_argent(self):
        self.somme = 0

    def ajoute_argent(self, ajout):
        self.somme += ajout
        if self.somme < 0:
            self.initialiser_argent()

    def afficher(self):
        police = pygame.font.SysFont("Arial", 40, bold=True)
        self.screen.blit(police.render(f"Argent: {self.somme}€", 1, (255, 215, 0)), self.pos)

    def est_dessus(self, h):  # bait
        return False

jeu()