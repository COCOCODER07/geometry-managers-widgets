import math
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ZOMBIE_SPEED_Y = 2
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Zombie Survival")

icon = pygame.image.load("zombie.png")
pygame.display.set_icon(icon)

background_image = pygame.transform.scale(
    pygame.image.load("city_bg.jpg"), (SCREEN_WIDTH, SCREEN_HEIGHT)
)

player_img = pygame.transform.scale(
    pygame.image.load("survivor.png"), (50, 50)
)
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

zombie_img = pygame.transform.scale(
    pygame.image.load("zombie.png"), (50, 50)
)

num_of_zombies = 6
zombieX = []
zombieY = []

for i in range(num_of_zombies):
    zombieX.append(random.randint(0, SCREEN_WIDTH - 64))
    zombieY.append(random.randint(0, 100))

bullet = pygame.transform.scale(
    pygame.image.load("bullet.png"), (20, 20)
)
bulletX = 0
bulletY = PLAYER_START_Y
bullet_state = "ready"

score_value = 0
font = pygame.font.Font(None, 32)
over_font = pygame.font.Font(None, 40)

def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("YOU WERE EATEN!", True, (255, 0, 0))
    screen.blit(over_text, (250, 250))

def player(x, y):
    screen.blit(player_img, (x, y))

def zombie(x, y):
    screen.blit(zombie_img, (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet, (x + 16, y + 10))

def isCollision(zombieX, zombieY, bulletX, bulletY):
    distance = math.sqrt((zombieX - bulletX) ** 2 + (zombieY - bulletY) ** 2)
    return distance < COLLISION_DISTANCE

running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background_image, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX
                bulletY = playerY
                fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                playerX_change = 0

    playerX += playerX_change
    playerX = max(0, min(playerX, SCREEN_WIDTH - 64))

    for i in range(num_of_zombies):

        if zombieY[i] > 340:
            for j in range(num_of_zombies):
                zombieY[j] = 2000
            game_over_text()
            break

        zombieY[i] += ZOMBIE_SPEED_Y

        if isCollision(zombieX[i], zombieY[i], bulletX, bulletY):
            bullet_state = "ready"
            bulletY = PLAYER_START_Y
            score_value += 1
            zombieX[i] = random.randint(0, SCREEN_WIDTH - 64)
            zombieY[i] = random.randint(0, 100)

        zombie(zombieX[i], zombieY[i])

    if bulletY <= 0:
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= BULLET_SPEED_Y

    player(playerX, playerY)
    show_score(10, 10)
    pygame.display.update()