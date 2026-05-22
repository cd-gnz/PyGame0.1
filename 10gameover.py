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
pygame.display.set_caption("Game Over Screen")

clock = pygame.time.Clock()

# Colors (Adjusted for the Game Over theme)
COLOR_RED_TEXT = (190, 40, 40) # A blood-red color for "GAME OVER"
COLOR_GRAY_SUBTITLE = (180, 180, 180) # Dark gray/white for subtitle
COLOR_GOLD_BTN = (212, 163, 89) # Keep the gold for the button text

# ---------------------------------------------------------
# LOAD ASSETS
# ---------------------------------------------------------
# 1. Load the new Dark Background Image
try:
    BACKGROUND = pygame.image.load("bgs/talobg.png").convert()
    BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    print("Warning: bgs/talobg.png not found! Using fallback dark color.")
    BACKGROUND = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    BACKGROUND.fill((15, 10, 10)) # Very dark gray/black

# 2. Load Button Textures (Same textures as before, or create a red version)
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
    FONT_TITLE = pygame.font.Font(FONT_FILE, 48)       # Keep "GAME OVER" nice and big
    FONT_SUBTITLE = pygame.font.Font(FONT_FILE, 16)    # Crisp for tagalog text
    FONT_BUTTON = pygame.font.Font(FONT_FILE, 14)      # Classic retro button font
except FileNotFoundError:
    print(f"Could not find '{FONT_FILE}'. Falling back to sharp system font.")
    FONT_TITLE = pygame.font.SysFont("couriernew", 72, bold=True)
    FONT_SUBTITLE = pygame.font.SysFont("couriernew", 24, bold=True)
    FONT_BUTTON = pygame.font.SysFont("couriernew", 20, bold=True)

# ---------------------------------------------------------
# BUTTON DEFINITIONS (Adjusted for 1 center button)
# ---------------------------------------------------------
# We define one large button perfectly centered at the bottom
btn_width = 280
btn_height = 70
try_again_rect = pygame.Rect((SCREEN_WIDTH // 2) - (btn_width // 2), 550, btn_width, btn_height)

# ---------------------------------------------------------
# HELPER DRAWING FUNCTIONS
# ---------------------------------------------------------
def draw_pixel_text_with_shadow(surface, text, font, color, center_pos):
    """Nagdodrowing ng text na may itim na shadow sa likod."""
    # 1. Render shadow (Black color offset by 3 pixels for readability on dark BG)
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
            glow.fill((255, 255, 255, 30)) # Slight white sheen
            surface.blit(glow, rect.topleft)
    else:
        # Fallback shapes if texture is missing
        color = (120, 50, 50) if is_hovered else (80, 30, 30) # Redder hues for Game Over
        pygame.draw.rect(surface, color, rect, border_radius=5)
        pygame.draw.rect(surface, COLOR_GOLD_BTN, rect, 2, border_radius=5)

    # Render pixel text for buttons
    text_surf = FONT_BUTTON.render(text, False, COLOR_GOLD_BTN)
    text_rect = text_surf.get_rect(center=rect.center)
    surface.blit(text_surf, text_rect)

# ---------------------------------------------------------
# MAIN GAME LOOP
# ---------------------------------------------------------
running = True
while running:
    # 1. Get Mouse Position
    mouse_pos = pygame.mouse.get_pos()
    
    # 2. Check hover for the single button
    hover_btn = try_again_rect.collidepoint(mouse_pos)

    # 3. Dynamic Hand Cursor Context
    if hover_btn:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    # 4. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                if hover_btn:
                    print("Try Again Clicked! (Restarting Level...)")
                    # Add your restart level or character death reset logic here

    # 5. Drawing / Rendering
    # Display the Dark Background image layout
    screen.blit(BACKGROUND, (0, 0))

    # Drop-shadow headers and descriptors using new text and red colors
    draw_pixel_text_with_shadow(screen, "GAME OVER", FONT_TITLE, COLOR_RED_TEXT, (SCREEN_WIDTH // 2, 140))
    draw_pixel_text_with_shadow(screen, "Naubos ang iyong pagkakataon...", FONT_SUBTITLE, COLOR_GRAY_SUBTITLE, (SCREEN_WIDTH // 2, 250))
    draw_pixel_text_with_shadow(screen, "Binalot ng dilim ang baryo.", FONT_SUBTITLE, COLOR_GRAY_SUBTITLE, (SCREEN_WIDTH // 2, 300))

    # Draw the single center UI Button
    draw_button(screen, try_again_rect, "TRY AGAIN", hover_btn)

    # Update Display frames
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()