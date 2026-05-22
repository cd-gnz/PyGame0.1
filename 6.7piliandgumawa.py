import sys
import pygame
import random  # Ginagamit para sa magic effects at bubbles

# Initialize Pygame
pygame.init()

# ---------------------------------------------------------
# CONSTANTS & SETUP
# ---------------------------------------------------------
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 682  
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Engkantadiks Fighter - Albularyo Crafting System")

clock = pygame.time.Clock()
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
RED = (220, 40, 40)
GREEN = (40, 220, 40)

# ---------------------------------------------------------
# FONTS SETUP
# ---------------------------------------------------------
try:
    font_large = pygame.font.Font(FONT_FILE, 16)      
    font_medium = pygame.font.Font(FONT_FILE, 11)     
    font_small = pygame.font.Font(FONT_FILE, 8)       
except Exception:
    font_large = pygame.font.SysFont('arial', 20, bold=True)
    font_medium = pygame.font.SysFont('arial', 13, bold=True)
    font_small = pygame.font.SysFont('arial', 10, bold=True)

# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------
def load_and_scale(path, size, fallback_color=(30, 30, 30)):
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, size)
    except FileNotFoundError:
        surf = pygame.Surface(size)
        surf.fill(fallback_color)
        return surf

def draw_text_with_shadow(surface, text, font, color, center_pos, offset=(2, 2)):
    """Nagre-render ng text na may itim na drop shadow para sa pixel art graphics."""
    # 1. Render at Blit ng Shadow (Itim)
    shadow_surf = font.render(text, True, BLACK)
    shadow_rect = shadow_surf.get_rect(center=(center_pos[0] + offset[0], center_pos[1] + offset[1]))
    surface.blit(shadow_surf, shadow_rect)
    
    # 2. Render at Blit ng Pangunahing Kulay
    main_surf = font.render(text, True, color)
    main_rect = main_surf.get_rect(center=center_pos)
    surface.blit(main_surf, main_rect)

# --- MGA BACKGROUND IMAGES ---
BACKGROUND_BATTLE = load_and_scale("bgs/5bsbg.png", (SCREEN_WIDTH, SCREEN_HEIGHT))
BACKGROUND_BAYONG = load_and_scale("bgs/bayong.png", (SCREEN_WIDTH, SCREEN_HEIGHT), fallback_color=(20, 14, 10))
BACKGROUND_POT_CRAFT = load_and_scale("bgs/cauldron_pot.png", (SCREEN_WIDTH, SCREEN_HEIGHT), fallback_color=(15, 12, 10))

# --- PLAYER AT MGA ENEMY ---
PLAYER_AVATAR = load_and_scale("bgs/albularyo.png", (90, 90))
HEART_IMG = load_and_scale("bgs/heart.png", (18, 18), RED)

ASWANG_IMG = load_and_scale("bgs/aswang_crop.png", (500, 420))
TIKBALANG_IMG = load_and_scale("bgs/tikbalang_crop.png", (500, 420))
HIGANTE_IMG = load_and_scale("bgs/higante_crop.png", (500, 420))
MANANANGGAL_IMG = load_and_scale("bgs/manananggal_crop.png", (500, 420))

# --- INGREDIENTS ---
ALL_INGREDIENTS = [
    "Bawang", "Holy Water", "Asin", "Agimat", 
    "Ginintuang Itlog", "Pawis ni Satanas", "Luha ng Diyosa", "Buntot ng Sigbin"
]

ING_IMAGES = {}
for ing in ALL_INGREDIENTS:
    filename = f"ingredients/{ing.lower()}.png"
    ING_IMAGES[ing] = load_and_scale(filename, (60, 60), fallback_color=(80, 50, 40))

CAULDRON_IMG = load_and_scale("ingredients/cauldron.png", (120, 120), fallback_color=(40, 40, 45))
POTION_SUCCESS_IMG = load_and_scale("ingredients/potion_success.png", (80, 80), fallback_color=(100, 0, 200))

# ---------------------------------------------------------
# GAME STATES & VARIABLES
# ---------------------------------------------------------
game_state = "BATTLE" 
current_round = 1  
player_hearts = 3  
max_hearts = 3      

rounds_data = {
    1: {"name": "ASWANG", "recipe": ["Holy Water", "Agimat"], "img": ASWANG_IMG},
    2: {"name": "TIKBALANG", "recipe": ["Agimat", "Ginintuang Itlog"], "img": TIKBALANG_IMG},
    3: {"name": "HIGANTENG DATU", "recipe": ["Pawis ni Satanas", "Luha ng Diyosa"], "img": HIGANTE_IMG},
    4: {"name": "MANANANGGAL", "recipe": ["Holy Water", "Buntot ng Sigbin"], "img": MANANANGGAL_IMG}
}

selected_ingredients = []  
craft_result = None  
effect_timer = 0  

# ---------------------------------------------------------
# BUTTON RECTS CONFIGURATION
# ---------------------------------------------------------
next_btn_rect = pygame.Rect(830, 590, 130, 30)      
proceed_btn_rect = pygame.Rect(412, 600, 200, 40)   
gumawa_btn_rect = pygame.Rect(387, 540, 250, 45)    
next_round_btn_rect = pygame.Rect(387, 540, 250, 45)  
try_again_btn_rect = pygame.Rect(387, 540, 250, 45)  

# ---------------------------------------------------------
# MAIN PROGRAM LOOP
# ---------------------------------------------------------
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    hovering_button = False
    effect_timer += 1  

    enemy_name = rounds_data[current_round]["name"]
    correct_recipe = rounds_data[current_round]["recipe"]
    enemy_img = rounds_data[current_round]["img"]

    # =========================================================
    # EVENT PROCESSING
    # =========================================================
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "BATTLE":
                if next_btn_rect.collidepoint(mouse_pos):
                    selected_ingredients = [] 
                    craft_result = None
                    game_state = "BAYONG"

            elif game_state == "BAYONG":
                for idx, ing_name in enumerate(ALL_INGREDIENTS):
                    col = idx % 4
                    row = idx // 4
                    box_rect = pygame.Rect(65 + (col * 230), 180 + (row * 150), 210, 115)
                    
                    if box_rect.collidepoint(mouse_pos):
                        if ing_name in selected_ingredients:
                            selected_ingredients.remove(ing_name)
                        elif len(selected_ingredients) < 2:
                            selected_ingredients.append(ing_name)
                
                if len(selected_ingredients) == 2 and proceed_btn_rect.collidepoint(mouse_pos):
                    game_state = "POT_CRAFT"

            elif game_state == "POT_CRAFT":
                if craft_result is None and gumawa_btn_rect.collidepoint(mouse_pos):
                    if set(selected_ingredients) == set(correct_recipe):
                        craft_result = "TAMA"
                    else:
                        craft_result = "MALI"
                        player_hearts -= 1 

                elif craft_result == "TAMA" and next_round_btn_rect.collidepoint(mouse_pos):
                    if current_round < 4:
                        current_round += 1        
                        selected_ingredients = []
                        craft_result = None
                        game_state = "BATTLE"     
                    else:
                        print("PANALO! NAILIGTAS MO ANG BUONG BAYAN!")
                        running = False

                elif craft_result == "MALI" and try_again_btn_rect.collidepoint(mouse_pos):
                    if player_hearts <= 0:
                        print("GAME OVER!")
                        running = False
                    else:
                        selected_ingredients = []
                        craft_result = None
                        game_state = "BAYONG"  # Babalik sa pagpili ng sangkap sa Bayong

    # =========================================================
    # RENDER SCREEN STATES
    # =========================================================
    
    # --- STATE: BATTLE SCREEN ---
    if game_state == "BATTLE":
        screen.blit(BACKGROUND_BATTLE, (0, 0))
        screen.blit(enemy_img, (480, 150))

        # Enemy UI Overlay
        round_surf = font_medium.render(f"ROUND {current_round}", True, GOLD)
        screen.blit(round_surf, (50, 55))
        name_surf = font_large.render(enemy_name, True, WHITE)
        screen.blit(name_surf, (50, 80))

        # HP Bar
        hp_bar_rect = pygame.Rect(50, 120, 250, 22)
        pygame.draw.rect(screen, HP_BG, hp_bar_rect)
        pygame.draw.rect(screen, UI_BOX_BORDER, hp_bar_rect, 2)
        pygame.draw.rect(screen, HP_GREEN, (52, 122, 246, 18))
        screen.blit(font_medium.render("120 / 120", True, WHITE), (315, 124))

        # Player Box UI Frame
        pygame.draw.rect(screen, UI_BOX_BG, (40, 520, 380, 120), border_radius=6)
        pygame.draw.rect(screen, UI_BOX_BORDER, (40, 520, 380, 120), 3, border_radius=6)
        screen.blit(PLAYER_AVATAR, (55, 535))
        pygame.draw.rect(screen, UI_BOX_BORDER, (55, 535, 90, 90), 2)

        for i in range(player_hearts):
            screen.blit(HEART_IMG, (165 + (i * 24), 540))

        pygame.draw.rect(screen, BLACK, (165, 575, 150, 35))
        pygame.draw.rect(screen, UI_BOX_BORDER, (165, 575, 150, 35), 2)
        heart_counter_str = f"{player_hearts} / {max_hearts}"  
        recipe_surf = font_medium.render(heart_counter_str, True, WHITE)
        screen.blit(recipe_surf, recipe_surf.get_rect(center=(240, 592)))

        # Dialogue Panel
        pygame.draw.rect(screen, UI_BOX_BG, (450, 540, 530, 90), border_radius=6)
        pygame.draw.rect(screen, UI_BOX_BORDER, (450, 540, 530, 90), 3, border_radius=6)
        dial_text = "Piliin ang 2 sangkap sa Bayong!"
        screen.blit(font_small.render(dial_text, True, WHITE), (472, 575))

        btn_hover = next_btn_rect.collidepoint(mouse_pos)
        hovering_button = hovering_button or btn_hover
        btn_col = GOLD if btn_hover else DARK_GOLD
        pygame.draw.rect(screen, BLACK, next_btn_rect)
        pygame.draw.rect(screen, btn_col, next_btn_rect, 2)
        n_text = font_small.render("NEXT >", True, btn_col)
        screen.blit(n_text, n_text.get_rect(center=next_btn_rect.center))

    # --- STATE: BAYONG SCREEN ---
    elif game_state == "BAYONG":
        screen.blit(BACKGROUND_BAYONG, (0, 0)) 
        
        pygame.draw.rect(screen, UI_BOX_BG, (40, 30, 944, 65), border_radius=4)
        pygame.draw.rect(screen, UI_BOX_BORDER, (40, 30, 944, 65), 2, border_radius=4)
        title_surf = font_large.render("BAYONG - PUMILI NG 2 SANGKAP", True, GOLD)
        screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH // 2, 62)))

        for idx, ing_name in enumerate(ALL_INGREDIENTS):
            col = idx % 4
            row = idx // 4
            box_rect = pygame.Rect(65 + (col * 230), 180 + (row * 150), 210, 115)
            
            if ing_name in selected_ingredients:
                bg_col = (60, 45, 30)
                bdr_col = GOLD
            elif box_rect.collidepoint(mouse_pos):
                bg_col = (40, 32, 25)
                bdr_col = WHITE
                hovering_button = True
            else:
                bg_col = UI_BOX_BG
                bdr_col = UI_BOX_BORDER
                
            pygame.draw.rect(screen, bg_col, box_rect, border_radius=6)
            pygame.draw.rect(screen, bdr_col, box_rect, 2, border_radius=6)
            
            screen.blit(ING_IMAGES[ing_name], (box_rect.x + 75, box_rect.y + 15))
            
            ing_surf = font_small.render(ing_name, True, WHITE)
            screen.blit(ing_surf, ing_surf.get_rect(center=(box_rect.centerx, box_rect.y + 95)))

        count_str = f"NAPILI: {len(selected_ingredients)} / 2"
        shadow_surf = font_medium.render(count_str, True, BLACK)
        main_surf = font_medium.render(count_str, True, GOLD)

        screen.blit(shadow_surf, (65 + 2, 560 + 2))
        screen.blit(main_surf, (65, 560))
        
        if len(selected_ingredients) == 2:
            btn_hover = proceed_btn_rect.collidepoint(mouse_pos)
            hovering_button = hovering_button or btn_hover
            p_col = GOLD if btn_hover else DARK_GOLD
            pygame.draw.rect(screen, UI_BOX_BG, proceed_btn_rect, border_radius=4)
            pygame.draw.rect(screen, p_col, proceed_btn_rect, 2, border_radius=4)
            p_text = font_medium.render("PROCEED >", True, p_col)
            screen.blit(p_text, p_text.get_rect(center=proceed_btn_rect.center))

    # --- STATE: GUMAWA NG GAYUMA SCREEN ---
    elif game_state == "POT_CRAFT":
        screen.blit(BACKGROUND_POT_CRAFT, (0, 0))
        
        # 1. SHADOW IMPLEMENTATION: "GUMAWA NG GAYUMA" Title
        draw_text_with_shadow(screen, "PAGHALO NG SANGKAP", font_large, GOLD, (SCREEN_WIDTH // 2, 90))
        
        slot1_rect = pygame.Rect(242, 170, 210, 140)
        slot2_rect = pygame.Rect(572, 170, 210, 140)
        
        # --- SLOT 1 ---
        pygame.draw.rect(screen, UI_BOX_BG, slot1_rect, border_radius=8)
        pygame.draw.rect(screen, UI_BOX_BORDER, slot1_rect, 3, border_radius=8)
        ing1_name = selected_ingredients[0]
        screen.blit(ING_IMAGES[ing1_name], (slot1_rect.centerx - 30, slot1_rect.y + 25))
        s1_surf = font_small.render(ing1_name, True, WHITE)
        screen.blit(s1_surf, s1_surf.get_rect(center=(slot1_rect.centerx, slot1_rect.y + 110)))
        
        plus_surf = font_large.render("+", True, GOLD)
        screen.blit(plus_surf, plus_surf.get_rect(center=(512, 240)))
        
        # --- SLOT 2 ---
        pygame.draw.rect(screen, UI_BOX_BG, slot2_rect, border_radius=8)
        pygame.draw.rect(screen, UI_BOX_BORDER, slot2_rect, 3, border_radius=8)
        ing2_name = selected_ingredients[1]
        screen.blit(ING_IMAGES[ing2_name], (slot2_rect.centerx - 30, slot2_rect.y + 25))
        s2_surf = font_small.render(ing2_name, True, WHITE)
        screen.blit(s2_surf, s2_surf.get_rect(center=(slot2_rect.centerx, slot2_rect.y + 110)))

        # --- CENTRAL POT / CAULDRON AREA ---
        pot_center_x, pot_center_y = 512, 430
        
        if craft_result is None:
            for _ in range(3):
                bubble_x = pot_center_x + random.randint(-40, 40)
                bubble_y = pot_center_y - 30 - (effect_timer % 40) + random.randint(-10, 10)
                pygame.draw.circle(screen, (155, 48, 255), (bubble_x, bubble_y), random.randint(3, 7))
            screen.blit(CAULDRON_IMG, (pot_center_x - 60, pot_center_y - 60))
            
            q_surf = font_large.render("?", True, GOLD)
            screen.blit(q_surf, q_surf.get_rect(center=(pot_center_x, pot_center_y + 10)))
            
        elif craft_result == "TAMA":
            glow_radius = 70 + (effect_timer % 10)
            glow_surf = pygame.Surface((glow_radius*2, glow_radius*2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (0, 255, 100, 50), (glow_radius, glow_radius), glow_radius)
            screen.blit(glow_surf, (pot_center_x - glow_radius, pot_center_y - glow_radius))
            
            screen.blit(CAULDRON_IMG, (pot_center_x - 60, pot_center_y - 60))
            screen.blit(POTION_SUCCESS_IMG, (pot_center_x - 40, pot_center_y - 70))
            
        elif craft_result == "MALI":
            glow_radius = 65 + (effect_timer % 5)
            glow_surf = pygame.Surface((glow_radius*2, glow_radius*2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (230, 40, 40, 60), (glow_radius, glow_radius), glow_radius)
            screen.blit(glow_surf, (pot_center_x - glow_radius, pot_center_y - glow_radius))
            screen.blit(CAULDRON_IMG, (pot_center_x - 60, pot_center_y - 60))

        # --- DYNAMIC ENEMY STATUS WINDOW (SA KANANG IBABA) ---
        enemy_box = pygame.Rect(765, 350, 190, 210)
        pygame.draw.rect(screen, UI_BOX_BG, enemy_box, border_radius=6)
        pygame.draw.rect(screen, UI_BOX_BORDER, enemy_box, 2, border_radius=6)
        
        mini_enemy = pygame.transform.scale(enemy_img, (150, 125))
        screen.blit(mini_enemy, (enemy_box.x + 20, enemy_box.y + 15))
        
        if craft_result == "TAMA":
            hp_text = font_small.render("0 / 120", True, RED)
            screen.blit(hp_text, hp_text.get_rect(center=(enemy_box.centerx, enemy_box.y + 165)))
            
            def_surf = font_medium.render("DEFEATED", True, RED)
            strip = pygame.Surface((150, 25), pygame.SRCALPHA)
            strip.fill((0, 0, 0, 180))
            screen.blit(strip, (enemy_box.x + 20, enemy_box.y + 65))
            screen.blit(def_surf, def_surf.get_rect(center=(enemy_box.centerx, enemy_box.y + 77)))
        else:
            hp_text = font_small.render("120 / 120", True, HP_GREEN)
            screen.blit(hp_text, hp_text.get_rect(center=(enemy_box.centerx, enemy_box.y + 165)))

        # --- INFO GUIDE BOX FRAME (SA KALIWANG IBABA) ---
        info_box = pygame.Rect(65, 350, 190, 210)
        pygame.draw.rect(screen, UI_BOX_BG, info_box, border_radius=6)
        pygame.draw.rect(screen, UI_BOX_BORDER, info_box, 2, border_radius=6)
        
        mali_txt = font_small.render("MALI = -1", True, RED)
        screen.blit(mali_txt, (info_box.x + 15, info_box.y + 25))
        screen.blit(HEART_IMG, (info_box.x + 15 + mali_txt.get_width() + 6, info_box.y + 19))
        
        screen.blit(font_small.render("GAMITIN ANG", True, WHITE), (info_box.x + 15, info_box.y + 75))
        screen.blit(font_small.render("TAMANG SANGKAP", True, WHITE), (info_box.x + 15, info_box.y + 95))
        screen.blit(font_small.render("UPANG MANALO!", True, WHITE), (info_box.x + 15, info_box.y + 115))

        # --- BUTTON RECTS ADJUSTMENTS ---
        gumawa_btn_rect.y = 570
        next_round_btn_rect.y = 570
        try_again_btn_rect.y = 570

        if craft_result is None:
            btn_hover = gumawa_btn_rect.collidepoint(mouse_pos)
            hovering_button = hovering_button or btn_hover
            g_col = GOLD if btn_hover else DARK_GOLD
            pygame.draw.rect(screen, UI_BOX_BG, gumawa_btn_rect, border_radius=6)
            pygame.draw.rect(screen, g_col, gumawa_btn_rect, 3, border_radius=6)
            g_text = font_medium.render("IHALO!", True, g_col)
            screen.blit(g_text, g_text.get_rect(center=gumawa_btn_rect.center))
            
        elif craft_result == "TAMA":
            # 2. SHADOW IMPLEMENTATION: "TAMA! NATALO MO ANG ENGKANTO!"
            res_str_tama = "TAMA! NATALO MO ANG ENGKANTO!"
            draw_text_with_shadow(screen, res_str_tama, font_medium, GREEN, (SCREEN_WIDTH // 2, 530))
            
            btn_hover = next_round_btn_rect.collidepoint(mouse_pos)
            hovering_button = hovering_button or btn_hover
            nr_col = (50, 205, 50) if btn_hover else (34, 139, 34)
            pygame.draw.rect(screen, UI_BOX_BG, next_round_btn_rect, border_radius=6)
            pygame.draw.rect(screen, nr_col, next_round_btn_rect, 3, border_radius=6)
            nr_text = font_medium.render("NEXT ROUND >", True, nr_col)
            screen.blit(nr_text, nr_text.get_rect(center=next_round_btn_rect.center))
            
        elif craft_result == "MALI":
            # 3. SHADOW IMPLEMENTATION: "MALI! NABAWASAN KA! NA LANG BUHAY MO"
            res_str_mali = f"MALI! NABAWASAN KA! ({player_hearts} / {max_hearts} NA LANG BUHAY MO)"
            draw_text_with_shadow(screen, res_str_mali, font_medium, RED, (SCREEN_WIDTH // 2, 530))
            
            btn_hover = try_again_btn_rect.collidepoint(mouse_pos)
            hovering_button = hovering_button or btn_hover
            ta_col = (255, 69, 0) if btn_hover else (178, 34, 34)
            pygame.draw.rect(screen, UI_BOX_BG, try_again_btn_rect, border_radius=6)
            pygame.draw.rect(screen, ta_col, try_again_btn_rect, 3, border_radius=6)
            ta_text = font_medium.render("TRY AGAIN", True, ta_col)
            screen.blit(ta_text, ta_text.get_rect(center=try_again_btn_rect.center))

    if hovering_button:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()