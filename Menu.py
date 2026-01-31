import pygame
import pygame as pg


pg.init()
screen = pg.display.set_mode((0, 0))
pg.display.set_caption("Dunk the Junk")
running = True

bk = pg.image.load("Images/menu_.jpg")
play = pg.image.load("Images/play.webp")

class Bouton:
    def __init__(self,img, x, y, width, height):
        self.img = img
        self.rect = pg.Rect(x, y, width, height)
    def draw(self):
        screen.blit(self.img, (self.rect.x, self.rect.y))

B1 = Bouton(play,50, 50, 50, 50)

while running:
    screen.blit(bk, (0, 0))
    B1.draw()
    pg.display.flip()
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                running = False
       # elif event.type == pg.MOUSEBUTTONUP:

    pygame.display.flip()
pg.quit()