from constants import *
from utils import *
from card import Card
from itertools import chain
import random as rng
import sys
import pygame as pg
pg.init()
pg.font.init()

print("Welcome to Bricks!")

music.play(loops = -1)

# Initializing Cards
if True:
    cBack = Card(name='back', rank=0, suit='none', surf=pg.image.load('../playing_cards/card_back.png'))

    cRJ = Card(name='redjoker', rank = -1, suit ='none', surf=pg.image.load('../playing_cards/red_joker.png'))
    cBJ = Card(name='blackjoker', rank = -1, suit = 'none', surf = pg.image.load('../playing_cards/black_joker.png'))

    cAh = Card(name='🂱A♥', rank=1, suit='heart', surf=pg.image.load('../playing_cards/ace_of_hearts.png'))
    c2h = Card(name='🂲2♥', rank=2, suit='heart', surf=pg.image.load('../playing_cards/2_of_hearts.png'))
    c3h = Card(name='🂳3♥', rank=3, suit='heart', surf=pg.image.load('../playing_cards/3_of_hearts.png'))
    c4h = Card(name='🂴4♥', rank=4, suit='heart', surf=pg.image.load('../playing_cards/4_of_hearts.png'))
    c5h = Card(name='🂵5♥', rank=5, suit='heart', surf=pg.image.load('../playing_cards/5_of_hearts.png'))
    c6h = Card(name='🂶6♥', rank=6, suit='heart', surf=pg.image.load('../playing_cards/6_of_hearts.png'))
    c7h = Card(name='🂷7♥', rank=7, suit='heart', surf=pg.image.load('../playing_cards/7_of_hearts.png'))
    c8h = Card(name='🂸8♥', rank=8, suit='heart', surf=pg.image.load('../playing_cards/8_of_hearts.png'))
    c9h = Card(name='🂹9♥', rank=9, suit='heart', surf=pg.image.load('../playing_cards/9_of_hearts.png'))
    c10h = Card(name='🂺10♥', rank=10, suit='heart', surf=pg.image.load('../playing_cards/10_of_hearts.png'))
    cJh = Card(name='🂻J♥', rank=11, suit='heart', surf=pg.image.load('../playing_cards/jack_of_hearts2.png'))
    cQh = Card(name='🂽Q♥', rank=12, suit='heart', surf=pg.image.load('../playing_cards/queen_of_hearts2.png'))
    cKh = Card(name='🂾K♥', rank=13, suit='heart', surf=pg.image.load('../playing_cards/king_of_hearts2.png'))

    cAd = Card(name='🃁A♦', rank=1, suit='diamond', surf=pg.image.load('../playing_cards/ace_of_diamonds.png'))
    c2d = Card(name='🃂2♦', rank=2, suit='diamond', surf=pg.image.load('../playing_cards/2_of_diamonds.png'))
    c3d = Card(name='🃃3♦', rank=3, suit='diamond', surf=pg.image.load('../playing_cards/3_of_diamonds.png'))
    c4d = Card(name='🃄4♦', rank=4, suit='diamond', surf=pg.image.load('../playing_cards/4_of_diamonds.png'))
    c5d = Card(name='🃅5♦', rank=5, suit='diamond', surf=pg.image.load('../playing_cards/5_of_diamonds.png'))
    c6d = Card(name='🃆6♦', rank=6, suit='diamond', surf=pg.image.load('../playing_cards/6_of_diamonds.png'))
    c7d = Card(name='🃇7♦', rank=7, suit='diamond', surf=pg.image.load('../playing_cards/7_of_diamonds.png'))
    c8d = Card(name='🃈8♦', rank=8, suit='diamond', surf=pg.image.load('../playing_cards/8_of_diamonds.png'))
    c9d = Card(name='🃉9♦', rank=9, suit='diamond', surf=pg.image.load('../playing_cards/9_of_diamonds.png'))
    c10d = Card(name='🃊10♦', rank=10, suit='diamond', surf=pg.image.load('../playing_cards/10_of_diamonds.png'))
    cJd = Card(name='🃋J♦', rank=11, suit='diamond', surf=pg.image.load('../playing_cards/jack_of_diamonds2.png'))
    cQd = Card(name='🃍Q♦', rank=12, suit='diamond', surf=pg.image.load('../playing_cards/queen_of_diamonds2.png'))
    cKd = Card(name='🃎K♦', rank=13, suit='diamond', surf=pg.image.load('../playing_cards/king_of_diamonds2.png'))

    cAc = Card(name='🃑A♣', rank=1, suit='club', surf=pg.image.load('../playing_cards/ace_of_clubs.png'))
    c2c = Card(name='🃒2♣', rank=2, suit='club', surf=pg.image.load('../playing_cards/2_of_clubs.png'))
    c3c = Card(name='🃓3♣', rank=3, suit='club', surf=pg.image.load('../playing_cards/3_of_clubs.png'))
    c4c = Card(name='🃔4♣', rank=4, suit='club', surf=pg.image.load('../playing_cards/4_of_clubs.png'))
    c5c = Card(name='🃕5♣', rank=5, suit='club', surf=pg.image.load('../playing_cards/5_of_clubs.png'))
    c6c = Card(name='🃖6♣', rank=6, suit='club', surf=pg.image.load('../playing_cards/6_of_clubs.png'))
    c7c = Card(name='🃗7♣', rank=7, suit='club', surf=pg.image.load('../playing_cards/7_of_clubs.png'))
    c8c = Card(name='🃘8♣', rank=8, suit='club', surf=pg.image.load('../playing_cards/8_of_clubs.png'))
    c9c = Card(name='🃙9♣', rank=9, suit='club', surf=pg.image.load('../playing_cards/9_of_clubs.png'))
    c10c = Card(name='🃚10♣', rank=10, suit='club', surf=pg.image.load('../playing_cards/10_of_clubs.png'))
    cJc = Card(name='🃛J♣', rank=11, suit='club', surf=pg.image.load('../playing_cards/jack_of_clubs2.png'))
    cQc = Card(name='🃝Q♣', rank=12, suit='club', surf=pg.image.load('../playing_cards/queen_of_clubs2.png'))
    cKc = Card(name='🃞K♣', rank=13, suit='club', surf=pg.image.load('../playing_cards/king_of_clubs2.png'))

    cAs = Card(name='🂡A♤', rank=1, suit='spade', surf=pg.image.load('../playing_cards/ace_of_spades.png'))
    c2s = Card(name='🂢2♤', rank=2, suit='spade', surf=pg.image.load('../playing_cards/2_of_spades.png'))
    c3s = Card(name='🂣3♤', rank=3, suit='spade', surf=pg.image.load('../playing_cards/3_of_spades.png'))
    c4s = Card(name='🂤4♤', rank=4, suit='spade', surf=pg.image.load('../playing_cards/4_of_spades.png'))
    c5s = Card(name='🂥5♤', rank=5, suit='spade', surf=pg.image.load('../playing_cards/5_of_spades.png'))
    c6s = Card(name='🂦6♤', rank=6, suit='spade', surf=pg.image.load('../playing_cards/6_of_spades.png'))
    c7s = Card(name='🂧7♤', rank=7, suit='spade', surf=pg.image.load('../playing_cards/7_of_spades.png'))
    c8s = Card(name='🂨8♤', rank=8, suit='spade', surf=pg.image.load('../playing_cards/8_of_spades.png'))
    c9s = Card(name='🂩9♤', rank=9, suit='spade', surf=pg.image.load('../playing_cards/9_of_spades.png'))
    c10s = Card(name='🂪10♤', rank=10, suit='spade', surf=pg.image.load('../playing_cards/10_of_spades.png'))
    cJs = Card(name='🂫J♤', rank=11, suit='spade', surf=pg.image.load('../playing_cards/jack_of_spades2.png'))
    cQs = Card(name='🂭Q♤', rank=12, suit='spade', surf=pg.image.load('../playing_cards/queen_of_spades2.png'))
    cKs = Card(name='🂮K♤', rank=13, suit='spade', surf=pg.image.load('../playing_cards/king_of_spades2.png'))
# Game Class
class Bricks:
    def __init__(self):
        self.setup_methods()

    def setup_methods(self):
        self.running = True
        self.title = True
        self.rules = False
        self.playing = False
        self.music_on = True
        self.victory = False

        self.deck = [c2h, c3h, c4h, c5h, c6h, c7h, c8h, c9h, c10h, cJh, cQh, cKh, cAh,
                     c2d, c3d, c4d, c5d, c6d, c7d, c8d, c9d, c10d, cJd, cQd, cKd, cAd,
                     c2c, c3c, c4c, c5c, c6c, c7c, c8c, c9c, c10c, cJc, cQc, cKc, cAc,
                     c2s, c3s, c4s, c5s, c6s, c7s, c8s, c9s, c10s, cJs, cQs, cKs, cAs]
        self.hand = []
        self.jokers = [cRJ, cBJ]
        self.held_card = None
        self.held_source = None
        self.held_source_index = None

        self.layers = {
            "layer0" : [cBack, cBack, cBack, cBack],
            "layer1" : [cBack, cBack, cBack, cBack],
            "layer2" : [cBack, cBack, cBack, cBack],
            "layer3" : [cBack, cBack, cBack, cBack],
            "layer4" : [cBack, cBack, cBack, cBack],
            "layer5" : [cBack, cBack, cBack, cBack],
            "layer6" : [cBack, cBack, cBack, cBack],
            "layer7" : [cBack, cBack, cBack, cBack],
            "layer8" : [cBack, cBack, cBack, cBack],
            "layer9" : [cBack, cBack, cBack, cBack],
            "layer10": [cBack, cBack, cBack, cBack],
            "layer11": [cBack, cBack, cBack, cBack],
            "layer12": [cBack, cBack, cBack, cBack]}                             # Layers, filled with dummies
        rng.shuffle(self.deck)                          # Shuffle deck
        for i in range(4):
            self.layers["layer0"][i] = self.deck.pop()  # Draw four cards, the FOUNDATION
            self.position_tower_card(0,i)         # Positioning the FOUNDATION
        for i in range(MAX_HAND_SIZE):
            self.hand.append(self.deck.pop())           # Draws five cards, the HAND
        self.position_all_hand_cards()
        for i in range(2):
            self.position_joker_card(i)

    def get_tower_card(self, layer:int, spot:int):  # fetches the card object at layer, spot
        layer = "layer"+str(layer)                  # layer between 0-12, spot between 0-3
        return self.layers[layer][spot]
    def get_hand_card(self, index):                 # fetches the card object in HAND at index
        return self.hand[index]
    def get_joker_card(self, index):                  # fetches the card object in JOKER at index
        return self.jokers[index]
    def get_card_source(self, card):
        # Sets the source of the card and its index as a game.property
        for i in range(len(self.hand)):
            if card == self.hand[i]:
                self.held_source = 'hand'
                self.held_source_index = i
        for i in range(len(self.jokers)):
            if card == self.jokers[i]:
                self.held_source = 'jokers'
                self.held_source_index = i

    def get_layer_number(self, spot):                   # For simpler "corner" clicks, returns correct layer
        count = 0
        for l in range(13):
            if self.get_tower_card(l, spot) != cBack: count += 1
        return count
    def get_tricky_layer_number(self, spotA, spotB):    # For "overlapping" clicks in middle, returns layer and spot
        layer = None; spot = None
        countA = 0; countB = 0
        for l in range(13):
            if self.get_tower_card(l, spotA) != cBack: countA += 1
            if self.get_tower_card(l, spotB) != cBack: countB += 1
        if countA <= countB:
            layer = countA; spot = spotA
        if countB < countA:
            layer = countB; spot = spotB
        return layer, spot
    def get_lowest_layer(self):
        lowest = 13
        for l in reversed(range(13)):
            for s in range(4):
                if self.get_tower_card(l,s) == cBack:
                    if lowest > l: lowest = l
        return lowest
    def get_highest_layer(self):
        highest = 0
        for l in range(13):
            for s in range(4):
                if self.get_tower_card(l,s) != cBack:
                    if highest < l: highest = l
        return highest + 1
    def get_empty_spots(self):
        empties = 0
        for l in range(1,13):
            for s in range(4):
                card = self.get_tower_card(l,s)
                fund1, fund2 = self.get_fundamentals(l-1,s)
                if card == cBack and fund1 != cBack and fund2 != cBack:
                    empties += 1
        return empties


    def position_tower_card(self, layer:int, spot:int):  # Seems to be working correctly
        card = self.get_tower_card(layer, spot)
        if layer % 2 == 0:
            if spot == 1 or spot == 2:
                card.make_horizontal()
            card.rect = card.surf.get_rect()
            if spot == 0: card.rect.topleft     = SPOT_0_POS
            if spot == 1: card.rect.topright    = SPOT_1_POS
            if spot == 2: card.rect.bottomleft  = SPOT_2_POS
            if spot == 3: card.rect.bottomright = SPOT_3_POS
        if layer % 2 == 1:
            if spot == 0 or spot == 3:
                card.make_horizontal()
            card.rect = card.surf.get_rect()
            if spot == 0: card.rect.topleft     = SPOT_0_POS
            if spot == 1: card.rect.topright    = SPOT_1_POS
            if spot == 2: card.rect.bottomleft  = SPOT_2_POS
            if spot == 3: card.rect.bottomright = SPOT_3_POS
        card.rect.y -= (layer * LAYER_HEIGHT_OFFSET)

    def position_all_hand_cards(self):
        num = 0
        for card in self.hand:
            card.rect.topleft = (HAND_CARD_POS[0] + (num * HAND_OFFSET), HAND_CARD_POS[1])
            num += 1
    def position_joker_card(self, index):
        card = self.get_joker_card(index)
        card.rect.topleft = (JOKER_CARD_POS[0]  + (index * JOKER_OFFSET), JOKER_CARD_POS[1])

    def pickup_card(self, card):
        self.get_card_source(card)
        self.held_card = card
        if self.held_source == 'hand':
            self.hand.pop(self.held_source_index)
            self.position_all_hand_cards()
        if self.held_source == 'jokers':
            self.jokers.pop(self.held_source_index)


    def get_fundamentals(self, fund_layer, spot):
        fund1 = None; fund2 = None  # Get fundamentals, fund1 and fund2
        if fund_layer % 2 == 0:  # Placing on EVEN fundamental
            if spot == 0:
                fund1 = self.get_tower_card(fund_layer, 0)
                fund2 = self.get_tower_card(fund_layer, 1)
            elif spot == 1:
                fund1 = self.get_tower_card(fund_layer, 1)
                fund2 = self.get_tower_card(fund_layer, 3)
            elif spot == 2:
                fund1 = self.get_tower_card(fund_layer, 2)
                fund2 = self.get_tower_card(fund_layer, 0)
            elif spot == 3:
                fund1 = self.get_tower_card(fund_layer, 3)
                fund2 = self.get_tower_card(fund_layer, 2)
        elif fund_layer % 2 == 1:  # Placing on ODD fundamental
            if spot == 0:
                fund1 = self.get_tower_card(fund_layer, 0)
                fund2 = self.get_tower_card(fund_layer, 2)
            elif spot == 1:
                fund1 = self.get_tower_card(fund_layer, 1)
                fund2 = self.get_tower_card(fund_layer, 0)
            elif spot == 2:
                fund1 = self.get_tower_card(fund_layer, 2)
                fund2 = self.get_tower_card(fund_layer, 3)
            elif spot == 3:
                fund1 = self.get_tower_card(fund_layer, 3)
                fund2 = self.get_tower_card(fund_layer, 1)
        return fund1, fund2

    def validate_placement(self, card, place_layer, place_spot):    # Returns True if valid placement, else False
        # if self.held_card is None:    # I think I dont need this?
        #     return False
        if place_layer > 12:
            return False

        fund1, fund2 = self.get_fundamentals(place_layer - 1, place_spot)
        if fund1 == cBack or fund2 == cBack: return False

        if self.get_tower_card(place_layer, place_spot) == cBack:       # Checking that the spot is empty
            if card.is_joker: return True                               # JOKER can be placed anywhere
            if fund1.is_joker or fund2.is_joker:                        # And any card can be placed on JOKER
                if fund1 != cBack and fund2 != cBack: return True
            else:                                                       # Validating placement according to rules
                if card.rank == fund1.rank or card.rank == fund2.rank: return True   # Equal ranks can be placed
                elif fund1.color == fund2.color:                        # If SAME color fundamental,
                    if   card.color == fund1.color:                     # Same color card is placed BETWEEN ranks
                        if card.rank in range(min(fund1.rank, fund2.rank), max(fund1.rank, fund2.rank)):
                            return True
                    elif card.color != fund1.color:                     # Diff color card is placed OUTSIDE ranks
                        if card.rank not in range(min(fund1.rank, fund2.rank), max(fund1.rank, fund2.rank)):
                            return True
                elif fund1.color != fund2.color:                        # If DIFF color fundamental,
                    fund_sum = fund1.rank + fund2.rank                  # card can be placed with rank = SUM
                    fund_dif = abs(fund1.rank - fund2.rank)             # or rank = DIF of fundamentals
                    if   card.rank == fund_sum: return True
                    elif card.rank == fund_dif: return True
        return False

    def confirm_placement(self, card, place_layer, place_spot):
        self.layers[f"layer{place_layer}"][place_spot] = card
        self.position_tower_card(place_layer, place_spot)
        self.held_card = None
        update_rects()
        if self.get_victory():
            print("You sure fricken did!")

    def release_held_card(self):
        if self.held_source == 'hand':
            self.hand.append(self.held_card)
        if self.held_source == 'jokers':
            self.jokers.append(self.held_card)
        self.held_card = None
        self.position_all_hand_cards()

    def replenish_hand(self):
        for num in range(MAX_HAND_SIZE - len(self.hand)):
            if len(self.deck) > 0:
                self.hand.append(self.deck.pop())
        self.position_all_hand_cards()

    def get_victory(self):
        if (self.get_tower_card(12,0) != cBack and self.get_tower_card(12,1) != cBack and
            self.get_tower_card(12,2) != cBack and self.get_tower_card(12,3) != cBack):
            print("I think you won!")
            game.victory = True
            return True
        else: return False
# Debug Class
class Debug():
    def __init__(self):
        pass
    def debug_blit_tower_rects(self):
        pg.draw.rect(screen, ("green"), (SPOT_0_EVEN_RECT.x, SPOT_0_EVEN_RECT.y, SPOT_0_EVEN_RECT.width, SPOT_0_EVEN_RECT.height), 6)
        pg.draw.rect(screen, ("green"), (SPOT_1_EVEN_RECT.x, SPOT_1_EVEN_RECT.y, SPOT_1_EVEN_RECT.width, SPOT_1_EVEN_RECT.height), 6)
        pg.draw.rect(screen, ("green"), (SPOT_2_EVEN_RECT.x, SPOT_2_EVEN_RECT.y, SPOT_2_EVEN_RECT.width, SPOT_2_EVEN_RECT.height), 6)
        pg.draw.rect(screen, ("green"), (SPOT_3_EVEN_RECT.x, SPOT_3_EVEN_RECT.y, SPOT_3_EVEN_RECT.width, SPOT_3_EVEN_RECT.height), 6)
        pg.draw.rect(screen, ("red")  , (SPOT_0_ODD_RECT.x , SPOT_0_ODD_RECT.y , SPOT_0_ODD_RECT.width , SPOT_0_ODD_RECT.height) , 3)
        pg.draw.rect(screen, ("red")  , (SPOT_1_ODD_RECT.x , SPOT_1_ODD_RECT.y , SPOT_1_ODD_RECT.width , SPOT_1_ODD_RECT.height) , 3)
        pg.draw.rect(screen, ("red")  , (SPOT_2_ODD_RECT.x , SPOT_2_ODD_RECT.y , SPOT_2_ODD_RECT.width , SPOT_2_ODD_RECT.height) , 3)
        pg.draw.rect(screen, ("red")  , (SPOT_3_ODD_RECT.x , SPOT_3_ODD_RECT.y , SPOT_3_ODD_RECT.width , SPOT_3_ODD_RECT.height) , 3)
    def debug_place_layers(self, num):
        for l in range(1, num):
            for i in range(4):
                game.layers[f"layer{l}"][i] = game.deck.pop()
                game.position_tower_card(l, i)
# Rect Updater
SPOT_0_EVEN_RECT=SPOT_1_EVEN_RECT=SPOT_2_EVEN_RECT=SPOT_3_EVEN_RECT=\
    SPOT_0_ODD_RECT=SPOT_1_ODD_RECT=SPOT_2_ODD_RECT=SPOT_3_ODD_RECT=pg.Rect(0,0,0,0)
def update_rects():
    global SPOT_0_EVEN_RECT, SPOT_0_ODD_RECT, SPOT_1_EVEN_RECT, SPOT_1_ODD_RECT
    global SPOT_2_EVEN_RECT, SPOT_2_ODD_RECT, SPOT_3_EVEN_RECT, SPOT_3_ODD_RECT
    RECT_SHIFT = LAYER_HEIGHT_OFFSET * (game.get_lowest_layer() - 1)
    rs = RECT_SHIFT; cs0 = CARD_SIZE[0]; cs1 = CARD_SIZE[1]
    SPOT_0_EVEN_RECT = pg.rect.Rect(SPOT_0_POS[0]    , SPOT_0_POS[1]-rs    , cs0, cs1)
    SPOT_1_EVEN_RECT = pg.rect.Rect(SPOT_1_POS[0]-cs1, SPOT_1_POS[1]-rs    , cs1, cs0)
    SPOT_2_EVEN_RECT = pg.rect.Rect(SPOT_2_POS[0]    , SPOT_2_POS[1]-cs0-rs, cs1, cs0)
    SPOT_3_EVEN_RECT = pg.rect.Rect(SPOT_3_POS[0]-cs0, SPOT_3_POS[1]-cs1-rs, cs0, cs1)
    SPOT_0_ODD_RECT  = pg.rect.Rect(SPOT_0_POS[0]    , SPOT_0_POS[1]-rs    , cs1, cs0)
    SPOT_1_ODD_RECT  = pg.rect.Rect(SPOT_1_POS[0]-cs0, SPOT_1_POS[1]-rs    , cs0, cs1)
    SPOT_2_ODD_RECT  = pg.rect.Rect(SPOT_2_POS[0]    , SPOT_2_POS[1]-cs1-rs, cs0, cs1)
    SPOT_3_ODD_RECT  = pg.rect.Rect(SPOT_3_POS[0]-cs1, SPOT_3_POS[1]-cs0-rs, cs1, cs0)

# Starting Things Up!
game = Bricks()
debug = Debug()
update_rects()

# Game Loop
mouse_pos = None
while game.running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            game.running = False
            pg.quit()
        # Title or Rules Screens
        if game.title or game.rules:
            if game.title: screen.blit(title_surf, (0, 0))
            if game.rules: screen.blit(rules_surf, (0, 0))
            if event.type == pg.MOUSEBUTTONDOWN: game.title=game.rules=False; game.playing=True
        # Gameplay
        elif game.playing:
            mouse_pos = pg.mouse.get_pos()
            # Clicking Buttons
            if event.type == pg.MOUSEBUTTONDOWN:
                if rules_button_rect.collidepoint(mouse_pos):
                    game.playing = False ; game.rules = True
                if   music_button_rect.collidepoint(mouse_pos) and not game.music_on:
                    game.music_on = True ; music.play(-1)
                elif music_button_rect.collidepoint(mouse_pos) and game.music_on:
                    game.music_on = False; music.stop()
            # Replenishing Hand
            if game.held_card is None and len(game.hand) < 5 and len(game.deck) != 0:
                game.replenish_hand()
            # Releasing Card on Right Click
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 3:
                if game.held_card: game.release_held_card()
            # Left Clicks:
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                # Picking Up a Card
                if game.held_card is None:
                    for card in reversed(game.hand):
                        if card.rect.collidepoint(mouse_pos):
                            game.pickup_card(card)
                            break
                    for card in reversed(game.jokers):
                        if card.rect.collidepoint(mouse_pos):
                            game.pickup_card(card)
                            break
                # Placing a Card
                elif game.held_card:
                    s0e=s1e=s2e=s3e=s0o=s1o=s2o=s3o=False
                    place_spot=None; place_layer=None
                    # Get True for all bounding rects clicked
                    if SPOT_0_EVEN_RECT.collidepoint(mouse_pos): s0e=True
                    if SPOT_1_EVEN_RECT.collidepoint(mouse_pos): s1e=True
                    if SPOT_2_EVEN_RECT.collidepoint(mouse_pos): s2e=True
                    if SPOT_3_EVEN_RECT.collidepoint(mouse_pos): s3e=True
                    if SPOT_0_ODD_RECT.collidepoint(mouse_pos):  s0o=True
                    if SPOT_1_ODD_RECT.collidepoint(mouse_pos):  s1o=True
                    if SPOT_2_ODD_RECT.collidepoint(mouse_pos):  s2o=True
                    if SPOT_3_ODD_RECT.collidepoint(mouse_pos):  s3o=True
                    # Get place_layer number when clicking the corner (bounds with even and odd box)
                    if   s0e and s0o: place_spot=0; place_layer=game.get_layer_number(0)
                    elif s1e and s1o: place_spot=1; place_layer=game.get_layer_number(1)
                    elif s2e and s2o: place_spot=2; place_layer=game.get_layer_number(2)
                    elif s3e and s3o: place_spot=3; place_layer=game.get_layer_number(3)
                    # Clicking on the "one box" zones, the thin gaps between cards
                    if   s0e and not s0o and not s2o: place_spot=0; place_layer = game.get_layer_number(0)
                    elif s1e and not s1o and not s0o: place_spot=1; place_layer = game.get_layer_number(1)
                    elif s2e and not s2o and not s3o: place_spot=2; place_layer = game.get_layer_number(2)
                    elif s3e and not s3o and not s1o: place_spot=3; place_layer = game.get_layer_number(3)
                    elif s0o and not s0e and not s1e: place_spot=0; place_layer = game.get_layer_number(0)
                    elif s1o and not s1e and not s3e: place_spot=1; place_layer = game.get_layer_number(1)
                    elif s2o and not s2e and not s0e: place_spot=2; place_layer = game.get_layer_number(2)
                    elif s3o and not s3e and not s2e: place_spot=3; place_layer = game.get_layer_number(3)
                    # Trickier case of "middle area" clicks, ov erlapping with other spots
                    elif s0e and s2o: place_layer, place_spot = game.get_tricky_layer_number(2, 0)
                    elif s1e and s0o: place_layer, place_spot = game.get_tricky_layer_number(0, 1)
                    elif s2e and s3o: place_layer, place_spot = game.get_tricky_layer_number(3, 2)
                    elif s3e and s1o: place_layer, place_spot = game.get_tricky_layer_number(1, 3)
                    # Validating placement after click on a tower card
                    if place_layer is not None and place_spot is not None:
                        if game.validate_placement(game.held_card, place_layer, place_spot):
                            game.confirm_placement(game.held_card, place_layer, place_spot)
                        else: game.release_held_card()
                    else: game.release_held_card()

    # Game Blit
    if game.playing:
        # Background
        screen.fill((69,145,19))
        # Drawing Tower
        for l in range(13):
            for s in range(4):
                if game.get_tower_card(l,s) != cBack:
                    screen.blit(game.get_tower_card(l,s).surf, game.get_tower_card(l,s).rect)
        # Drawing Hand
        for c in range(len(game.hand)): screen.blit(game.get_hand_card(c).surf, game.get_hand_card(c).rect)
        # Drawing Jokers
        for c in range(len(game.jokers)): screen.blit(game.get_joker_card(c).surf, game.get_joker_card(c).rect)
        # Drawing Deck
        for c in range(len(game.deck)): screen.blit(cBack.surf, (DECK_POS[0], DECK_POS[1]+(c * 3)))
        # Drawing Held Card
        if game.held_card and mouse_pos: screen.blit(game.held_card.surf, (mouse_pos[0]-CARD_SIZE[0]/2, mouse_pos[1]-CARD_SIZE[1]/2))
        # Text Update & Blit
        lowest_layer = game.get_lowest_layer()
        lowest_text  = font.render( f"Lowest: {lowest_layer}/13"     ,True, 'White')
        screen.blit(lowest_text, LOWEST_TEXT_POS)
        highest_layer = game.get_highest_layer()
        highest_text  = font.render(f"Highest: {highest_layer}/13"   ,True, 'White')
        screen.blit(highest_text, HIGHEST_TEXT_POS)
        empties_num  = game.get_empty_spots()
        empties_text = font.render( f"Available spots: {empties_num}",True, 'White')
        screen.blit(empties_text, EMPTIES_TEXT_POS)
        # Tower Spot Indicator
        arrow_offset = 0
        if game.held_card:
            for off in range(lowest_layer):
                arrow_offset -= LAYER_HEIGHT_OFFSET
            for l in range(lowest_layer, highest_layer+1):
                if game.validate_placement(game.held_card,l,0):
                    if l % 2 == 0: screen.blit(right_arrow_surf, (UPPER_RIGHT_ARROW_POS[0] , UPPER_RIGHT_ARROW_POS[1]  + arrow_offset))
                    if l % 2 == 1: screen.blit(down_arrow_surf , (LEFTER_DOWN_ARROW_POS[0] , LEFTER_DOWN_ARROW_POS[1]  + arrow_offset))
                if game.validate_placement(game.held_card,l,1):
                    if l % 2 == 0: screen.blit(down_arrow_surf , (RIGHTER_DOWN_ARROW_POS[0], RIGHTER_DOWN_ARROW_POS[1] + arrow_offset))
                    if l % 2 == 1: screen.blit(left_arrow_surf , (UPPER_LEFT_ARROW_POS[0]  , UPPER_LEFT_ARROW_POS[1]   + arrow_offset))
                if game.validate_placement(game.held_card,l,2):
                    if l % 2 == 0: screen.blit(up_arrow_surf   ,  LEFTER_UP_ARROW_POS                                                 )
                    if l % 2 == 1: screen.blit(right_arrow_surf, (LOWER_RIGHT_ARROW_POS[0] , LOWER_RIGHT_ARROW_POS[1]  + arrow_offset))
                if game.validate_placement(game.held_card,l,3):
                    if l % 2 == 0: screen.blit(left_arrow_surf , (LOWER_LEFT_ARROW_POS[0]  , LOWER_LEFT_ARROW_POS[1]   + arrow_offset))
                    if l % 2 == 1: screen.blit(up_arrow_surf   ,  RIGHTER_UP_ARROW_POS                                                )
        # Playable Card Indicator
        valid_card_exists = True
        if game.held_card is None:
            valid_card_exists = False
            offset = 0
            for card in game.hand:
                for l in range(lowest_layer, highest_layer+1):
                    for s in range(4):
                        if game.validate_placement(card,l,s):
                            valid_card_exists = True
                            screen.blit(down_arrow_surf, (PLAYABLE_CARD_ARROW_POS[0]+offset, PLAYABLE_CARD_ARROW_POS[1]))
                offset += 50
            if not valid_card_exists:
                offset = 0
                for joker in game.jokers:
                    screen.blit(down_arrow_surf, (PLAYABLE_JOKER_ARROW_POS[0]+offset, PLAYABLE_JOKER_ARROW_POS[1]))
                    offset += 50

        # Buttons
        screen.blit(rules_button_surf, rules_button_rect)
        screen.blit(music_button_surf, music_button_rect)
        if not game.music_on: screen.blit(music_off_surf, music_off_rect)

        # Bricks Left
        num_A  = sum(1 for n in chain(game.deck) if n.rank == 1)
        num_2  = sum(1 for n in chain(game.deck) if n.rank == 2)
        num_3  = sum(1 for n in chain(game.deck) if n.rank == 3)
        num_4  = sum(1 for n in chain(game.deck) if n.rank == 4)
        num_5  = sum(1 for n in chain(game.deck) if n.rank == 5)
        num_6  = sum(1 for n in chain(game.deck) if n.rank == 6)
        num_7  = sum(1 for n in chain(game.deck) if n.rank == 7)
        num_8  = sum(1 for n in chain(game.deck) if n.rank == 8)
        num_9  = sum(1 for n in chain(game.deck) if n.rank == 9)
        num_10 = sum(1 for n in chain(game.deck) if n.rank == 10)
        num_J  = sum(1 for n in chain(game.deck) if n.rank == 11)
        num_Q  = sum(1 for n in chain(game.deck) if n.rank == 12)
        num_K  = sum(1 for n in chain(game.deck) if n.rank == 13)
        rem_A = font.render("A " * num_A , True, 'White')
        rem_2 = font.render("2 " * num_2 , True, 'White')
        rem_3 = font.render("3 " * num_3 , True, 'White')
        rem_4 = font.render("4 " * num_4 , True, 'White')
        rem_5 = font.render("5 " * num_5 , True, 'White')
        rem_6 = font.render("6 " * num_6 , True, 'White')
        rem_7 = font.render("7 " * num_7 , True, 'White')
        rem_8 = font.render("8 " * num_8 , True, 'White')
        rem_9 = font.render("9 " * num_9 , True, 'White')
        rem_10= font.render("T " * num_10, True, 'White')
        rem_J = font.render("J " * num_J , True, 'White')
        rem_Q = font.render("Q"  * num_Q , True, 'White')
        rem_K = font.render("K " * num_K , True, 'White')
        screen.blit(rem_A , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*1), REMAINING_POS[1]-REMAINING_OFFSET[1]*1))
        screen.blit(rem_2 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*0), REMAINING_POS[1]+REMAINING_OFFSET[1]*0))
        screen.blit(rem_3 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*1), REMAINING_POS[1]+REMAINING_OFFSET[1]*0))
        screen.blit(rem_4 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*2), REMAINING_POS[1]+REMAINING_OFFSET[1]*0))
        screen.blit(rem_5 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*0), REMAINING_POS[1]+REMAINING_OFFSET[1]*1))
        screen.blit(rem_6 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*1), REMAINING_POS[1]+REMAINING_OFFSET[1]*1))
        screen.blit(rem_7 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*2), REMAINING_POS[1]+REMAINING_OFFSET[1]*1))
        screen.blit(rem_8 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*0), REMAINING_POS[1]+REMAINING_OFFSET[1]*2))
        screen.blit(rem_9 , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*1), REMAINING_POS[1]+REMAINING_OFFSET[1]*2))
        screen.blit(rem_10, (REMAINING_POS[0]+(REMAINING_OFFSET[0]*2), REMAINING_POS[1]+REMAINING_OFFSET[1]*2))
        screen.blit(rem_J , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*0), REMAINING_POS[1]+REMAINING_OFFSET[1]*3))
        screen.blit(rem_Q , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*1), REMAINING_POS[1]+REMAINING_OFFSET[1]*3))
        screen.blit(rem_K , (REMAINING_POS[0]+(REMAINING_OFFSET[0]*2), REMAINING_POS[1]+REMAINING_OFFSET[1]*3))

    # Display Flip & Clock Tick
    pg.display.flip()
    clock.tick(60)
pg.quit()
sys.exit()

