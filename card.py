from constants import *
import pygame as pg

class Card(pg.sprite.Sprite):
    def __init__(self, name: str, rank: int, suit: str, surf):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else: super().__init__()
        self.name = name
        self.rank = rank
        self.suit = suit
        self.surf = surf
        self.color = None
        self.is_joker = False
        self.is_horizontal = False
        self.setup_methods()

    def setup_methods(self):
        self.get_color()
        self.get_joker()
        self.surf = pg.transform.scale(self.surf, CARD_SIZE)
        if self.name != 'back': self.add_outline()
        self.rect = self.surf.get_rect()

    def add_outline(self):
        outline_surf = pg.Surface((CARD_SIZE[0]+3, CARD_SIZE[1]+3), pg.SRCALPHA)
        pg.draw.rect(outline_surf, 'black', (0,0, CARD_SIZE[0]+3, CARD_SIZE[1]+3),3,7)
        pg.draw.rect(outline_surf, (0,0,0,0), (2, 2, CARD_SIZE[0]-3, CARD_SIZE[1]-3),border_radius=7)
        outline_surf.blit(self.surf, (1,1))
        self.surf = outline_surf

    def get_color(self):
        if self.suit == 'heart' or self.suit == 'diamond': self.color = 'red'
        if self.suit == 'club' or self.suit == 'spade': self.color = 'black'
    def get_joker(self):
        if self.rank == -1: self.is_joker = True
        else: self.is_joker = False

    def make_horizontal(self):
        self.is_horizontal = True
        self.surf = pg.transform.rotate(self.surf, 90)
        # self.rect = self.surf.get_rect    # Disabled for DEBUG

    def update(self,pos):
        self.rect.center = pos

