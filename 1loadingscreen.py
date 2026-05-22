import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen Dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Engkantadiks Fighter")

# Colors
GOLD = (243, 207, 138)
DARK_GOLD = (166, 124, 0)
GREEN_BAR = (109, 179, 63)
BUTTON_RED = (120, 20, 20)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# ---------------------------------------------------------
# RETRO PIXEL FONTS SETUP
# ---------------------------------------------------------
FONT_FILE = "PressStart2P-Regular.ttf"

try:
    font_main = pygame.font.Font(FONT_FILE, 36) # Ginawang 36 para magkasya ang malapad na "ENGKANTADIKS"
    font_sub = pygame.font.Font(FONT_FILE, 16)  # Swak para sa "Loading...", sub-titles, at %
    font_btn = pygame.font.Font(FONT_FILE, 12)  # Tamang sukat para magkasya sa loob ng button box
except FileNotFoundError:
    print(f"Could not find '{FONT_FILE}'. Falling back to system font.")
    font_main = pygame.font.SysFont('georgia', 80, bold=True)
    font_sub = pygame.font.SysFont('georgia', 30)
    font_btn = pygame.font.SysFont('arial', 22, bold=True)

# --- LOAD BACKGROUND ---
try:
    bg_image = pygame.image.load('bgs/loadingscreenbg.png').convert()
    bg_image = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    print("Warning: 'bgs/loadingscreenbg.png' not found! Using fallback green-dark surface.")
    bg_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    bg_image.fill((10, 20, 10)) 

# ---------------------------------------------------------
# HELPER DRAWING FUNCTIONS
# ---------------------------------------------------------
def draw_pixel_text_with_shadow(surface, text, font, color, center_pos):
    """Nagdodrowing ng text na may itim na shadow sa likod para sa pixel rendering."""
    # 1. Render shadow (Itim, naka-offset ng 2 pixels pababa at pakanan)
    shadow_surf = font.render(text, False, BLACK)
    shadow_rect = shadow_surf.get_rect(center=(center_pos[0] + 2, center_pos[1] + 2))
    surface.blit(shadow_surf, shadow_rect)
    
    # 2. Render core text sa ibabaw
    text_surf = font.render(text, False, color)
    text_rect = text_surf.get_rect(center=center_pos)
    surface.blit(text_surf, text_rect)

def draw_next_button(x, y, w, h):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    
    # Hover conditional statement
    is_hovered = x + w > mouse[0] > x and y + h > mouse[1] > y
    color = (180, 30, 30) if is_hovered else BUTTON_RED
    
    # Dynamic hand cursor context
    if is_hovered:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
    
    # Draw Button Box
    pygame.draw.rect(screen, color, (x, y, w, h), border_radius=8)
    pygame.draw.rect(screen, GOLD, (x, y, w, h), 3, border_radius=8)
    
    # Text on Button (Naka-set sa False ang anti-aliasing para malinaw ang pixel font)
    btn_text = font_btn.render("NEXT >>", False, WHITE)
    text_rect = btn_text.get_rect(center=(x + w//2, y + h//2))
    screen.blit(btn_text, text_rect)
    
    # Logic for clicking
    if is_hovered and click[0] == 1:
        print("Transitioning to Main Game...")
        # Add your scene change here

# Main Loop Variables
progress_val = 0
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 1. Draw Background Image
    screen.blit(bg_image, (0, 0))
    
    # 2. Draw Title Logo using Shadow Helper
    draw_pixel_text_with_shadow(screen, "ENGKANTADIKS", font_main, GOLD, (SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
    draw_pixel_text_with_shadow(screen, "— FIGHTER —", font_sub, GOLD, (SCREEN_WIDTH//2, SCREEN_HEIGHT//3 + 55))

    # 3. Loading Logic
    if progress_val < 100:
        progress_val += 0.5  # Controls loading speed
        
        # Draw "Loading..." text with shadow helper
        draw_pixel_text_with_shadow(screen, "Loading...", font_sub, WHITE, (SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50))

        # Progress Bar Container (Outline)
        bar_w, bar_h = 400, 30
        bar_x, bar_y = (SCREEN_WIDTH - bar_w) // 2, SCREEN_HEIGHT // 2 + 90
        pygame.draw.rect(screen, BLACK, (bar_x, bar_y, bar_w, bar_h))
        pygame.draw.rect(screen, DARK_GOLD, (bar_x, bar_y, bar_w, bar_h), 2)

        # The Progress Bar Fill
        fill_width = int((progress_val / 100) * (bar_w - 10))
        if fill_width > 0:
            pygame.draw.rect(screen, GREEN_BAR, (bar_x + 5, bar_y + 5, fill_width, bar_h - 10))

        # Percentage Text with shadow helper
        draw_pixel_text_with_shadow(screen, f"{int(progress_val)}%", font_sub, GOLD, (SCREEN_WIDTH//2, bar_y + 50))
    
    else:
        # 4. Show NEXT button when 100% is reached
        draw_next_button(SCREEN_WIDTH - 180, SCREEN_HEIGHT - 80, 140, 50)

    pygame.display.flip()
    clock.tick(60)