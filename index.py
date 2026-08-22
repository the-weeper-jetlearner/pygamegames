import pygame
import random
import math

pygame.init()

WIDTH = 1000
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
bg = pygame.image.load("galaxy.png")
ship1image = pygame.image.load("spaceship1.png")
ship1image = pygame.transform.scale(ship1image,(100, 100))
ship1image = pygame.transform.rotate(ship1image,90)
ship = pygame.image.load("spaceship.png")
ship = pygame.transform.scale(ship,(100, 100))
ship = pygame.transform.rotate(ship,270)

class prop(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
            super().__init__() 
            self.x = x
            self.y = y
            self.color = color
            if self.color == "red":
                 self.image = ship1image
            if self.color == "yellow":
                 self.image = ship
            self.rect = self.image.get_rect()
            self.rect.topleft = self.x,self.y
redship = prop(WIDTH/4, HEIGHT/2, "red")
yellowship = prop(WIDTH*3/4, HEIGHT/2, "yellow")




running = True

while running:
    t = clock.tick(60) / 1000
    screen.blit(bg,(0,0))
    screen.blit(redship.image, redship.rect.topleft)
    screen.blit(yellowship.image, yellowship.rect.topleft)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.flip()

pygame.quit()
