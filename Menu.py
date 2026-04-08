import pygame
import pygame as pg

Play = pg.image.load("Images/play.png")
Play = pg.transform.scale(Play, (306, 204))
Shop = pg.image.load("Images/boutique.png")
Shop = pg.transform.scale(Shop, (306, 204))

class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((0, 0))
        pg.display.set_caption("Dunk the Junk")
        self.running = True
        self.play = Play
        self.shop = Shop
        self.place = pg.Rect(self.screen.get_rect())

    def run(self):
        self.play = Bouton(self.play, self.place.center, 306, 204)
        self.shop = Bouton(self.shop, (self.place.center[0],self.place.center[1] + 100), 306, 204)
        pg.display.flip()
        bk = pg.image.load("Images/Menu.dtk.jpeg")
        bk = pg.transform.scale(bk, self.screen.get_size())
        while self.running:
            self.screen.blit(bk, (0, 0))
            self.play.draw()
            self.shop.draw()
            pg.display.flip()
            for event in pg.event.get():
                if self.play.click(event):
                    self.running = False
                if event.type == pg.QUIT:
                    self.running = False
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        self.running = False
        pg.quit()

class Bouton(Game):
    def __init__(self,img, pos, width, height):
        super().__init__()
        self.img1 = img
        self.img2 = img
        self.pos = (pos[0] - 163, pos[1] - 180)
        self.rect1 = pg.Rect(self.pos[0] , self.pos[1] + 200, width , height - 150)
        self.rect2 = pg.Rect(self.pos[0] , self.pos[1] + 200, width , height - 150)
        self.rectt = pg.Rect(self.pos[0] , self.pos[1] + 220, width , height - 130)
        self.imgg = pg.transform.scale(self.img1, (width + 30, height + 20))


    def draw(self):
        souris_pos = pg.mouse.get_pos()
        self.screen.blit(self.img1, (self.rect1.x, self.rect1.y - 70))
        if self.rect1.collidepoint(souris_pos):
            self.img1 = self.imgg
            self.rect1.x = self.rectt.x
            self.rect1.y = self.rectt.y
            self.rect1.height = self.rectt.height
        else:
            self.img1 = self.img2
            self.rect1.x = self.rect2.x
            self.rect1.y = self.rect2.y
            self.rect1.height = self.rect2.height
        #pg.draw.rect(self.screen, (255, 0, 0), self.rect1)

    def click(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.rect.collidepoint(event.pos):
                    return True
        return False

if __name__ == "__main__":
    game = Game()
    game.run()

class Niv:
    id = 0
    bg = 'Gray'
    def __init__(self, *args, **kwargs):
        game.Niv = self
        self.id =  Niv.id
        Niv.id += 1
        self.ob = []
        self.bg = pg.Color(self.bg)
    def draw(self):
        game.screen.fill(self.bg)
        for ob in self.ob:
            ob.draw()
        pygame.display.flip()

class Demo(Game):
    def __init__(self):
        super().__init__()
        Niv1 = Niv()
        self.curr = Niv1
    def run(self):
        self.curr.draw()
#if __name__ == '__main__':

pg.quit()


