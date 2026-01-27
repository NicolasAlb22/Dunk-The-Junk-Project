import pygame as pg

pg.init()
screen = pg.display.set_mode((0, 0))
pg.display.set_caption("Dunk the Junk")
running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                running = False
pg.quit()