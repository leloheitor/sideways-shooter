import pygame
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent


class Settings:
    def __init__(self):
        self.screen_width = 1920
        self.screen_height = 1080
        self.bg_color = (25, 25, 25)
        self.ship_speed = 10
        self.ship_limit = 3
        self.bullet_speed = 4
        self.bullet_width = 10
        self.bullet_height = 5
        self.bullet_color = (255, 255, 255)
        self.bullet_allowed = 3
        self.bullet_sound = pygame.mixer.Sound(str(ASSETS_DIR / "bullet.wav"))
        self.bullet_sound.set_volume(0.1)
        self.alien_speed = 5
        self.alien_sound = pygame.mixer.Sound(str(ASSETS_DIR / "alien.wav"))
        self.alien_sound.set_volume(0.1)
        self.fleet_drop_speed = 10
        self.fleet_direction = 1
        self.barrier_speed = 10
        self.barrier_direction = 1
        self.superbullet_height = self.bullet_height * 5
        self.superbullet_width = self.bullet_width * 5
        self.superbullet_speed = self.bullet_speed * 3
        self.superbullet_color = (0, 255, 90)
        self.superbullet_allowed = 0
        self.superbullet_sound = pygame.mixer.Sound(str(ASSETS_DIR / "superbullet.wav"))
        self.superbullet_sound.set_volume(0.1)
        self.slowbullet_speed = 1.2
        self.slowbullet_width = 20
        self.slowbullet_height = 30
        self.slowbullet_color = (255, 100, 0)
        self.slowbullet_allowed = 2
        self.slowbullet_sound = pygame.mixer.Sound(str(ASSETS_DIR / "slowbullet.wav"))
        self.slowbullet_sound.set_volume(0.1)
        self.alien_points = 50
