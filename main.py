import sys
import pygame
import random

# ============================================================
# ENGKANTADIKS FIGHTER - MAIN.PY
# Master flow controller - isang screen lang, walang lag,
# walang bagong window na magbubukas.
# ============================================================

pygame.init()
pygame.mixer.init()

# ============================================================
# AUDIO ENGINE
# ============================================================
CURRENT_BGM = None
music_enabled = True
sound_enabled = True

def play_bgm(track_name):
    global CURRENT_BGM
    if not music_enabled:
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()
        CURRENT_BGM = None
        return
    
    if CURRENT_BGM == track_name:
        return
    
    try:
        if track_name:
            pygame.mixer.music.load(f"sounds/{track_name}.mp3")
            pygame.mixer.music.play(-1)
        else:
            pygame.mixer.music.stop()
        CURRENT_BGM = track_name
    except Exception as e:
        print(f"Could not load/play BGM {track_name}: {e}")

try:
    SFX_CLICK = pygame.mixer.Sound("sounds/click.wav")
    SFX_POTION = pygame.mixer.Sound("sounds/potion.wav")
    SFX_LOSE = pygame.mixer.Sound("sounds/lose.wav")
    SFX_GAMEOVER = pygame.mixer.Sound("sounds/game over.wav")
    SFX_WIN = pygame.mixer.Sound("sounds/wim.wav")
except Exception as e:
    print(f"Error loading SFX: {e}")
    SFX_CLICK = SFX_POTION = SFX_LOSE = SFX_GAMEOVER = SFX_WIN = None

def play_sfx(sfx_obj):
    if sound_enabled and sfx_obj:
        sfx_obj.play()

# Pinagsamang resolution (ginagamit ng karamihan ng screens: 1024x682)
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 682
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Engkantadiks Fighter")
clock = pygame.time.Clock()

# ============================================================
# GAME STATES
# ============================================================
STATE_LOADING    = "LOADING"
STATE_MAINMENU   = "MAINMENU"
STATE_STORY      = "STORY"
STATE_ROUNDSEL   = "ROUNDSEL"
STATE_BATTLE     = "BATTLE"
STATE_GAMEOVER   = "GAMEOVER"
STATE_PANALO     = "PANALO"
STATE_HOWTOPLAY  = "HOWTOPLAY"
STATE_CREDITS    = "CREDITS"

current_state = STATE_LOADING

# ============================================================
# COLORS
# ============================================================
BLACK      = (0, 0, 0)
WHITE      = (255, 255, 255)
GOLD       = (243, 207, 138)
DARK_GOLD  = (166, 124, 0)
BUTTON_RED = (120, 20, 20)
GREEN_BAR  = (109, 179, 63)
HP_GREEN   = (34, 177, 76)
HP_BG      = (60, 30, 30)
UI_BOX_BG  = (28, 22, 18)
UI_BOX_BDR = (55, 45, 35)
RED        = (220, 40, 40)
GREEN      = (40, 220, 40)
LIGHT_GOLD = (243, 207, 138)
CARD_BG    = (28, 22, 18)
BORDER_NRM = (55, 45, 35)
RED_LOCKED = (220, 40, 40)
COLOR_GOLD = (212, 163, 89)
COLOR_WHT  = (240, 240, 240)
COLOR_RED  = (190, 40, 40)
COLOR_GRAY = (180, 180, 180)
STORY_TXT  = (45, 30, 15)
BG_DARK    = (20, 16, 14)

# ============================================================
# FONTS
# ============================================================
FONT_FILE = "PressStart2P-Regular.ttf"
try:
    font_load_main  = pygame.font.Font(FONT_FILE, 36)
    font_load_sub   = pygame.font.Font(FONT_FILE, 16)
    font_load_btn   = pygame.font.Font(FONT_FILE, 12)
    font_menu_title = pygame.font.Font(FONT_FILE, 40)
    font_menu_sub   = pygame.font.Font(FONT_FILE, 18)
    font_menu_btn   = pygame.font.Font(FONT_FILE, 11)
    font_story      = pygame.font.SysFont('georgia', 22, bold=True)
    font_story_tap  = pygame.font.SysFont('georgia', 15, italic=True)
    font_story_btn  = pygame.font.Font(FONT_FILE, 10)
    font_rs_title   = pygame.font.Font(FONT_FILE, 18)
    font_rs_round   = pygame.font.Font(FONT_FILE, 8)
    font_rs_name    = pygame.font.Font(FONT_FILE, 10)
    font_rs_footer  = pygame.font.Font(FONT_FILE, 11)
    font_rs_lock    = pygame.font.Font(FONT_FILE, 12)
    font_bat_large  = pygame.font.Font(FONT_FILE, 16)
    font_bat_med    = pygame.font.Font(FONT_FILE, 11)
    font_bat_small  = pygame.font.Font(FONT_FILE, 8)
    font_go_title   = pygame.font.Font(FONT_FILE, 48)
    font_go_sub     = pygame.font.Font(FONT_FILE, 16)
    font_go_btn     = pygame.font.Font(FONT_FILE, 14)
    font_pan_title  = pygame.font.Font(FONT_FILE, 40)
    font_pan_sub    = pygame.font.Font(FONT_FILE, 16)
    font_pan_btn    = pygame.font.Font(FONT_FILE, 14)
    font_htp_title  = pygame.font.Font(FONT_FILE, 22)
    font_htp_med    = pygame.font.Font(FONT_FILE, 11)
    font_htp_small  = pygame.font.Font(FONT_FILE, 8)
    font_crd_title  = pygame.font.Font(FONT_FILE, 32)
    font_crd_header = pygame.font.Font(FONT_FILE, 14)
    font_crd_cont   = pygame.font.Font(FONT_FILE, 12)
    font_crd_footer = pygame.font.Font(FONT_FILE, 16)
except FileNotFoundError:
    print(f"Warning: {FONT_FILE} not found! Using fallback fonts.")
    font_load_main  = pygame.font.SysFont('georgia', 80, bold=True)
    font_load_sub   = pygame.font.SysFont('georgia', 30)
    font_load_btn   = pygame.font.SysFont('arial', 22, bold=True)
    font_menu_title = pygame.font.SysFont('georgia', 70, bold=True)
    font_menu_sub   = pygame.font.SysFont('georgia', 28)
    font_menu_btn   = pygame.font.SysFont('arial', 20, bold=True)
    font_story      = pygame.font.SysFont('serif', 20, bold=True)
    font_story_tap  = pygame.font.SysFont('arial', 14, italic=True)
    font_story_btn  = pygame.font.SysFont('arial', 12, bold=True)
    font_rs_title   = pygame.font.SysFont('arial', 24, bold=True)
    font_rs_round   = pygame.font.SysFont('arial', 11, bold=True)
    font_rs_name    = pygame.font.SysFont('arial', 14, bold=True)
    font_rs_footer  = pygame.font.SysFont('arial', 14, bold=True)
    font_rs_lock    = pygame.font.SysFont('arial', 14, bold=True)
    font_bat_large  = pygame.font.SysFont('arial', 20, bold=True)
    font_bat_med    = pygame.font.SysFont('arial', 13, bold=True)
    font_bat_small  = pygame.font.SysFont('arial', 10, bold=True)
    font_go_title   = pygame.font.SysFont('couriernew', 72, bold=True)
    font_go_sub     = pygame.font.SysFont('couriernew', 24, bold=True)
    font_go_btn     = pygame.font.SysFont('couriernew', 20, bold=True)
    font_pan_title  = pygame.font.SysFont('couriernew', 72, bold=True)
    font_pan_sub    = pygame.font.SysFont('couriernew', 24, bold=True)
    font_pan_btn    = pygame.font.SysFont('couriernew', 20, bold=True)
    font_htp_title  = pygame.font.SysFont('arial', 28, bold=True)
    font_htp_med    = pygame.font.SysFont('arial', 14, bold=True)
    font_htp_small  = pygame.font.SysFont('arial', 11, bold=True)
    font_crd_title  = pygame.font.SysFont('arial', 40, bold=True)
    font_crd_header = pygame.font.SysFont('arial', 18, bold=True)
    font_crd_cont   = pygame.font.SysFont('arial', 16)
    font_crd_footer = pygame.font.SysFont('arial', 22, bold=True)

# ============================================================
# ASSET LOADER HELPER
# ============================================================
def load_img(path, size, fallback_color=(30, 30, 30), convert_alpha=False):
    try:
        img = pygame.image.load(path).convert_alpha() if convert_alpha else pygame.image.load(path).convert()
        return pygame.transform.scale(img, size)
    except FileNotFoundError:
        surf = pygame.Surface(size, pygame.SRCALPHA if convert_alpha else 0)
        surf.fill(fallback_color)
        return surf

# ============================================================
# LOAD ALL ASSETS ONCE (para walang lag sa transitions)
# ============================================================
# --- Loading Screen ---
bg_loading = load_img("bgs/loadingscreenbg.png", (SCREEN_WIDTH, SCREEN_HEIGHT), (10, 20, 10))

# --- Main Menu ---
bg_mainmenu = load_img("bgs/mainmenubg.png", (SCREEN_WIDTH, SCREEN_HEIGHT), (15, 25, 15))

# --- Story Screen ---
bg_story = load_img("bgs/storyscreenbg.png", (SCREEN_WIDTH, SCREEN_HEIGHT), (20, 15, 10))

# --- Round Select (reuses story bg) ---
bg_roundsel = bg_story

# --- Battle Screens ---
bg_battle    = load_img("bgs/5bsbg.png",        (SCREEN_WIDTH, SCREEN_HEIGHT), (15, 12, 10))
bg_bayong    = load_img("bgs/bayong.png",        (SCREEN_WIDTH, SCREEN_HEIGHT), (20, 14, 10))
bg_pot_craft = load_img("bgs/cauldron_pot.png",  (SCREEN_WIDTH, SCREEN_HEIGHT), (15, 12, 10))

# --- Characters & UI ---
player_avatar  = load_img("bgs/albularyo.png",       (90, 90),   (60, 60, 60), True)
heart_img      = load_img("bgs/heart.png",            (18, 18),   RED,          True)
aswang_img     = load_img("bgs/aswang_crop.png",      (500, 420), (40, 30, 30), True)
tikbalang_img  = load_img("bgs/tikbalang_crop.png",   (500, 420), (30, 40, 30), True)
higante_img    = load_img("bgs/higante_crop.png",     (500, 420), (30, 30, 40), True)
manananggal_img= load_img("bgs/manananggal_crop.png", (500, 420), (40, 30, 40), True)
cauldron_img   = load_img("ingredients/cauldron.png", (120, 120), (60, 60, 70), True)
potion_ok_img  = load_img("ingredients/potion_success.png", (80, 80), (0,200,100), True)
magic_fx_img   = load_img("ingredients/magic_effect.png", (50, 50), (155,48,255), True)

# Round Select portrait cards
rs_aswang     = load_img("bgs/aswang.png",     (190, 290), (35, 25, 25), True)
rs_tikbalang  = load_img("bgs/tikbalang.png",  (190, 290), (25, 35, 25), True)
rs_higante    = load_img("bgs/higante.png",    (190, 290), (25, 25, 35), True)
rs_mananang   = load_img("bgs/manananggal.png",(190, 290), (35, 25, 35), True)

# Game Over & Panalo
bg_gameover = load_img("bgs/talobg.png",   (SCREEN_WIDTH, SCREEN_HEIGHT), (15, 10, 10))
bg_panalo   = load_img("bgs/panalobg.png", (SCREEN_WIDTH, SCREEN_HEIGHT), (40, 30, 20))

# How to Play icons
htp_bayong  = load_img("ingredients/bayong2.png",     (50, 50), (139, 69, 19), True)
htp_cauldron= load_img("ingredients/cauldron.png",    (50, 50), (70, 70, 80),  True)
htp_magic   = load_img("ingredients/magic_effect.png",(50, 50), (155,48,255),  True)
htp_heart   = load_img("bgs/heart.png",               (40, 40), RED,           True)

# Credits background (fallback: star gradient surface)
try:
    bg_credits = pygame.image.load("bgs/credits_bg.png").convert()
    bg_credits = pygame.transform.scale(bg_credits, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    bg_credits = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    for y in range(SCREEN_HEIGHT):
        color_val = int((y / SCREEN_HEIGHT) * 30)
        pygame.draw.line(bg_credits, (10, 12, 20 + color_val), (0, y), (SCREEN_WIDTH, y))
    import random as _r
    for _ in range(120):
        sx, sy = _r.randint(0, SCREEN_WIDTH), _r.randint(0, SCREEN_HEIGHT)
        pygame.draw.rect(bg_credits, (200, 200, 255), (sx, sy, 2, 2))

# Ingredient images dict
ALL_INGREDIENTS = [
    "Holy Water", "Agimat", "Buntot ng Sigbin",
    "Ginintuang Itlog", "Pawis ni Satanas", "Luha ng Diyosa",
    "Bawang", "Asin"
]
ING_IMAGES = {
    "Holy Water":       load_img("ingredients/holy water.png",         (60, 60), (100,150,200), True),
    "Agimat":           load_img("ingredients/agimat.png",              (60, 60), (200,150,50),  True),
    "Buntot ng Sigbin": load_img("ingredients/buntot ng sigbin.png",    (60, 60), (100,80,120),  True),
    "Ginintuang Itlog": load_img("ingredients/ginintuang itlog.png",    (60, 60), (220,180,0),   True),
    "Pawis ni Satanas": load_img("ingredients/pawis ni satanas.png",    (60, 60), (80,120,80),   True),
    "Luha ng Diyosa":   load_img("ingredients/luha ng diyosa.png",      (60, 60), (150,200,220), True),
    "Bawang":           load_img("ingredients/bawang.png",              (60, 60), (200,200,180), True),
    "Asin":             load_img("ingredients/asin.png",                (60, 60), (220,220,220), True),
}

# ============================================================
# SHARED HELPER FUNCTIONS
# ============================================================
def draw_shadow_text(surface, text, font, color, center_pos, offset=(2, 2)):
    shadow = font.render(text, False, BLACK)
    surface.blit(shadow, shadow.get_rect(center=(center_pos[0]+offset[0], center_pos[1]+offset[1])))
    main = font.render(text, False, color)
    surface.blit(main, main.get_rect(center=center_pos))

def render_wrapped_text(surface, text, font, color, x, y, max_width, line_spacing=32):
    lines = text.split('\n')
    current_y = y
    for line in lines:
        if line == "":
            current_y += 15
            continue
        words = line.split(' ')
        current_line = ""
        for word in words:
            test_line = current_line + word + " "
            if font.size(test_line)[0] < max_width:
                current_line = test_line
            else:
                surface.blit(font.render(current_line, True, color), (x, current_y))
                current_line = word + " "
                current_y += line_spacing
        if current_line:
            surface.blit(font.render(current_line, True, color), (x, current_y))
            current_y += line_spacing
    return current_y

# ============================================================
# STATE VARIABLES - initialized/reset per screen
# ============================================================

# -- Loading Screen --
load_progress = 0

# -- Main Menu --
music_enabled = True
sound_enabled = True

# -- Story Screen --
story_current_page = 0
story_pages = [
    "Noong unang panahon, payapa ang mga baryo sa Pilipinas dahil pinoprotektahan ito ng mga albularyo at mahiwagang tagapagbantay.\n\n"
    "Ngunit habang lumilipas ang panahon, unti-unting nakalimutan ng mga tao ang mga alamat at ritwal laban sa mga Engkanto.\n\n"
    "Hindi na naniniwala ang mga kabataan sa mga sinaunang nilalang. Nawala ang mga sagradong ritwal. At humina ang proteksyong bumabalot sa buong baryo.",

    "Unti-unting nabalot ng takot ang buong baryo. Dahil dito, muling nagising ang mga nilalang ng dilim:\n\n"
    "- Ang Aswang ay muling gumagala sa gabi.\n"
    "- Ang Tikbalang ay inililigaw ang mga manlalakbay.\n"
    "- Ang Higanteng Datu ay nagdudulot ng takot sa buong bayan.\n"
    "- At ang Manananggal ay muling lumilipad sa ilalim ng pulang buwan.",

    "Ngayon, ikaw ang napiling tagapagligtas ng baryo.\n\n"
    "Gamit ang mahiwagang Bayong at mga sagradong sangkap, kailangan mong gumawa ng tamang gayuma upang talunin ang mga Engkanto.\n\n"
    "Ngunit mag-ingat... Tatlong pagkakamali lamang at babagsak ang baryo sa kadiliman.\n\n"
    "Handa ka na bang harapin ang mga nilalang ng dilim?"
]
STORY_TOTAL_PAGES = len(story_pages)

# -- Battle System --
battle_game_state    = "BATTLE"
battle_current_round = 1
player_hearts        = 3
max_hearts           = 3
selected_ingredients = []
craft_result         = None
effect_timer         = 0

rounds_data = {
    1: {"name": "ASWANG",         "recipe": ["Holy Water", "Agimat"],              "img": aswang_img},
    2: {"name": "TIKBALANG",      "recipe": ["Agimat", "Ginintuang Itlog"],         "img": tikbalang_img},
    3: {"name": "HIGANTENG DATU", "recipe": ["Pawis ni Satanas", "Luha ng Diyosa"], "img": higante_img},
    4: {"name": "MANANANGGAL",    "recipe": ["Holy Water", "Buntot ng Sigbin"],     "img": manananggal_img},
}

# ============================================================
# RESET FUNCTIONS (para maayos ang state pag nagba-back/restart)
# ============================================================
def reset_loading():
    global load_progress
    load_progress = 0

def reset_story():
    global story_current_page
    story_current_page = 0

def reset_battle():
    global battle_game_state, battle_current_round, player_hearts, selected_ingredients, craft_result, effect_timer
    battle_game_state    = "BATTLE"
    battle_current_round = 1
    player_hearts        = 3
    selected_ingredients = []
    craft_result         = None
    effect_timer         = 0

# ============================================================
# ---- MAIN MENU WIDGET LAYOUT ----
# ============================================================
btn_w, btn_h = 320, 60
buttons_right_x = (SCREEN_WIDTH // 2) + 200
btn_start_rect  = pygame.Rect(buttons_right_x - (btn_w // 2), 260, btn_w, btn_h)
btn_how_rect    = pygame.Rect(buttons_right_x - (btn_w // 2), 340, btn_w, btn_h)
btn_cred_rect   = pygame.Rect(buttons_right_x - (btn_w // 2), 420, btn_w, btn_h)
btn_exit_rect   = pygame.Rect(buttons_right_x - (btn_w // 2), 500, btn_w, btn_h)
btn_music_rect  = pygame.Rect(25, 25, 50, 50)
btn_sound_rect  = pygame.Rect(90, 25, 50, 50)
btn_gear_rect   = pygame.Rect(SCREEN_WIDTH - 75, 25, 50, 50)

def draw_menu_button(surface, rect, text, is_hovered):
    color = (160, 35, 35) if is_hovered else BUTTON_RED
    pygame.draw.rect(surface, color, rect, border_radius=6)
    pygame.draw.rect(surface, GOLD, rect, 2, border_radius=6)
    txt = font_menu_btn.render(text, False, GOLD)
    surface.blit(txt, txt.get_rect(center=rect.center))

def draw_music_icon(surface, rect, is_hovered, active):
    import math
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
    import math
    bg_color = (60, 50, 40) if is_hovered else (40, 30, 20)
    pygame.draw.rect(surface, bg_color, rect, border_radius=6)
    pygame.draw.rect(surface, GOLD, rect, 2, border_radius=6)
    cx, cy = rect.centerx, rect.centery
    pygame.draw.circle(surface, GOLD, (cx, cy), 9, 3)
    pygame.draw.circle(surface, GOLD, (cx, cy), 2)
    for i in range(8):
        angle = i * (math.pi / 4)
        tx = int(cx + math.cos(angle) * 11)
        ty = int(cy + math.sin(angle) * 11)
        pygame.draw.circle(surface, GOLD, (tx, ty), 3)

# ============================================================
# ---- ROUND SELECT LAYOUT ----
# ============================================================
CARD_W, CARD_H = 210, 390
CARD_Y = 165
GAP = 18
TOTAL_CARDS_WIDTH = (CARD_W * 4) + (GAP * 3)
START_X = (SCREEN_WIDTH - TOTAL_CARDS_WIDTH) // 2

engkanto_data = [
    {"round": "ROUND 1", "name": "ASWANG",         "image": rs_aswang,    "locked": False},
    {"round": "ROUND 2", "name": "TIKBALANG",       "image": rs_tikbalang, "locked": True},
    {"round": "ROUND 3", "name": "HIGANTENG DATU",  "image": rs_higante,   "locked": True},
    {"round": "ROUND 4", "name": "MANANANGGAL",     "image": rs_mananang,  "locked": True},
]
card_rects = [pygame.Rect(START_X + i * (CARD_W + GAP), CARD_Y, CARD_W, CARD_H) for i in range(4)]

# ============================================================
# ---- BATTLE RECTS ----
# ============================================================
bat_next_btn_rect     = pygame.Rect(830, 590, 130, 30)
bat_proceed_btn_rect  = pygame.Rect(412, 600, 200, 40)
bat_gumawa_btn_rect   = pygame.Rect(387, 540, 250, 45)
bat_nextround_btn     = pygame.Rect(387, 540, 250, 45)
bat_tryagain_btn      = pygame.Rect(387, 540, 250, 45)

# ============================================================
# MAIN GAME LOOP
# ============================================================
running = True
previous_state = None
is_paused = False
fade_alpha = 0
fade_state = None
next_state_after_fade = None
craft_anim_timer = 0

pause_box_rect = pygame.Rect((SCREEN_WIDTH // 2) - 150, (SCREEN_HEIGHT // 2) - 100, 300, 200)
pause_btn_continue = pygame.Rect(pause_box_rect.x + 25, pause_box_rect.y + 40, 250, 40)
pause_btn_audio = pygame.Rect(pause_box_rect.x + 25, pause_box_rect.y + 90, 250, 40)
pause_btn_quit = pygame.Rect(pause_box_rect.x + 25, pause_box_rect.y + 140, 250, 40)

while running:
    if current_state != previous_state:
        if current_state in [STATE_LOADING, STATE_GAMEOVER, STATE_PANALO]:
            play_bgm(None)
        else:
            play_bgm("bgmusic")
        
        if current_state == STATE_GAMEOVER:
            play_sfx(SFX_GAMEOVER)
        elif current_state == STATE_PANALO:
            play_sfx(SFX_WIN)
            
        previous_state = current_state

    mouse_pos = pygame.mouse.get_pos()
    hovering_any = False

    # ============================================================
    # EVENT HANDLING
    # ============================================================
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE and current_state not in [STATE_LOADING, STATE_MAINMENU]:
                play_sfx(SFX_CLICK)
                is_paused = not is_paused

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if is_paused:
                if pause_btn_continue.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    is_paused = False
                elif pause_btn_audio.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    sound_enabled = not sound_enabled
                    music_enabled = not music_enabled
                    if not music_enabled:
                        pygame.mixer.music.stop()
                        CURRENT_BGM = None
                    else:
                        CURRENT_BGM = None
                        play_bgm("bgmusic")
                elif pause_btn_quit.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    is_paused = False
                    current_state = STATE_MAINMENU
                continue  # Skip normal game clicks if paused

            # ---------- LOADING SCREEN ----------
            if current_state == STATE_LOADING:
                if load_progress >= 100:
                    btn_x = SCREEN_WIDTH - 180
                    btn_y = SCREEN_HEIGHT - 80
                    btn_rect = pygame.Rect(btn_x, btn_y, 140, 50)
                    if btn_rect.collidepoint(mouse_pos):
                        play_sfx(SFX_CLICK)
                        current_state = STATE_MAINMENU

            # ---------- MAIN MENU ----------
            elif current_state == STATE_MAINMENU:
                hover_start = btn_start_rect.collidepoint(mouse_pos)
                hover_how   = btn_how_rect.collidepoint(mouse_pos)
                hover_cred  = btn_cred_rect.collidepoint(mouse_pos)
                hover_exit  = btn_exit_rect.collidepoint(mouse_pos)
                hover_music = btn_music_rect.collidepoint(mouse_pos)
                hover_sound = btn_sound_rect.collidepoint(mouse_pos)

                if hover_start:
                    play_sfx(SFX_CLICK)
                    reset_story()
                    fade_state = "FADING_OUT"
                    next_state_after_fade = STATE_STORY
                elif hover_how:
                    play_sfx(SFX_CLICK)
                    current_state = STATE_HOWTOPLAY
                elif hover_cred:
                    play_sfx(SFX_CLICK)
                    current_state = STATE_CREDITS
                elif hover_exit:
                    play_sfx(SFX_CLICK)
                    running = False
                elif hover_music:
                    play_sfx(SFX_CLICK)
                    music_enabled = not music_enabled
                    if not music_enabled:
                        pygame.mixer.music.stop()
                    else:
                        CURRENT_BGM = None
                        play_bgm("bgmusic")
                elif hover_sound:
                    play_sfx(SFX_CLICK)
                    sound_enabled = not sound_enabled

            # ---------- STORY SCREEN ----------
            elif current_state == STATE_STORY:
                paper_rect_story = pygame.Rect(50, 50, 540, 580)
                btn_w_story, btn_h_story = 160, 45
                next_btn_story = pygame.Rect(
                    paper_rect_story.right - btn_w_story - 40,
                    paper_rect_story.bottom - btn_h_story - 30,
                    btn_w_story, btn_h_story
                )
                if next_btn_story.collidepoint(mouse_pos) or paper_rect_story.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    if story_current_page < STORY_TOTAL_PAGES - 1:
                        story_current_page += 1
                    else:
                        reset_battle()
                        current_state = STATE_ROUNDSEL

            # ---------- ROUND SELECT ----------
            elif current_state == STATE_ROUNDSEL:
                for idx, rect in enumerate(card_rects):
                    if rect.collidepoint(mouse_pos):
                        if not engkanto_data[idx]["locked"]:
                            play_sfx(SFX_CLICK)
                            reset_battle()
                            current_state = STATE_BATTLE

            # ---------- BATTLE / BAYONG / POT_CRAFT ----------
            elif current_state == STATE_BATTLE:
                enemy_name     = rounds_data[battle_current_round]["name"]
                correct_recipe = rounds_data[battle_current_round]["recipe"]

                if battle_game_state == "BATTLE":
                    if bat_next_btn_rect.collidepoint(mouse_pos):
                        play_sfx(SFX_CLICK)
                        selected_ingredients = []
                        craft_result = None
                        battle_game_state = "BAYONG"

                elif battle_game_state == "BAYONG":
                    for idx, ing_name in enumerate(ALL_INGREDIENTS):
                        col = idx % 4
                        row = idx // 4
                        box_rect = pygame.Rect(65 + (col * 230), 180 + (row * 150), 210, 115)
                        if box_rect.collidepoint(mouse_pos):
                            play_sfx(SFX_CLICK)
                            if ing_name in selected_ingredients:
                                selected_ingredients.remove(ing_name)
                            elif len(selected_ingredients) < 2:
                                selected_ingredients.append(ing_name)
                    if len(selected_ingredients) == 2 and bat_proceed_btn_rect.collidepoint(mouse_pos):
                        play_sfx(SFX_CLICK)
                        battle_game_state = "POT_CRAFT"

                elif battle_game_state == "POT_CRAFT":
                    if craft_result is None and bat_gumawa_btn_rect.collidepoint(mouse_pos) and craft_anim_timer == 0:
                        play_sfx(SFX_POTION)
                        craft_anim_timer = 90  # 1.5 seconds animation delay
                    
                    elif craft_result == "TAMA" and bat_nextround_btn.collidepoint(mouse_pos):
                        play_sfx(SFX_CLICK)
                        if battle_current_round < 4:
                            battle_current_round += 1
                            selected_ingredients = []
                            craft_result = None
                            battle_game_state = "BATTLE"
                        else:
                            # PANALO - natalo lahat ng 4 engkanto
                            current_state = STATE_PANALO

                    elif craft_result == "MALI" and bat_tryagain_btn.collidepoint(mouse_pos):
                        play_sfx(SFX_CLICK)
                        if player_hearts <= 0:
                            # GAME OVER - naubos ang buhay
                            current_state = STATE_GAMEOVER
                        else:
                            selected_ingredients = []
                            craft_result = None
                            battle_game_state = "BAYONG"

            # ---------- GAME OVER ----------
            elif current_state == STATE_GAMEOVER:
                go_btn_rect = pygame.Rect((SCREEN_WIDTH // 2) - 140, 550, 280, 70)
                if go_btn_rect.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    # Try Again -> babalik sa Main Menu
                    current_state = STATE_MAINMENU

            # ---------- PANALO ----------
            elif current_state == STATE_PANALO:
                pan_btn_rect = pygame.Rect((SCREEN_WIDTH // 2) - 140, 540, 280, 70)
                if pan_btn_rect.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    current_state = STATE_MAINMENU

            # ---------- HOW TO PLAY ----------
            elif current_state == STATE_HOWTOPLAY:
                htp_back_rect = pygame.Rect(412, 565, 200, 45)
                if htp_back_rect.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    current_state = STATE_MAINMENU

            # ---------- CREDITS ----------
            elif current_state == STATE_CREDITS:
                crd_back_rect = pygame.Rect((SCREEN_WIDTH // 2) - 100, 580, 200, 45)
                if crd_back_rect.collidepoint(mouse_pos):
                    play_sfx(SFX_CLICK)
                    current_state = STATE_MAINMENU

    # ============================================================
    # UPDATE LOGIC
    # ============================================================
    if not is_paused:
        if craft_anim_timer > 0:
            craft_anim_timer -= 1
            if craft_anim_timer == 0:
                if set(selected_ingredients) == set(rounds_data[battle_current_round]["recipe"]):
                    craft_result = "TAMA"
                else:
                    craft_result = "MALI"
                    player_hearts -= 1
                    play_sfx(SFX_LOSE)

    # ============================================================
    # RENDER
    # ============================================================

    # --------------------------------------------------------
    # LOADING SCREEN
    # --------------------------------------------------------
    if current_state == STATE_LOADING:
        screen.blit(bg_loading, (0, 0))

        draw_shadow_text(screen, "ENGKANTADIKS", font_load_main, GOLD, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        draw_shadow_text(screen, "— FIGHTER —", font_load_sub, GOLD, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 55))

        if load_progress < 100:
            load_progress += 0.5
            draw_shadow_text(screen, "Loading...", font_load_sub, WHITE, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            bar_w, bar_h = 400, 30
            bar_x = (SCREEN_WIDTH - bar_w) // 2
            bar_y = SCREEN_HEIGHT // 2 + 90
            pygame.draw.rect(screen, BLACK,     (bar_x, bar_y, bar_w, bar_h))
            pygame.draw.rect(screen, DARK_GOLD, (bar_x, bar_y, bar_w, bar_h), 2)
            fill_width = int((load_progress / 100) * (bar_w - 10))
            if fill_width > 0:
                pygame.draw.rect(screen, GREEN_BAR, (bar_x + 5, bar_y + 5, fill_width, bar_h - 10))
            draw_shadow_text(screen, f"{int(load_progress)}%", font_load_sub, GOLD, (SCREEN_WIDTH // 2, bar_y + 50))
        else:
            # Show NEXT button
            btn_x = SCREEN_WIDTH - 180
            btn_y = SCREEN_HEIGHT - 80
            btn_rect = pygame.Rect(btn_x, btn_y, 140, 50)
            is_hov = btn_rect.collidepoint(mouse_pos)
            hovering_any = is_hov
            color = (180, 30, 30) if is_hov else BUTTON_RED
            pygame.draw.rect(screen, color, btn_rect, border_radius=8)
            pygame.draw.rect(screen, GOLD, btn_rect, 3, border_radius=8)
            btn_text = font_load_btn.render("NEXT >>", False, WHITE)
            screen.blit(btn_text, btn_text.get_rect(center=btn_rect.center))

    # --------------------------------------------------------
    # MAIN MENU
    # --------------------------------------------------------
    elif current_state == STATE_MAINMENU:
        screen.blit(bg_mainmenu, (0, 0))

        h_start = btn_start_rect.collidepoint(mouse_pos)
        h_how   = btn_how_rect.collidepoint(mouse_pos)
        h_cred  = btn_cred_rect.collidepoint(mouse_pos)
        h_exit  = btn_exit_rect.collidepoint(mouse_pos)
        h_music = btn_music_rect.collidepoint(mouse_pos)
        h_sound = btn_sound_rect.collidepoint(mouse_pos)
        h_gear  = btn_gear_rect.collidepoint(mouse_pos)
        hovering_any = any([h_start, h_how, h_cred, h_exit, h_music, h_sound, h_gear])

        draw_shadow_text(screen, "ENGKANTADIKS", font_menu_title, GOLD, (SCREEN_WIDTH // 2, 110), (3, 3))
        draw_shadow_text(screen, "— FIGHTER —",  font_menu_sub,   GOLD, (SCREEN_WIDTH // 2, 170), (3, 3))

        draw_menu_button(screen, btn_start_rect, "START GAME",  h_start)
        draw_menu_button(screen, btn_how_rect,   "HOW TO PLAY", h_how)
        draw_menu_button(screen, btn_cred_rect,  "CREDITS",     h_cred)
        draw_menu_button(screen, btn_exit_rect,  "EXIT",        h_exit)

        draw_music_icon(screen, btn_music_rect, h_music, music_enabled)
        draw_sound_icon(screen, btn_sound_rect, h_sound, sound_enabled)
        draw_gear_icon (screen, btn_gear_rect,  h_gear)

    # --------------------------------------------------------
    # STORY SCREEN
    # --------------------------------------------------------
    elif current_state == STATE_STORY:
        screen.blit(bg_story, (0, 0))

        paper_rect = pygame.Rect(50, 50, 540, 580)
        btn_w_s, btn_h_s = 160, 45
        next_btn_s = pygame.Rect(paper_rect.right - btn_w_s - 40, paper_rect.bottom - btn_h_s - 30, btn_w_s, btn_h_s)
        h_next = next_btn_s.collidepoint(mouse_pos)
        hovering_any = h_next

        # Parchment paper
        pygame.draw.rect(screen, (30, 20, 15), (paper_rect.x + 6, paper_rect.y + 6, paper_rect.width, paper_rect.height), border_radius=12)
        pygame.draw.rect(screen, (240, 222, 192), paper_rect, border_radius=12)
        pygame.draw.rect(screen, (160, 130, 95),  paper_rect, 4, border_radius=12)

        render_wrapped_text(screen, story_pages[story_current_page], font_story, STORY_TXT,
                            paper_rect.x + 45, paper_rect.y + 50, paper_rect.width - 90)

        btn_color = (150, 30, 30) if h_next else BUTTON_RED
        pygame.draw.rect(screen, btn_color, next_btn_s, border_radius=6)
        pygame.draw.rect(screen, GOLD, next_btn_s, 2, border_radius=6)
        btn_label = "START GAME" if story_current_page == STORY_TOTAL_PAGES - 1 else "NEXT"
        btn_surf = font_story_btn.render(btn_label, True, GOLD)
        screen.blit(btn_surf, btn_surf.get_rect(center=next_btn_s.center))

    # --------------------------------------------------------
    # ROUND SELECT
    # --------------------------------------------------------
    elif current_state == STATE_ROUNDSEL:
        screen.blit(bg_roundsel, (0, 0))
        dark_tint = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        dark_tint.fill((0, 0, 0, 120))
        screen.blit(dark_tint, (0, 0))

        title_surf = font_rs_title.render("PILIIN ANG IYONG KALABAN!", True, GOLD)
        screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH // 2, 95)))

        aswang_hovered = False
        for idx, rect in enumerate(card_rects):
            is_hov    = rect.collidepoint(mouse_pos)
            is_locked = engkanto_data[idx]["locked"]

            if is_hov and not is_locked:
                aswang_hovered = True
                cur_border = LIGHT_GOLD
                thickness  = 4
            else:
                cur_border = BORDER_NRM
                thickness  = 2

            pygame.draw.rect(screen, CARD_BG, rect, border_radius=8)
            img_x = rect.x + (CARD_W - 190) // 2
            img_y = rect.y + 12
            screen.blit(engkanto_data[idx]["image"], (img_x, img_y))
            pygame.draw.rect(screen, BORDER_NRM, (img_x, img_y, 190, 290), 1)

            r_color = LIGHT_GOLD if (is_hov and not is_locked) else (GOLD if not is_locked else (120, 110, 100))
            rnd_surf = font_rs_round.render(engkanto_data[idx]["round"], True, r_color)
            screen.blit(rnd_surf, rnd_surf.get_rect(center=(rect.centerx, rect.y + 325)))

            n_color = WHITE if not is_locked else (100, 90, 85)
            nm_surf = font_rs_name.render(engkanto_data[idx]["name"], True, n_color)
            screen.blit(nm_surf, nm_surf.get_rect(center=(rect.centerx, rect.y + 355)))

            if is_locked:
                lock_overlay = pygame.Surface((190, 290), pygame.SRCALPHA)
                lock_overlay.fill((40, 10, 10, 180))
                screen.blit(lock_overlay, (img_x, img_y))
                lk_shadow = font_rs_lock.render("LOCKED", True, BLACK)
                lk_text   = font_rs_lock.render("LOCKED", True, RED_LOCKED)
                lk_rect   = lk_text.get_rect(center=(rect.centerx, img_y + 145))
                screen.blit(lk_shadow, (lk_rect.x + 2, lk_rect.y + 2))
                screen.blit(lk_text, lk_rect)

            pygame.draw.rect(screen, cur_border, rect, thickness, border_radius=8)

        footer_surf = font_rs_footer.render("TALUNIN ANG LAHAT NG ENGKANTO AT ILIGTAS ANG BAYAN!", True, GOLD)
        screen.blit(footer_surf, footer_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 65)))

        hovering_any = aswang_hovered

    # --------------------------------------------------------
    # BATTLE SYSTEM (BATTLE / BAYONG / POT_CRAFT)
    # --------------------------------------------------------
    elif current_state == STATE_BATTLE:
        effect_timer += 1
        enemy_name     = rounds_data[battle_current_round]["name"]
        correct_recipe = rounds_data[battle_current_round]["recipe"]
        enemy_img      = rounds_data[battle_current_round]["img"]

        bat_nextround_btn.y = 570
        bat_tryagain_btn.y  = 570
        bat_gumawa_btn_rect.y = 570 if battle_game_state == "POT_CRAFT" else 540

        # ---- BATTLE STATE ---- (exact copy ng original 6.7piliandgumawa.py layout)
        if battle_game_state == "BATTLE":
            screen.blit(bg_battle, (0, 0))
            screen.blit(enemy_img, (480, 150))

            # Enemy UI Overlay (top-left: round + name + HP bar)
            round_surf = font_bat_med.render(f"ROUND {battle_current_round}", True, GOLD)
            screen.blit(round_surf, (50, 55))
            name_surf = font_bat_large.render(enemy_name, True, WHITE)
            screen.blit(name_surf, (50, 80))

            # HP Bar
            hp_bar_rect = pygame.Rect(50, 120, 250, 22)
            pygame.draw.rect(screen, HP_BG,    hp_bar_rect)
            pygame.draw.rect(screen, UI_BOX_BDR, hp_bar_rect, 2)
            pygame.draw.rect(screen, HP_GREEN, (52, 122, 246, 18))
            screen.blit(font_bat_med.render("120 / 120", True, WHITE), (315, 124))

            # Player Box UI Frame (bottom-left)
            pygame.draw.rect(screen, UI_BOX_BG,  (40, 520, 380, 120), border_radius=6)
            pygame.draw.rect(screen, UI_BOX_BDR, (40, 520, 380, 120), 3, border_radius=6)
            screen.blit(player_avatar, (55, 535))
            pygame.draw.rect(screen, UI_BOX_BDR, (55, 535, 90, 90), 2)

            for i in range(player_hearts):
                screen.blit(heart_img, (165 + (i * 24), 540))

            pygame.draw.rect(screen, BLACK,     (165, 575, 150, 35))
            pygame.draw.rect(screen, UI_BOX_BDR, (165, 575, 150, 35), 2)
            heart_counter_str = f"{player_hearts} / {max_hearts}"
            recipe_surf = font_bat_med.render(heart_counter_str, True, WHITE)
            screen.blit(recipe_surf, recipe_surf.get_rect(center=(240, 592)))

            # Dialogue Panel (bottom-right)
            pygame.draw.rect(screen, UI_BOX_BG,  (450, 540, 530, 90), border_radius=6)
            pygame.draw.rect(screen, UI_BOX_BDR, (450, 540, 530, 90), 3, border_radius=6)
            dial_text = "Piliin ang 2 sangkap sa Bayong!"
            screen.blit(font_bat_small.render(dial_text, True, WHITE), (472, 575))

            n_hov = bat_next_btn_rect.collidepoint(mouse_pos)
            hovering_any = n_hov
            n_col = GOLD if n_hov else DARK_GOLD
            pygame.draw.rect(screen, BLACK, bat_next_btn_rect)
            pygame.draw.rect(screen, n_col, bat_next_btn_rect, 2)
            n_txt = font_bat_small.render("NEXT >", True, n_col)
            screen.blit(n_txt, n_txt.get_rect(center=bat_next_btn_rect.center))

        # ---- BAYONG STATE ----
        elif battle_game_state == "BAYONG":
            screen.blit(bg_bayong, (0, 0))
            pygame.draw.rect(screen, UI_BOX_BG,  (40, 30, 944, 65), border_radius=4)
            pygame.draw.rect(screen, UI_BOX_BDR, (40, 30, 944, 65), 2, border_radius=4)
            title_surf = font_bat_large.render("BAYONG - PUMILI NG 2 SANGKAP", True, GOLD)
            screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH // 2, 62)))

            for idx, ing_name in enumerate(ALL_INGREDIENTS):
                col = idx % 4
                row = idx // 4
                box_rect = pygame.Rect(65 + (col * 230), 180 + (row * 150), 210, 115)

                if ing_name in selected_ingredients:
                    bg_col, bdr_col = (60, 45, 30), GOLD
                elif box_rect.collidepoint(mouse_pos):
                    bg_col, bdr_col = (40, 32, 25), WHITE
                    hovering_any = True
                else:
                    bg_col, bdr_col = UI_BOX_BG, UI_BOX_BDR

                pygame.draw.rect(screen, bg_col, box_rect, border_radius=6)
                pygame.draw.rect(screen, bdr_col, box_rect, 2, border_radius=6)
                screen.blit(ING_IMAGES[ing_name], (box_rect.x + 75, box_rect.y + 15))
                ing_surf = font_bat_small.render(ing_name, True, WHITE)
                screen.blit(ing_surf, ing_surf.get_rect(center=(box_rect.centerx, box_rect.y + 95)))

            cnt_str  = f"NAPILI: {len(selected_ingredients)} / 2"
            cnt_shad = font_bat_med.render(cnt_str, True, BLACK)
            cnt_main = font_bat_med.render(cnt_str, True, GOLD)
            screen.blit(cnt_shad, (67, 562))
            screen.blit(cnt_main, (65, 560))

            if len(selected_ingredients) == 2:
                p_hov = bat_proceed_btn_rect.collidepoint(mouse_pos)
                hovering_any = hovering_any or p_hov
                p_col = GOLD if p_hov else DARK_GOLD
                pygame.draw.rect(screen, UI_BOX_BG,  bat_proceed_btn_rect, border_radius=4)
                pygame.draw.rect(screen, p_col, bat_proceed_btn_rect, 2, border_radius=4)
                p_txt = font_bat_med.render("PROCEED >", True, p_col)
                screen.blit(p_txt, p_txt.get_rect(center=bat_proceed_btn_rect.center))

        # ---- POT_CRAFT STATE ----
        elif battle_game_state == "POT_CRAFT":
            screen.blit(bg_pot_craft, (0, 0))
            draw_shadow_text(screen, "PAGHALO NG SANGKAP", font_bat_large, GOLD, (SCREEN_WIDTH // 2, 90))

            slot1_rect = pygame.Rect(242, 170, 210, 140)
            slot2_rect = pygame.Rect(572, 170, 210, 140)

            pygame.draw.rect(screen, UI_BOX_BG,  slot1_rect, border_radius=8)
            pygame.draw.rect(screen, UI_BOX_BDR, slot1_rect, 3, border_radius=8)
            ing1 = selected_ingredients[0]
            screen.blit(ING_IMAGES[ing1], (slot1_rect.centerx - 30, slot1_rect.y + 25))
            s1_surf = font_bat_small.render(ing1, True, WHITE)
            screen.blit(s1_surf, s1_surf.get_rect(center=(slot1_rect.centerx, slot1_rect.y + 110)))

            plus_surf = font_bat_large.render("+", True, GOLD)
            screen.blit(plus_surf, plus_surf.get_rect(center=(512, 240)))

            pygame.draw.rect(screen, UI_BOX_BG,  slot2_rect, border_radius=8)
            pygame.draw.rect(screen, UI_BOX_BDR, slot2_rect, 3, border_radius=8)
            ing2 = selected_ingredients[1]
            screen.blit(ING_IMAGES[ing2], (slot2_rect.centerx - 30, slot2_rect.y + 25))
            s2_surf = font_bat_small.render(ing2, True, WHITE)
            screen.blit(s2_surf, s2_surf.get_rect(center=(slot2_rect.centerx, slot2_rect.y + 110)))

            pot_cx, pot_cy = 512, 430
            if craft_anim_timer > 0:
                for _ in range(12):
                    bx = pot_cx + random.randint(-50, 50)
                    by = pot_cy - 20 - random.randint(0, 80)
                    col = (random.randint(100, 255), random.randint(50, 150), random.randint(200, 255))
                    pygame.draw.circle(screen, col, (bx, by), random.randint(4, 12))
                    pygame.draw.circle(screen, WHITE, (bx - 2, by - 2), 2)
                screen.blit(cauldron_img, (pot_cx - 60, pot_cy - 60))
            elif craft_result is None:
                for _ in range(3):
                    bx = pot_cx + random.randint(-40, 40)
                    by = pot_cy - 30 - (effect_timer % 40) + random.randint(-10, 10)
                    pygame.draw.circle(screen, (155, 48, 255), (bx, by), random.randint(3, 7))
                screen.blit(cauldron_img, (pot_cx - 60, pot_cy - 60))
                q_surf = font_bat_large.render("?", True, GOLD)
                screen.blit(q_surf, q_surf.get_rect(center=(pot_cx, pot_cy + 10)))
            elif craft_result == "TAMA":
                gr = 70 + (effect_timer % 10)
                gs = pygame.Surface((gr*2, gr*2), pygame.SRCALPHA)
                pygame.draw.circle(gs, (0, 255, 100, 50), (gr, gr), gr)
                screen.blit(gs, (pot_cx - gr, pot_cy - gr))
                screen.blit(cauldron_img,  (pot_cx - 60, pot_cy - 60))
                screen.blit(potion_ok_img, (pot_cx - 40, pot_cy - 70))
            elif craft_result == "MALI":
                gr = 65 + (effect_timer % 5)
                gs = pygame.Surface((gr*2, gr*2), pygame.SRCALPHA)
                pygame.draw.circle(gs, (230, 40, 40, 60), (gr, gr), gr)
                screen.blit(gs, (pot_cx - gr, pot_cy - gr))
                screen.blit(cauldron_img, (pot_cx - 60, pot_cy - 60))

            # Enemy status box (right)
            enemy_box = pygame.Rect(765, 350, 190, 210)
            pygame.draw.rect(screen, UI_BOX_BG,  enemy_box, border_radius=6)
            pygame.draw.rect(screen, UI_BOX_BDR, enemy_box, 2, border_radius=6)
            mini_enemy = pygame.transform.scale(enemy_img, (150, 125))
            screen.blit(mini_enemy, (enemy_box.x + 20, enemy_box.y + 15))
            if craft_result == "TAMA":
                hp_txt = font_bat_small.render("0 / 120", True, RED)
                screen.blit(hp_txt, hp_txt.get_rect(center=(enemy_box.centerx, enemy_box.y + 165)))
                def_surf = font_bat_med.render("DEFEATED", True, RED)
                strip = pygame.Surface((150, 25), pygame.SRCALPHA)
                strip.fill((0, 0, 0, 180))
                screen.blit(strip, (enemy_box.x + 20, enemy_box.y + 65))
                screen.blit(def_surf, def_surf.get_rect(center=(enemy_box.centerx, enemy_box.y + 77)))
            else:
                hp_txt = font_bat_small.render("120 / 120", True, HP_GREEN)
                screen.blit(hp_txt, hp_txt.get_rect(center=(enemy_box.centerx, enemy_box.y + 165)))

            # Info guide box (left)
            info_box = pygame.Rect(65, 350, 190, 210)
            pygame.draw.rect(screen, UI_BOX_BG,  info_box, border_radius=6)
            pygame.draw.rect(screen, UI_BOX_BDR, info_box, 2, border_radius=6)
            mali_txt = font_bat_small.render("MALI = -1", True, RED)
            screen.blit(mali_txt, (info_box.x + 15, info_box.y + 25))
            screen.blit(heart_img, (info_box.x + 15 + mali_txt.get_width() + 6, info_box.y + 19))
            screen.blit(font_bat_small.render("GAMITIN ANG",        True, WHITE), (info_box.x + 15, info_box.y + 75))
            screen.blit(font_bat_small.render("TAMANG SANGKAP",     True, WHITE), (info_box.x + 15, info_box.y + 95))
            screen.blit(font_bat_small.render("UPANG MANALO!",      True, WHITE), (info_box.x + 15, info_box.y + 115))

            # Action buttons
            if craft_result is None:
                g_hov = bat_gumawa_btn_rect.collidepoint(mouse_pos)
                hovering_any = g_hov
                g_col = GOLD if g_hov else DARK_GOLD
                pygame.draw.rect(screen, UI_BOX_BG, bat_gumawa_btn_rect, border_radius=6)
                pygame.draw.rect(screen, g_col, bat_gumawa_btn_rect, 3, border_radius=6)
                g_txt = font_bat_med.render("IHALO!", True, g_col)
                screen.blit(g_txt, g_txt.get_rect(center=bat_gumawa_btn_rect.center))
            elif craft_result == "TAMA":
                draw_shadow_text(screen, "TAMA! NATALO MO ANG ENGKANTO!", font_bat_med, GREEN, (SCREEN_WIDTH // 2, 530))
                nr_hov = bat_nextround_btn.collidepoint(mouse_pos)
                hovering_any = nr_hov
                nr_col = (50, 205, 50) if nr_hov else (34, 139, 34)
                pygame.draw.rect(screen, UI_BOX_BG, bat_nextround_btn, border_radius=6)
                pygame.draw.rect(screen, nr_col, bat_nextround_btn, 3, border_radius=6)
                nr_txt = font_bat_med.render("NEXT ROUND >", True, nr_col)
                screen.blit(nr_txt, nr_txt.get_rect(center=bat_nextround_btn.center))
            elif craft_result == "MALI":
                res_str = f"MALI! NABAWASAN KA! ({player_hearts} / {max_hearts} NA LANG BUHAY MO)"
                draw_shadow_text(screen, res_str, font_bat_med, RED, (SCREEN_WIDTH // 2, 530))
                ta_hov = bat_tryagain_btn.collidepoint(mouse_pos)
                hovering_any = ta_hov
                ta_col = (255, 69, 0) if ta_hov else (178, 34, 34)
                pygame.draw.rect(screen, UI_BOX_BG, bat_tryagain_btn, border_radius=6)
                pygame.draw.rect(screen, ta_col, bat_tryagain_btn, 3, border_radius=6)
                ta_txt = font_bat_med.render("TRY AGAIN", True, ta_col)
                screen.blit(ta_txt, ta_txt.get_rect(center=bat_tryagain_btn.center))

    # --------------------------------------------------------
    # GAME OVER
    # --------------------------------------------------------
    elif current_state == STATE_GAMEOVER:
        screen.blit(bg_gameover, (0, 0))
        go_btn_rect = pygame.Rect((SCREEN_WIDTH // 2) - 140, 550, 280, 70)
        h_go = go_btn_rect.collidepoint(mouse_pos)
        hovering_any = h_go

        draw_shadow_text(screen, "GAME OVER",                        font_go_title, COLOR_RED,  (SCREEN_WIDTH // 2, 140), (3,3))
        draw_shadow_text(screen, "Naubos ang iyong pagkakataon...",  font_go_sub,   COLOR_GRAY, (SCREEN_WIDTH // 2, 250), (2,2))
        draw_shadow_text(screen, "Binalot ng dilim ang baryo.",      font_go_sub,   COLOR_GRAY, (SCREEN_WIDTH // 2, 300), (2,2))

        btn_color = (120, 50, 50) if h_go else (80, 30, 30)
        pygame.draw.rect(screen, btn_color, go_btn_rect, border_radius=5)
        pygame.draw.rect(screen, COLOR_GOLD, go_btn_rect, 2, border_radius=5)
        go_txt = font_go_btn.render("TRY AGAIN", False, COLOR_GOLD)
        screen.blit(go_txt, go_txt.get_rect(center=go_btn_rect.center))

    # --------------------------------------------------------
    # PANALO (VICTORY)
    # --------------------------------------------------------
    elif current_state == STATE_PANALO:
        screen.blit(bg_panalo, (0, 0))
        pan_btn_rect = pygame.Rect((SCREEN_WIDTH // 2) - 140, 540, 280, 70)
        h_pan = pan_btn_rect.collidepoint(mouse_pos)
        hovering_any = h_pan

        draw_shadow_text(screen, "PANALO!",                              font_pan_title, COLOR_GOLD, (SCREEN_WIDTH // 2, 180), (3,3))
        draw_shadow_text(screen, "Natalo mo ang mga Engkanto at",        font_pan_sub,   COLOR_WHT,  (SCREEN_WIDTH // 2, 250), (2,2))
        draw_shadow_text(screen, "nailigtas ang baryo!",                 font_pan_sub,   COLOR_WHT,  (SCREEN_WIDTH // 2, 300), (2,2))

        btn_color = (80, 70, 50) if h_pan else (50, 40, 30)
        pygame.draw.rect(screen, btn_color, pan_btn_rect, border_radius=5)
        pygame.draw.rect(screen, COLOR_GOLD, pan_btn_rect, 2, border_radius=5)
        pan_txt = font_pan_btn.render("BACK TO MAIN MENU", False, COLOR_GOLD)
        screen.blit(pan_txt, pan_txt.get_rect(center=pan_btn_rect.center))

    # --------------------------------------------------------
    # HOW TO PLAY  (exact copy ng howtoplay.py render)
    # --------------------------------------------------------
    elif current_state == STATE_HOWTOPLAY:
        screen.fill(BG_DARK)
        htp_back_rect = pygame.Rect(412, 565, 200, 45)
        h_back = htp_back_rect.collidepoint(mouse_pos)
        hovering_any = h_back

        # --- MAIN FRAME PANEL ---
        main_panel = pygame.Rect(50, 40, 924, 600)
        pygame.draw.rect(screen, UI_BOX_BG,  main_panel, border_radius=12)
        pygame.draw.rect(screen, UI_BOX_BDR, main_panel, 4, border_radius=12)

        # --- TOP HEADER BANNER ---
        header_rect = pygame.Rect(50, 40, 924, 75)
        pygame.draw.rect(screen, (40, 30, 25), header_rect, border_top_left_radius=12, border_top_right_radius=12)
        pygame.draw.line(screen, UI_BOX_BDR, (50, 115), (974, 115), 4)

        # Title with shadow (topleft pos style like original)
        title_text = "PAANO MAGLARO"
        shadow_title = font_htp_title.render(title_text, True, BLACK)
        title_surf  = font_htp_title.render(title_text, True, GOLD)
        title_rect  = title_surf.get_rect(center=(SCREEN_WIDTH // 2, 78))
        screen.blit(shadow_title, (title_rect.x + 3, title_rect.y + 3))
        screen.blit(title_surf, title_rect)

        # --- INSTRUCTIONS ROWS (ICON + TEXT) ---
        start_y      = 160
        row_spacing  = 100
        icon_x       = 120
        text_x       = 210

        # Row 1
        screen.blit(htp_bayong,   (icon_x, start_y))
        shadow = font_htp_med.render("Pumili ng 3 sangkap sa Bayong.", True, BLACK)
        main   = font_htp_med.render("Pumili ng 3 sangkap sa Bayong.", True, WHITE)
        screen.blit(shadow, (text_x + 2, start_y + 18 + 2))
        screen.blit(main,   (text_x,     start_y + 18))

        # Row 2
        screen.blit(htp_cauldron, (icon_x, start_y + row_spacing))
        shadow = font_htp_med.render("Pagsamahin ang mga ito upang makagawa ng gayuma.", True, BLACK)
        main   = font_htp_med.render("Pagsamahin ang mga ito upang makagawa ng gayuma.", True, WHITE)
        screen.blit(shadow, (text_x + 2, start_y + row_spacing + 18 + 2))
        screen.blit(main,   (text_x,     start_y + row_spacing + 18))

        # Row 3
        screen.blit(htp_magic,    (icon_x, start_y + row_spacing * 2))
        shadow = font_htp_med.render("Kung tama ang gayuma, mahisina ang Engkanto.", True, BLACK)
        main   = font_htp_med.render("Kung tama ang gayuma, mahisina ang Engkanto.", True, WHITE)
        screen.blit(shadow, (text_x + 2, start_y + row_spacing * 2 + 18 + 2))
        screen.blit(main,   (text_x,     start_y + row_spacing * 2 + 18))

        # Row 4 (red warning)
        screen.blit(htp_heart,    (icon_x, start_y + row_spacing * 3))
        shadow = font_htp_med.render("3 pagkakamali = Game Over!", True, BLACK)
        main   = font_htp_med.render("3 pagkakamali = Game Over!", True, RED)
        screen.blit(shadow, (text_x + 2, start_y + row_spacing * 3 + 18 + 2))
        screen.blit(main,   (text_x,     start_y + row_spacing * 3 + 18))

        # Back button
        btn_col_htp = GOLD if h_back else DARK_GOLD
        pygame.draw.rect(screen, BLACK,       htp_back_rect, border_radius=6)
        pygame.draw.rect(screen, btn_col_htp, htp_back_rect, 3, border_radius=6)
        b_txt = font_htp_med.render("< BACK", True, btn_col_htp)
        screen.blit(b_txt, b_txt.get_rect(center=htp_back_rect.center))

    # --------------------------------------------------------
    # CREDITS  (exact copy ng 12credit.py render)
    # --------------------------------------------------------
    elif current_state == STATE_CREDITS:
        screen.blit(bg_credits, (0, 0))
        crd_back_rect = pygame.Rect((SCREEN_WIDTH // 2) - 100, 580, 200, 45)
        h_crd_back = crd_back_rect.collidepoint(mouse_pos)
        hovering_any = h_crd_back

        # Helper: centered text with shadow (mirrors draw_centered_text_shadow in 12credit.py)
        def _crd_text(text, font, color, center_y):
            shadow = font.render(text, True, BLACK)
            screen.blit(shadow, shadow.get_rect(center=(SCREEN_WIDTH // 2 + 3, center_y + 3)))
            main = font.render(text, True, color)
            screen.blit(main, main.get_rect(center=(SCREEN_WIDTH // 2, center_y)))

        # 1. Title
        _crd_text("CREDITS", font_crd_title, GOLD, 100)

        # 2. Developers
        _crd_text("DEVELOPERS",        font_crd_header, GOLD,  200)
        _crd_text("Engkantadiks Team", font_crd_cont,   WHITE, 235)

        # 3. Art & Design
        _crd_text("ART & DESIGN",      font_crd_header, GOLD,  300)
        _crd_text("Engkantadiks Team", font_crd_cont,   WHITE, 335)

        # 4. Music & Sound
        _crd_text("MUSIC & SOUND",     font_crd_header, GOLD,  400)
        _crd_text("Engkantadiks Team", font_crd_cont,   WHITE, 435)

        # 5. Footer
        _crd_text("SALAMAT SA PAGLARO!", font_crd_footer, GOLD, 510)

        # Back button
        btn_col_crd = GOLD if h_crd_back else DARK_GOLD
        pygame.draw.rect(screen, (15, 12, 10), crd_back_rect, border_radius=6)
        pygame.draw.rect(screen, btn_col_crd,  crd_back_rect, 3, border_radius=6)
        cb_txt = font_crd_header.render("< BACK", True, btn_col_crd)
        screen.blit(cb_txt, cb_txt.get_rect(center=crd_back_rect.center))

    # ============================================================
    # OVERLAYS (FADE & PAUSE)
    # ============================================================
    if fade_state == "FADING_OUT":
        fade_alpha += 15
        if fade_alpha >= 255:
            fade_alpha = 255
            current_state = next_state_after_fade
            fade_state = "FADING_IN"
    elif fade_state == "FADING_IN":
        fade_alpha -= 15
        if fade_alpha <= 0:
            fade_alpha = 0
            fade_state = None

    if fade_alpha > 0:
        fade_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        fade_surf.set_alpha(fade_alpha)
        fade_surf.fill((0, 0, 0))
        screen.blit(fade_surf, (0, 0))

    if is_paused:
        pause_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pause_overlay.fill((0, 0, 0, 180))
        screen.blit(pause_overlay, (0, 0))
        
        pygame.draw.rect(screen, UI_BOX_BG, pause_box_rect, border_radius=12)
        pygame.draw.rect(screen, UI_BOX_BDR, pause_box_rect, 4, border_radius=12)
        draw_shadow_text(screen, "GAME PAUSED", font_menu_sub, GOLD, (pause_box_rect.centerx, pause_box_rect.y + 20))
        
        p_hov_cont = pause_btn_continue.collidepoint(mouse_pos)
        p_hov_aud = pause_btn_audio.collidepoint(mouse_pos)
        p_hov_quit = pause_btn_quit.collidepoint(mouse_pos)
        hovering_any = hovering_any or p_hov_cont or p_hov_aud or p_hov_quit

        for btn, hov, text in [
            (pause_btn_continue, p_hov_cont, "RESUME GAME"),
            (pause_btn_audio, p_hov_aud, f"AUDIO: {'ON' if sound_enabled else 'OFF'}"),
            (pause_btn_quit, p_hov_quit, "QUIT TO MAIN MENU")
        ]:
            col = GOLD if hov else DARK_GOLD
            pygame.draw.rect(screen, BLACK, btn, border_radius=6)
            pygame.draw.rect(screen, col, btn, 2, border_radius=6)
            txt_surf = font_menu_btn.render(text, True, col)
            screen.blit(txt_surf, txt_surf.get_rect(center=btn.center))

    # ============================================================
    # CURSOR UPDATE
    # ============================================================
    if hovering_any:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
