import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Лови монетки!")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

player = pygame.Rect(270, 340, 50, 35)

score = 0
missed = 0
speed = 4
game_over = False
coins = []

def new_coin():
    return pygame.Rect(random.randint(0, 575), random.randint(-400, -25), 25, 25)

def restart():
    global score, missed, game_over, coins
    score = 0
    missed = 0
    game_over = False
    player.x = 270
    coins = [new_coin()]

restart()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_SPACE:
                restart()

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= 8
        if keys[pygame.K_RIGHT]:
            player.x += 8

        for coin in coins[:]:
            coin.y += speed

            if player.colliderect(coin):
                score += 1
                coins.remove(coin)
                coins.append(new_coin())

            elif coin.y > HEIGHT:
                missed += 1
                coins.remove(coin)

        needed_coins = 1 + score // 10

        while len(coins) < needed_coins:
            coins.append(new_coin())

        if missed >= 3:
            game_over = True

    screen.fill((25, 30, 50))

    if not game_over:
        pygame.draw.rect(screen, (50, 150, 255), player)

        for coin in coins:
            pygame.draw.ellipse(screen, (255, 220, 0), coin)

        screen.blit(font.render(f"Монети: {score}", True, (255,255,255)), (15,15))
        screen.blit(font.render(f"Пропущено: {missed}/3", True, (255,255,255)), (15,50))

    else:
        screen.blit(font.render("ТИ ПРОГРАВ!", True, (255,70,70)), (190,140))
        screen.blit(font.render(f"Рахунок: {score}", True, (255,255,255)), (220,190))
        screen.blit(font.render("SPACE - Грати знову", True, (255,255,255)), (125,250))

    pygame.display.flip()

pygame.quit()

