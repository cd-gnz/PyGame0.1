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
pygame.display.set_caption("Engkantadiks Fighter - Story Screen")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GOLD = (243, 207, 138)
BUTTON_RED = (120, 20, 20)
STORY_TEXT_COLOR = (45, 30, 15)  
CONTINUE_COLOR = (90, 75, 60)    

# ---------------------------------------------------------
# LOAD ASSETS
# ---------------------------------------------------------
try:
    BACKGROUND = pygame.image.load("bgs/storyscreenbg.png").convert()
    BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    print("Warning: bgs/storyscreenbg.png not found! Using fallback dark surface.")
    BACKGROUND = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    BACKGROUND.fill((20, 15, 10))

# ---------------------------------------------------------
# FONTS SETUP
# ---------------------------------------------------------
try:
    font_story = pygame.font.SysFont('georgia', 22, bold=True) 
    font_tap = pygame.font.SysFont('georgia', 15, italic=True)
    font_btn = pygame.font.Font("PressStart2P-Regular.ttf", 10) # Maliit na pixel font para sa button text
except Exception:
    font_story = pygame.font.SysFont('serif', 20, bold=True)
    font_tap = pygame.font.SysFont('arial', 14, italic=True)
    font_btn = pygame.font.SysFont('arial', 12, bold=True)

# ---------------------------------------------------------
# EXACTLY 3 PAGES STORY DATA
# ---------------------------------------------------------
# Pinagsama-sama ang mga talata para saktong 3 pahina lang ang ma-occupy
story_pages = [
    # PAGE 1: Ang Panimula at ang Pagkawala ng Tradisyon
    "Noong unang panahon, payapa ang mga baryo sa Pilipinas dahil pinoprotektahan ito ng mga albularyo at mahiwagang tagapagbantay.\n\n"
    "Ngunit habang lumilipas ang panahon, unti-unting nakalimutan ng mga tao ang mga alamat at ritwal laban sa mga Engkanto.\n\n"
    "Hindi na naniniwala ang mga kabataan sa mga sinaunang nilalang. Nawala ang mga sagradong ritwal. At humina ang proteksyong bumabalot sa buong baryo.",
    
    # PAGE 2: Ang Pagbabalik ng mga Nilalang ng Dilim
    "Unti-unting nabalot ng takot ang buong baryo. Dahil dito, muling nagising ang mga nilalang ng dilim:\n\n"
    "- Ang Aswang ay muling gumagala sa gabi.\n"
    "- Ang Tikbalang ay inililigaw ang mga manlalakbay.\n"
    "- Ang Higanteng Datu ay nagdudulot ng takot sa buong bayan.\n"
    "- At ang Manananggal ay muling lumilipad sa ilalim ng pulang buwan.",
    
    # PAGE 3: Ang Patawag sa Tagapagligtas at Babala
    "Ngayon, ikaw ang napiling tagapagligtas ng baryo.\n\n"
    "Gamit ang mahiwagang Bayong at mga sagradong sangkap, kailangan mong gumawa ng tamang gayuma upang talunin ang mga Engkanto.\n\n"
    "Ngunit mag-ingat... Tatlong pagkakamali lamang at babagsak ang baryo sa kadiliman.\n\n"
    "Handa ka na bang harapin ang mga nilalang ng dilim?"
]

current_page = 0
total_pages = len(story_pages)

# ---------------------------------------------------------
# UI INTERFACE POSITIONING (PAGILID DESIGN)
# ---------------------------------------------------------
# Naka-align sa kaliwa (X=50) para litaw ang artwork sa kanan gaya ng mockup mo
paper_rect = pygame.Rect(50, 50, 540, 580)

# Mas malapad nang kaunti ang button para magkasya ang "START GAME" sa Page 3
btn_w, btn_h = 160, 45
next_btn_rect = pygame.Rect(paper_rect.right - btn_w - 40, paper_rect.bottom - btn_h - 30, btn_w, btn_h)

# ---------------------------------------------------------
# HELPER WRAPPING FUNCTION
# ---------------------------------------------------------
def render_wrapped_text(surface, text, font, color, x, y, max_width, line_spacing=32):
    """Awtomatikong naghahati ng mahabang talata at rumerender nang maayos gamit ang spacing."""
    lines = text.split('\n')
    current_y = y
    
    for line in lines:
        if line == "":  # Kung may double newline (\n\n), mag-iwan ng saktong space sa pagitan ng paragraph
            current_y += 15
            continue
            
        words = line.split(' ')
        current_line = ""
        
        for word in words:
            test_line = current_line + word + " "
            if font.size(test_line)[0] < max_width:
                current_line = test_line
            else:
                text_surf = font.render(current_line, True, color)
                surface.blit(text_surf, (x, current_y))
                current_line = word + " "
                current_y += line_spacing
                
        if current_line:
            text_surf = font.render(current_line, True, color)
            surface.blit(text_surf, (x, current_y))
            current_y += line_spacing
            
    return current_y

# ---------------------------------------------------------
# MAIN GAME LOOP
# ---------------------------------------------------------
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    hover_next = next_btn_rect.collidepoint(mouse_pos)
    
    # Cursor feedback handler
    if hover_next:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
    
    # Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse click
                # Kung pinindot ang button o ang mismong papel
                if hover_next or paper_rect.collidepoint(mouse_pos):
                    if current_page < total_pages - 1:
                        current_page += 1
                    else:
                        # Pagkatapos ng Page 3, papasok na sa gameplay
                        print("Transitioning to the main gameplay loop...")
                        running = False 

    # 1. Draw Background Image
    screen.blit(BACKGROUND, (0, 0))

    # 2. Draw Pagilid Paper/Scroll Area
    # Shadow
    pygame.draw.rect(screen, (30, 20, 15), (paper_rect.x + 6, paper_rect.y + 6, paper_rect.width, paper_rect.height), border_radius=12)
    # Main Parchment Paper
    pygame.draw.rect(screen, (240, 222, 192), paper_rect, border_radius=12)
    # Borders
    pygame.draw.rect(screen, (160, 130, 95), paper_rect, 4, border_radius=12)

    # 3. Render CURRENT PAGE Story Content
    start_x = paper_rect.x + 45
    start_y = paper_rect.y + 50
    max_text_width = paper_rect.width - 90  

    active_text = story_pages[current_page]
    render_wrapped_text(screen, active_text, font_story, STORY_TEXT_COLOR, start_x, start_y, max_text_width)

    

    # 5. Draw Dynamic Styled Button (NEXT or START GAME)
    btn_color = (150, 30, 30) if hover_next else BUTTON_RED
    pygame.draw.rect(screen, btn_color, next_btn_rect, border_radius=6)
    pygame.draw.rect(screen, GOLD, next_btn_rect, 2, border_radius=6)
    
    # Baguhin ang label: "NEXT" kapag may pahina pa, "START" naman kapag nasa huling pahina na
    button_label = "START GAME" if current_page == total_pages - 1 else "NEXT"
    
    btn_text_surf = font_btn.render(button_label, True, GOLD)
    btn_text_rect = btn_text_surf.get_rect(center=next_btn_rect.center)
    screen.blit(btn_text_surf, btn_text_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()