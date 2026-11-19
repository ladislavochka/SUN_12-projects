import pygame as pg
print("Привествуем в игре Arkanoid, твоя задача собрать 150 очков с блоков, отбевай мяч в сам блоки, но следи чтобы мяч не упал!")

YELLOW = (200, 200, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

WIDTH = 500
HEIGHT = 500

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))

image_ball = pg.image.load("SUN_12/Andriy/Ball.png").convert_alpha()
image_block1 = pg.image.load("SUN_12/Andriy/Block1.png").convert_alpha()
image_block2 = pg.image.load("SUN_12/Andriy/Block2.png").convert_alpha()
image_block3 = pg.image.load("SUN_12/Andriy/Block3.png").convert_alpha()
image_platform1 = pg.image.load("SUN_12/Andriy/Platform1.png").convert_alpha()
image_platform2 = pg.image.load("SUN_12/Andriy/Platform2.png").convert_alpha()
image_platform3 = pg.image.load("SUN_12/Andriy/Platform3.png").convert_alpha()
image_bg = pg.image.load("SUN_12/Andriy/background.jpg").convert()
image_enemy = pg.image.load("SUN_12/Andriy/Enemy.png").convert_alpha()

class TextLabel:
    def __init__(self, x, y, size=32, color=WHITE):
        self.x = x
        self.y = y
        self.color = color
        self.image = None
        self.font = pg.font.Font(None, size)

    def set_text(self, text):
        self.image = self.font.render(text, True, self.color)

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

class Sprite:
    def __init__(self, x, y, image):
        self.image = image
        self.rect = pg.Rect(x, y, self.image.get_width(),
                            self.image.get_height())

    def collide(self, sprite):
        return self.rect.colliderect(sprite.rect)

    def draw(self, screen):
        screen.blit(self.image, (self.rect.left, self.rect.top))
class Player(Sprite):
    def __init__(self, x, y, image_base, image_right, image_left):
        self.image_base = image_base
        self.image_right = image_right
        self.image_left = image_left
        self.dir = 'stop'
        super().__init__(x,y,image_base)
    def update(self):
        keys = pg.key.get_pressed()
        if keys[pg.K_a]:
            self.rect.left -= 8
            self.image = self.image_left
            self.dir = "left"
        elif keys[pg.K_d]:
            self.rect.left += 8
            self.image = self.image_right
            self.dir = "right"
        else:
            self.image = self.image_base
            self.dir = "stop"
class Ball(Sprite):
    def __init__(self,x,y,image,velocity):
        self.base_image = image
        super().__init__(x,y,image)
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
            self.image = pg.transform.rotate(self.base_image, self.angle)
        elif self.dir == "left":
            self.angle -= 10
            self.image = pg.transform.rotate(self.base_image, self.angle)
            if self.angle > 360:
                self.angle -= 360
            if self.angle < 360:
                self.angle += 360
        if self.rect.left < 0:
            self.velocityx = -self.velocityx
        if self.rect.right > WIDTH:
            self.velocityx = -self.velocityx
        if self.rect.top < 0:
            self.velocityy = self.SPEED
        if self.rect.bottom > HEIGHT:
            running = False
            print("GAME OVER")
    def change_velocity(self, player):
        self.velocityy = -self.SPEED
        self.dir = player.dir
        if player.dir == "right":
            self.velocityx += 2
        elif player.dir == "left":
            self.velocityx -= 2
        if self.velocityx < -6:
            self.velocityx = -6
        if self.velocityx > 6:
            self.velocityx = 6
ball = Ball(100, 250, image_ball, 4)
player = Player(200, 440, image_platform1, image_platform2, image_platform3)
score = 0
label = TextLabel(370, 470, 28)
label.set_text(f"Score: {score}")
blocks = []
for i in range(15):
    row = i // 5
    col = i % 5
    blocks.append(Sprite(50 + col * 80, 20 + row * 40,
                [image_block1, image_block2, image_block3][row]))
clock = pg.time.Clock()
running = True
while running:
    for e in pg.event.get():
        if e.type == pg.QUIT:
            running = False
    ball.update()
    player.update()
    if player.collide(ball):
        ball.change_velocity(player)
    screen.blit(image_bg, (0,0))
    for b in blocks:
        if b.collide(ball):
            blocks.remove(b)
            ball.velocityy = ball.SPEED
            score += 100
            label.set_text(f"Score: {score}")
            if score == 1500:
                print("!YOU WIN!")
        b.draw(screen)
    ball.draw(screen)
    label.draw(screen)
    player.draw(screen)
    pg.display.flip()
    clock.tick(50)
pg.quit()