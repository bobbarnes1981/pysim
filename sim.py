import pygame
import sys
from pygame.locals import *
import random

pygame.init()

vec = pygame.math.Vector2

HEIGHT = 480
WIDTH = 640
FPS = 60

FramePerSec = pygame.time.Clock()

displaysurface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SIM")

class Trail(pygame.sprite.Sprite):
    def __init__(self, size, colour):
        pygame.sprite.Sprite.__init__(self)
        self.surf = pygame.Surface(size)
        self.surf.fill(colour)
        self.rect = self.surf.get_rect()

        self.pos = vec((0,0))
    def update(self):
         self.rect.midbottom = self.pos

class Ball(pygame.sprite.Sprite):
    def __init__(self, size, location, colour, trails):
        pygame.sprite.Sprite.__init__(self)
        self.surf = pygame.Surface(size)
        self.surf.fill(colour)
        self.rect = self.surf.get_rect()

        self.pos = vec(location)
        self.vel = vec(
            (
                random.choice([random.randint(1,3),-random.randint(-3,-1)]),
                random.choice([random.randint(1,3),-random.randint(-3,-1)])
            ))
        self.trails = trails
        self.counter = 0
    def move(self):
        if self.counter > 5:
            self.counter = 0
            self.trails[0].pos = self.pos
            self.trails[0].update()
        self.counter += 1

        self.pos += self.vel

        if self.pos.x > WIDTH:
            self.pos.x = 0
        if self.pos.x < 0:
            self.pos.x = WIDTH

        self.rect.midbottom = self.pos

    def update(self):
        hits = pygame.sprite.spritecollide(self, walls, False)
        if hits:
            # TODO: set location outside of wall when colliding
            if hits[0].rect.top > self.rect.top: # bottom
                self.vel.y = -self.vel.y
            elif hits[0].rect.bottom < self.rect.bottom: # top
                self.vel.y = -self.vel.y
            elif hits[0].rect.left < self.rect.right: # right
                self.vel.x = -self.vel.x
            elif hits[0].rect.right > self.rect.left: # left
                self.vel.x = -self.vel.x

class Wall(pygame.sprite.Sprite):
    def __init__(self, size, location, colour):
        pygame.sprite.Sprite.__init__(self)
        self.surf = pygame.Surface(size)
        self.surf.fill(colour)
        self.rect = self.surf.get_rect(center = location)

trails = pygame.sprite.Group()
t1 = Trail((8,8), (255,0,0))
trails.add(t1)
t2 = Trail((8,8), (255,255,0))
trails.add(t2)
t3 = Trail((8,8), (0,0,255))
trails.add(t3)

balls = pygame.sprite.Group()
balls.add(Ball((10,10),(30, 365),(255,0,0), [t1]))
balls.add(Ball((10,10),(70, 365),(255,255,0), [t2]))
balls.add(Ball((10,10),(110, 365),(0,0,255), [t3]))

walls = pygame.sprite.Group()
walls.add(Wall((WIDTH,20),(WIDTH/2, HEIGHT-10),(0,255,0)))
walls.add(Wall((WIDTH,20),(WIDTH/2, 10),(0,255,0)))
walls.add(Wall((20,HEIGHT),(WIDTH-10, HEIGHT/2),(0,255,0)))
walls.add(Wall((20,HEIGHT),(10, HEIGHT/2),(0,255,0)))

walls.add(Wall((20,200),(80, 100),(0,255,0)))

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    displaysurface.fill((0,0,0))

    for entity in balls:
        entity.update()
        entity.move()
        displaysurface.blit(entity.surf, entity.rect)
    for entity in walls:
        displaysurface.blit(entity.surf, entity.rect)
    for entity in trails:
        displaysurface.blit(entity.surf, entity.rect)

    pygame.display.update()
    FramePerSec.tick(FPS)
