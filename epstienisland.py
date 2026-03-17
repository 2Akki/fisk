
import pygame
from vector import *
from Bluefish import BlueFish
from OrangeFish import OrangeFish
from Flock import Flock
from random import randrange

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("fisk")

clock = pygame.time.Clock()
running = True

background = pygame.image.load("epstienisald2.jpg")
background = pygame.transform.scale(background, screen.get_size())

epstien_img = pygame.image.load("epstien.jpg")

kids_imgs = ["kids.jpg","baby2.jpg","baby1.jpg"]

blueFishes = []
orangeFishes = []

blueFlock = Flock(blueFishes)
orangeFlock = Flock(orangeFishes)

for i in range(30):
    kids_img=pygame.image.load(kids_imgs[randrange(0,3)])
    blueFishes.append(BlueFish(
        Vector(randrange(50, 700), randrange(100, 600)),
        Vector(randrange(-2, 2), randrange(-2, 2)),
        kids_img,
        screen,
        orangeFlock.fishes
    ))

for i in range(10):
    orangeFishes.append(OrangeFish(
        Vector(randrange(50, 700), randrange(100, 600)),
        Vector(randrange(-2, 2), randrange(-2, 2)),
        epstien_img,
        screen,
        blueFlock.fishes
    ))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    screen.blit(background, (0, 0))

    blueFlock.update(separationFactor=0.5, tooClose=40, cohesionFactor=0.01, visibleDistance=80, alignmentFactor=0.05)
    orangeFlock.update(separationFactor=0.5, tooClose=40, cohesionFactor=0.01, visibleDistance=80, alignmentFactor=0.05)

    blueFlock.draw(screen)
    orangeFlock.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()