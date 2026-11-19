import pygame
import sys

# 1. Инициализация Pygame
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Undertale: Pub & Arcade")

clock = pygame.time.Clock()
FPS = 60

# Абсолютно безопасная функция для создания текстов без падений
def render_text(text, size, color, bold=False):
    for font_name in ["arial", "sans-serif", "dejavusans", "liberationsans"]:
        try:
            font = pygame.font.SysFont(font_name, size, bold=bold)
            return font.render(text, True, color)
        except:
            continue
    # Если системные шрифты не подошли, создаем через SysFont без имени
    try:
        font = pygame.font.SysFont(None, size, bold=bold)
        return font.render(text, True, color)
    except:
        surf = pygame.Surface((len(text) * size // 2, size))
        surf.fill((0, 0, 0))
        return surf

# Всеядная функция загрузки фонов
def load_background(names):
    for filename in names:
        try:
            return pygame.image.load(filename).convert()
        except:
            continue
    return None

bg_street = load_background(["SUN_12/Masha/фон.jpg", "bg.jpg", "background.jpg"])
bg_pub = load_background(["SUN_12/Masha/фон3.jpg", "pub.jpg", "arcade.jpg"])
bg_clicker = load_background(["SUN_12/Masha/fon.png", "SUN_12/Masha/bobr_bg.jpg"])

# Загрузка спрайтов
def load_img(filename):
    try:
        return pygame.image.load(filename).convert_alpha()
    except:
        return None

btn_img = load_img("btn.png")
bobr_img = load_img("bobr1.png")
molot_img = load_img("molot.png")

# Функция переноса текста (безопасная, без прямого вызова Font(None))
def wrap_text(text, font_size, max_width):
    words = text.split(" ")
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        test_surf = render_text(test_line, font_size, (255, 255, 255))
        if test_surf.get_width() <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)
    return lines

# Универсальная функция отрисовки красивой кнопки с текстурой btn.png
def draw_button(surface, rect, text, font_size, enabled=True):
    if btn_img:
        scaled_btn = pygame.transform.scale(btn_img, (rect.width, rect.height))
        surface.blit(scaled_btn, (rect.x, rect.y))
    else:
        color = (70, 70, 160) if enabled else (50, 50, 50)
        pygame.draw.rect(surface, color, rect, border_radius=8)
        pygame.draw.rect(surface, (0, 255, 255), rect, 2, border_radius=8)
    
    text_color = (255, 255, 255) if enabled else (150, 150, 150)
    text_surf = render_text(text, font_size, text_color, bold=True)
    surface.blit(text_surf, (
        rect.centerx - text_surf.get_width() // 2,
        rect.centery - text_surf.get_height() // 2
    ))

# Сценарий диалогов новеллы
dialogues = [
    {"speaker": "Санс", "text": "хей, кид. дошли наконец-то до этого места.", "bg": "street"},
    {"speaker": "Фриск", "text": "...?", "bg": "street"},
    {"speaker": "Санс", "text": "тут неподалеку открылся новый паб с аркадными автоматами. говорят, здешние игры никому не победить.", "bg": "street"},
    {"speaker": "Санс", "text": "ну что, проверим твою решимость за джойстиком?", "bg": "street"},
    {"speaker": "Система", "text": "* (Вы заходите в неоновый зал паба. Перед вами меню аркадных автоматов.)", "bg": "pub"},
    {"speaker": "Мини-игра", "text": "Открываем главное меню аркады...", "bg": "pub"}
]

current_dialogue_index = 0
game_started = False

# Состояния игры: "NOVEL", "ARCADE_MENU", "CLICKER_MENU", "CLICKER_PLAY"
game_state = "NOVEL"

# Переменные кликера
click_score = 0
click_target_rect = pygame.Rect(WIDTH // 2 - 80, HEIGHT // 2 - 80, 160, 160)

arcade_btn_rects = [
    pygame.Rect(WIDTH // 2 - 160, 180 + i * 50, 320, 42)
    for i in range(7)
]

clicker_btn_rects = [
    pygame.Rect(WIDTH // 2 - 160, 220 + i * 60, 320, 50)
    for i in range(3)
]

# Главный игровой цикл
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.KEYDOWN:
            if not game_started:
                game_started = True
            elif game_state == "NOVEL":
                if dialogues[current_dialogue_index]["speaker"] == "Мини-игра":
                    game_state = "ARCADE_MENU"
                else:
                    current_dialogue_index += 1
                    if current_dialogue_index >= len(dialogues):
                        current_dialogue_index = len(dialogues) - 1

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if not game_started:
                    game_started = True
                elif game_state == "NOVEL":
                    pass
                    
                elif game_state == "ARCADE_MENU":
                    if arcade_btn_rects[0].collidepoint(mouse_pos):
                        game_state = "CLICKER_MENU"
                    elif arcade_btn_rects[6].collidepoint(mouse_pos):
                        game_state = "NOVEL"
                        
                elif game_state == "CLICKER_MENU":
                    if clicker_btn_rects[0].collidepoint(mouse_pos):
                        game_state = "CLICKER_PLAY"
                        click_score = 0
                    elif clicker_btn_rects[1].collidepoint(mouse_pos):
                        print("Магазин улучшений (скоро)")
                    elif clicker_btn_rects[2].collidepoint(mouse_pos):
                        game_state = "ARCADE_MENU"
                        
                elif game_state == "CLICKER_PLAY":
                    if click_target_rect.collidepoint(mouse_pos):
                        click_score += 1
                    exit_btn_rect = pygame.Rect(WIDTH - 140, 20, 120, 40)
                    if exit_btn_rect.collidepoint(mouse_pos):
                        game_state = "CLICKER_MENU"

        elif event.type == pygame.KEYDOWN and game_state == "CLICKER_PLAY":
            if event.key == pygame.K_ESCAPE:
                game_state = "CLICKER_MENU"

    screen.fill((15, 15, 35))

    if not game_started:
        if bg_street:
            bg_x = (WIDTH - bg_street.get_width()) // 2
            screen.blit(bg_street, (bg_x, 0))
        title_surf = render_text("UNDERTALE: PUB & ARCADE", 42, (255, 255, 0), bold=True)
        sub_surf = render_text("Нажмите любую клавишу, чтобы начать...", 24, (255, 255, 255))
        
        screen.blit(title_surf, (WIDTH // 2 - title_surf.get_width() // 2, HEIGHT // 2 - 40))
        screen.blit(sub_surf, (WIDTH // 2 - sub_surf.get_width() // 2, HEIGHT // 2 + 20))
        
    elif game_state == "ARCADE_MENU":
        if bg_pub:
            bg_x = (WIDTH - bg_pub.get_width()) // 2
            screen.blit(bg_pub, (bg_x, 0))
        
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        menu_title = render_text("ВЫБЕРИТЕ АРКАДНЫЙ АВТОМАТ", 42, (0, 255, 255), bold=True)
        screen.blit(menu_title, (WIDTH // 2 - menu_title.get_width() // 2, 80))

        options = [
            "1. Кликер (Бобр)",
            "2. Angry Birds (Скоро)",
            "3. Змейка (Скоро)",
            "4. Флэтти Бёрд (Скоро)",
            "5. Лабиринт (Скоро)",
            "6. Пакман (Скоро)",
            "Назад к сюжету"
        ]

        for i, opt in enumerate(options):
            enabled = ("Скоро" not in opt)
            draw_button(screen, arcade_btn_rects[i], opt, 24, enabled=enabled)

    elif game_state == "CLICKER_MENU":
        if bg_clicker:
            bg_x = (WIDTH - bg_clicker.get_width()) // 2
            screen.blit(bg_clicker, (bg_x, 0))

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))

        c_menu_title = render_text("АВТОМАТ: БОБР-КЛИКЕР", 42, (255, 150, 0), bold=True)
        screen.blit(c_menu_title, (WIDTH // 2 - c_menu_title.get_width() // 2, 100))

        c_options = [
            "Начать игру",
            "Магазин улучшений (Скоро)",
            "Назад к автоматам"
        ]

        for i, opt in enumerate(c_options):
            enabled = ("Скоро" not in opt)
            draw_button(screen, clicker_btn_rects[i], opt, 24, enabled=enabled)

    elif game_state == "CLICKER_PLAY":
        if bg_clicker:
            bg_x = (WIDTH - bg_clicker.get_width()) // 2
            screen.blit(bg_clicker, (bg_x, 0))

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))

        clicker_title = render_text("КЛИКАЙ ПО БОБРУ!", 42, (255, 100, 255), bold=True)
        screen.blit(clicker_title, (WIDTH // 2 - clicker_title.get_width() // 2, 30))

        if bobr_img:
            scaled_bobr = pygame.transform.scale(bobr_img, (160, 160))
            screen.blit(scaled_bobr, (click_target_rect.x, click_target_rect.y))
        else:
            pygame.draw.rect(screen, (50, 150, 200), click_target_rect, border_radius=15)

        score_surf = render_text(f"Очки: {click_score}", 60, (255, 255, 0), bold=True)
        screen.blit(score_surf, (WIDTH // 2 - score_surf.get_width() // 2, HEIGHT - 130))

        exit_btn_rect = pygame.Rect(WIDTH - 140, 20, 120, 40)
        draw_button(screen, exit_btn_rect, "Выход", 24)

    else:
        current_node = dialogues[current_dialogue_index]
        speaker = current_node["speaker"]
        text = current_node["text"]
        bg_type = current_node.get("bg", "street")
        
        active_bg = bg_pub if bg_type == "pub" and bg_pub else bg_street
        if active_bg:
            bg_x = (WIDTH - active_bg.get_width()) // 2
            screen.blit(active_bg, (bg_x, 0))
        
        box_rect = pygame.Rect(40, 390, WIDTH - 80, 170)
        pygame.draw.rect(screen, (0, 0, 0), box_rect)
        pygame.draw.rect(screen, (255, 255, 255), box_rect, 4)
        
        if speaker not in ["Система", "Мини-игра"]:
            name_rect = pygame.Rect(60, 355, 180, 40)
            pygame.draw.rect(screen, (0, 0, 0), name_rect)
            pygame.draw.rect(screen, (255, 255, 255), name_rect, 2)
            name_surf = render_text(speaker, 28, (255, 255, 0) if speaker == "Санс" else (255, 255, 255), bold=True)
            name_y = name_rect.y + (name_rect.height - name_surf.get_height()) // 2
            screen.blit(name_surf, (name_rect.x + 15, name_y))
        
        max_text_width = box_rect.width - 50
        wrapped_lines = wrap_text(text, 24, max_text_width)
        
        for i, line in enumerate(wrapped_lines):
            line_surf = render_text(line, 24, (255, 255, 255))
            screen.blit(line_surf, (box_rect.x + 25, box_rect.y + 35 + i * 28))
        
        hint_surf = render_text("[Нажми любую клавишу далее]", 24, (150, 150, 150))
        screen.blit(hint_surf, (box_rect.x + 25, box_rect.y + 130))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()