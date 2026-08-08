import pygame

pygame.init()

WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))

class Rect:
    def __init__(self, x, y, w, h, color):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.color = color
    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.w, self.h))
rect1 =Rect(400, 400, 60, 70, "#00CCFF")
rect2 =Rect(0, 0, 60, 70, "#C0502E")
running = True

while running:
    screen.fill("#162124")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEMOTION:
            pos = pygame.mouse.get_pos()
            rect2.x = pos[0]
            rect2.y = pos[1]
        if event.type == pygame.MOUSEBUTTONDOWN:
            rect2.w += 5
            rect2.h += 5

        # if event.type == pygame.KEYDOWN:
        #     if event.key == pygame.K_a:
        #         rect1.x += -10
        #     if event.key == pygame.K_d:
        #         rect1.x += 10
        #     if event.key == pygame.K_w:
        #         rect1.y += -10
        #     if event.key == pygame.K_s:
        #         rect1.y += 10
    key=pygame.key.get_pressed()
    if key[pygame.K_d] and rect1.x < 700:
        rect1.x += 0.5
    if key[pygame.K_a] and rect1.x > 50:
        rect1.x += -0.5
    if key[pygame.K_w] and rect1.y > 50:
        rect1.y += -0.5
    if key[pygame.K_s] and rect1.y < 700:
        rect1.y += 0.5
    rect1.draw()
    rect2.draw()
    pygame.display.flip()

pygame.quit()