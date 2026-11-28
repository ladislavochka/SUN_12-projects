import pygame
import random

# кольори
WHITE = (255, 255, 255)

# налаштування Pygame
pygame.init()
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

GROUND_Y = 420
BASE_SPEED = 7

dino_img = pygame.image.load("SUN_12/Jenya/DinoJump.png").convert_alpha()
cactus_imgs = [
    pygame.image.load("SUN_12/Jenya/SmallCactus1.png1.png").convert_alpha(),
    pygame.image.load("SUN_12/Jenya/SmallCactus2.png1.jpg").convert_alpha(),
]
track_img = pygame.image.load("SUN_12/Jenya/Track.png.png").convert_alpha()
track_w = track_img.get_width()


def make_r(img, mid_x, bottom_y):
    w = img.get_width()
    h = img.get_height()
    x = int(mid_x - w // 2)
    y = int(bottom_y - h)
    return pygame.Rect(x, y, w, h)


class Player:
    def __init__(self):
        self.image = dino_img
        self.rect = make_r(self.image, 120, GROUND_Y)
        self.vel_y = 0
        self.gravity = 0.7
        self.jump_power = -14
        self.in_air = False

    def input(self):
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and not self.in_air:
            self.vel_y = self.jump_power
            self.in_air = True

    def apply_gravity(self):
        self.vel_y += self.gravity
        self.rect.y += int(self.vel_y)
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.vel_y = 0
            self.in_air = False

    def update(self):
        self.input()
        self.apply_gravity()

    def hitbox(self):
        r = self.rect
        return pygame.Rect(r.x + 10, r.y + 5, r.width - 20, r.height - 10)

    def draw(self, surf):
        surf.blit(self.image, (self.rect.x, self.rect.y))


class Cactus:
    def __init__(self):
        self.image = cactus_imgs[random.randint(0, len(cactus_imgs) - 1)]
        self.rect = make_r(self.image, WIDTH + 50, GROUND_Y)

    def update(self, speed):
        self.rect.x -= speed

    def hitbox(self):
        r = self.rect
        return pygame.Rect(r.x + 3, r.y + 2, r.width - 6, r.height - 4)

    def draw(self, surf):
        surf.blit(self.image, (self.rect.x, self.rect.y))


def reset():
    return (
        Player(),
        [],
        0,
        pygame.time.get_ticks() + random.randint(900, 1500),
        0,
    )


player, cacti, score, next_spawn_time, track_x = reset()
font = pygame.font.Font(None, 32)
game_over = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            player, cacti, score, next_spawn_time, track_x = reset()
            game_over = False

    now = pygame.time.get_ticks()
    speed = BASE_SPEED + score // 500  # поступово швидшає

    if not game_over:
        player.update()

        # прокрутка доріжки
        track_x = (track_x + speed) % track_w

        for c in cacti[:]:
            c.update(speed)
            if c.rect.right < 0:
                cacti.remove(c)

        if now >= next_spawn_time:
            if len(cacti) < 2:
                cacti.append(Cactus())
            next_spawn_time = now + random.randint(900, 1500)

        for c in cacti:
            if player.hitbox().colliderect(c.hitbox()):
                game_over = True

        score += 1

    screen.fill(WHITE)

    # доріжка, що повторюється по всій ширині екрана
    x = -track_x
    while x < WIDTH:
        screen.blit(track_img, (x, GROUND_Y - 20))
        x += track_w

    player.draw(screen)

    for c in cacti:
        c.draw(screen)

    txt = font.render(f"score: {score // 10}", True, (40, 40, 40))
    screen.blit(txt, (10, 10))

    if game_over:
        msg = font.render("ти програв (R - з початку)", True, (200, 0, 0))
        screen.blit(msg, (WIDTH // 2 - msg.get_width() // 2, 60))

    pygame.display.flip()
    clock.tick(50)

pygame.quit()