
import pygame as pg

# Кольори
YELLOW = (200, 200, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Розміри екрана
WIDTH = 500
HEIGHT = 500

# Ініціалізація Pygame
pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Arkanoid")
clock = pg.time.Clock()

# Завантаження зображень
image_ball = pg.image.load("SUN_12/VovaSi/Ball.png").convert_alpha()
image_block1 = pg.image.load("SUN_12/VovaSi/Block1.png").convert_alpha()
image_block2 = pg.image.load("SUN_12/VovaSi/Block2.png").convert_alpha()
image_block3 = pg.image.load("SUN_12/VovaSi/Block3.png").convert_alpha()
image_platform1 = pg.image.load("SUN_12/VovaSi/Platform1.png").convert_alpha()
image_platform2 = pg.image.load("SUN_12/VovaSi/Platform2.png").convert_alpha()
image_platform3 = pg.image.load("SUN_12/VovaSi/Platform3.png").convert_alpha()
image_bg = pg.image.load("SUN_12/VovaSi/background.png").convert()

# Масштабування фону
image_bg = pg.transform.scale(image_bg, (WIDTH, HEIGHT))


# Клас текстової позначки
class TextLabel:
    def __init__(self, x, y, size=32, color=BLACK):
        self.x = x
        self.y = y
        self.color = color
        self.image = None
        self.font = pg.font.Font(None, size)

    def set_text(self, text):
        self.image = self.font.render(text, True, self.color)

    def draw(self, screen):
        if self.image:
            screen.blit(self.image, (self.x, self.y))


# Базовий клас спрайтів
class Sprite:
    def __init__(self, x, y, image):
        self.image = image
        self.rect = pg.Rect(
            x, y,
            self.image.get_width(),
            self.image.get_height()
        )

    def collide(self, sprite):
        return self.rect.colliderect(sprite.rect)

    def draw(self, screen):
        screen.blit(self.image, self.rect)


# Клас гравця
class Player(Sprite):
    def __init__(self, x, y, image_base, image_right, image_left):
        self.image_base = image_base
        self.image_left = image_left
        self.image_right = image_right
        self.dir = "stop"
        super().__init__(x, y, image_base)

    def update(self):
        keys = pg.key.get_pressed()

        if keys[pg.K_LEFT]:
            self.rect.left -= 5
            self.image = self.image_left
            self.dir = "left"

        elif keys[pg.K_RIGHT]:
            self.rect.left += 5
            self.image = self.image_right
            self.dir = "right"

        else:
            self.image = self.image_base
            self.dir = "stop"

        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > WIDTH:
            self.rect.right = WIDTH


# Клас м'яча
class Ball(Sprite):
    def __init__(self, x, y, image, velocity):
        self.base_image = image
        super().__init__(x, y, image)

        self.SPEED = velocity
        self.velocityx = velocity
        self.velocityy = -velocity
        self.angle = 0
        self.dir = "stop"

    def update(self):
        self.rect.left += self.velocityx
        self.rect.top += self.velocityy

        if self.dir == "right":
            self.angle += 10
            self.image = pg.transform.rotate(
                self.base_image, self.angle
            )

        elif self.dir == "left":
            self.angle -= 10
            self.image = pg.transform.rotate(
                self.base_image, self.angle
            )

        if self.rect.left < 0:
            self.rect.left = 0
            self.velocityx = abs(self.velocityx)

        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
            self.velocityx = -abs(self.velocityx)

        if self.rect.top < 0:
            self.rect.top = 0
            self.velocityy = abs(self.velocityy)

    def change_velocity(self, player):
        self.velocityy = -abs(self.SPEED)
        self.dir = player.dir

        if player.dir == "right":
            self.velocityx += 2

        elif player.dir == "left":
            self.velocityx -= 2

        if self.velocityx < -6:
            self.velocityx = -6

        if self.velocityx > 6:
            self.velocityx = 6


# Клас кнопки
class Button:
    def __init__(self, x, y, text, w):
        self.rect = pg.Rect(x, y, w, 50)

        self.rect_image = pg.Surface((w, 50))
        self.rect_image.fill(BLUE)

        self.rect_image_active = pg.Surface((w, 50))
        self.rect_image_active.fill(GREEN)

        self.font = pg.font.Font(None, 32)
        self.text_image = self.font.render(text, True, WHITE)

        self.text_rect = self.text_image.get_rect(
            center=self.rect.center
        )

        self.active = False
        self.fn = None
        self.activated = False

    def update(self):
        x, y = pg.mouse.get_pos()
        collision = self.rect.collidepoint(x, y)
        click = pg.mouse.get_pressed()[0]

        if not click:
            self.activated = False

        if collision:
            self.active = True

            if click and self.fn and not self.activated:
                self.activated = True
                self.fn()

        else:
            self.active = False

    def draw(self, surface):
        if self.active:
            surface.blit(self.rect_image_active, self.rect)
        else:
            surface.blit(self.rect_image, self.rect)

        surface.blit(self.text_image, self.text_rect)

    def onclick(self, fn):
        self.fn = fn


# Створення блоків
def create_blocks():
    blocks = []

    images = [
        image_block1,
        image_block2,
        image_block3
    ]

    for i in range(15):
        row = i // 5
        col = i % 5

        blocks.append(
            Sprite(
                50 + col * 70,
                20 + row * 40,
                images[row]
            )
        )

    for i in range(15):
        row = i // 5
        col = i % 5

        blocks.append(
            Sprite(
                70 + col * 60,
                140 + row * 25,
                images[row]
            )
        )

    return blocks


# Початкові значення гри
game_part = "menu"
running = True

block = 0
blocks = []

ball = None
player = None
label = None


# Початок гри
def start_game():
    global game_part, ball, player, blocks
    global block, label

    game_part = "game"

    ball = Ball(100, 350, image_ball, 4)

    player = Player(
        200, 440,
        image_platform1,
        image_platform2,
        image_platform3
    )

    blocks = create_blocks()

    block = 0

    label = TextLabel(330, 470, 28, WHITE)
    label.set_text(f"Block: {block}")


# Меню гри
def menu():
    global game_part, running

    start_button = Button(
        100, 200,
        "Почати гру",
        300
    )

    start_button.onclick(start_game)

    while game_part == "menu" and running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
                return

        screen.fill(WHITE)

        title_font = pg.font.Font(None, 60)
        title = title_font.render(
            "ARKANOID",
            True,
            BLACK
        )

        screen.blit(
            title,
            title.get_rect(center=(WIDTH // 2, 120))
        )

        start_button.update()
        start_button.draw(screen)

        pg.display.flip()
        clock.tick(50)


# Основний ігровий цикл
while running:

    if game_part == "menu":
        menu()

    if not running:
        break

    if game_part == "game":

        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        if not running:
            break

        # Оновлення об'єктів
        ball.update()
        player.update()

        # Зіткнення м'яча з платформою
        if player.collide(ball) and ball.velocityy > 0:
            ball.change_velocity(player)

        # Зіткнення м'яча з блоками
        for b in blocks[:]:
            if b.collide(ball):
                blocks.remove(b)

                ball.velocityy = -ball.velocityy

                block += 1
                label.set_text(f"Block: {block}")

                break

        # Малювання фону
        screen.blit(image_bg, (0, 0))

        # Малювання блоків
        for b in blocks:
            b.draw(screen)

        # Малювання м'яча
        ball.draw(screen)

        # Малювання платформи
        player.draw(screen)

        # Малювання рахунку
        label.draw(screen)

        # Перевірка перемоги
        if len(blocks) == 0:
            game_part = "win"

        # Перевірка програшу
        if ball.rect.top > HEIGHT:
            game_part = "game_over"

        pg.display.flip()

        clock.tick(50)

    # Екран завершення гри
    if game_part == "game_over" or game_part == "win":

        screen.fill(BLACK)

        if game_part == "win":
            message = "YOU WIN!"
            color = GREEN
        else:
            message = "GAME OVER"
            color = RED

        title_font = pg.font.Font(None, 60)
        title = title_font.render(message, True, color)

        screen.blit(
            title,
            title.get_rect(center=(WIDTH // 2, 180))
        )

        score_font = pg.font.Font(None, 36)
        score_text = score_font.render(
            f"Destroyed blocks: {block}",
            True,
            WHITE
        )

        screen.blit(
            score_text,
            score_text.get_rect(center=(WIDTH // 2, 250))
        )

        restart_button = Button(
            100, 320,
            "Грати знову",
            300
        )

        restart_button.onclick(start_game)

        while game_part in ["game_over", "win"] and running:

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    running = False

            restart_button.update()
            restart_button.draw(screen)

            pg.display.flip()
            clock.tick(50)


pg.quit()
