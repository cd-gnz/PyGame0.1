import sys
import pygame

# Initialize Pygame
pygame.init()

# ---------------------------------------------------------
# CONSTANTS & SETUP
# ---------------------------------------------------------
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 682  # Keeps the aspect ratio of the original image
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Victory Screen")

clock = pygame.time.Clock()

# Colors
COLOR_GOLD = (212, 163, 89)
COLOR_WHITE = (240, 240, 240)

# ---------------------------------------------------------
# LOAD ASSETS
# ---------------------------------------------------------
# Load Background Image
try:
    BACKGROUND = pygame.image.load("bgs/panalobg.png").convert()
    BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    print("Warning: bgs/panalobg.png not found! Using fallback solid color.")
    BACKGROUND = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    BACKGROUND.fill((40, 30, 20)) 

# Load Button Textures
try:
    BTN_TEXTURE = pygame.image.load("button_border.png").convert_alpha()
    BTN_TEXTURE = pygame.transform.scale(BTN_TEXTURE, (280, 70))
except FileNotFoundError:
    print("Warning: button_border.png not found! Using default vector shapes.")
    BTN_TEXTURE = None

# ---------------------------------------------------------
# PIXEL FONTS SETUP
# ---------------------------------------------------------
FONT_FILE = "PressStart2P-Regular.ttf" 

try:
    FONT_TITLE = pygame.font.Font(FONT_FILE, 40)       # Fits "PANALO!" perfectly
    FONT_SUBTITLE = pygame.font.Font(FONT_FILE, 16)    # Fits sub-lines cleanly
    FONT_BUTTON = pygame.font.Font(FONT_FILE, 14)      # Fits inside buttons
except FileNotFoundError:
    print(f"Could not find '{FONT_FILE}'. Falling back to sharp system font.")
    FONT_TITLE = pygame.font.SysFont("couriernew", 72, bold=True)
    FONT_SUBTITLE = pygame.font.SysFont("couriernew", 24, bold=True)
    FONT_BUTTON = pygame.font.SysFont("couriernew", 20, bold=True)

# ---------------------------------------------------------
# BUTTON DEFINITIONS (Naka-center na sa X-axis)
# ---------------------------------------------------------
# Lapad ng button = 280. Para makuha ang gitna: (1024 // 2) - (280 // 2) = 512 - 140 = 372
button_width = 280
button_height = 70
button_x = (SCREEN_WIDTH // 2) - (button_width // 2)
button_y = 540  # Tamang taas mula sa ibaba

menu_btn_rect = pygame.Rect(button_x, button_y, button_width, button_height)

# ---------------------------------------------------------
# HELPER DRAWING FUNCTIONS
# ---------------------------------------------------------
def draw_pixel_text_with_shadow(surface, text, font, color, center_pos):
    """Nagdodrowing ng text na may itim na shadow sa likod."""
    # 1. Render shadow (Black color offset by 3 pixels)
    shadow_surf = font.render(text, False, (0, 0, 0))
    shadow_rect = shadow_surf.get_rect(center=(center_pos[0] + 3, center_pos[1] + 3))
    surface.blit(shadow_surf, shadow_rect)
    
    # 2. Render core text on top
    text_surf = font.render(text, False, color)
    text_rect = text_surf.get_rect(center=center_pos)
    surface.blit(text_surf, text_rect)

def draw_button(surface, rect, text, is_hovered):
    """Draws a styled button with text."""
    if BTN_TEXTURE:
        surface.blit(BTN_TEXTURE, rect.topleft)
        if is_hovered:
            glow = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            glow.fill((255, 255, 255, 30)) 
            surface.blit(glow, rect.topleft)
    else:
        color = (80, 70, 50) if is_hovered else (50, 40, 30)
        pygame.draw.rect(surface, color, rect, border_radius=5)
        pygame.draw.rect(surface, COLOR_GOLD, rect, 2, border_radius=5)

    # Render pixel text for buttons
    text_surf = FONT_BUTTON.render(text, False, COLOR_GOLD)
    text_rect = text_surf.get_rect(center=rect.center)
    surface.blit(text_surf, text_rect)

# ---------------------------------------------------------
# MAIN GAME LOOP
# ---------------------------------------------------------
running = True
while running:
    # 1. Get Mouse Position
    mouse_pos = pygame.mouse.get_pos()
    
    # 2. Check hovers
    hover_menu = menu_btn_rect.collidepoint(mouse_pos)

    # 3. Dynamic Hand Cursor Context
    if hover_menu:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    # 4. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                if hover_menu:
                    print("Returning to Main Menu...")

    # 5. Drawing / Rendering
    # Display Background image layout
    screen.blit(BACKGROUND, (0, 0))

    # Drop-shadow headers and descriptors
    draw_pixel_text_with_shadow(screen, "PANALO!", FONT_TITLE, COLOR_GOLD, (SCREEN_WIDTH // 2, 180))
    draw_pixel_text_with_shadow(screen, "Natalo mo ang mga Engkanto at", FONT_SUBTITLE, COLOR_WHITE, (SCREEN_WIDTH // 2, 250))
    draw_pixel_text_with_shadow(screen, "nailigtas ang baryo!", FONT_SUBTITLE, COLOR_WHITE, (SCREEN_WIDTH // 2, 300))

    # Binago ang string papuntang "MAIN MENU" para magkasya sa button size mo
    draw_button(screen, menu_btn_rect, "BACK TO MAIN MENU", hover_menu)

    # Update Display frames
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()