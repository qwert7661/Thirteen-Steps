from constants import *
from card import *
import random as rng
class Bricks:
    def __init__(self):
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
            "layer12": [cBack, cBack, cBack, cBack]}     # Layers, filled with dummies
        self.setup_methods()

    def setup_methods(self):
        rng.shuffle(self.deck)                          # Shuffle deck
        for i in range(4):
            self.layers["layer0"][i] = self.deck.pop()  # Draw four cards, the FOUNDATION
            self.position_tower_card(0,i)         # Positioning the FOUNDATION
        for i in range(MAX_HAND_SIZE):
            self.hand.append(self.deck.pop())              # Draws five cards, the HAND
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
        print("layer_number",count)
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
            if spot == 0: card.rect.topleft     = SPOT_0_EVEN_POS
            if spot == 1: card.rect.topright    = SPOT_1_EVEN_POS
            if spot == 2: card.rect.bottomleft  = SPOT_2_EVEN_POS
            if spot == 3: card.rect.bottomright = SPOT_3_EVEN_POS
        if layer % 2 == 1:
            if spot == 0 or spot == 3:
                card.make_horizontal()
            card.rect = card.surf.get_rect()
            if spot == 0: card.rect.topleft     = SPOT_0_ODD_POS
            if spot == 1: card.rect.topright    = SPOT_1_ODD_POS
            if spot == 2: card.rect.bottomleft  = SPOT_2_ODD_POS
            if spot == 3: card.rect.bottomright = SPOT_3_ODD_POS
        card.rect.y -= (layer * LAYER_HEIGHT_OFFSET)

    def position_all_hand_cards(self):
        num = 0
        for card in self.hand:
            card.rect.topleft = (HAND_CARD_POS[0] + (num * HAND_OFFSET), HAND_CARD_POS[1])
            num += 1
    def position_joker_card(self, index):
        print("positioning JOKERS")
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
        update_gaps()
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
            return True
        else: return False
