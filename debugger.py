
import pygame
import random
import math
import array

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Explorer")

clock = pygame.time.Clock()
frozen = False
player = pygame.Rect(375, 500, 50, 50)

font = pygame.font.SysFont("Arial", 20)
text = font.render("Restart", True, "black")
small_asteroid=[]
big_asteroid=[]
medium_asteroid=[]
heath = 10

class button:
    def __init__(self, x, y, w, h, color):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.color = color
        self.rect = pygame.Rect(int(x), int(y), int(w), int(h))

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)

Button = button(300, 300, 200, 40, "white")

sample_rate = 44100
duration = 0.12
frequency = 880
sound_data = array.array("h")

for i in range(int(sample_rate * duration)):
    fade = 1 - (i / (sample_rate * duration))
    sample = int(10000 * fade * math.sin(2 * math.pi * frequency * i / sample_rate))
    sound_data.append(sample)

star_sound = pygame.mixer.Sound(buffer=sound_data)

stars = []
asteroids = []

score = 0
high_score = 0
lives = 3

game_over = False
game_won = False

font = pygame.font.SysFont(None, 36)

def restart():
    global score, lives, game_over, game_won
    global frozen, stars, asteroids, player

    score = 0
    lives = 3
    game_over = False
    game_won = False
    frozen = False
    stars = []
    asteroids = []
    player.x = 375
    player.y = 500

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not frozen and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.y -= 50

        if frozen and event.type == pygame.MOUSEBUTTONDOWN:
            if Button.rect.collidepoint(event.pos):
                restart()
        if not frozen:
            if heath==0:
                lives -1
                heath==10


    if not frozen:
        screen.fill((10, 10, 40))

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= 5

        if keys[pygame.K_RIGHT]:
            player.x += 5

        player.x = max(0, min(WIDTH - player.width, player.x))
        player.y = max(0, min(HEIGHT - player.height, player.y))

        if random.randint(1, 30) == 1:
            star = pygame.Rect(random.randint(0, WIDTH - 20), 0, 20, 20)
            stars.append(star)

        if random.randint(1, 40) == 1:
            width =  random.randint(10,40)
            height =  random.randint(10,40)
            asteroid = pygame.Rect(random.randint(0, WIDTH - 40), 0, width, height )
            asteroid.y += 5
            pygame.draw.rect(screen, (150, 150, 150), asteroid)
            if width< 17 and height<17: 
                small_asteroid.append(asteroid)
            if width>30 and height>30:
                big_asteroid.append(asteroid)
            else:
                medium_asteroid.append(asteroid)
            if player.colliderect(asteroid):
                if asteroid in small_asteroid:
                    small_asteroid.remove(asteroid)
                    print("small")
                    heath -=5
                if asteroid in medium_asteroid:
                    medium_asteroid.remove(asteroid)
                    print("medium")
                    lives-=1
                if asteroid in big_asteroid:
                    big_asteroid.remove(asteroid)
                    print("big boy")
                    lives -= 1
                    heath - 5 
                if lives <= 0 and heath==0:
                    game_over = True
            
            elif asteroid.y > HEIGHT:
                if asteroid in small_asteroid:
                    small_asteroid.remove(asteroid)
                    print("removedsmall")
                if asteroid in medium_asteroid:
                    medium_asteroid.remove(asteroid)
                    print("removedmedi")
                if asteroid in big_asteroid:
                    big_asteroid.remove(asteroid)
                    print("removedbig")
        for star in stars[:]:
            star.y += 4
            pygame.draw.circle(screen, (255, 255, 0), star.center, 10)

            if player.colliderect(star):
                score += 1
                star_sound.play()
                stars.remove(star)

                if score > high_score:
                    high_score = score

            elif star.y > HEIGHT:
                stars.remove(star)


        pygame.draw.rect(screen, (0, 200, 255), player)

        score_text = font.render("Score: " + str(score), True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        high_text = font.render("High Score: " + str(high_score), True, (255, 215, 0))
        screen.blit(high_text, (10, 45))

        lives_text = font.render("Lives: " + str(lives), True, (255, 100, 100))
        screen.blit(lives_text, (10, 80))

        if score >= 10:
            game_won = True

        if game_over:
            game_over_text = font.render("YOU LOST", True, (255, 0, 0))
            screen.blit(game_over_text, (300, 250))
            Button.draw()
            screen.blit(text, (300, 300))
            frozen = True

        if game_won:
            game_won_text = font.render("YOU WIN!", True, (0, 255, 0))
            screen.blit(game_won_text, (300, 250))
            Button.draw()
            screen.blit(text, (300, 300))
            frozen = True

        pygame.display.update()

    clock.tick(60)

pygame.quit()
