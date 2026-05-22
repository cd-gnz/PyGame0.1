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
pygame.display.set_caption("Engkantadiks Fighter - Main Menu")

clock = pygame.time.Clock()

# Colors
GOLD = (243, 207, 138)
DARK_GOLD = (166, 124, 0)
BUTTON_RED = (120, 20, 20)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Audio & State Variables (Placeholder indicators)
music_enabled = True
sound_enabled = True

# ---------------------------------------------------------
# LOAD ASSETS
# ---------------------------------------------------------
try:
    BACKGROUND = pygame.image.load("bgs/mainmenubg.png").convert()
    BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    print("Warning: bgs/mainmenubg.png not found! Using fallback dark surface.")
    BACKGROUND = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    BACKGROUND.fill((15, 25, 15)) 

try:
    BTN_TEXTURE = pygame.image.load("button_border.png").convert_alpha()
    BTN_TEXTURE = pygame.transform.scale(BTN_TEXTURE, (320, 60))
except FileNotFoundError:
    BTN_TEXTURE = None

# ---------------------------------------------------------
# RETRO PIXEL FONTS SETUP
# ---------------------------------------------------------
FONT_FILE = "PressStart2P-Regular.ttf"

try:
    font_title = pygame.font.Font(FONT_FILE, 40)  
    font_sub = pygame.font.Font(FONT_FILE, 18)    
    font_btn = pygame.font.Font(FONT_FILE, 11)    # Binago sa 11 para eksaktong magkasya ang teksto
except FileNotFoundError:
    print(f"Could not find '{FONT_FILE}'. Falling back to system fonts.")
    font_title = pygame.font.SysFont('georgia', 70, bold=True)
    font_sub = pygame.font.SysFont('georgia', 28)
    font_btn = pygame.font.SysFont('arial', 20, bold=True)

# ---------------------------------------------------------
# UI BUTTON RECTANGLES (ALIGNED RIGHT)
# ---------------------------------------------------------
# Naka-set sa +200 para lalong mausog pakanan at lumayo sa tabi ng karakter
btn_w, btn_h = 320, 60
buttons_right_x = (SCREEN_WIDTH // 2) + 200 

btn_start_rect = pygame.Rect(buttons_right_x - (btn_w // 2), 260, btn_w, btn_h)
btn_how_rect   = pygame.Rect(buttons_right_x - (btn_w // 2), 340, btn_w, btn_h)
btn_cred_rect  = pygame.Rect(buttons_right_x - (btn_w // 2), 420, btn_w, btn_h)
btn_exit_rect  = pygame.Rect(buttons_right_x - (btn_w // 2), 500, btn_w, btn_h)

# Corner Control Widgets (Music at Sound sa kaliwa, Settings sa kanan)
btn_music_rect = pygame.Rect(25, 25, 50, 50)
btn_sound_rect = pygame.Rect(90, 25, 50, 50)
btn_gear_rect  = pygame.Rect(SCREEN_WIDTH - 75, 25, 50, 50)

# ---------------------------------------------------------
# HELPER DRAWING FUNCTIONS
# ---------------------------------------------------------
def draw_pixel_text_with_shadow(surface, text, font, color, center_pos):
    """Nagdodrowing ng teksto na may solid black background shadow."""
    shadow_surf = font.render(text, False, BLACK)
    shadow_rect = shadow_surf.get_rect(center=(center_pos[0] + 3, center_pos[1] + 3))
    surface.blit(shadow_surf, shadow_rect)
    
    text_surf = font.render(text, False, color)
    text_rect = text_surf.get_rect(center=center_pos)
    surface.blit(text_surf, text_rect)

def draw_menu_button(surface, rect, text, is_hovered):
    """Nagdodrowing ng styled menu button."""
    if BTN_TEXTURE:
        surface.blit(BTN_TEXTURE, rect.topleft)
        if is_hovered:
            glow = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            glow.fill((255, 255, 255, 35))
            surface.blit(glow, rect.topleft)
    else:
        color = (160, 35, 35) if is_hovered else BUTTON_RED
        pygame.draw.rect(surface, color, rect, border_radius=6)
        pygame.draw.rect(surface, GOLD, rect, 2, border_radius=6)

    text_surf = font_btn.render(text, False, GOLD)
    text_rect = text_surf.get_rect(center=rect.center)
    surface.blit(text_surf, text_rect)

# ---------------------------------------------------------
# VECTOR CONTROLS DRAWING ENGINES
# ---------------------------------------------------------
def draw_music_icon(surface, rect, is_hovered, active):
    """Nagdodrowing ng magandang Musical Note icon gamit ang geometry code."""
    bg_color = (60, 50, 40) if is_hovered else (40, 30, 20)
    pygame.draw.rect(surface, bg_color, rect, border_radius=6)
    pygame.draw.rect(surface, GOLD, rect, 2, border_radius=6)
    
    color = GOLD if active else (100, 90, 80)
    cx, cy = rect.centerx, rect.centery
    
    pygame.draw.circle(surface, color, (cx - 4, cy + 6), 5)
    pygame.draw.rect(surface, color, (cx, cy - 8, 3, 15))
    pygame.draw.rect(surface, color, (cx, cy - 8, 8, 3))
    
    if not active: 
        pygame.draw.line(surface, (200, 40, 40), (rect.left + 8, rect.top + 8), (rect.right - 8, rect.bottom - 8), 3)

def draw_sound_icon(surface, rect, is_hovered, active):
    """Nagdodrowing ng Speaker/Sound Effects icon."""
    bg_color = (60, 50, 40) if is_hovered else (40, 30, 20)
    pygame.draw.rect(surface, bg_color, rect, border_radius=6)
    pygame.draw.rect(surface, GOLD, rect, 2, border_radius=6)
    
    color = GOLD if active else (100, 90, 80)
    cx, cy = rect.centerx, rect.centery
    
    pygame.draw.rect(surface, color, (cx - 8, cy - 5, 6, 10))
    points = [(cx - 2, cy - 5), (cx + 4, cy - 10), (cx + 4, cy + 10), (cx - 2, cy + 5)]
    pygame.draw.polygon(surface, color, points)
    
    if active:
        pygame.draw.arc(surface, color, (cx, cy - 6, 10, 12), -1.5, 1.5, 2)
        pygame.draw.arc(surface, color, (cx - 4, cy - 10, 18, 20), -1.5, 1.5, 2)
    else:
        pygame.draw.line(surface, (200, 40, 40), (rect.left + 8, rect.top + 8), (rect.right - 8, rect.bottom - 8), 3)

def draw_gear_icon(surface, rect, is_hovered):
    """Nagdodrowing ng detalyadong Settings Gear mechanical symbol."""
    bg_color = (60, 50, 40) if is_hovered else (40, 30, 20)
    pygame.draw.rect(surface, bg_color, rect, border_radius=6)
    pygame.draw.rect(surface, GOLD, rect, 2, border_radius=6)
    
    cx, cy = rect.centerx, rect.centery
    
    pygame.draw.circle(surface, GOLD, (cx, cy), 9, 3)
    pygame.draw.circle(surface, GOLD, (cx, cy), 2)
    
    for i in range(8):
        import math
        angle = i * (math.pi / 4)
        tx = int(cx + math.cos(angle) * 11)
        ty = int(cy + math.sin(angle) * 11)
        pygame.draw.circle(surface, GOLD, (tx, ty), 3)

# ---------------------------------------------------------
# MAIN GAME LOOP
# ---------------------------------------------------------
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    
    # 1. Check screen collisions (Dapat laging nauuna ito)
    hover_start = btn_start_rect.collidepoint(mouse_pos)
    hover_how   = btn_how_rect.collidepoint(mouse_pos)
    hover_cred  = btn_cred_rect.collidepoint(mouse_pos)
    hover_exit  = btn_exit_rect.collidepoint(mouse_pos)
    hover_music = btn_music_rect.collidepoint(mouse_pos)
    hover_sound = btn_sound_rect.collidepoint(mouse_pos)
    hover_gear  = btn_gear_rect.collidepoint(mouse_pos)

    # 2. Mouse Hand Cursor updates
    if (hover_start or hover_how or hover_cred or hover_exit or 
        hover_music or hover_sound or hover_gear):
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    # 3. Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse click handlers
                if hover_start:
                    print("Transitioning to Loading Core...")
                elif hover_how:
                    print("Opening Help Frame...")
                elif hover_cred:
                    print("Opening Credits Canvas...")
                elif hover_exit:
                    running = False
                elif hover_music:
                    music_enabled = not music_enabled
                    print(f"Music toggled: {music_enabled}")
                elif hover_sound:
                    sound_enabled = not sound_enabled
                    print(f"Sound FX toggled: {sound_enabled}")
                elif hover_gear:
                    print("Opening Config Window...")

    # 4. Rendering Pipeline
    screen.blit(BACKGROUND, (0, 0))

    # Ang pamagat ay perpektong naka-center sa buong window frame
    title_center_x = SCREEN_WIDTH // 2
    draw_pixel_text_with_shadow(screen, "ENGKANTADIKS", font_title, GOLD, (title_center_x, 110))
    draw_pixel_text_with_shadow(screen, "— FIGHTER —", font_sub, GOLD, (title_center_x, 170))

    # Draw Game Interface Selection Links
    draw_menu_button(screen, btn_start_rect, "START GAME", hover_start)
    draw_menu_button(screen, btn_how_rect, "HOW TO PLAY", hover_how)
    draw_menu_button(screen, btn_cred_rect, "CREDITS", hover_cred)
    draw_menu_button(screen, btn_exit_rect, "EXIT", hover_exit)

    # Draw Custom High-Fidelity Corner Controls
    draw_music_icon(screen, btn_music_rect, hover_music, music_enabled)
    draw_sound_icon(screen, btn_sound_rect, hover_sound, sound_enabled)
    draw_gear_icon(screen, btn_gear_rect, hover_gear)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()