import pygame
import math
import random

# Initialize Pygame
pygame.init()

# Constants
CELL_SIZE = 24
COLS = 28
ROWS = 31
SCREEN_WIDTH = COLS * CELL_SIZE
SCREEN_HEIGHT = ROWS * CELL_SIZE + 40  # Extra space for score display
FPS = 60

# Colors
BLACK = (0, 0, 0)
BLUE = (25, 25, 166)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
PINK = (255, 184, 255)
CYAN = (0, 255, 255)
ORANGE = (255, 184, 82)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_BLUE = (0, 0, 100)
GOLD = (255, 215, 0)
PURPLE = (147, 112, 219)

# Classic Pac-Man Grid Layout: 1=Wall, 0=Pellet, 2=Power Pellet, 3=Empty, 4=Ghost House Door
GRID = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,2,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,2,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
    [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,0,1,1,1,1,1,3,1,1,3,1,1,1,1,1,0,1,1,1,1,1,1],
    [3,3,3,3,3,1,0,1,1,1,1,1,3,1,1,3,1,1,1,1,1,0,1,3,3,3,3,3],
    [3,3,3,3,3,1,0,1,1,3,3,3,3,3,3,3,3,3,3,1,1,0,1,3,3,3,3,3],
    [3,3,3,3,3,1,0,1,1,3,1,1,1,4,4,1,1,1,3,1,1,0,1,3,3,3,3,3],
    [1,1,1,1,1,1,0,1,1,3,1,3,3,3,3,3,3,1,3,1,1,0,1,1,1,1,1,1],
    [3,3,3,3,3,3,0,3,3,3,1,3,3,3,3,3,3,1,3,3,3,0,3,3,3,3,3,3],
    [1,1,1,1,1,1,0,1,1,3,1,3,3,3,3,3,3,1,3,1,1,0,1,1,1,1,1,1],
    [3,3,3,3,3,1,0,1,1,3,1,1,1,1,1,1,1,1,3,1,1,0,1,3,3,3,3,3],
    [3,3,3,3,3,1,0,1,1,3,3,3,3,3,3,3,3,3,3,1,1,0,1,3,3,3,3,3],
    [3,3,3,3,3,1,0,1,1,3,1,1,1,1,1,1,1,1,3,1,1,0,1,3,3,3,3,3],
    [1,1,1,1,1,1,0,1,1,3,1,1,1,1,1,1,1,1,3,1,1,0,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
    [1,2,0,0,1,1,0,0,0,0,0,0,0,3,3,0,0,0,0,0,0,0,1,1,0,0,2,1],
    [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
    [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
    [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]


class Pacman:
    def __init__(self, x, y):
        self.start_x = x
        self.start_y = y
        self.reset()

    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.dir_x = 0
        self.dir_y = 0
        self.next_dir_x = 0
        self.next_dir_y = 0
        self.speed = 3
        self.mouth_angle = 0
        self.mouth_speed = 6
        self.opening = True
        self.power_timer = 0

    def update(self, maze, background_surface):
        if self.power_timer > 0:
            self.power_timer -= 1

        if self.x % CELL_SIZE == 0 and self.y % CELL_SIZE == 0:
            grid_x = int(self.x // CELL_SIZE)
            grid_y = int(self.y // CELL_SIZE)

            if grid_x <= 0 and self.dir_x == -1:
                self.x = (COLS - 1) * CELL_SIZE
            elif grid_x >= COLS - 1 and self.dir_x == 1:
                self.x = 0

            next_gx = grid_x + self.next_dir_x
            next_gy = grid_y + self.next_dir_y
            if 0 <= next_gx < COLS and 0 <= next_gy < ROWS:
                if self.power_timer > 0:
                    if maze[next_gy][next_gx] != 4:
                        self.dir_x = self.next_dir_x
                        self.dir_y = self.next_dir_y
                else:
                    if maze[next_gy][next_gx] != 1 and maze[next_gy][next_gx] != 4:
                        self.dir_x = self.next_dir_x
                        self.dir_y = self.next_dir_y

            curr_next_gx = grid_x + self.dir_x
            curr_next_gy = grid_y + self.dir_y
            if 0 <= curr_next_gx < COLS and 0 <= curr_next_gy < ROWS:
                if maze[curr_next_gy][curr_next_gx] == 1:
                    if self.power_timer > 0:
                        maze[curr_next_gy][curr_next_gx] = 3
                        px = curr_next_gx * CELL_SIZE
                        py = curr_next_gy * CELL_SIZE
                        pygame.draw.rect(background_surface, BLACK, (px, py, CELL_SIZE, CELL_SIZE))
                    else:
                        self.dir_x = 0
                        self.dir_y = 0
                elif maze[curr_next_gy][curr_next_gx] == 4:
                    self.dir_x = 0
                    self.dir_y = 0

        self.x += self.dir_x * self.speed
        self.y += self.dir_y * self.speed

        if self.dir_x != 0 or self.dir_y != 0:
            if self.opening:
                self.mouth_angle += self.mouth_speed
                if self.mouth_angle >= 45:
                    self.opening = False
            else:
                self.mouth_angle -= self.mouth_speed
                if self.mouth_angle <= 0:
                    self.opening = True

    def draw(self, screen, skin_color):
        center_x = int(self.x + CELL_SIZE // 2)
        center_y = int(self.y + CELL_SIZE // 2)
        radius = (CELL_SIZE // 2 + 4) if self.power_timer > 0 else (CELL_SIZE // 2)

        angle = 0
        if self.dir_x == 1:
            angle = 0
        elif self.dir_x == -1:
            angle = 180
        elif self.dir_y == -1:
            angle = 90
        elif self.dir_y == 1:
            angle = 270

        start_angle = math.radians(angle + self.mouth_angle)
        end_angle = math.radians(angle + 360 - self.mouth_angle)

        points = [(center_x, center_y)]
        num_segments = 20
        for i in range(num_segments + 1):
            theta = start_angle + (end_angle - start_angle) * i / num_segments
            px = center_x + radius * math.cos(theta)
            py = center_y - radius * math.sin(theta)
            points.append((px, py))

        if len(points) > 2:
            pygame.draw.polygon(screen, skin_color, points)


class Ghost:
    def __init__(self, x, y, color):
        self.start_x = x
        self.start_y = y
        self.base_color = color
        self.reset()

    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.dir_x = 0
        self.dir_y = -1
        self.speed = 3
        self.frightened = False
        self.frightened_timer = 0

    def update(self, maze, pacman_x, pacman_y):
        if self.frightened:
            self.frightened_timer -= 1
            if self.frightened_timer <= 0:
                self.frightened = False

        if self.x % CELL_SIZE == 0 and self.y % CELL_SIZE == 0:
            grid_x = int(self.x // CELL_SIZE)
            grid_y = int(self.y // CELL_SIZE)

            valid_dirs = []
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if dx == -self.dir_x and dy == -self.dir_y:
                    continue
                nx, ny = grid_x + dx, grid_y + dy
                if 0 <= nx < COLS and 0 <= ny < ROWS:
                    if maze[ny][nx] != 1:
                        valid_dirs.append((dx, dy))

            if not valid_dirs:
                valid_dirs.append((-self.dir_x, -self.dir_y))

            if self.frightened:
                self.dir_x, self.dir_y = random.choice(valid_dirs)
            else:
                best_dir = valid_dirs[0]
                min_dist = float('inf')
                for dx, dy in valid_dirs:
                    target_dist = (grid_x + dx - pacman_x // CELL_SIZE)**2 + (grid_y + dy - pacman_y // CELL_SIZE)**2
                    if target_dist < min_dist:
                        min_dist = target_dist
                        best_dir = (dx, dy)
                self.dir_x, self.dir_y = best_dir

        self.x += self.dir_x * self.speed
        self.y += self.dir_y * self.speed

    def make_frightened(self, duration=300):
        self.frightened = True
        self.frightened_timer = duration

    def draw(self, screen, skin_color):
        center_x = int(self.x + CELL_SIZE // 2)
        center_y = int(self.y + CELL_SIZE // 2)
        radius = CELL_SIZE // 2

        color = DARK_BLUE if self.frightened else skin_color

        pygame.draw.circle(screen, color, (center_x, center_y - 2), radius)
        pygame.draw.rect(screen, color, (self.x, center_y - 2, CELL_SIZE, radius))

        if not self.frightened:
            eye_radius = 3
            pygame.draw.circle(screen, WHITE, (center_x - 5, center_y - 4), eye_radius)
            pygame.draw.circle(screen, WHITE, (center_x + 5, center_y - 4), eye_radius)
            pygame.draw.circle(screen, BLUE, (center_x - 5 + self.dir_x, center_y - 4 + self.dir_y), 1)
            pygame.draw.circle(screen, BLUE, (center_x + 5 + self.dir_x, center_y - 4 + self.dir_y), 1)


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Pygame Pac-Man (50 Coins per Power Pellet)")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 28)
        self.background = pygame.Surface((SCREEN_WIDTH, ROWS * CELL_SIZE))
        
        self.coins = 0
        
        self.pacman_skins = [
            {"name": "Classic Yellow", "color": YELLOW, "cost": 0, "unlocked": True},
            {"name": "Neon Pink", "color": PINK, "cost": 100, "unlocked": False},
            {"name": "Ice Cyan", "color": CYAN, "cost": 250, "unlocked": False}
        ]
        self.current_pacman_skin = 0

        self.ghost_skins = [
            {"name": "Classic Arcade", "color": RED, "cost": 0, "unlocked": True},
            {"name": "Royal Purple", "color": PURPLE, "cost": 150, "unlocked": False},
            {"name": "Neon Gold", "color": GOLD, "cost": 300, "unlocked": False}
        ]
        self.current_ghost_skin = 0

        self.in_shop = False
        self.reset_game()

    def reset_game(self):
        self.maze = [row[:] for row in GRID]
        self.score = 0
        self.lives = 3
        self.game_over = False
        self.won = False
        self.pacman = Pacman(13 * CELL_SIZE, 23 * CELL_SIZE)
        self.ghosts = [
            Ghost(13 * CELL_SIZE, 11 * CELL_SIZE, RED),
            Ghost(14 * CELL_SIZE, 11 * CELL_SIZE, PINK),
            Ghost(13 * CELL_SIZE, 14 * CELL_SIZE, CYAN),
            Ghost(14 * CELL_SIZE, 14 * CELL_SIZE, ORANGE)
        ]
        self.render_background()

    def render_background(self):
        self.background.fill(BLACK)
        for y, row in enumerate(self.maze):
            for x, cell in enumerate(row):
                px = x * CELL_SIZE
                py = y * CELL_SIZE
                if cell == 1:
                    pygame.draw.rect(self.background, BLUE, (px, py, CELL_SIZE, CELL_SIZE), 2)
                elif cell == 4:
                    pygame.draw.line(self.background, WHITE, (px, py + CELL_SIZE // 2), (px + CELL_SIZE, py + CELL_SIZE // 2), 2)

    def reset_positions(self):
        self.pacman.reset()
        for ghost in self.ghosts:
            ghost.reset()

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if self.in_shop:
                    if event.key == pygame.K_1:
                        skin = self.pacman_skins[1]
                        if skin["unlocked"]:
                            self.current_pacman_skin = 1
                        elif self.coins >= skin["cost"]:
                            self.coins -= skin["cost"]
                            skin["unlocked"] = True
                            self.current_pacman_skin = 1
                    elif event.key == pygame.K_2:
                        skin = self.pacman_skins[2]
                        if skin["unlocked"]:
                            self.current_pacman_skin = 2
                        elif self.coins >= skin["cost"]:
                            self.coins -= skin["cost"]
                            skin["unlocked"] = True
                            self.current_pacman_skin = 2
                    elif event.key == pygame.K_3:
                        skin = self.ghost_skins[1]
                        if skin["unlocked"]:
                            self.current_ghost_skin = 1
                        elif self.coins >= skin["cost"]:
                            self.coins -= skin["cost"]
                            skin["unlocked"] = True
                            self.current_ghost_skin = 1
                    elif event.key == pygame.K_4:
                        skin = self.ghost_skins[2]
                        if skin["unlocked"]:
                            self.current_ghost_skin = 2
                        elif self.coins >= skin["cost"]:
                            self.coins -= skin["cost"]
                            skin["unlocked"] = True
                            self.current_ghost_skin = 2
                    elif event.key == pygame.K_s or event.key == pygame.K_ESCAPE:
                        self.in_shop = False
                else:
                    if event.key == pygame.K_UP:
                        self.pacman.next_dir_x, self.pacman.next_dir_y = 0, -1
                    elif event.key == pygame.K_DOWN:
                        self.pacman.next_dir_x, self.pacman.next_dir_y = 0, 1
                    elif event.key == pygame.K_LEFT:
                        self.pacman.next_dir_x, self.pacman.next_dir_y = -1, 0
                    elif event.key == pygame.K_RIGHT:
                        self.pacman.next_dir_x, self.pacman.next_dir_y = 1, 0
                    elif event.key == pygame.K_r and self.game_over:
                        self.reset_game()
                    elif event.key == pygame.K_s and self.game_over:
                        self.in_shop = True
        return True

    def update(self):
        if self.game_over or self.in_shop:
            return

        self.pacman.update(self.maze, self.background)

        gx = int((self.pacman.x + CELL_SIZE // 2) // CELL_SIZE)
        gy = int((self.pacman.y + CELL_SIZE // 2) // CELL_SIZE)

        if 0 <= gx < COLS and 0 <= gy < ROWS:
            if self.maze[gy][gx] == 0:
                self.maze[gy][gx] = 3
                self.score += 10
                self.coins += 1
            elif self.maze[gy][gx] == 2:
                self.maze[gy][gx] = 3
                self.score += 50
                self.coins += 50  # <--- Now gives 50 coins for eating the big dot!
                self.pacman.power_timer = 350
                for ghost in self.ghosts:
                    ghost.make_frightened(350)

        pellets_left = any(cell in (0, 2) for row in self.maze for cell in row)
        if not pellets_left:
            self.game_over = True
            self.won = True
            return

        for ghost in self.ghosts:
            ghost.update(self.maze, self.pacman.x, self.pacman.y)
            dist = math.hypot(self.pacman.x - ghost.x, self.pacman.y - ghost.y)
            if dist < CELL_SIZE // 2:
                if ghost.frightened:
                    self.score += 200
                    self.coins += 20
                    ghost.reset()
                else:
                    self.lives -= 1
                    if self.lives <= 0:
                        self.game_over = True
                        self.won = False
                    else:
                        self.reset_positions()

    def draw(self):
        self.screen.fill(BLACK)

        if self.in_shop:
            title = self.font.render("=== IN-GAME SKIN SHOP ===", True, GOLD)
            coins_text = self.font.render(f"Coins Available: {self.coins}", True, YELLOW)
            self.screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 80))
            self.screen.blit(coins_text, (SCREEN_WIDTH // 2 - coins_text.get_width() // 2, 120))

            p_skin1 = self.pacman_skins[1]
            p1_status = "[EQUIPPED]" if self.current_pacman_skin == 1 else ("UNLOCKED" if p_skin1["unlocked"] else f"COST: {p_skin1['cost']} Coins")
            t1 = self.font.render(f"[1] Pac-Man Neon Pink: {p1_status}", True, WHITE)
            self.screen.blit(t1, (50, 200))

            p_skin2 = self.pacman_skins[2]
            p2_status = "[EQUIPPED]" if self.current_pacman_skin == 2 else ("UNLOCKED" if p_skin2["unlocked"] else f"COST: {p_skin2['cost']} Coins")
            t2 = self.font.render(f"[2] Pac-Man Ice Cyan: {p2_status}", True, WHITE)
            self.screen.blit(t2, (50, 250))

            g_skin1 = self.ghost_skins[1]
            g1_status = "[EQUIPPED]" if self.current_ghost_skin == 1 else ("UNLOCKED" if g_skin1["unlocked"] else f"COST: {g_skin1['cost']} Coins")
            t3 = self.font.render(f"[3] Ghost Royal Purple: {g1_status}", True, WHITE)
            self.screen.blit(t3, (50, 330))

            g_skin2 = self.ghost_skins[2]
            g2_status = "[EQUIPPED]" if self.current_ghost_skin == 2 else ("UNLOCKED" if g_skin2["unlocked"] else f"COST: {g_skin2['cost']} Coins")
            t4 = self.font.render(f"[4] Ghost Neon Gold: {g2_status}", True, WHITE)
            self.screen.blit(t4, (50, 380))

            back_text = self.font.render("Press 'S' or 'ESC' to return", True, RED)
            self.screen.blit(back_text, (SCREEN_WIDTH // 2 - back_text.get_width() // 2, 500))

        else:
            self.screen.blit(self.background, (0, 0))

            for y, row in enumerate(self.maze):
                for x, cell in enumerate(row):
                    if cell == 0 or cell == 2:
                        px = x * CELL_SIZE
                        py = y * CELL_SIZE
                        if cell == 0:
                            pygame.draw.circle(self.screen, WHITE, (px + CELL_SIZE // 2, py + CELL_SIZE // 2), 3)
                        elif cell == 2:
                            pygame.draw.circle(self.screen, WHITE, (px + CELL_SIZE // 2, py + CELL_SIZE // 2), 7)

            p_color = self.pacman_skins[self.current_pacman_skin]["color"]
            self.pacman.draw(self.screen, p_color)

            g_color = self.ghost_skins[self.current_ghost_skin]["color"]
            for ghost in self.ghosts:
                ghost.draw(self.screen, g_color)

            score_surface = self.font.render(f"SCORE: {self.score}", True, WHITE)
            coins_surface = self.font.render(f"COINS: {self.coins}", True, GOLD)
            lives_surface = self.font.render(f"LIVES: {self.lives}", True, WHITE)
            
            self.screen.blit(score_surface, (10, SCREEN_HEIGHT - 32))
            self.screen.blit(coins_surface, (200, SCREEN_HEIGHT - 32))
            self.screen.blit(lives_surface, (SCREEN_WIDTH - 110, SCREEN_HEIGHT - 32))

            if self.game_over:
                if self.won:
                    over_text = self.font.render("YOU WIN! - Press 'R' to Restart | 'S' for Shop", True, GREEN)
                else:
                    over_text = self.font.render("GAME OVER - Press 'R' to Restart | 'S' for Shop", True, RED)
                self.screen.blit(over_text, (SCREEN_WIDTH // 2 - over_text.get_width() // 2, SCREEN_HEIGHT // 2))

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()