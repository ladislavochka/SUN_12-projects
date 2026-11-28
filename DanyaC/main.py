
import pygame as pg
import random

pg.init()

# Налаштування екрана
WIDTH = 400
HEIGHT = 500
screen = pg.display.set_mode([WIDTH, HEIGHT])
pg.display.set_caption('TRAKTOR')

# Кольори
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (125, 125, 125)
background = GRAY

# Завантаження зображення гравця
player = pg.transform.scale(pg.image.load('SUN_12/DanyaC/images.png'), (90, 70))

# Налаштування гри
fps = 60
font = pg.font.Font(None, 36)
timer = pg.time.Clock()

# Початкові координати гравця
player_x = 170
player_y = 400

# Платформи
platforms = [[175, 480, 70, 10]]

# Змінні стрибка
jump = False
y_change = 0

# Перевірка зіткнень
def check_collisions(rect_list):
    global y_change
    global jump
    for block in rect_list:
        if block.colliderect([player_x, player_y + 60, 90, 10]) and y_change > 0:
            y_change = -10
            jump = True

# Оновлення позиції гравця
def update_player(y_pos):
    global jump
    global y_change
    gravity = 0.5
    if jump:
        y_change = -10
        jump = False
    y_pos += y_change
    y_change += gravity
    return y_pos

# Основний ігровий цикл
running = True

while running:
    timer.tick(fps)
    screen.fill(background)

    # Малювання гравця
    screen.blit(player, (player_x, player_y))

    # Малювання платформ
    blocks = []
    for platform in platforms:
        block = pg.draw.rect(screen, BLACK, platform, 0, 3)
        blocks.append(block)

    # Обробка подій
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # Керування гравцем
    keys = pg.key.get_pressed()
    if keys[pg.K_LEFT]:
        player_x -= 5
    if keys[pg.K_RIGHT]:
        player_x += 5

    # Оновлення позиції
    player_y = update_player(player_y)

    # Перевірка зіткнень
    check_collisions(blocks)

    # Обмеження руху гравця
    if player_x < 0:
        player_x = 0
    if player_x > WIDTH - 90:
        player_x = WIDTH - 90

    # Перевірка падіння
    if player_y > HEIGHT:
        player_y = 400
        y_change = 0

    pg.display.flip()

pg.quit()
