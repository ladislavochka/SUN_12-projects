import pygame
from random import randint
pygame.init()
# ---------------- Базовий клас ----------------
class Sprite:
    def __init__(self, x, y, img):
        self.img = pygame.image.load(img)
        self.rect = pygame.Rect(x, y, 24, 24)
        
    def draw(self, surface):
        surface.blit(self.img, (self.rect.x, self.rect.y))

# ---------------- Лічильники ----------------
class Label(Sprite):
    def __init__(self, x, y, img, count, dx, dy):
        super().__init__(x, y, img)
        self.count = count
        self.dx = dx
        self.dy = dy
        self.font = pygame.font.Font(None, 36)

    def draw(self, surface):
        super().draw(surface)
        text_surface = self.font.render(str(self.count), True, (0, 0, 0))
        surface.blit(text_surface, (self.rect.x + self.dx, self.rect.y + self.dy))  

# ---------------- Труби ----------------
class Wall:
    def __init__(self):
        self.rects = []
        self.img = pygame.image.load('SUN_12/Glib/wall.png')

        x = 500
        for _ in range(3):
            self.add_pipe_pair(x)
            x += 200

    def add_pipe_pair(self, x):
        y = randint(-70, 0)
        top = pygame.Rect(x, y, 50, 250)
        bottom = pygame.Rect(x, y + 360, 50, 250)
        self.rects.extend([top, bottom])

    def randomize_pipe(self, i):
        max_x = max(rect.x for rect in self.rects)
        x = max_x + 200
        y = randint(-70, 0)
        
        if i % 2 == 0:
            self.rects[i].x, self.rects[i].y = x, y
            self.rects[i+1].x, self.rects[i+1].y = x, y + 360
        else:
            self.rects[i-1].x, self.rects[i-1].y = x, y
            self.rects[i].x, self.rects[i].y = x, y + 360

    def draw(self, surface):
        for rect in self.rects:
            scaled_img = pygame.transform.scale(self.img, (rect.width, rect.height))
            surface.blit(scaled_img, (rect.x, rect.y))

    def update(self):
        for i, rect in enumerate(self.rects):
            rect.x -= 2
            if rect.x < -80:
                self.randomize_pipe(i)

# ---------------- Пташка ----------------
class Bird(Sprite):
    def __init__(self, x, y):
        super().__init__(x, y, 'SUN_12/Glib/b1.png')
        self.rect = pygame.Rect(x, y, 30, 30)
        self.images = [pygame.image.load('SUN_12/Glib/b1.png'), pygame.image.load('SUN_12/Glib/b2.png')]
        self.image_index = 0
        self.animation_counter = 0
        self.dy = 0
        self.gravity = 0.5
        self.jump_power = -7

    def animate(self):
        self.animation_counter += 1
        if self.animation_counter >= 10:
            self.image_index = (self.image_index + 1) % len(self.images)
            self.img = self.images[self.image_index]
            self.animation_counter = 0

    def update(self):
        self.dy += self.gravity
        self.rect.y += int(self.dy)
        
        if self.rect.top < 0:
            self.rect.top = 0
            self.dy = 0
        if self.rect.bottom > 500:
            self.rect.bottom = 500
            self.dy = 0

    def jump(self):
        self.dy = self.jump_power
    def collide(self, wall):
        for rect in wall.rects:
            if self.rect.colliderect(rect):
                return True
        return False

# ---------------- Ініціалізація ----------------
screen = pygame.display.set_mode((500, 500))
fon = pygame.image.load('SUN_12/Glib/fon.png')
clock = pygame.time.Clock()

running = True
game_started = False
game_over = False
win = False

font_big = pygame.font.Font(None, 48)
font_small = pygame.font.Font(None, 32)

def reset_game():
    global bird, wall, health_label, time_label, timer_counter, game_over, win
    bird = Bird(100, 250)
    wall = Wall()
    health_label = Label(30, 30, 'SUN_12/Glib/hp.png', 3, 35, 0)
    time_label = Label(380, 30, 'SUN_12/Glib/time.png', 30, 35, 0)
    timer_counter = 0
    game_over = False
    win = False

reset_game()

# ---------------- Основний цикл ----------------
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not game_started:
                    game_started = True
                    bird.jump()
                elif not game_over:
                    bird.jump()
            if event.key == pygame.K_r and game_over:
                reset_game()

    screen.blit(fon, (0, 0))
    
    if not game_started:
        bird.draw(screen)
        text_start = font_small.render("Натисніть SPACE для початку", True, (0, 0, 0))
        screen.blit(text_start, (95, 200))
        
    elif not game_over:
        wall.update()
        wall.draw(screen)

        bird.update()
        bird.animate()
        bird.draw(screen)
        
        if bird.collide(wall):
            health_label.count -= 1
            bird.rect.x = 100
            bird.rect.y = 250
            bird.dy = 0
            wall = Wall()

        timer_counter += 1
        if timer_counter >= 40:
            time_label.count -= 1
            timer_counter = 0

        if health_label.count <= 0:
            game_over = True
            win = False
        elif time_label.count <= 0:
            game_over = True
            win = True
    else:
        wall.draw(screen)
        bird.draw(screen)

        if win:
            text_go = font_big.render("ПЕРЕМОГА!", True, (0, 150, 0))
            screen.blit(text_go, (155, 180))
        else:
            text_go = font_big.render("ГРУ ЗАКІНЧЕНО!", True, (200, 0, 0))
            screen.blit(text_go, (120, 180))

        text_res = font_small.render("Натисніть 'R' для перезапуску", True, (0, 0, 0))
        screen.blit(text_res, (100, 240))

    health_label.draw(screen)
    time_label.draw(screen)

    pygame.display.flip()
    clock.tick(50)

pygame.quit()