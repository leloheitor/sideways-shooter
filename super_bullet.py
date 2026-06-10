import pygame
from pygame.sprite import Sprite


class SuperBullet(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.superbullet_color
        self.rect = pygame.Rect(0, 0, self.settings.superbullet_width, self.settings.superbullet_height)
        self.rect.midright = ai_game.ship.rect.midright
        self.x = float(self.rect.x)

    def update(self):
        self.x += self.settings.superbullet_speed
        self.rect.x = self.x

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
