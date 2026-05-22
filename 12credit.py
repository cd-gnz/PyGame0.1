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
pygame.display.set_caption("Engkantadiks Fighter - Credits")

clock = pygame.time.Clock()
FONT_FILE = "PressStart2P-Regular.ttf"

# --- DEFINE COLORS ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GOLD = (218, 165, 32)
DARK_GOLD = (139, 101, 8)
GRAY = (160, 160, 160)

# ---------------------------------------------------------
# FONTS SETUP
# ---------------------------------------------------------
try:
    font_title = pygame.font.Font(FONT_FILE, 32)       # Para sa malaking CREDITS
    font_header = pygame.font.Font(FONT_FILE, 14)      # Para sa DEVELOPERS, ART & DESIGN, etc.
    font_content = pygame.font.Font(FONT_FILE, 12)     # Para sa Engkantadiks Team
    font_footer = pygame.font.Font(FONT_FILE, 16)      # Para sa SALAMAT SA PAGLARO!
except Exception:
    # Fallback system font kung wala pa ang ttf file
    font_title = pygame.font.SysFont('arial', 40, bold=True)
    font_header = pygame.font.SysFont('arial', 18, bold=True)
    font_content = pygame.font.SysFont('arial', 16)
    font_footer = pygame.font.SysFont('arial', 22, bold=True)

# ---------------------------------------------------------
# BACKGROUND SETUP
# ---------------------------------------------------------
try:
    # Subukang i-load ang credits background image mo
    BACKGROUND_IMG = pygame.image.load("bgs/credits_bg.png").convert()
    BACKGROUND_IMG = pygame.transform.scale(BACKGROUND_IMG, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    # Fallback: Gumawa ng simpleng gabi/dark gradient surface kung wala pa ang image file
    BACKGROUND_IMG = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    for y in range(SCREEN_HEIGHT):
        # Mula sa dark navy blue pababa sa medyo itim
        color_val = max(0, 20 - int(y * 0.03))
        pygame.draw.line(BACKGROUND_IMG, (10, 12, 20 + color_val), (0, y), (SCREEN_WIDTH, y))
    
    # Magdagdag ng ilang simpleng pixel stars para sa gabi vibe
    import random
    random.seed(42) # Para permanenteng nakaposisyon ang mga bituin
    for _ in range(50):
        sx = random.randint(0, SCREEN_WIDTH)
        sy = random.randint(0, SCREEN_HEIGHT // 2)
        pygame.draw.rect(BACKGROUND_IMG, (200, 200, 255), (sx, sy, 2, 2))

# ---------------------------------------------------------
# HELPER FUNCTION FOR CENTERED TEXT WITH DROPSHADOW
# ---------------------------------------------------------
def draw_centered_text_shadow(surface, text, font, color, center_y, shadow_offset=(3, 3)):
    """Nagdo-draw ng text na awtomatikong naka-center sa X axis at may shadow."""
    # Render shadow
    shadow_surf = font.render(text, True, BLACK)
    shadow_rect = shadow_surf.get_rect(center=(SCREEN_WIDTH // 2 + shadow_offset[0], center_y + shadow_offset[1]))
    surface.blit(shadow_surf, shadow_rect)
    
    # Render main text
    main_surf = font.render(text, True, color)
    main_rect = main_surf.get_rect(center=(SCREEN_WIDTH // 2, center_y))
    surface.blit(main_surf, main_rect)

# ---------------------------------------------------------
# BACK BUTTON CONFIGURATION
# ---------------------------------------------------------
# Nilagay sa gitna sa pinaka-ibaba at tinaasan nang konti para iwas sagad
back_btn_rect = pygame.Rect((SCREEN_WIDTH // 2) - 100, 580, 200, 45)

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
                running = False 

    # =========================================================
    # RENDER SCREEN
    # =========================================================
    # Draw ang background image o star gradient
    screen.blit(BACKGROUND_IMG, (0, 0))

    # --- 1. MAIN TITLE ---
    draw_centered_text_shadow(screen, "CREDITS", font_title, GOLD, 100)

    # --- 2. DEVELOPERS SECTION ---
    draw_centered_text_shadow(screen, "DEVELOPERS", font_header, GOLD, 200)
    draw_centered_text_shadow(screen, "Engkantadiks Team", font_content, WHITE, 235)

    # --- 3. ART & DESIGN SECTION ---
    draw_centered_text_shadow(screen, "ART & DESIGN", font_header, GOLD, 300)
    draw_centered_text_shadow(screen, "Engkantadiks Team", font_content, WHITE, 335)

    # --- 4. MUSIC & SOUND SECTION ---
    draw_centered_text_shadow(screen, "MUSIC & SOUND", font_header, GOLD, 400)
    draw_centered_text_shadow(screen, "Engkantadiks Team", font_content, WHITE, 435)

    # --- 5. FOOTER MESSAGE ---
    draw_centered_text_shadow(screen, "SALAMAT SA PAGLARO!", font_footer, GOLD, 510)


    # =========================================================
    # BACK BUTTON RENDER
    # =========================================================
    btn_hover = back_btn_rect.collidepoint(mouse_pos)
    hovering_button = hovering_button or btn_hover
    btn_col = GOLD if btn_hover else DARK_GOLD

    # Translucent o solid black box para sa button background
    pygame.draw.rect(screen, (15, 12, 10), back_btn_rect, border_radius=6)
    pygame.draw.rect(screen, btn_col, back_btn_rect, 3, border_radius=6)
    
    b_text = font_header.render("< BACK", True, btn_col)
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