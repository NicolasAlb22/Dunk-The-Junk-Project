import pygame as pg

pg.init()
screen = pg.display.set_mode((1540, 900))
pg.display.set_caption("Dunk the Junk")
running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False


pg.quit()