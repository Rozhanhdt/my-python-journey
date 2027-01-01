import sys
import random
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
        self.alien_bullet_speed = 4
        self.alien_bullet_color = (255, 80, 80)
        self.alien_fire_chance = 0.005
        self.game_active = True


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


class AlienBullet(Sprite):
    def __init__(self, screen, alien, settings):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.rect = pygame.Rect(0, 0, 10, 5)
        self.rect.midleft = alien.rect.midleft
        self.color = settings.alien_bullet_color

    def update(self):
        self.rect.x -= self.settings.alien_bullet_speed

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
        self.rect.y = random.randint(50, 500)

    def update(self):
        self.rect.x -= self.settings.alien_speed


class Shield(Sprite):
    def __init__(self, screen, x, y):
        super().__init__()
        self.screen = screen
        self.image = pygame.Surface((20, 100))
        self.image.fill((0, 180, 0))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.health = 3

    def hit(self):
        self.health -= 1
        if self.health <= 0:
            self.kill()


class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Exercise 14-7: Expanding the Game")
        self.font = pygame.font.SysFont(None, 36)
        self.ship = Ship(self.screen, self.settings)
        self.bullets = Group()
        self.aliens = Group()
        self.alien_bullets = Group()
        self.shields = Group()
        self._create_shields()
        self._create_aliens()

    def _create_shields(self):
        for i in range(3):
            shield = Shield(self.screen, 150, 150 + i * 150)
            self.shields.add(shield)

    def _create_aliens(self):
        for i in range(3):
            alien = Alien(self.screen, self.settings)
            alien.rect.y = 100 + i * 150
            self.aliens.add(alien)

    def run_game(self):
        while True:
            self._check_events()
            if self.settings.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                self._alien_fire()
                self._update_alien_bullets()
                self._check_shield_collisions()
            self._update_screen()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = True
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = True
                elif event.key == pygame.K_SPACE and self.settings.game_active:
                    self._fire_bullet()
                elif event.key == pygame.K_q:
                    sys.exit()
            elif event.type == pygame.KEYUP:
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
        pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

    def _update_aliens(self):
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self.settings.game_active = False

    def _alien_fire(self):
        for alien in self.aliens:
            if random.random() < self.settings.alien_fire_chance:
                self.alien_bullets.add(
                    AlienBullet(self.screen, alien, self.settings)
                )

    def _update_alien_bullets(self):
        self.alien_bullets.update()
        for bullet in self.alien_bullets.copy():
            if bullet.rect.right < 0:
                self.alien_bullets.remove(bullet)
        if pygame.sprite.spritecollideany(self.ship, self.alien_bullets):
            self.settings.game_active = False

    def _check_shield_collisions(self):
        pygame.sprite.groupcollide(self.shields, self.alien_bullets, False, True)
        for shield in self.shields.sprites():
            if shield.health <= 0:
                shield.kill()

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.shields.draw(self.screen)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        for bullet in self.alien_bullets.sprites():
            bullet.draw_bullet()
        if not self.settings.game_active:
            msg = self.font.render("GAME OVER - press Q to quit", True, (255, 200, 0))
            self.screen.blit(msg, (200, 300))
        pygame.display.flip()


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()