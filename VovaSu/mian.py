
import pygame
import random
import sys

pygame.init()

# Налаштування вікна
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

# Кольори
SKY = (110, 195, 245)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 40)
ORANGE = (245, 145, 20)
GREEN = (65, 190, 75)
DARK_GREEN = (35, 140, 45)
BROWN = (150, 95, 55)
BLACK = (30, 30, 30)

# Налаштування пташки
bird_x = 130
bird_y = 350
bird_speed = 0
gravity = 0.45
jump = -8
bird_radius = 22

# Налаштування труб
pipes = []
PIPE_WIDTH = 75
PIPE_GAP = 190
pipe_speed = 4

# Ігрові змінні
score = 0
game_active = False
game_over = False

# Час появи труб
PIPE_SPAWN_DELAY = 1500
next_pipe_spawn = 0

# Хмари
clouds = [
    [100, 130],
    [350, 220],
    [500, 100]
]

# Малювання пташки
def draw_bird():
    pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y)), bird_radius)
    pygame.draw.ellipse(screen, WHITE, (bird_x - 18, int(bird_y) - 5, 22, 14))
    pygame.draw.circle(screen, WHITE, (bird_x + 9, int(bird_y) - 9), 8)
    pygame.draw.circle(screen, BLACK, (bird_x + 12, int(bird_y) - 9), 3)
    pygame.draw.polygon(screen, ORANGE, [
        (bird_x + 18, int(bird_y)),
        (bird_x + 35, int(bird_y) + 6),
        (bird_x + 18, int(bird_y) + 11)
    ])

# Малювання хмар
def draw_cloud(x, y):
    pygame.draw.circle(screen, WHITE, (x, y), 25)
    pygame.draw.circle(screen, WHITE, (x + 25, y - 10), 30)
    pygame.draw.circle(screen, WHITE, (x + 50, y), 25)
    pygame.draw.rect(screen, WHITE, (x, y, 50, 20))

# Малювання фону
def draw_background():
    screen.fill(SKY)

    for cloud in clouds:
        draw_cloud(cloud[0], cloud[1])

    pygame.draw.rect(screen, BROWN, (0, HEIGHT - 65, WIDTH, 65))
    pygame.draw.rect(screen, GREEN, (0, HEIGHT - 75, WIDTH, 15))

# Створення труби
def create_pipe():
    gap_y = random.randint(260, 520)

    pipes.append({
        "x": WIDTH,
        "gap": gap_y,
        "passed": False
    })

# Малювання труб
def draw_pipes():
    for pipe in pipes:
        x = pipe["x"]
        gap = pipe["gap"]

        top_height = gap - PIPE_GAP // 2
        bottom_y = gap + PIPE_GAP // 2

        pygame.draw.rect(screen, GREEN, (x, 0, PIPE_WIDTH, top_height))
        pygame.draw.rect(screen, DARK_GREEN, (x - 5, top_height - 15, PIPE_WIDTH + 10, 15))

        pygame.draw.rect(screen, GREEN, (x, bottom_y, PIPE_WIDTH, HEIGHT - 75 - bottom_y))
        pygame.draw.rect(screen, DARK_GREEN, (x - 5, bottom_y, PIPE_WIDTH + 10, 15))

# Перевірка зіткнень
def collision():
    bird_rect = pygame.Rect(
        bird_x - bird_radius,
        int(bird_y) - bird_radius,
        bird_radius * 2,
        bird_radius * 2
    )

    if bird_y - bird_radius < 0:
        return True

    if bird_y + bird_radius > HEIGHT - 75:
        return True

    for pipe in pipes:
        x = pipe["x"]
        gap = pipe["gap"]

        top_height = gap - PIPE_GAP // 2
        bottom_y = gap + PIPE_GAP // 2

        top_rect = pygame.Rect(x, 0, PIPE_WIDTH, top_height)
        bottom_rect = pygame.Rect(x, bottom_y, PIPE_WIDTH, HEIGHT - 75 - bottom_y)

        if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
            return True

    return False

# Відображення тексту
def draw_text(text, size, color, y):
    font = pygame.font.SysFont("Arial", size, bold=True)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, y))
    screen.blit(text_surface, text_rect)

# Скидання та запуск гри
def reset_game():
    global bird_y, bird_speed
    global pipes, score
    global game_active, game_over
    global next_pipe_spawn

    bird_y = 350
    bird_speed = 0
    pipes = []
    score = 0

    game_active = True
    game_over = False

    create_pipe()

    next_pipe_spawn = pygame.time.get_ticks() + PIPE_SPAWN_DELAY

# Головний ігровий цикл
running = True

while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Керування клавіатурою
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                if not game_active:
                    reset_game()

                if game_active:
                    bird_speed = jump

        # Керування мишкою
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not game_active:
                reset_game()

            if game_active:
                bird_speed = jump

        # Керування сенсорним екраном
        if event.type == pygame.FINGERDOWN:
            if not game_active:
                reset_game()

            if game_active:
                bird_speed = jump

    # Малювання фону
    draw_background()

    # Оновлення гри
    if game_active:

        # Рух пташки
        bird_speed += gravity
        bird_y += bird_speed

        # Створення труб через певний час
        current_time = pygame.time.get_ticks()

        if current_time >= next_pipe_spawn:
            create_pipe()
            next_pipe_spawn = current_time + PIPE_SPAWN_DELAY

        # Рух труб та нарахування очок
        for pipe in pipes:
            pipe["x"] -= pipe_speed

            if not pipe["passed"] and pipe["x"] + PIPE_WIDTH < bird_x:
                score += 1
                pipe["passed"] = True

        # Видалення труб за межами екрана
        pipes = [pipe for pipe in pipes if pipe["x"] > -PIPE_WIDTH]

        # Перевірка зіткнень
        if collision():
            game_active = False
            game_over = True

        # Малювання ігрових об'єктів
        draw_pipes()
        draw_bird()

        # Відображення рахунку
        draw_text(str(score), 50, WHITE, 70)

    else:
        draw_bird()

        if game_over:
            draw_text("GAME OVER", 48, WHITE, 280)
            draw_text("Score: " + str(score), 35, YELLOW, 340)
            draw_text("Tap to restart", 28, WHITE, 410)

        else:
            draw_text("FLAPPY BIRD", 48, WHITE, 250)
            draw_text("TAP TO START", 30, YELLOW, 330)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
