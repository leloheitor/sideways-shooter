import json
import pygame
from pygame.sprite import Group
from pathlib import Path

from ship import Ship

ASSETS_DIR = Path(__file__).resolve().parent


class ScoreBoard:
    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        self.text_color = (100, 100, 100)
        self.font = pygame.font.SysFont(None, 40)
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()
        self.prep_bullet()
        self.prep_bullet_text()
        self.prep_slowbullet()
        self.prep_slowbullet_text()
        self.prep_superbullet()
        self.prep_superbullet_text()
        self.prep_superbullet_count()

    def prep_score(self):
        rounded_score = round(self.stats.score, -1)
        score_str = f"{rounded_score}"
        self.score_image = self.font.render(score_str, True, self.text_color, self.settings.bg_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)
        self.screen.blit(self.bullet_image, self.bullet_rect)
        self.screen.blit(self.bullet_str_image, self.bullet_str_rect)
        self.screen.blit(self.slowbullet_image, self.slowbullet_rect)
        self.screen.blit(self.slowbullet_str_image, self.slowbullet_str_rect)
        self.screen.blit(self.superbullet_image, self.superbullet_rect)
        self.screen.blit(self.superbullet_str_image, self.superbullet_str_rect)
        self.screen.blit(self.superscore_image, self.superscore_rect)

    def prep_high_score(self):
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"{high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color, self.settings.bg_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def check_high_score(self):
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            path = Path(str(ASSETS_DIR / "high_score.json"))
            path.write_text(json.dumps(self.stats.high_score))
            self.prep_high_score()

    def prep_level(self):
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True, self.text_color, self.settings.bg_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def prep_bullet(self):
        self.bullet_image = pygame.image.load(str(ASSETS_DIR / "bala.bmp"))
        self.bullet_rect = self.bullet_image.get_rect()
        self.bullet_rect.right = self.high_score_rect.right - 600
        self.bullet_rect.top = self.high_score_rect.top - 10

    def prep_bullet_text(self):
        bullet_str = "Space"
        self.bullet_str_image = self.font.render(bullet_str, True, self.text_color, self.settings.bg_color)
        self.bullet_str_rect = self.bullet_str_image.get_rect()
        self.bullet_str_rect.right = self.bullet_rect.right - 40
        self.bullet_str_rect.top = self.bullet_rect.top + 10

    def prep_slowbullet(self):
        self.slowbullet_image = pygame.image.load(str(ASSETS_DIR / "bala2.bmp"))
        self.slowbullet_rect = self.slowbullet_image.get_rect()
        self.slowbullet_rect.right = self.high_score_rect.right - 300
        self.slowbullet_rect.top = self.high_score_rect.top - 10

    def prep_slowbullet_text(self):
        slowbullet_str = "Shift"
        self.slowbullet_str_image = self.font.render(slowbullet_str, True, self.text_color, self.settings.bg_color)
        self.slowbullet_str_rect = self.slowbullet_str_image.get_rect()
        self.slowbullet_str_rect.right = self.slowbullet_rect.right - 40
        self.slowbullet_str_rect.top = self.bullet_rect.top + 10

    def prep_superbullet(self):
        self.superbullet_image = pygame.image.load(str(ASSETS_DIR / "bala3.bmp"))
        self.superbullet_rect = self.superbullet_image.get_rect()
        self.superbullet_rect.right = self.high_score_rect.right + 300
        self.superbullet_rect.top = self.high_score_rect.top - 10

    def prep_superbullet_text(self):
        superbullet_str = "E"
        self.superbullet_str_image = self.font.render(superbullet_str, True, self.text_color, self.settings.bg_color)
        self.superbullet_str_rect = self.superbullet_str_image.get_rect()
        self.superbullet_str_rect.right = self.superbullet_rect.right - 40
        self.superbullet_str_rect.top = self.bullet_rect.top + 10

    def prep_superbullet_count(self):
        superscore = self.settings.superbullet_allowed
        superscore_str = f"{superscore}"
        self.superscore_image = self.font.render(superscore_str, True, self.text_color, self.settings.bg_color)
        self.superscore_rect = self.superscore_image.get_rect()
        self.superscore_rect.right = self.superbullet_rect.right + 10
        self.superscore_rect.top = self.bullet_rect.top + 10
