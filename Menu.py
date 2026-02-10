import pygame
import pygame as pg

bk = pg.image.load("Images/menu_.jpg")
play = pg.image.load("Images/play.webp")
running = True

class Game:
    def __init__(self):
        pg.init()
        Game.screen = pg.display.set_mode((0, 0))
        pg.display.set_caption("Dunk the Junk")
        Game.running = True

    def run(self):
        while Game.running:
            Game.screen.blit(bk, (0, 0))
            pg.display.flip()
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    Game.running = False
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        Game.running = False
        pg.quit()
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
if __name__ == '__main__':
    demo = Demo()
    demo.run()

class Bouton:
    def __init__(self,img, x, y, width, height):
        self.img = img
        self.rect = pg.Rect(x, y, width, height)
    def draw(self):
        self.blit(self.img, (self.rect.x, self.rect.y))

B1 = Bouton(play,50, 50, 50, 50)




pg.quit()