class Bouton_E:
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