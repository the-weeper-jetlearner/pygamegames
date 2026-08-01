import pygame
import random
import time
pygame.init()
WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
class Ball:
    def __init__(self, x, y, r, vx, vy, color):
        self.x = x
        self.y = y
        self.r = r
        self.vx = vx
        self.vy = vy
        self.color = color

    def draw(self):
            pygame.draw.circle(screen, self.color, (self.x, self.y), self.r)
    def update(self,t):
        u = self.vy
        self.vy += 1
        self.y += (u + self.vy) * 0.5 * t
        if self.y > 800 - self.r:
            self.y = 800 - self.r
            self.vy =-self.vy * 0.9
            




circle2 = Ball(400, 450, 50, 150, 150, "#FFD900")
running = True

while running:
    t = clock.tick(60)/1000
    screen.fill("#00E5FF")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    circle2.update(t)

    circle2.draw()
    pygame.display.flip()

pygame.quit()
