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
pygame.display.set_caption("Engkantadiks Fighter - Paano Maglaro")

clock = pygame.time.Clock()
FONT_FILE = "PressStart2P-Regular.ttf"

# --- DEFINE COLORS ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GOLD = (218, 165, 32)
DARK_GOLD = (139, 101, 8)
RED = (220, 40, 40)
BG_DARK = (20, 16, 14)          # Madilim na background para sa retro RPG feel
UI_BOX_BG = (28, 22, 18)        # Kulay ng panel base sa nakaraang UI
UI_BOX_BORDER = (55, 45, 35)    # Border ng panel

# ---------------------------------------------------------
# FONTS SETUP
# ---------------------------------------------------------
try:
    font_title = pygame.font.Font(FONT_FILE, 22)      
    font_medium = pygame.font.Font(FONT_FILE, 11)     
    font_small = pygame.font.Font(FONT_FILE, 8)       
except Exception:
    # Fallback kung sakaling wala pa ang ttf file sa directory
    font_title = pygame.font.SysFont('arial', 28, bold=True)
    font_medium = pygame.font.SysFont('arial', 14, bold=True)
    font_small = pygame.font.SysFont('arial', 11, bold=True)

# ---------------------------------------------------------
# LOAD IMAGES / ICONS
# ---------------------------------------------------------
def load_and_scale(path, size, fallback_color=(80, 50, 40)):
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, size)
    except FileNotFoundError:
        # Gagawa ng simpleng surface kung wala pa ang files mo para iwas crash
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.rect(surf, fallback_color, (0, 0, size[0], size[1]), border_radius=5)
        return surf

# Palitan ang mga paths na ito base sa lokasyon ng iyong mga icon file
BAYONG_ICON = load_and_scale("ingredients/bayong2.png", (50, 50), fallback_color=(139, 69, 19))
CAULDRON_ICON = load_and_scale("ingredients/cauldron.png", (50, 50), fallback_color=(70, 70, 80))
MAGIC_ICON = load_and_scale("ingredients/magic_effect.png", (50, 50), fallback_color=(155, 48, 255))
HEART_ICON = load_and_scale("bgs/heart.png", (40, 40), fallback_color=RED)

# ---------------------------------------------------------
# HELPER FUNCTION FOR TEXT DROPSHADOW
# ---------------------------------------------------------
def render_text_shadow(surface, text, font, color, pos, offset=(2, 2)):
    """Nagpapakita ng text na may pixel-art drop shadow effect."""
    # Shadow text
    shadow_surf = font.render(text, True, BLACK)
    surface.blit(shadow_surf, (pos[0] + offset[0], pos[1] + offset[1]))
    # Main text
    main_surf = font.render(text, True, color)
    surface.blit(main_surf, pos)

# ---------------------------------------------------------
# BUTTON CONFIGURATION
# ---------------------------------------------------------
back_btn_rect = pygame.Rect(412, 565, 200, 45)

# ---------------------------------------------------------
# MAIN PROGRAM LOOP
# ---------------------------------------------------------
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    hovering_button = False

    # =========================================================
    # EVENT PROCESSING
    # =========================================================
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if back_btn_rect.collidepoint(mouse_pos):
                print("Babalik sa Main Menu...")
                running = False # Pansamantalang isasara ang screen kapag clinick

    # =========================================================
    # RENDER SCREEN
    # =========================================================
    screen.fill(BG_DARK)

    # --- MAIN FRAME PANEL ---
    main_panel = pygame.Rect(50, 40, 924, 600)
    pygame.draw.rect(screen, UI_BOX_BG, main_panel, border_radius=12)
    pygame.draw.rect(screen, UI_BOX_BORDER, main_panel, 4, border_radius=12)

    # --- TOP HEADER BANNER ---
    header_rect = pygame.Rect(50, 40, 924, 75)
    pygame.draw.rect(screen, (40, 30, 25), header_rect, border_top_left_radius=12, border_top_right_radius=12)
    pygame.draw.line(screen, UI_BOX_BORDER, (50, 115), (974, 115), 4)
    
    # Header Title Text with Shadow
    title_text = "PAANO MAGLARO"
    title_surf = font_title.render(title_text, True, GOLD)
    title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, 78))
    # Draw Shadow manual offset for title
    shadow_title = font_title.render(title_text, True, BLACK)
    screen.blit(shadow_title, (title_rect.x + 3, title_rect.y + 3))
    screen.blit(title_surf, title_rect)

    # =========================================================
    # INSTRUCTIONS ROWS (ICON + TEXT)
    # =========================================================
    start_y = 160
    row_spacing = 100
    start_x_icon = 120
    start_x_text = 210

    # --- ROW 1: PUMILI NG SANGKAP ---
    screen.blit(BAYONG_ICON, (start_x_icon, start_y))
    render_text_shadow(screen, "Pumili ng 3 sangkap sa Bayong.", font_medium, WHITE, (start_x_text, start_y + 18))

    # --- ROW 2: PAGSAMAHIN ANG MGA SANGKAP ---
    screen.blit(CAULDRON_ICON, (start_x_icon, start_y + row_spacing))
    render_text_shadow(screen, "Pagsamahin ang mga ito upang makagawa ng gayuma.", font_medium, WHITE, (start_x_text, start_y + row_spacing + 18))

    # --- ROW 3: KUNG TAMA ANG GAYUMA ---
    screen.blit(MAGIC_ICON, (start_x_icon, start_y + (row_spacing * 2)))
    render_text_shadow(screen, "Kung tama ang gayuma, mahisina ang Engkanto.", font_medium, WHITE, (start_x_text, start_y + (row_spacing * 2) + 18))

    # --- ROW 4: 3 PAGKAKAMALI = GAME OVER ---
    screen.blit(HEART_ICON, (start_x_icon, start_y + (row_spacing * 3)))
    render_text_shadow(screen, "3 pagkakamali = Game Over!", font_medium, RED, (start_x_text, start_y + (row_spacing * 3) + 18))


    # =========================================================
    # BACK BUTTON RENDER
    # =========================================================
    btn_hover = back_btn_rect.collidepoint(mouse_pos)
    hovering_button = hovering_button or btn_hover
    btn_col = GOLD if btn_hover else DARK_GOLD

    pygame.draw.rect(screen, BLACK, back_btn_rect, border_radius=6)
    pygame.draw.rect(screen, btn_col, back_btn_rect, 3, border_radius=6)
    
    b_text = font_medium.render("< BACK", True, btn_col)
    screen.blit(b_text, b_text.get_rect(center=back_btn_rect.center))

    # --- CURSOR CONTROL ---
    if hovering_button:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()