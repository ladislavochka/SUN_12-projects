import pygame

pygame.init()
W, H = 480, 840
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Хомяк-кликер")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 28)
big = pygame.font.Font(None, 64)


BG        = (28, 24, 48)
YELLOW    = (255, 197, 61)
ORANGE    = (240, 138, 60)
DARK      = (61, 53, 96)
DARK_TEXT = (42, 26, 0)
MUTED     = (167, 156, 201)
LIGHT     = (245, 236, 255)

try:
    image_hamster = pygame.image.load("SUN_12/Dima/Hamster.png").convert_alpha()
except Exception:
    image_hamster = None


def blit_center(surface, cx, cy):
    screen.blit(surface, (cx - surface.get_width() // 2,
                          cy - surface.get_height() // 2))


def inside(rect, x, y):
    return (rect.x <= x < rect.x + rect.width and
            rect.y <= y < rect.y + rect.height)


class Upgrade:
    def __init__(self, name, base, grow, y):
        self.name = name
        self.base = base
        self.grow = grow
        self.level = 0
        self.rect = pygame.Rect(20, y, W - 40, 68)

    def cost(self):
        return int(self.base * self.grow ** self.level)

    def buy(self, coins):
        if coins >= self.cost():
            coins -= self.cost()
            self.level += 1
        return coins

    def draw(self, coins):
        ok = coins >= self.cost()
        pygame.draw.rect(screen, YELLOW if ok else DARK, self.rect)
        col = DARK_TEXT if ok else MUTED
        screen.blit(font.render(f"{self.name} (ур. {self.level})", True, col),
                    (self.rect.x + 14, self.rect.y + 10))
        screen.blit(font.render(f"Цена: {self.cost()}", True, col),
                    (self.rect.x + 14, self.rect.y + 38))


class Skin:
    def __init__(self, name, price, color, y, owned=False):
        self.name = name
        self.price = price
        self.color = color
        self.owned = owned
        self.rect = pygame.Rect(20, y, W - 40, 58)

    def draw(self, coins, is_current):
        if is_current:
            label, bg, col = "Надето", ORANGE, DARK_TEXT
        elif self.owned:
            label, bg, col = "Надеть", YELLOW, DARK_TEXT
        elif coins >= self.price:
            label, bg, col = f"Купить: {self.price}", YELLOW, DARK_TEXT
        else:
            label, bg, col = f"Цена: {self.price}", DARK, MUTED
        pygame.draw.rect(screen, bg, self.rect)
        pygame.draw.circle(screen, self.color, (self.rect.x + 30, self.rect.y + 29), 14)
        screen.blit(font.render(self.name, True, col),
                    (self.rect.x + 54, self.rect.y + 15))
        text = font.render(label, True, col)
        screen.blit(text, (self.rect.right - text.get_width() - 14,
                           self.rect.y + (self.rect.height - text.get_height()) // 2))


class FloatingText:
    def __init__(self, x, y, text):
        self.x = x
        self.y = y
        self.text = text
        self.life = 40

    @property
    def alive(self):
        return self.life > 0

    def update(self):
        self.y -= 1.5
        self.life -= 1

    def draw(self):
        screen.blit(font.render(self.text, True, YELLOW), (int(self.x), int(self.y)))


class Hamster:
    def __init__(self, image):
        self.image = image
        if image is not None:
            w, h = image.get_size()
        else:
            w, h = 240, 240
        self.rect = pygame.Rect(W // 2 - w // 2, 280 - h // 2, w, h)
        self.radius = max(w, h) // 2 + 12
        self.press_until = 0

    def press(self, now):
        self.press_until = now + 80

    def draw(self, aura_color, now):
        dy = 8 if now < self.press_until else 0
        cx = self.rect.x + self.rect.width // 2
        cy = self.rect.y + self.rect.height // 2 + dy
        pygame.draw.circle(screen, aura_color, (cx, cy), self.radius)

        if self.image is not None:
            screen.blit(self.image, (self.rect.x, self.rect.y + dy))
        else:
            body = (240, 170, 90)
            pygame.draw.circle(screen, body, (cx - 75, cy - 70), 32)
            pygame.draw.circle(screen, body, (cx + 75, cy - 70), 32)
            pygame.draw.circle(screen, (255, 190, 190), (cx - 75, cy - 70), 16)
            pygame.draw.circle(screen, (255, 190, 190), (cx + 75, cy - 70), 16)
            pygame.draw.circle(screen, body, (cx, cy + 10), 105)
            pygame.draw.circle(screen, (255, 235, 210), (cx, cy + 45), 55)
            pygame.draw.circle(screen, (30, 20, 20), (cx - 38, cy - 5), 10)
            pygame.draw.circle(screen, (30, 20, 20), (cx + 38, cy - 5), 10)
            pygame.draw.circle(screen, (255, 255, 255), (cx - 35, cy - 8), 3)
            pygame.draw.circle(screen, (255, 255, 255), (cx + 41, cy - 8), 3)
            pygame.draw.circle(screen, (230, 120, 130), (cx, cy + 28), 9)


class Game:
    def __init__(self):
        self.coins = 5000
        self.energy = 500
        self.hamster = Hamster(image_hamster)
        self.floats = []
        self.last_second = pygame.time.get_ticks()

        self.upgrades = [
            Upgrade("Сила тапа",      50,  1.7,  575),
            Upgrade("Запас энергии",  80,  1.8,  655),
            Upgrade("Ферма (+1/сек)", 120, 1.65, 735),
        ]
        self.skins = [
            Skin("Обычный", 0,    (61, 53, 96),    575, owned=True),
            Skin("Крутой",  500,  (90, 150, 230),  641),
            Skin("Золотой", 2000, (255, 200, 40),  707),
            Skin("Космос",  5000, (150, 100, 230), 773),
        ]
        self.current_skin = 0

        self.tab = 0
        self.tab_rects = [pygame.Rect(20, 520, 215, 40), pygame.Rect(245, 520, 215, 40)]
        self.tab_names = ["Улучшения", "Скины"]

    @property
    def tap_power(self):
        return 1 + self.upgrades[0].level

    @property
    def max_energy(self):
        return 500 + 100 * self.upgrades[1].level

    @property
    def per_sec(self):
        return self.upgrades[2].level

    def click(self, x, y, now):
        if inside(self.hamster.rect, x, y) and self.energy >= self.tap_power:
            self.energy -= self.tap_power
            self.coins += self.tap_power
            self.hamster.press(now)
            self.floats.append(FloatingText(x, y, f"+{self.tap_power}"))

        for i, r in enumerate(self.tab_rects):
            if inside(r, x, y):
                self.tab = i

        if self.tab == 0:
            for u in self.upgrades:
                if inside(u.rect, x, y):
                    self.coins = u.buy(self.coins)
        else:
            for i, s in enumerate(self.skins):
                if inside(s.rect, x, y):
                    if s.owned:
                        self.current_skin = i
                    elif self.coins >= s.price:
                        self.coins -= s.price
                        s.owned = True
                        self.current_skin = i

    def update(self, now):
        if now - self.last_second >= 1000:
            self.last_second = now
            self.coins += self.per_sec
            self.energy = min(self.max_energy, self.energy + 3)

        for f in self.floats:
            f.update()
        self.floats = [f for f in self.floats if f.alive]

    def draw(self, now):
        screen.fill(BG)

        blit_center(big.render(str(self.coins), True, YELLOW), W // 2, 60)
        self.hamster.draw(self.skins[self.current_skin].color, now)

        bar = pygame.Rect(40, 430, W - 80, 20)
        pygame.draw.rect(screen, DARK, bar)
        fill = pygame.Rect(bar.x, bar.y, int(bar.width * self.energy / self.max_energy), bar.height)
        pygame.draw.rect(screen, ORANGE, fill)
        e = font.render(f"Энергия: {self.energy}/{self.max_energy}", True, LIGHT)
        blit_center(e, W // 2, 475)

        for i, r in enumerate(self.tab_rects):
            active = (i == self.tab)
            pygame.draw.rect(screen, YELLOW if active else DARK, r)
            tt = font.render(self.tab_names[i], True, DARK_TEXT if active else MUTED)
            blit_center(tt, r.x + r.width // 2, r.y + r.height // 2)

        if self.tab == 0:
            for u in self.upgrades:
                u.draw(self.coins)
        else:
            for i, s in enumerate(self.skins):
                s.draw(self.coins, i == self.current_skin)

        for f in self.floats:
            f.draw()

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            now = pygame.time.get_ticks()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    x = event.pos[0]
                    y = event.pos[1]
                    self.click(x, y, now)
            self.update(now)
            self.draw(now)
            clock.tick(60)
        pygame.quit()


Game().run()