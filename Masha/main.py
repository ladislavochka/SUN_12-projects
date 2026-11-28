import pygame
import random

pygame.init()
WIDTH, HEIGHT = 400, 360
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Undertale: Arcade Pub")
clock = pygame.time.Clock()
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 100)

font_main = pygame.font.SysFont("Courier New", 13, True)
font_small = pygame.font.SysFont("Courier New", 11)

def load_img(filename, fallback_color=(100, 100, 100)):
    try:
        return pygame.image.load(filename)
    except:
        surf = pygame.Surface(16, 16)
        surf.fill(fallback_color)
        return surf

def safe_blit(surf, pos):
    if not surf:
        return
    try:
        if surf.get_width() > 0 and surf.get_height() > 0:
            screen.blit(surf, pos)
    except:
        pass

spr_building = load_img("bg_grillbyout.png")
bg_inside = load_img("bg_grillbyplaceholder.png")
bg_arcade = load_img("фон3.jpg")
bg_game = load_img("фон3.jpg")

spr_frisk_normal = load_img("spr_maincharad_0.png")
spr_frisk_shock = load_img("spr_maincharad_pranked_0.png")
spr_papyrus_normal = load_img("spr_papyrus_d_0.png")
spr_papyrus_mad = load_img("spr_papyrus_mad1_0.png")
spr_sans_normal = load_img("spr_sans_d_0.png")
spr_sans_shrug = load_img("spr_sans_shrug1_0.png")
spr_sans_sleep = load_img("spr_sans_sleep_0.png")
spr_sans_dark = load_img("spr_sans_d_dark_0.png")
spr_food = load_img("spr_sansburger_0.png", YELLOW)

flappy_bg = load_img("fon.png")
flappy_start = load_img("fon_start.png")
flappy_btn = load_img("btn_play.png")
flappy_b1 = load_img("b1.png")
flappy_b2 = load_img("b2.png")
flappy_wall = load_img("wall.png")
flappy_time = load_img("time.png")
flappy_win = load_img("b_win.png")
flappy_lose = load_img("b_lose.png")
m_door = load_img("door.png", YELLOW)
m_door_open = load_img("door_open.png", GREEN)
m_key = load_img("key.png", YELLOW)
m_enemy = load_img("enemy.png", GREEN)
m_hp = load_img("хпшка.png", RED)
m_hp_broken = load_img("hp_broken.png", (100, 100, 100))
m_hero_s = load_img("hero_start.png", WHITE)
m_hero_r = load_img("hero_r.png", WHITE)
m_hero_l = load_img("hero_l.png", WHITE)
m_hero_ud = load_img("hero_up_down.png", WHITE)
m_win = load_img("hero_win.png")
m_lose = load_img("hero_lose.png")
m_fon = load_img("фон53.png")
m_btn = load_img("Кнопочкастарта.png")
m_end = load_img("конец.png")

c_fon = load_img("676767.png", (70, 160, 70))
c_btn = load_img("кнопканачало.png")
c_nirka = load_img("nirka.png", (110, 70, 40))
c_molot = load_img("molot.png")
c_molot_down = load_img("molot_down.png")
c_timer_icon = load_img("тимер66.png")
c_win = load_img("виазечемпион.png")
c_lose = load_img("проигрыш.png")
bobr_frames = [load_img(f"bobr{i}.png") for i in range(1, 9)]

flap_anim_timer = 0
flappy_elapsed = 0.0
play_btn_rect = pygame.Rect(140, 220, 120, 50)
maze_btn_rect = pygame.Rect(140, 120, 120, 120)
clicker_btn_rect = pygame.Rect(140, 120, 120, 120)

intro_dialogues = [
    ("Санс", "хех. ну вот мы и на месте, малец.", "sans_normal"),
    ("Санс", "гриллби открыл зал с автоматами прямо за дверью.", "sans_sleep"),
    ("Санс", "разбегаемся по разным углам? посмотрим, кто кого.", "sans_shrug"),
    ("Фриск", "* (Вы чувствуете решимость побить этого лентяя.)", "frisk_normal")
]

ending_dialogues = [
    ("Папирус", "ЧЕЛОВЕК ФРИСК! И ТЫ, САНС, ЛЕНИВЫЙ КОСТЬМИ!", "papyrus_mad"),
    ("Папирус", "ВЫ ЧТО, ОПЯТЬ ПРОЖИГАЕТЕ ВРЕМЯ В ПАБЕ?!", "papyrus_mad"),
    ("Санс", "расслабься, бро. мы просто тренируем реакцию.", "sans_shrug"),
    ("Папирус", "НИКАКИХ ОПРАВДАНИЙ! ПОРА КАЛИБРОВАТЬ ГОЛОВОЛОМКИ!", "papyrus_normal")
]

result_dialogues = []
scene = "DIALOGUE"
current_dialog_list = intro_dialogues
dialog_index = 0
player_score = 0
sans_score = 0
max_possible_score = 20
clicker_timer = 20.0
holes_pos = [(65, 165), (175, 165), (285, 165), (65, 275), (175, 275), (285, 275)]
active_hole = 0
bobr_anim = 0.0
hammer_hit_timer = 0.0
mouse_pos = (200, 180)

soul_y = 180
soul_vel = 0
pipes = []
pipe_timer = 0
snake_body = []
snake_dir = (10, 0)
next_dir = (10, 0)
food_pos = (200, 180)
snake_timer = 0
catcher_x = 180
falling_items = []
catch_timer = 12.0
spawn_timer = 0

MAZE_MAP = [
    "WWWWWWWWWWWWWWWWWWWW",
    "W   W     W        W",
    "W W W WWW W WWWWWW W",
    "W W   W   W      W W",
    "W WWWWW WWWWWWWW W W",
    "W     W   W      W W",
    "WWWWW WWW W WWWWWW W",
    "W   W     W   K  W W",
    "W W WWWWWWWWWWWW W W",
    "W W   W        W   W",
    "W WWW W WWWWWW WWW W",
    "W     W   W        W",
    "WWWWWWWWW W WWWWWWWW",
    "W         W        W",
    "W WWWWWWWWWWWWWWWW W",
    "W   W          W   W",
    "W P   WWWWWWWW   D W",
    "WWWWWWWWWWWWWWWWWWWW"
]
maze_walls = []
maze_enemies = []
maze_player = pygame.Rect(44, 324, 12, 12)
maze_key_rect = pygame.Rect(0, 0, 14, 14)
maze_door_rect = pygame.Rect(0, 0, 16, 18)
maze_has_key = False
maze_hp = 5
maze_invuln = 0.0
maze_timer = 0.0
maze_hero_img = m_hero_s

def reset_clicker():
    global clicker_timer, active_hole, bobr_anim, hammer_hit_timer, player_score, max_possible_score
    clicker_timer = 20.0; active_hole = random.randint(0, 5); bobr_anim = 0.0; hammer_hit_timer = 0.0
    player_score = 0; max_possible_score = 20

def hit_bobr(hole_idx):
    global player_score, active_hole, bobr_anim, hammer_hit_timer
    hammer_hit_timer = 0.25
    if hole_idx == active_hole and player_score < max_possible_score:
        player_score += 1
        old = active_hole
        while active_hole == old:
            active_hole = random.randint(0, 5)
        bobr_anim = 0.0

def reset_flappy():
    global soul_y, soul_vel, pipes, pipe_timer, player_score, max_possible_score, flappy_elapsed
    soul_y = 180; soul_vel = 0; pipes = []; pipe_timer = 0; player_score = 0; max_possible_score = 15; flappy_elapsed = 0.0

def reset_snake():
    global snake_body, snake_dir, next_dir, food_pos, snake_timer, player_score, max_possible_score
    snake_body = [(200, 180), (190, 180), (180, 180)]; snake_dir = (10, 0); next_dir = (10, 0)
    food_pos = (random.randrange(20, WIDTH - 20, 10), random.randrange(40, HEIGHT - 20, 10))
    snake_timer = 0; player_score = 0; max_possible_score = 20

def reset_catcher():
    global catcher_x, falling_items, catch_timer, spawn_timer, player_score, max_possible_score
    catcher_x = 180; falling_items = []; catch_timer = 12.0; spawn_timer = 0; player_score = 0; max_possible_score = 25

def reset_maze():
    global maze_walls, maze_enemies, maze_player, maze_key_rect, maze_door_rect
    global maze_has_key, maze_hp, maze_invuln, maze_timer, player_score, max_possible_score, maze_hero_img
    maze_walls = []; maze_has_key = False; maze_hp = 5; maze_invuln = 0.0; maze_timer = 0.0
    player_score = 0; max_possible_score = 30; maze_hero_img = m_hero_s
    for r_idx, row in enumerate(MAZE_MAP):
        for c_idx, ch in enumerate(row):
            x, y = c_idx * 20, r_idx * 20
            if ch == "W": maze_walls.append(pygame.Rect(x, y, 20, 20))
            elif ch == "P": maze_player = pygame.Rect(x + 4, y + 4, 12, 12)
            elif ch == "K": maze_key_rect = pygame.Rect(x + 3, y + 3, 14, 14)
            elif ch == "D": maze_door_rect = pygame.Rect(x + 2, y + 1, 16, 18)
    maze_enemies = [
        {"rect": pygame.Rect(142, 62, 14, 14), "dx": 4},
        {"rect": pygame.Rect(222, 182, 14, 14), "dx": -4},
        {"rect": pygame.Rect(62, 262, 14, 14), "dx": 4}
    ]
def finish_minigame(extra_info=""):
    global sans_score, result_dialogues, current_dialog_list, dialog_index, scene
    sans_score = max_possible_score - random.randint(0, 2)
    score_line = f"Твой счет: {player_score}{extra_info}. Счет Санса: {sans_score}!"
    if player_score > sans_score:
        result_dialogues = [
            ("Система", score_line, "sans_normal"),
            ("Санс", "ого. а ты реально вспотел, малец.", "sans_normal"),
            ("Санс", "такая реакция... будто ты не раз уклонялся.", "sans_dark"),
            ("Санс", "хех. шучу. отличная игра.", "sans_shrug")
        ]
    elif player_score == sans_score:
        result_dialogues = [
            ("Система", score_line, "sans_shrug"),
            ("Санс", "ничья? неплохо для новичка.", "sans_shrug")
        ]
    else:
        result_dialogues = [
            ("Система", score_line, "sans_shrug"),
            ("Санс", "хех. видимо, мои кости сегодня быстрее.", "sans_shrug"),
            ("Фриск", "* (КАК ОН ЭТО СДЕЛАЛ?! ОН ЖЕ ДАЖЕ НЕ СМОТРЕЛ!)", "frisk_shock")
        ]
    current_dialog_list = result_dialogues
    dialog_index = 0
    scene = "DIALOGUE"

def draw_dialogue_box(speaker, text):
    box_rect = pygame.Rect(15, HEIGHT - 105, WIDTH - 30, 95)
    pygame.draw.rect(screen, BLACK, box_rect)
    pygame.draw.rect(screen, WHITE, box_rect, 3)
    screen.blit(font_main.render("* " + speaker.upper() + ":", True, YELLOW), (25, HEIGHT - 95))
    words = text.split(" ")
    line1, line2 = "", ""
    for w in words:
        if len(line1) + len(w) + 1 <= 40: line1 = (line1 + " " + w).strip()
        else: line2 = (line2 + " " + w).strip()
    screen.blit(font_main.render(line1, True, WHITE), (25, HEIGHT - 72))
    if line2: screen.blit(font_main.render(line2, True, WHITE), (25, HEIGHT - 52))
    screen.blit(font_small.render("[ENTER / ПРОБЕЛ]", True, (170, 170, 170)), (WIDTH - 135, HEIGHT - 28))

running = True
while running:
    dt = 1.0 / FPS
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.MOUSEMOTION:
            mouse_pos = pygame.mouse.get_pos()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            mouse_pos = (mx, my)
            if scene == "CLICKER_MENU" and clicker_btn_rect.collidepoint(mx, my): reset_clicker(); scene = "MINIGAME_CLICKER"
            elif scene == "FLAPPY_MENU" and play_btn_rect.collidepoint(mx, my): reset_flappy(); scene = "MINIGAME_FLAPPY"
            elif scene == "MAZE_MENU" and maze_btn_rect.collidepoint(mx, my): reset_maze(); scene = "MINIGAME_MAZE"
            elif scene == "MINIGAME_CLICKER":
                hammer_hit_timer = 0.25
                hx, hy = holes_pos[active_hole]
                if abs(mx - (hx + 25)) < 45 and abs(my - (hy - 10)) < 50: hit_bobr(active_hole)
        if event.type == pygame.KEYDOWN:
            if scene == "DIALOGUE" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN):
                dialog_index += 1
                if dialog_index >= len(current_dialog_list):
                    dialog_index = 0
                    if current_dialog_list == intro_dialogues or current_dialog_list == result_dialogues: scene = "MENU_GAMES"
                    elif current_dialog_list == ending_dialogues: scene = "GAME_OVER_SCREEN"
            elif scene == "GAME_OVER_SCREEN" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): running = False
            elif scene == "MENU_GAMES":
                if event.key == pygame.K_1: scene = "CLICKER_MENU"
                elif event.key == pygame.K_2: scene = "FLAPPY_MENU"
                elif event.key == pygame.K_3: reset_snake(); scene = "MINIGAME_SNAKE"
                elif event.key == pygame.K_4: reset_catcher(); scene = "MINIGAME_CATCHER"
                elif event.key == pygame.K_5: scene = "MAZE_MENU"
                elif event.key == pygame.K_6: current_dialog_list = ending_dialogues; dialog_index = 0; scene = "DIALOGUE"
            elif scene == "CLICKER_MENU" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): reset_clicker(); scene = "MINIGAME_CLICKER"
            elif scene == "CLICKER_RESULT" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): finish_minigame()
            elif scene == "FLAPPY_MENU" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): reset_flappy(); scene = "MINIGAME_FLAPPY"
            elif scene == "FLAPPY_RESULT" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): finish_minigame(f" ({round(flappy_elapsed, 1)}с)")
            elif scene == "MAZE_MENU" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): reset_maze(); scene = "MINIGAME_MAZE"
            elif scene == "MAZE_RESULT" and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN): finish_minigame(f" ({round(maze_timer, 1)}с)")
            elif scene == "MINIGAME_CLICKER":
                if event.key == pygame.K_SPACE: hit_bobr(active_hole)
                elif pygame.K_1 <= event.key <= pygame.K_6: hit_bobr(event.key - pygame.K_1)
            elif scene == "MINIGAME_FLAPPY" and event.key == pygame.K_SPACE: soul_vel = -210
            elif scene == "MINIGAME_SNAKE":
                if event.key in (pygame.K_UP, pygame.K_w) and snake_dir != (0, 10): next_dir = (0, -10)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and snake_dir != (0, -10): next_dir = (0, 10)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and snake_dir != (10, 0): next_dir = (-10, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and snake_dir != (-10, 0): next_dir = (10, 0)
    if scene == "DIALOGUE":
        if current_dialog_list == intro_dialogues and dialog_index == 0:
            screen.fill((25, 35, 65))
            pygame.draw.rect(screen, (230, 240, 255), pygame.Rect(0, 180, WIDTH, 180))
            safe_blit(spr_building, (75, 10))
        else:
            screen.fill((45, 22, 12))
            safe_blit(bg_inside, (40, 10))
        speaker, text, who = current_dialog_list[dialog_index]
        if who == "sans_normal": safe_blit(spr_sans_normal, (185, 150))
        elif who == "sans_shrug": safe_blit(spr_sans_shrug, (185, 150))
        elif who == "sans_sleep": safe_blit(spr_sans_sleep, (185, 150))
        elif who == "sans_dark": safe_blit(spr_sans_dark, (185, 150))
        elif who == "frisk_normal": safe_blit(spr_frisk_normal, (190, 150))
        elif who == "frisk_shock": safe_blit(spr_frisk_shock, (190, 150))
        elif who == "papyrus_normal": safe_blit(spr_papyrus_normal, (185, 135))
        elif who == "papyrus_mad": safe_blit(spr_papyrus_mad, (185, 135))
        draw_dialogue_box(speaker, text)
    elif scene == "GAME_OVER_SCREEN":
        screen.fill(BLACK)
        if m_end and m_end.get_width() > 0: safe_blit(m_end, (max(0, (WIDTH - m_end.get_width()) // 2), 40))
        screen.blit(font_small.render("[Нажми ПРОБЕЛ для выхода]", True, YELLOW), (110, 320))
    elif scene == "MENU_GAMES":
        screen.fill((20, 20, 40)); safe_blit(bg_arcade, (0, 0))
        overlay = pygame.Surface(WIDTH, HEIGHT, pygame.SRCALPHA); overlay.fill((0, 0, 0, 180)); safe_blit(overlay, (0, 0))
        screen.blit(font_main.render("ВЫБЕРИ ИГРОВОЙ АВТОМАТ (НАЖМИ ЦИФРУ):", True, YELLOW), (30, 40))
        screen.blit(font_main.render("1. Ударь Бобра (Рекорд: 20)", True, WHITE), (30, 85))
        screen.blit(font_main.render("2. Flappy Soul (Рекорд: 15)", True, WHITE), (30, 115))
        screen.blit(font_main.render("3. Змейка (Рекорд: 20)", True, WHITE), (30, 145))
        screen.blit(font_main.render("4. Бургер дождь (Рекорд: 25)", True, WHITE), (30, 175))
        screen.blit(font_main.render("5. Лабиринт (Рекорд: 30)", True, WHITE), (30, 205))
        screen.blit(font_main.render("6. Закончить (Позвать Папируса)", True, (255, 150, 150)), (30, 255))
    elif scene == "CLICKER_MENU":
        screen.fill((50, 140, 60)); safe_blit(c_fon, (0, 0))
        overlay = pygame.Surface(WIDTH, HEIGHT, pygame.SRCALPHA); overlay.fill((0, 0, 0, 120)); safe_blit(overlay, (0, 0))
        screen.blit(font_main.render("АВТОМАТ: УДАРЬ БОБРА (Рекорд: 20)", True, YELLOW), (60, 35))
        if c_btn and c_btn.get_width() > 0:
            bx = (WIDTH - c_btn.get_width()) // 2
            clicker_btn_rect = pygame.Rect(bx, 115, c_btn.get_width(), c_btn.get_height())
            safe_blit(c_btn, (bx, 115))
        screen.blit(font_small.render("[Кликни кнопку или нажми ПРОБЕЛ]", True, WHITE), (80, 325))
    elif scene == "CLICKER_RESULT":
        screen.fill((15, 15, 25))
        banner = c_win if player_score >= 18 else c_lose
        if banner and banner.get_width() > 0: safe_blit(banner, (max(0, (WIDTH - banner.get_width()) // 2), 30))
        screen.blit(font_main.render(f"ПОЙМАНО БОБРОВ: {player_score} / {max_possible_score}", True, YELLOW), (90, 225))
        screen.blit(font_small.render("[Нажми ПРОБЕЛ, чтобы свериться с Сансом]", True, GREEN), (55, 300))
    elif scene == "FLAPPY_MENU":
        screen.fill((15, 25, 45)); safe_blit(flappy_start, (0, 0))
        if flappy_btn and flappy_btn.get_width() > 0:
            bx = (WIDTH - flappy_btn.get_width()) // 2
            play_btn_rect = pygame.Rect(bx, 210, flappy_btn.get_width(), flappy_btn.get_height())
            safe_blit(flappy_btn, (bx, 210))
        screen.blit(font_small.render("[Кликни PLAY или нажми ПРОБЕЛ]", True, YELLOW), (95, 325))
    elif scene == "FLAPPY_RESULT":
        screen.fill((15, 15, 25)); safe_blit(flappy_bg, (0, 0))
        overlay = pygame.Surface(WIDTH, HEIGHT, pygame.SRCALPHA); overlay.fill((0, 0, 0, 160)); safe_blit(overlay, (0, 0))
        banner = flappy_win if player_score >= 14 else flappy_lose
        if banner and banner.get_width() > 0: safe_blit(banner, (max(0, (WIDTH - banner.get_width()) // 2), 40))
        screen.blit(font_main.render(f"ПРОЛЕТЫ: {player_score} / {max_possible_score}", True, YELLOW), (110, 210))
        screen.blit(font_main.render(f"ТВОЕ ВРЕМЯ: {round(flappy_elapsed, 1)} сек", True, WHITE), (110, 240))
        screen.blit(font_small.render("[Нажми ПРОБЕЛ, чтобы свериться с Сансом]", True, GREEN), (55, 300))
    elif scene == "MAZE_MENU":
        screen.fill((20, 30, 50)); safe_blit(m_fon, (0, 0))
        overlay = pygame.Surface(WIDTH, HEIGHT, pygame.SRCALPHA); overlay.fill((0, 0, 0, 120)); safe_blit(overlay, (0, 0))
        screen.blit(font_main.render("АВТОМАТ: ЛАБИРИНТ (Рекорд: 30)", True, YELLOW), (65, 35))
        if m_btn and m_btn.get_width() > 0:
            bx = (WIDTH - m_btn.get_width()) // 2
            maze_btn_rect = pygame.Rect(bx, 110, m_btn.get_width(), m_btn.get_height())
            safe_blit(m_btn, (bx, 110))
        screen.blit(font_small.render("[Кликни кнопку или нажми ПРОБЕЛ]", True, WHITE), (80, 325))
    elif scene == "MAZE_RESULT":
        screen.fill((15, 15, 25))
        banner = m_win if maze_hp > 0 and maze_has_key else m_lose
        if banner and banner.get_width() > 0: safe_blit(banner, (max(0, (WIDTH - banner.get_width()) // 2), 30))
        screen.blit(font_main.render(f"ОЧКИ ЛАБИРИНТА: {player_score} / {max_possible_score}", True, YELLOW), (95, 210))
        screen.blit(font_main.render(f"ВРЕМЯ: {round(maze_timer, 1)} сек | ЖИЗНИ: {maze_hp}/5", True, WHITE), (85, 240))
        screen.blit(font_small.render("[Нажми ПРОБЕЛ, чтобы свериться с Сансом]", True, GREEN), (55, 300))
    elif scene == "MINIGAME_CLICKER":
        screen.fill((60, 150, 70)); safe_blit(c_fon, (0, 0))
        clicker_timer -= 0.05
        if hammer_hit_timer > 0: hammer_hit_timer -= 0.08
        if bobr_anim < 7: bobr_anim += 0.8
        for idx, (hx, hy) in enumerate(holes_pos):
            safe_blit(c_nirka, (hx, hy))
            if idx == active_hole:
                frame = bobr_frames[min(7, int(bobr_anim))]
                fh = frame.get_height() if frame and frame.get_height() > 0 else 30
                safe_blit(frame, (hx + 6, hy - fh + 16))
            screen.blit(font_small.render(str(idx + 1), True, YELLOW), (hx + 22, hy + 22))
        safe_blit(c_timer_icon, (10, 8))
        screen.blit(font_main.render(f"{max(0, round(clicker_timer, 1))}с", True, WHITE), (48, 15))
        screen.blit(font_main.render(f"БОБРЫ: {player_score}/{max_possible_score}", True, YELLOW), (255, 15))
        screen.blit(font_small.render("[Кликай по бобру или жми 1-6 / ПРОБЕЛ]", True, BLACK), (75, 342))
        mx, my = mouse_pos
        hm = c_molot_down if hammer_hit_timer > 0 else c_molot
        safe_blit(hm, (mx - 20, my - 20))
        if clicker_timer <= 0 or player_score >= max_possible_score: scene = "CLICKER_RESULT"
    elif scene == "MINIGAME_FLAPPY":
        screen.fill((15, 15, 25)); safe_blit(flappy_bg, (0, 0))
        flappy_elapsed += dt; soul_vel += 550 * dt; soul_y += soul_vel * dt; flap_anim_timer += dt
        bird_img = flappy_b1 if int(flap_anim_timer * 8) % 2 == 0 else flappy_b2
        bw = bird_img.get_width() if bird_img and bird_img.get_width() > 0 else 20
        bh = bird_img.get_height() if bird_img and bird_img.get_height() > 0 else 20
        soul_rect = pygame.Rect(80, int(soul_y), min(bw, 26), min(bh, 26))
        pipe_timer += dt
        if pipe_timer > 1.6:
            pipe_timer = 0; gap_y = random.randint(95, 245)
            pipes.append({"top": pygame.Rect(WIDTH, 0, 32, gap_y - 48), "bot": pygame.Rect(WIDTH, gap_y + 48, 32, HEIGHT), "passed": False})
        hit = False
        for p in pipes:
            p["top"].x -= int(135 * dt); p["bot"].x -= int(135 * dt)
            if flappy_wall and flappy_wall.get_width() > 0:
                safe_blit(flappy_wall, (p["top"].x, p["top"].bottom - flappy_wall.get_height()))
                safe_blit(flappy_wall, (p["bot"].x, p["bot"].y))
            else:
                pygame.draw.rect(screen, WHITE, p["top"]); pygame.draw.rect(screen, WHITE, p["bot"])
            if not p["passed"] and p["top"].x < 80: p["passed"] = True; player_score += 1
            if soul_rect.colliderect(p["top"]) or soul_rect.colliderect(p["bot"]): hit = True
        pipes = [p for p in pipes if p["top"].x > -50]
        if bird_img and bird_img.get_width() > 0: safe_blit(bird_img, (soul_rect.x, soul_rect.y))
        else: pygame.draw.rect(screen, RED, soul_rect)
        screen.blit(font_main.render(f"ПРОЛЕТЫ: {player_score} / {max_possible_score}", True, YELLOW), (15, 12))
        safe_blit(flappy_time, (245, 8)); screen.blit(font_main.render(f"{round(flappy_elapsed, 1)}с", True, WHITE), (285, 15))
        if hit or soul_y < 0 or soul_y > HEIGHT or player_score >= max_possible_score: scene = "FLAPPY_RESULT"
    elif scene == "MINIGAME_SNAKE":
        screen.fill((15, 15, 25)); safe_blit(bg_game, (0, 0))
        overlay = pygame.Surface(WIDTH, HEIGHT, pygame.SRCALPHA); overlay.fill((0, 0, 0, 170)); safe_blit(overlay, (0, 0))
        snake_timer += dt
        if snake_timer >= 0.12:
            snake_timer = 0; snake_dir = next_dir; head = snake_body.pop(0); snake_body.insert(0, head)
            head_x = list(head).pop(0) + list(snake_dir).pop(0); head_y = list(head).pop(1) + list(snake_dir).pop(1)
            new_head = (head_x, head_y)
            if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or new_head in snake_body or player_score >= max_possible_score: finish_minigame()
            else:
                snake_body.insert(0, new_head)
                if new_head == food_pos: player_score += 1; food_pos = (random.randrange(20, WIDTH - 20, 10), random.randrange(40, HEIGHT - 20, 10))
                else: snake_body.pop()
        safe_blit(spr_food, food_pos)
        for seg in snake_body: pygame.draw.rect(screen, GREEN, pygame.Rect(list(seg).pop(0), list(seg).pop(1), 9, 9))
        screen.blit(font_main.render(f"ЗМЕЙКА (Стрелки): {player_score} / {max_possible_score}", True, YELLOW), (15, 15))
    elif scene == "MINIGAME_CATCHER":
        screen.fill((15, 15, 25)); safe_blit(bg_game, (0, 0))
        overlay = pygame.Surface(WIDTH, HEIGHT, pygame.SRCALPHA); overlay.fill((0, 0, 0, 150)); safe_blit(overlay, (0, 0))
        catch_timer -= dt
        if keys[pygame.K_LEFT] and catcher_x > 10: catcher_x -= 4
        if keys[pygame.K_RIGHT] and catcher_x < WIDTH - 50: catcher_x += 4
        player_rect = pygame.Rect(catcher_x, HEIGHT - 40, 40, 12); spawn_timer += dt
        if spawn_timer >= 0.45: spawn_timer = 0; falling_items.append(pygame.Rect(random.randint(15, WIDTH - 30), 0, 16, 16))
        for item in falling_items[:]:
            item.y += int(180 * dt); safe_blit(spr_food, (item.x, item.y))
            if item.colliderect(player_rect):
                falling_items.remove(item)
                if player_score < max_possible_score: player_score += 1
            elif item.y > HEIGHT: falling_items.remove(item)
        pygame.draw.rect(screen, WHITE, player_rect)
        screen.blit(font_main.render(f"ВРЕМЯ: {max(0, round(catch_timer, 1))} | ПОЙМАНО: {player_score}/{max_possible_score}", True, YELLOW), (15, 15))
        if catch_timer <= 0 or player_score >= max_possible_score: finish_minigame()
    elif scene == "MINIGAME_MAZE":
        screen.fill((135, 215, 245))
        for w in maze_walls:
            pygame.draw.rect(screen, (195, 75, 45), w)
            pygame.draw.rect(screen, (110, 40, 20), w, 1)
        maze_timer += 0.25
        if maze_invuln > 0: maze_invuln -= 0.3
        vx, vy = 0, 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: vx = -4; maze_hero_img = m_hero_l
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]: vx = 4; maze_hero_img = m_hero_r
        if keys[pygame.K_UP] or keys[pygame.K_w]: vy = -4; maze_hero_img = m_hero_ud
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]: vy = 4; maze_hero_img = m_hero_ud
        for _ in range(10):
            if vx != 0:
                rem_y = (maze_player.y - 4) % 20
                if rem_y <= 6: maze_player.y -= rem_y
                elif rem_y >= 14: maze_player.y += (20 - rem_y)
                maze_player.x += vx
                for w in maze_walls:
                    if maze_player.colliderect(w):
                        if vx > 0: maze_player.right = w.left
                        if vx < 0: maze_player.left = w.right
            if vy != 0:
                rem_x = (maze_player.x - 4) % 20
                if rem_x <= 6: maze_player.x -= rem_x
                elif rem_x >= 14: maze_player.x += (20 - rem_x)
                maze_player.y += vy
                for w in maze_walls:
                    if maze_player.colliderect(w):
                        if vy > 0: maze_player.bottom = w.top
                        if vy < 0: maze_player.top = w.bottom
        if not maze_has_key:
            safe_blit(m_key, (maze_key_rect.x, maze_key_rect.y))
            if abs(maze_player.x - maze_key_rect.x) < 20 and abs(maze_player.y - maze_key_rect.y) < 20:
                maze_has_key = True; player_score += 5
        safe_blit(m_door_open if maze_has_key else m_door, (maze_door_rect.x, maze_door_rect.y))
        for en in maze_enemies:
            step = 12 if en["dx"] > 0 else -12; en["rect"].x += step
            for w in maze_walls:
                if en["rect"].colliderect(w): en["dx"] = -en["dx"]; en["rect"].x -= step
            safe_blit(m_enemy, (en["rect"].x, en["rect"].y))
            if maze_player.colliderect(en["rect"]) and maze_invuln <= 0:
                maze_hp -= 1; maze_invuln = 1.2; maze_player.x, maze_player.y = 44, 324
                if maze_hp <= 0: scene = "MAZE_RESULT"
        if maze_invuln <= 0 or int(maze_invuln * 10) % 2 == 0:
            safe_blit(maze_hero_img, (maze_player.x - 2, maze_player.y - 2))
        for i in range(5): safe_blit(m_hp if i < maze_hp else m_hp_broken, (295 + i * 20, 2))
        if maze_has_key and abs(maze_player.x - maze_door_rect.x) < 24 and abs(maze_player.y - maze_door_rect.y) < 24:
            bonus = 10 if maze_timer < 25 else (5 if maze_timer < 45 else 0)
            player_score = min(max_possible_score, 10 + maze_hp * 2 + bonus)
            scene = "MAZE_RESULT"
    clock.tick(FPS)
    pygame.display.flip()

pygame.quit()
