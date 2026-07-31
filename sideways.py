import sys
import pygame
from pathlib import Path

from settings import Settings
from ship import Ship
from alien import Alien
from bullet import Bullet
from slow_bullet import SlowBullet
from super_bullet import SuperBullet
from barrier import Barrier
from game_stats import GameStats
from button import Button
from scoreboard import ScoreBoard

ASSETS_DIR = Path(__file__).resolve().parent


class AlienInvasion:
    def __init__(self):
        pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
        pygame.init()
        pygame.mixer.music.load(str(ASSETS_DIR / "musica.wav"))
        pygame.mixer.music.set_volume(0.1)
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")
        self.bg_color = self.settings.bg_color
        self.stats = GameStats(self)
        self.ship = Ship(self)
        self.aliens = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self._create_fleet()
        self.barriers = pygame.sprite.Group()
        self._create_barrier()
        self.superbullets = pygame.sprite.Group()
        self.game_active = False
        self.play_button = Button(self, "Jogar")
        self.slowbullets = pygame.sprite.Group()
        self.sb = ScoreBoard(self)

    def run_game(self):
        while True:
            self._update_screen()
            self._check_events()
            if self.game_active:
                self.ship.update()
                self._update_aliens()
                self.bullets.update()
                self.update_bullets()
                self._update_barrier()
                self.update_superbullets()
                self.superbullets.update()
                self.slowbullets.update()
                self.update_slowbullets()
                self.sb.prep_superbullet_count()

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        for superbullet in self.superbullets.sprites():
            superbullet.draw_bullet()
        for slowbullet in self.slowbullets.sprites():
            slowbullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.sb.show_score()
        self.barriers.draw(self.screen)
        if not self.game_active:
            self.play_button.draw_button()
        pygame.display.flip()
        self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.sb.prep_bullet()
            self.sb.prep_bullet_text()
            self.sb.prep_slowbullet()
            self.sb.prep_slowbullet_text()
            self.sb.prep_superbullet()
            self.sb.prep_superbullet_text()
            self.game_active = True
            self.bullets.empty()
            self.superbullets.empty()
            self.slowbullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            self.settings.superbullet_allowed = 0
            self.settings.alien_speed = 5
            self.settings.ship_speed = 10
            self.settings.alien_points = 50
            if self.stats.ships_left > 0:
                pygame.mixer.music.play(loops=-1)

    def _check_keydown_events(self, event):
        if event.key == pygame.K_w:
            self.ship.moving_top = True
        elif event.key == pygame.K_s:
            self.ship.moving_bottom = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_e and self.settings.superbullet_allowed > 0:
            self._fire_superbullet()
            self.settings.superbullet_allowed -= 1
        elif event.key == pygame.K_LSHIFT:
            self._fire_slowbullet()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_w:
            self.ship.moving_top = False
        elif event.key == pygame.K_s:
            self.ship.moving_bottom = False
        elif event.key == pygame.K_q:
            sys.exit()

    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 2 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x + 300, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.y = y_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _update_aliens(self):
        self.aliens.update()
        self._check_fleet_edges()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_left()

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.x -= self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullet_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.settings.bullet_sound.play()

    def update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.right >= self.settings.screen_width:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()
        self._check_barrier_bullet_collision()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
            self.settings.alien_sound.play()
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.stats.level += 1
            self.sb.prep_level()
            self.settings.superbullet_allowed += 3
            self.settings.alien_speed *= 1.2
            self.settings.ship_speed *= 1.3
            self.settings.alien_points = int(self.settings.alien_points * 1.5)

    def _create_barrier(self):
        barrier = Barrier(self)
        self.barriers.add(barrier)

    def _update_barrier(self):
        self.barriers.update()
        self._check_barrier_edges()

    def _check_barrier_edges(self):
        for barrier in self.barriers.sprites():
            if barrier.check_edges():
                self._change_barrier_direction()
                break

    def _change_barrier_direction(self):
        self.settings.barrier_direction *= -1

    def _check_barrier_bullet_collision(self):
        collisions = pygame.sprite.groupcollide(self.bullets, self.barriers, True, False)

    def _fire_superbullet(self):
        new_bullet = SuperBullet(self)
        self.superbullets.add(new_bullet)
        self.settings.superbullet_sound.play()

    def update_superbullets(self):
        self.superbullets.update()
        for superbullet in self.superbullets.copy():
            if superbullet.rect.right >= self.settings.screen_width:
                self.superbullets.remove(superbullet)
        self._check_superbullet_alien_collisions()
        self._check_barrier_superbullet_collision()

    def _check_superbullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(self.superbullets, self.aliens, False, True)
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
            self.settings.alien_sound.play()

    def _check_barrier_superbullet_collision(self):
        collisions = pygame.sprite.groupcollide(self.superbullets, self.barriers, True, False)

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_ships()
            self.bullets.empty()
            self.superbullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
        else:
            self.game_active = False
            pygame.mixer.music.fadeout(1500)

    def _check_aliens_left(self):
        for alien in self.aliens.sprites():
            if alien.rect.left <= 0:
                self._ship_hit()
                break

    def _fire_slowbullet(self):
        if len(self.slowbullets) < self.settings.slowbullet_allowed:
            new_bullet = SlowBullet(self)
            self.slowbullets.add(new_bullet)
            self.settings.slowbullet_sound.play()

    def update_slowbullets(self):
        self.slowbullets.update()
        for slowbullet in self.slowbullets.copy():
            if slowbullet.rect.right >= self.settings.screen_width:
                self.slowbullets.remove(slowbullet)
        self._check_slowbullet_alien_collisions()
        self._check_barrier_slowbullet_collision()

    def _check_slowbullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(self.slowbullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
            self.settings.alien_sound.play()

    def _check_barrier_slowbullet_collision(self):
        collisions = pygame.sprite.groupcollide(self.slowbullets, self.barriers, False, False)


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()

