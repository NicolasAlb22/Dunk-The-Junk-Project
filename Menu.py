import pygame
import pygame as pg

Play = pg.image.load("Images/Play.png")
running = True

class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((0, 0))
        pg.display.set_caption("Dunk the Junk")
        self.running = True
        self.play = Play

    def run(self):
        self.play = Bouton(self.play, 1000, 100, 249, 81)
        pg.display.flip()
        bk = pg.image.load("Images/Menu.dtk.jpeg")
        bk = pg.transform.scale(bk, self.screen.get_size())
        while self.running:
            self.screen.blit(bk, (0, 0))
            self.play.draw()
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
    def __init__(self,img, x, y, width, height):
        super().__init__()
        self.img = img
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x - 10, y -10)

    def draw(self):
        souris_pos = pg.mouse.get_pos()
        self.screen.blit(self.img, (self.rect.x, self.rect.y))
        if self.rect.collidepoint(souris_pos):
            self.img = pg.transform.scale(self.img, (self.rect.width + 20, self.rect.height + 20))
            self.rect.x = self.pos[0]
            self.rect.y = self.pos[1]
        else:
            self.img = pg.transform.scale(self.img, (self.rect.width , self.rect.height))
            self.rect.x = self.pos[0] + 10
            self.rect.y = self.pos[1] + 10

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