import sys
import pygame

# Initialize Pygame
pygame.init()

# ---------------------------------------------------------
# CONSTANTS & SETUP
# ---------------------------------------------------------
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 682  
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Engkantadiks Fighter - Battle Screen")

clock = pygame.time.Clock()

# Purong Pixel Font para sa buong laro
FONT_FILE = "PressStart2P-Regular.ttf"

# --- DEFINE COLORS ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GOLD = (218, 165, 32)
DARK_GOLD = (139, 101, 8)
HP_GREEN = (34, 177, 76)
HP_BG = (60, 30, 30)
UI_BOX_BG = (28, 22, 18)
UI_BOX_BORDER = (55, 45, 35)

# ---------------------------------------------------------
# LOAD ASSETS
# ---------------------------------------------------------
# 1. Background Image
try:
    BACKGROUND = pygame.image.load("bgs/5bsbg.png").convert()
    BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    BACKGROUND = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    BACKGROUND.fill((20, 15, 15))

# 2. Manananggal Portrait
try:
    MANANANGGAL_IMG = pygame.image.load("bgs/manananggal_crop.png").convert_alpha()
    MANANANGGAL_IMG = pygame.transform.scale(MANANANGGAL_IMG, (500, 420))
except FileNotFoundError:
    MANANANGGAL_IMG = pygame.Surface((500, 420))
    MANANANGGAL_IMG.fill((50, 20, 20))

# 3. Player Portrait
try:
    PLAYER_AVATAR = pygame.image.load("bgs/albularyo.png").convert_alpha()
    PLAYER_AVATAR = pygame.transform.scale(PLAYER_AVATAR, (90, 90))
except FileNotFoundError:
    PLAYER_AVATAR = pygame.Surface((90, 90))
    PLAYER_AVATAR.fill((40, 60, 90))

# 4. Heart Asset Setup
try:
    HEART_IMG = pygame.image.load("bgs/heart.png").convert_alpha()
    HEART_IMG = pygame.transform.scale(HEART_IMG, (18, 18))  
except FileNotFoundError:
    HEART_IMG = None  

# ---------------------------------------------------------
# FONTS SETUP
# ---------------------------------------------------------
try:
    font_large = pygame.font.Font(FONT_FILE, 20)      # Para sa Pangalan ng Kalaban
    font_medium = pygame.font.Font(FONT_FILE, 12)     # Para sa Round indicator at HP Text
    font_small = pygame.font.Font(FONT_FILE, 9)       # Para sa Dialogue/Instruksyon panel
except Exception:
    font_large = pygame.font.SysFont('arial', 24, bold=True)
    font_medium = pygame.font.SysFont('arial', 14, bold=True)
    font_small = pygame.font.SysFont('arial', 11, bold=True)

# ---------------------------------------------------------
# GAME VARIABLES
# ---------------------------------------------------------
enemy_name = "MANANANGGAL"
enemy_round = "ROUND 4"
enemy_max_hp = 120
enemy_current_hp = 120

player_current_hearts = 3  

dialogue_text = "Piliin ang 2 sangkap sa Bayong upang makagawa ng gayuma!"

# --- BUTTON CONFIGURATION ---
# Posisyon ng NEXT button (Ibabang kanan ng dialogue box)
next_btn_rect = pygame.Rect(870, 595, 90, 25)

# ---------------------------------------------------------
# MAIN PROGRAM LOOP
# ---------------------------------------------------------
running = True
while running:
    # Kuhanin ang kasalukuyang posisyon ng mouse cursor para sa hover check
    mouse_pos = pygame.mouse.get_pos()
    button_hovered = next_btn_rect.collidepoint(mouse_pos)

    # Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                enemy_current_hp = max(0, enemy_current_hp - 20)
                
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: # Left Click
                if button_hovered:
                    # DITO MO ILALAGAY ANG TRANSITION PAPUNTA SA SCREEN NG SANGKAP
                    print("Lilipat na sa ibang screen para pumili ng sangkap...")
                    # Halimbawa: screen_state = "SELECT_INGREDIENTS"

    # Mouse Pointer Cursor State Update (Nagbabago kapag tinuturo ang button)
    if button_hovered:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    # 1. Render Background & Dark Overlay
    screen.blit(BACKGROUND, (0, 0))
    dark_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    dark_overlay.fill((0, 0, 0, 100))  
    screen.blit(dark_overlay, (0, 0))

    # 2. Draw Enemy Figure
    screen.blit(MANANANGGAL_IMG, (480, 150))

    # ==========================================
    # ENEMY UI OVERLAY (Itaas na Kaliwa)
    # ==========================================
    round_surf = font_medium.render(enemy_round, True, GOLD)
    screen.blit(round_surf, (50, 55))

    name_surf = font_large.render(enemy_name, True, WHITE)
    screen.blit(name_surf, (50, 80))

    hp_bar_rect = pygame.Rect(50, 120, 250, 22)
    pygame.draw.rect(screen, HP_BG, hp_bar_rect)
    pygame.draw.rect(screen, UI_BOX_BORDER, hp_bar_rect, 2)

    hp_pct = enemy_current_hp / enemy_max_hp
    hp_fill_width = int(246 * hp_pct)
    if hp_fill_width > 0:
        pygame.draw.rect(screen, HP_GREEN, (52, 122, hp_fill_width, 18))

    hp_str = f"{enemy_current_hp} / {enemy_max_hp}"
    hp_text_surf = font_medium.render(hp_str, True, WHITE)
    screen.blit(hp_text_surf, (315, 124))

    # ==========================================
    # PLAYER UI OVERLAY (Ibabang Kaliwa)
    # ==========================================
    player_box = pygame.Rect(40, 520, 380, 120)
    pygame.draw.rect(screen, UI_BOX_BG, player_box, border_radius=6)
    pygame.draw.rect(screen, UI_BOX_BORDER, player_box, 3, border_radius=6)

    screen.blit(PLAYER_AVATAR, (55, 535))
    pygame.draw.rect(screen, UI_BOX_BORDER, (55, 535, 90, 90), 2)

    # Hearts
    for i in range(player_current_hearts):
        h_x = 165 + (i * 24)
        h_y = 540
        if HEART_IMG:
            screen.blit(HEART_IMG, (h_x, h_y))
        else:
            pygame.draw.rect(screen, (220, 40, 40), (h_x, h_y, 16, 16))

    # Recipe Box
    recipe_box = pygame.Rect(165, 575, 150, 35)
    pygame.draw.rect(screen, BLACK, recipe_box)
    pygame.draw.rect(screen, UI_BOX_BORDER, recipe_box, 2)
    
    recipe_surf = font_medium.render("3 / 3", True, WHITE)
    recipe_rect = recipe_surf.get_rect(center=recipe_box.center)
    screen.blit(recipe_surf, recipe_rect)

    # ==========================================
    # DIALOGUE / INSTRUCTION BOX (Ibabang Kanan)
    # ==========================================
    dialogue_box = pygame.Rect(450, 540, 530, 90)
    pygame.draw.rect(screen, UI_BOX_BG, dialogue_box, border_radius=6)
    pygame.draw.rect(screen, UI_BOX_BORDER, dialogue_box, 3, border_radius=6)

    # Word wrapping logic (Tiniyak na may espasyo sa kanan para sa NEXT button)
    words = dialogue_text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        # Binabaan sa 400 para hindi magpatong ang text sa gagawing button
        if font_small.size(test_line)[0] < 400: 
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)

    line_y = dialogue_box.y + 22
    for line in lines:
        text_line_surf = font_small.render(line.strip(), True, WHITE)
        screen.blit(text_line_surf, (dialogue_box.x + 22, line_y))
        line_y += 20

    # ---------------------------------------------------------
    # DRAW INTERACTIVE NEXT BUTTON
    # ---------------------------------------------------------
    # Kulay ng button: iilaw ng GOLD kapag tinuturo ng mouse, DARK_GOLD naman kapag hindi
    btn_color = GOLD if button_hovered else DARK_GOLD
    
    pygame.draw.rect(screen, BLACK, next_btn_rect) # Background ng button
    pygame.draw.rect(screen, btn_color, next_btn_rect, 2) # Border ng button
    
    next_surf = font_small.render("NEXT >", True, btn_color)
    next_rect = next_surf.get_rect(center=next_btn_rect.center)
    screen.blit(next_surf, next_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()