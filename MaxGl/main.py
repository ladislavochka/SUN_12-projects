
import pygame
import random
import time

# кольори
YELLOW = (200, 200, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# налаштування Pygame
pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Geometry Dash")
clock = pygame.time.Clock()
GROUND_Y = 420
SPEED = 5

# завантаження зображень
dino_img = pygame.image.load("SUN_12/MaxGl/geometry_dash_cube_square_100x100.png").convert_alpha()
play_img = pygame.image.load("SUN_12/MaxGl/play_button_transparent_200x200.png").convert_alpha()
logo_img = pygame.image.load("SUN_12/MaxGl/geometry-dash-logo-png_seeklogo-621141.png").convert_alpha()
death_img = pygame.image.load("SUN_12/MaxGl/shattered_cube_pile_300x300_transparent.png").convert_alpha()
bg_img = pygame.image.load("SUN_12/MaxGl/geometry_dash_background_free_to_use__by_greaterhtrae_dggqyse-fullview.jpg").convert_alpha()
cactus_imgs = [
    pygame.image.load("SUN_12/MaxGl/single_spike_100x100.png").convert_alpha(),
    pygame.image.load("SUN_12/MaxGl/double_spikes_large_200x100.png").convert_alpha()
]
track_img = pygame.image.load("SUN_12/MaxGl/ground.jpg").convert_alpha()

# створення прямокутника для об'єкта
def make_r(img, mid_x, bottom_y):
    w = img.get_width()
    h = img.get_height()
    x = int(mid_x - w // 2)
    y = int(bottom_y - h)
    return pygame.Rect(x, y, w, h)

# клас гравця
class Player:
    def __init__(self):
        self.image = dino_img
        self.rect = make_r(self.image, 120, GROUND_Y)
        self.vel_y = 0
        self.gravity = 0.6
        self.jump_power = -23
        self.in_air = False

    def input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                if not self.in_air:
                    self.vel_y = self.jump_power
                    self.in_air = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and not self.in_air:
                self.vel_y = self.jump_power
                self.in_air = True

    def apply_gravity(self):
        self.vel_y += self.gravity
        self.rect.y += int(self.vel_y)

        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.vel_y = 0
            self.in_air = False

    def death(self):
        self.image = death_img
        self.rect = make_r(self.image, 120, GROUND_Y)

    def update(self):
        self.apply_gravity()

    def draw(self, surf):
        surf.blit(self.image, self.rect)

# клас перешкод
class Cactus:
    def __init__(self):
        self.image = random.choice(cactus_imgs)
        self.rect = make_r(self.image, 600, GROUND_Y)

    def update(self):
        self.rect.x -= SPEED

    def draw(self, surf):
        surf.blit(self.image, self.rect)

# клас кнопки старту
class Play_button:
    def __init__(self):
        self.image = play_img
        self.rect = make_r(self.image, 250, 350)

    def tap(self, event):
        global scene, game_over
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                scene = "game"
                game_over = False
                reset_game()

    def draw(self, surf):
        surf.blit(self.image, self.rect)

# клас логотипа
class Img:
    def __init__(self):
        self.image = logo_img
        self.rect = make_r(self.image, 250, 250)

    def draw(self, surf):
        surf.blit(self.image, self.rect)

# скидання параметрів гри
def reset_game():
    global player, cacti, score, next_spawn_time
    player = Player()
    cacti = []
    score = 0
    next_spawn_time = pygame.time.get_ticks() + random.randint(900, 1500)

# початкові налаштування
scene = "menu"
player = Player()
play = Play_button()
logo = Img()
cacti = []
score = 0
font = pygame.font.Font(None, 32)
game_over = False
ground_x = 0
next_spawn_time = pygame.time.get_ticks() + random.randint(900, 1500)

running = True

# головний ігровий цикл
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        if scene == "menu":
            play.tap(e)

        if scene == "game" and not game_over:
            player.input(e)

        if scene == "game" and game_over:
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                reset_game()
                game_over = False

    screen.fill(WHITE)
    screen.blit(bg_img, (0, 0))

    # логіка гри
    if scene == "game" and not game_over:
        player.update()

        # рух землі
        ground_x -= SPEED
        if ground_x <= -200:
            ground_x = 0

        # рух перешкод
        for cactus in cacti[:]:
            cactus.update()
            if cactus.rect.right < 0:
                cacti.remove(cactus)

        # створення нових перешкод
        now = pygame.time.get_ticks()
        if now >= next_spawn_time:
            if len(cacti) < 2:
                cacti.append(Cactus())
            next_spawn_time = now + random.randint(1800, 2500)

        # перевірка зіткнення
        for cactus in cacti:
            if player.rect.colliderect(cactus.rect):
                player.death()
                game_over = True
                break

        # нарахування очок
        score += 1

    # відображення меню
    if scene == "menu":
        play.draw(screen)
        logo.draw(screen)

    # відображення гри
    if scene == "game":
        screen.blit(track_img, (ground_x, GROUND_Y))
        screen.blit(track_img, (ground_x + 200, GROUND_Y))
        screen.blit(track_img, (ground_x + 400, GROUND_Y))

        player.draw(screen)

        for cactus in cacti:
            cactus.draw(screen)

        txt = font.render(f"Score: {score // 10}", True, RED)
        screen.blit(txt, (10, 10))

    # екран програшу
    if game_over:
        msg = font.render("Game over! Press SPACE to restart", True, RED)
        msg_x = 250 - msg.get_width() // 2
        screen.blit(msg, (msg_x, 60))

    pygame.display.flip()
    clock.tick(50)

pygame.quit()
