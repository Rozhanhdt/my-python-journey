import sys
import os
import pygame
from pygame.sprite import Sprite, Group

HIGH_SCORE_FILE = "high_score.txt"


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
        self.score_scale = 1.5
        self.game_active = False

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)


class GameStats:
    def __init__(self, ai_settings):
        self.ai_settings = ai_settings
        self.reset_stats()
        self.high_score = self._load_high_score()

    def reset_stats(self):
        self.ships_left = 3
        self.score = 0
        self.level = 1

    def _load_high_score(self):
        if os.path.exists(HIGH_SCORE_FILE):
            try:
                with open(HIGH_SCORE_FILE, "r") as f:
                    return int(f.read().strip())
            except ValueError:
                return 0
        return 0

    def save_high_score(self):
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(self.high_score))


class Ship(Sprite):
    def __init__(self, screen, ai_settings):
        super().__init__()
        self.screen = screen
        self.settings = ai_settings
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
    def __init__(self, screen, ship, ai_settings):
        super().__init__()
        self.screen = screen
        self.settings = ai_settings
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width, ai_settings.bullet_height)
        self.rect.midleft = ship.rect.midright
        self.color = ai_settings.bullet_color

    def update(self):
        self.rect.x += self.settings.bullet_speed

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)


class Alien(Sprite):
    def __init__(self, screen, ai_settings):
        super().__init__()
        self.screen = screen
        self.settings = ai_settings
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
        self.stats = GameStats(self.settings)
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Exercise 14-5: All-Time High Score")
        self.font = pygame.font.SysFont(None, 36)
        self.ship = Ship(self.screen, self.settings)
        self.bullets = Group()
        self.aliens = Group()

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
                self._close_game()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _close_game(self):
        self.stats.save_high_score()
        sys.exit()

    def _check_keydown_events(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE and self.settings.game_active:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            self._close_game()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self.screen, self.ship, self.settings))

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.left > self.screen.get_rect().right:
                self.bullets.remove(bullet)
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )
        for aliens in collisions.values():
            self.stats.score += self.settings.alien_points * len(aliens)
        if not self.aliens:
            self.settings.increase_speed()
            self.stats.level += 1
            self.aliens.add(Alien(self.screen, self.settings))

    def _update_aliens(self):
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self.stats.ships_left -= 1
            if self.stats.ships_left <= 0:
                self.settings.game_active = False
                if self.stats.score > self.stats.high_score:
                    self.stats.high_score = self.stats.score
            else:
                self.aliens.empty()
                self.aliens.add(Alien(self.screen, self.settings))

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)

        hud = f"Score: {self.stats.score}  High: {self.stats.high_score}  Level: {self.stats.level}  Ships: {self.stats.ships_left}"
        hud_surface = self.font.render(hud, True, (255, 255, 255))
        self.screen.blit(hud_surface, (10, 10))

        if not self.settings.game_active:
            msg = self.font.render("Press SPACE to start", True, (255, 200, 0))
            self.screen.blit(msg, (250, 300))

        pygame.display.flip()


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()