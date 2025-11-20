import pygame, sys
from pygame.locals import *
import random

pygame.init()

FPS = 60
FramePerSec = pygame.time.Clock()

BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

DISPLAYSURF = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game")

background = pygame.image.load("AnimatedStreet.png")

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)

    def move(self):
        """Move enemy down with current enemy speed"""
        global enemy_speed
        self.rect.move_ip(0, enemy_speed)

        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.top = 0
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)

    def draw(self, surface):
        surface.blit(self.image, self.rect)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)

    def update(self):
        """Player movement"""
        pressed_keys = pygame.key.get_pressed()

        if pressed_keys[K_LEFT] and self.rect.left > 0:
            self.rect.move_ip(-5, 0)

        if pressed_keys[K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.move_ip(5, 0)

    def draw(self, surface):
        surface.blit(self.image, self.rect)

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        img = pygame.image.load("coin.png")
        self.image = pygame.transform.scale(img, (30, 30))
        self.rect = self.image.get_rect()
        self.reset()

    def move(self):
        """Coin falling down"""
        self.rect.move_ip(0, 4)

        if self.rect.top > SCREEN_HEIGHT:
            self.reset()

    def reset(self):
        """Respawn coin at new random position and random value"""
        self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), -20)
        self.value = random.choice([1, 1, 2, 3])  # coin weight

    def draw(self, surface):
        surface.blit(self.image, self.rect)


P1 = Player()
E1 = Enemy()
coins = [Coin() for _ in range(3)]

coin_score = 0
font = pygame.font.SysFont("Arial", 20)

enemy_speed = 5
coins_to_levelup = 10

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    P1.update()
    E1.move()
    for c in coins:
        c.move()

    for c in coins:
        if P1.rect.colliderect(c.rect):
            coin_score += c.value
            c.reset()

            if coin_score % coins_to_levelup == 0:
                enemy_speed += 1
                print("Enemy speed increased:", enemy_speed)

    DISPLAYSURF.blit(background, (0, 0))

    P1.draw(DISPLAYSURF)
    E1.draw(DISPLAYSURF)
    for c in coins:
        c.draw(DISPLAYSURF)

    score_text = font.render(f"Coins: {coin_score}", True, BLACK)
    DISPLAYSURF.blit(score_text, (10, 10))

    pygame.display.update()
    FramePerSec.tick(FPS)
