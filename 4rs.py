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
pygame.display.set_caption("Engkantadiks Fighter - Round Selection")

clock = pygame.time.Clock()

# Ginamit ang iyong itinalagang pangunahing pixel font file
FONT_FILE = "PressStart2P-Regular.ttf"

# --- DEFINE ALL COLORS ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GOLD = (218, 165, 32)            # Pangunahing ginto para sa teksto
LIGHT_GOLD = (243, 207, 138)      # Para sa card glow effect kapag naka-hover
CARD_BG = (28, 22, 18)            # Madilim na panel sa loob ng card
BORDER_NORMAL = (55, 45, 35)      # Normal na kulay ng gilid ng card
RED_LOCKED = (220, 40, 40)        # Kulay para sa lock indicators

# ---------------------------------------------------------
# LOAD ASSETS
# ---------------------------------------------------------
try:
    BACKGROUND = pygame.image.load("bgs/storyscreenbg.png").convert()
    BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    try:
        BACKGROUND = pygame.image.load("bgs/mainmenubg.png").convert()
        BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
    except FileNotFoundError:
        BACKGROUND = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        BACKGROUND.fill((15, 12, 10))

# Impormasyon para sa apat na card ng mga Engkanto na may LOCK STATE
engkanto_data = [
    {"round": "ROUND 1", "name": "ASWANG", "img_path": "bgs/aswang.png", "locked": False},
    {"round": "ROUND 2", "name": "TIKBALANG", "img_path": "bgs/tikbalang.png", "locked": True},
    {"round": "ROUND 3", "name": "HIGANTENG DATU", "img_path": "bgs/higante.png", "locked": True},
    {"round": "ROUND 4", "name": "MANANANGGAL", "img_path": "bgs/manananggal.png", "locked": True}
]

# I-load ang mga retrato o gumawa ng placeholder panel kung wala pa ang file
for idx, data in enumerate(engkanto_data):
    try:
        img = pygame.image.load(data["img_path"]).convert_alpha()
        data["image"] = pygame.transform.scale(img, (190, 290))
    except FileNotFoundError:
        placeholder = pygame.Surface((190, 290))
        placeholder.fill((35 + (idx * 15), 25, 25))
        data["image"] = placeholder

# ---------------------------------------------------------
# FONTS SETUP (Purong PressStart2P-Regular Lamang)
# ---------------------------------------------------------
try:
    font_title = pygame.font.Font(FONT_FILE, 18)
    font_card_round = pygame.font.Font(FONT_FILE, 8)
    font_card_name = pygame.font.Font(FONT_FILE, 10)
    font_footer = pygame.font.Font(FONT_FILE, 11)
    font_lock = pygame.font.Font(FONT_FILE, 12)       # Para sa katagang "LOCKED"
except Exception:
    print(f"Warning: {FONT_FILE} not found! Using fallback bold system font.")
    font_title = pygame.font.SysFont('arial', 24, bold=True)
    font_card_round = pygame.font.SysFont('arial', 11, bold=True)
    font_card_name = pygame.font.SysFont('arial', 14, bold=True)
    font_footer = pygame.font.SysFont('arial', 14, bold=True)
    font_lock = pygame.font.SysFont('arial', 14, bold=True)

# ---------------------------------------------------------
# LAYOUT POSITIONING
# ---------------------------------------------------------
CARD_W, CARD_H = 210, 390
CARD_Y = 165
GAP = 18
TOTAL_CARDS_WIDTH = (CARD_W * 4) + (GAP * 3)
START_X = (SCREEN_WIDTH - TOTAL_CARDS_WIDTH) // 2

# Listahan ng Rect para sa mouse collision/hover detection
card_rects = []
for i in range(4):
    x_pos = START_X + i * (CARD_W + GAP)
    card_rects.append(pygame.Rect(x_pos, CARD_Y, CARD_W, CARD_H))

# ---------------------------------------------------------
# MAIN PROGRAM LOOP
# ---------------------------------------------------------
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    aswang_hovered = False  # Tanging unlocked button cursor control
    
    # Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click handler
                for idx, rect in enumerate(card_rects):
                    if rect.collidepoint(mouse_pos):
                        # Pagsusuri: Kung locked, bawal i-click!
                        if engkanto_data[idx]["locked"]:
                            print(f"Bawal piliin! Naka-lock pa si {engkanto_data[idx]['name']}.")
                        else:
                            print(f"Lalabanan mo si: {engkanto_data[idx]['name']}!")
                            running = False # Tutuloy na sa laro

    # 1. I-draw ang Background Image at Dark Overlay
    screen.blit(BACKGROUND, (0, 0))
    dark_tint = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    dark_tint.fill((0, 0, 0, 120))  # Translucent layer para madaling basahin ang text
    screen.blit(dark_tint, (0, 0))

    # 2. Main Title - "PILIIN ANG IYONG LABAN!"
    title_surf = font_title.render("PILIIN ANG IYONG KALABAN!", True, GOLD)
    title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, 95))
    screen.blit(title_surf, title_rect)

    # 3. Loop para i-draw ang 4 na Interactive Cards
    for idx, rect in enumerate(card_rects):
        is_hovered = rect.collidepoint(mouse_pos)
        is_locked = engkanto_data[idx]["locked"]

        # Kung hindi locked at naka-hover, doon lang gagana ang hand cursor at glow border
        if is_hovered and not is_locked:
            aswang_hovered = True
            current_border = LIGHT_GOLD
            thickness = 4
        else:
            current_border = BORDER_NORMAL
            thickness = 2

        # Draw Base Card Panel Frame
        pygame.draw.rect(screen, CARD_BG, rect, border_radius=8)
        
        # Draw Engkanto Image Portrait
        img_x = rect.x + (CARD_W - 190) // 2
        img_y = rect.y + 12
        screen.blit(engkanto_data[idx]["image"], (img_x, img_y))
        pygame.draw.rect(screen, BORDER_NORMAL, (img_x, img_y, 190, 290), 1)

        # Draw Round Indicator gamit ang Pixel Font (e.g., "ROUND 1")
        r_color = LIGHT_GOLD if (is_hovered and not is_locked) else GOLD
        if is_locked:
            r_color = (120, 110, 100) # Gawing madilim na gray ang round text kung naka-lock
        round_surf = font_card_round.render(engkanto_data[idx]["round"], True, r_color)
        round_rect = round_surf.get_rect(center=(rect.centerx, rect.y + 325))
        screen.blit(round_surf, round_rect)

        # Draw Name Text gamit ang Pixel Font (e.g., "ASWANG")
        n_color = WHITE if not is_locked else (100, 90, 85) # Dimmed text for locked
        name_surf = font_card_name.render(engkanto_data[idx]["name"], True, n_color)
        name_rect = name_surf.get_rect(center=(rect.centerx, rect.y + 355))
        screen.blit(name_surf, name_rect)

        # ---- LUCK OVERLAY ART FOR ROUNDS 2-4 ----
        if is_locked:
            # Gumawa ng pulang tint sa ibabaw ng portrait panel upang magmukhang disbaled
            lock_overlay = pygame.Surface((190, 290), pygame.SRCALPHA)
            lock_overlay.fill((40, 10, 10, 180))  # Madilim na pulang transparent overlay
            screen.blit(lock_overlay, (img_x, img_y))
            
            # Maglagay ng tekstong "LOCKED" sa gitna ng restricted portrait
            lock_text = font_lock.render("LOCKED", True, RED_LOCKED)
            lock_text_rect = lock_text.get_rect(center=(rect.centerx, img_y + 145))
            
            # Black shadow para sa LOCKED text
            lock_shadow = font_lock.render("LOCKED", True, BLACK)
            screen.blit(lock_shadow, (lock_text_rect.x + 2, lock_text_rect.y + 2))
            screen.blit(lock_text, lock_text_rect)

        # Draw Outer Frame Border Box
        pygame.draw.rect(screen, current_border, rect, thickness, border_radius=8)

    # 4. Draw Footer Message Panel gamit ang Pixel Font
    footer_text = "TALUNIN ANG LAHAT NG ENGKANTO AT ILIGTAS ANG BAYAN!"
    footer_surf = font_footer.render(footer_text, True, GOLD)
    footer_rect = footer_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 65))
    screen.blit(footer_surf, footer_rect)

    # Mouse pointer handler: Magiging Hand icon LANG kapag nakatapat sa ASWANG
    if aswang_hovered:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()