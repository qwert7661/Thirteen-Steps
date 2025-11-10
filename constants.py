import pygame as pg
pg.init()
pg.font.init()

# Game Configs ########################################################################################################
MAX_HAND_SIZE = 5

# Setting up Screen, Clock & Font #####################################################################################
SCREEN_SIZE = (1000,800)
screen = pg.display.set_mode(SCREEN_SIZE)
pg.display.set_caption("Bricks")
clock = pg.time.Clock()
font = pg.font.Font(None,30)
bigfont = pg.font.Font(None,75)
music = pg.mixer.Sound('assets/music.mp3')

# Sizes and Positions #################################################################################################
SCREEN_CENTER = (SCREEN_SIZE[0]/2, SCREEN_SIZE[1]/2)
CARD_SIZE = (138,200)
DECK_POS  = (100,180)
HAND_CARD_POS  = (SCREEN_CENTER[0]-438, SCREEN_SIZE[1]-220)
JOKER_CARD_POS = (SCREEN_CENTER[0]+100, SCREEN_SIZE[1]-220)
HAND_OFFSET = JOKER_OFFSET  = 50
    # Text & Buttons
LOWEST_TEXT_POS  = ( 50, 50)
HIGHEST_TEXT_POS = ( 50,100)
EMPTIES_TEXT_POS = ( 50,150)
RULES_BUTTON_POS = (200, 50)
REMAINING_POS    = (740,200)
REMAINING_OFFSET = ( 80, 20)
    # Tower
        # Tower Basics
TOWER_OFFSET = 175
TOWER_RAISE  = 100
TOWER_CENTER = (SCREEN_CENTER[0], SCREEN_CENTER[1] - TOWER_RAISE)
LAYER_HEIGHT_OFFSET = 5
        # Tower Spots
SPOT_0_POS = (TOWER_CENTER[0]-TOWER_OFFSET,TOWER_CENTER[1]-TOWER_OFFSET)
SPOT_1_POS = (TOWER_CENTER[0]+TOWER_OFFSET,TOWER_CENTER[1]-TOWER_OFFSET)
SPOT_2_POS = (TOWER_CENTER[0]-TOWER_OFFSET,TOWER_CENTER[1]+TOWER_OFFSET)
SPOT_3_POS = (TOWER_CENTER[0]+TOWER_OFFSET,TOWER_CENTER[1]+TOWER_OFFSET)

        # Tower Spot Rects
SPOT_0_EVEN_RECT = pg.rect.Rect(SPOT_0_POS[0]             , SPOT_0_POS[1]             , CARD_SIZE[0], CARD_SIZE[1])
SPOT_1_EVEN_RECT = pg.rect.Rect(SPOT_1_POS[0]-CARD_SIZE[1], SPOT_1_POS[1]             , CARD_SIZE[1], CARD_SIZE[0])
SPOT_2_EVEN_RECT = pg.rect.Rect(SPOT_2_POS[0]             , SPOT_2_POS[1]-CARD_SIZE[0], CARD_SIZE[1], CARD_SIZE[0])
SPOT_3_EVEN_RECT = pg.rect.Rect(SPOT_3_POS[0]-CARD_SIZE[0], SPOT_3_POS[1]-CARD_SIZE[1], CARD_SIZE[0], CARD_SIZE[1])
SPOT_0_ODD_RECT  = pg.rect.Rect(SPOT_0_POS[0]             , SPOT_0_POS[1]             , CARD_SIZE[1], CARD_SIZE[0])
SPOT_1_ODD_RECT  = pg.rect.Rect(SPOT_1_POS[0]-CARD_SIZE[0], SPOT_1_POS[1]             , CARD_SIZE[0], CARD_SIZE[1])
SPOT_2_ODD_RECT  = pg.rect.Rect(SPOT_2_POS[0]             , SPOT_2_POS[1]-CARD_SIZE[1], CARD_SIZE[0], CARD_SIZE[1])
SPOT_3_ODD_RECT  = pg.rect.Rect(SPOT_3_POS[0]-CARD_SIZE[1], SPOT_3_POS[1]-CARD_SIZE[0], CARD_SIZE[1], CARD_SIZE[0])
    # Arrows
        # Tower Arrow Offsets
SIDE_UPPER_Y_OFFSET = 135
SIDE_LOWER_Y_OFFSET = 197
ABOVE_Y_OFFSET      = -52
BELOW_Y_OFFSET      = 370
FAR_LEFT_X_OFFSET   = -60
FAR_RIGHT_X_OFFSET  =  20
MED_LEFT_X_OFFSET   = 132
MED_RIGHT_X_OFFSET  = 194
        # Tower Arrow Positions
UPPER_RIGHT_ARROW_POS  = (SPOT_0_POS[0] +  FAR_LEFT_X_OFFSET, SPOT_0_POS[1] + SIDE_UPPER_Y_OFFSET)
LOWER_RIGHT_ARROW_POS  = (SPOT_0_POS[0] +  FAR_LEFT_X_OFFSET, SPOT_0_POS[1] + SIDE_LOWER_Y_OFFSET)
UPPER_LEFT_ARROW_POS   = (SPOT_1_POS[0] + FAR_RIGHT_X_OFFSET, SPOT_1_POS[1] + SIDE_UPPER_Y_OFFSET)
LOWER_LEFT_ARROW_POS   = (SPOT_1_POS[0] + FAR_RIGHT_X_OFFSET, SPOT_1_POS[1] + SIDE_LOWER_Y_OFFSET)
LEFTER_DOWN_ARROW_POS  = (SPOT_0_POS[0] +  MED_LEFT_X_OFFSET, SPOT_0_POS[1] + ABOVE_Y_OFFSET)
RIGHTER_DOWN_ARROW_POS = (SPOT_0_POS[0] + MED_RIGHT_X_OFFSET, SPOT_0_POS[1] + ABOVE_Y_OFFSET)
LEFTER_UP_ARROW_POS    = (SPOT_0_POS[0] +  MED_LEFT_X_OFFSET, SPOT_0_POS[1] + BELOW_Y_OFFSET)
RIGHTER_UP_ARROW_POS   = (SPOT_0_POS[0] + MED_RIGHT_X_OFFSET, SPOT_0_POS[1] + BELOW_Y_OFFSET)
        # Hand and Joker Arrows
PLAYABLE_CARD_ARROW_POS  = [HAND_CARD_POS[0]+5, HAND_CARD_POS[1]-50]
PLAYABLE_JOKER_ARROW_POS = [PLAYABLE_CARD_ARROW_POS[0]+540, PLAYABLE_CARD_ARROW_POS[1]]

# Buttons
rules_button_text = font.render("RULES",True,'White')
rules_button_surf = pg.Surface((80,30))
rules_button_surf.fill((0,50,200))
rules_button_surf.blit(rules_button_text,(5,7))
rules_button_rect = rules_button_surf.get_rect(topleft=RULES_BUTTON_POS)
music_button_surf = pg.image.load('assets/music_symbol.png')
music_button_surf = pg.transform.scale(music_button_surf, (40,40))
music_button_rect = music_button_surf.get_rect(topleft = (925,725))
music_off_surf = pg.image.load('assets/cancel.png')
music_off_surf = pg.transform.scale(music_off_surf, (20,20))
music_off_rect = music_off_surf.get_rect(topleft = (925,725))

# Other Screens
title_surf = pg.image.load("assets/title.png")
title_surf = pg.transform.scale(title_surf, SCREEN_SIZE)
rules_surf = pg.image.load("assets/rules.png")
rules_surf = pg.transform.scale(rules_surf, SCREEN_SIZE)

# Drawing the Arrow
arrow_surf = pg.surface.Surface((40,24),pg.SRCALPHA)
pg.draw.rect(arrow_surf,'yellow',(0,8,20,8))
pg.draw.rect(arrow_surf,'black' ,(2,10,20,4))
pg.draw.polygon(arrow_surf,'yellow',((20,0),(20,24),(40,12)))
pg.draw.polygon(arrow_surf,'black' ,((22,4),(22,20),(36,12)))
right_arrow_surf = arrow_surf
left_arrow_surf  = pg.transform.rotate(arrow_surf,180)
down_arrow_surf  = pg.transform.rotate(arrow_surf,-90)
up_arrow_surf    = pg.transform.rotate(arrow_surf,90)