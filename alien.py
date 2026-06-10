import pygame
from pygame.sprite import Sprite
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent


class Alien(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.image = pygame.image.load(str(ASSETS_DIR / "alien2.bmp"))
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.y = float(self.rect.y)

    def update(self):
        self.y += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.y = self.y

    def check_edges(self):
        self.screen_rect = self.screen.get_rect()
        return (self.rect.bottom >= self.screen_rect.bottom) or (self.rect.top <= 0)
