import sys
import pygame
from pygame.sprite import Sprite, Group


class Settings:
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (30, 30, 30)
        self.ship_speed = 5
        self.bullet_speed = 8
        self.bullet_width = 15
        self.bullet_height = 5
        self.bullet_color = (255, 255, 0)
        self.bullets_allowed = 5
        self.alien_speed = 2
        self.alien_points = 50
        self.speedup_scale = 1.1
        self.game_active = False

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale


class Scoreboard:
    def __init__(self, screen, stats, settings):
        self.screen = screen
        self.stats = stats
        self.settings = settings
        self.font = pygame.font.SysFont(None, 36)
        self.prep_images()

    def prep_images(self):
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        self.score_image = self.font.render(
            f"Score: {self.stats.score}", True, (255, 255, 255)
        )
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen.get_rect().right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        self.high_score_image = self.font.render(
            f"High: {self.stats.high_score}", True, (255, 255, 0)
        )
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen.get_rect().centerx
        self.high_score_rect.top = 20

    def prep_level(self):
        self.level_image = self.font.render(
            f"Level: {self.stats.level}", True, (255, 255, 255)
        )
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = pygame.Surface((30, 30))
            ship.fill((100, 200, 255))
            ship_rect = ship.get_rect()
            ship_rect.x = 10 + ship_number * 40
            ship_rect.y = 10
            sprite = Sprite()
            sprite.image = ship
            sprite.rect = ship_rect
            self.ships.add(sprite)

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)


class GameStats:
    def __init__(self):
        self.reset_stats()
        self.high_score = 0

    def reset_stats(self):
        self.ships_left = 3
        self.score = 0
        self.level = 1


class Ship(Sprite):
    def __init__(self, screen, settings):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.image = pygame.Surface((40, 60))
        self.image.fill((100, 200, 255))
        self.rect = self.image.get_rect()
        self.rect.midleft = screen.get_rect().midleft
        self.moving_up = False
        self.moving_down = False

    def update(self):
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.settings.ship_speed
        if self.moving_down and self.rect.bottom < self.screen.get_rect().bottom:
            self.rect.y += self.settings.ship_speed

    def blitme(self):
        self.screen.blit(self.image, self.rect)


class Bullet(Sprite):
    def __init__(self, screen, ship, settings):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.rect = pygame.Rect(0, 0, settings.bullet_width, settings.bullet_height)
        self.rect.midleft = ship.rect.midright
        self.color = settings.bullet_color

    def update(self):
        self.rect.x += self.settings.bullet_speed

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)


class Alien(Sprite):
    def __init__(self, screen, settings):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.image = pygame.Surface((40, 40))
        self.image.fill((255, 80, 80))
        self.rect = self.image.get_rect()
        self.rect.x = screen.get_rect().right - 100
        self.rect.y = 250

    def update(self):
        self.rect.x -= self.settings.alien_speed


class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.stats = GameStats()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Exercise 14-6: Refactoring")
        self.ship = Ship(self.screen, self.settings)
        self.bullets = Group()
        self.aliens = Group()
        self.scoreboard = Scoreboard(self.screen, self.stats, self.settings)

    def run_game(self):
        while True:
            self._check_events()
            if self.settings.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE:
            if self.settings.game_active:
                self._fire_bullet()
            else:
                self._start_game()
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False

    def _start_game(self):
        self.settings.game_active = True
        self.stats.reset_stats()
        self.bullets.empty()
        self.aliens.empty()
        self.ship.rect.midleft = self.screen.get_rect().midleft
        self.aliens.add(Alien(self.screen, self.settings))
        self.scoreboard.prep_images()

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self.screen, self.ship, self.settings))

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.left > self.screen.get_rect().right:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )
        for aliens in collisions.values():
            self.stats.score += self.settings.alien_points * len(aliens)
        self.scoreboard.prep_score()
        if not self.aliens:
            self.start_new_level()

    def start_new_level(self):
        """Refactored: start a new level when all aliens are destroyed."""
        self.settings.increase_speed()
        self.stats.level += 1
        self.scoreboard.prep_level()
        self.aliens.add(Alien(self.screen, self.settings))

    def _update_aliens(self):
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.scoreboard.prep_ships()
            self.aliens.empty()
            self.bullets.empty()
            self.aliens.add(Alien(self.screen, self.settings))
        else:
            self.settings.game_active = False

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)
        self.scoreboard.show_score()

        if not self.settings.game_active:
            msg = self.scoreboard.font.render(
                "Press SPACE to start", True, (255, 200, 0)
            )
            self.screen.blit(msg, (250, 300))

        pygame.display.flip()


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()