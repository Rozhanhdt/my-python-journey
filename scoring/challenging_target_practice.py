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

        # Target settings
        self.target_speed = 2          # initial speed
        self.target_speed_increment = 0.5  # speed increase per hit
        self.misses_allowed = 3

        self.game_active = False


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


class Target(Sprite):
    """A rectangular target moving up and down on the right edge."""

    def __init__(self, screen, ai_settings):
        super().__init__()
        self.screen = screen
        self.settings = ai_settings
        self.image = pygame.Surface((30, 100))
        self.image.fill((255, 80, 80))
        self.rect = self.image.get_rect()
        self.rect.right = screen.get_rect().right - 10
        self.rect.centery = screen.get_rect().centery
        self.moving_down = True

    def update(self):
        if self.moving_down:
            self.rect.y += self.settings.target_speed
            if self.rect.bottom >= self.screen.get_rect().bottom:
                self.moving_down = False
        else:
            self.rect.y -= self.settings.target_speed
            if self.rect.top <= 0:
                self.moving_down = True


class TargetPractice:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Exercise 14-3: Challenging Target Practice")
        self.font = pygame.font.SysFont(None, 48)
        self.small_font = pygame.font.SysFont(None, 28)

        self.ship = Ship(self.screen, self.settings)
        self.bullets = Group()
        self.target = Target(self.screen, self.settings)

        self.misses = 0
        self.hits = 0

        self.play_button = pygame.Rect(0, 0, 200, 50)
        self.play_button.center = self.screen.get_rect().center

    def run_game(self):
        while True:
            self._check_events()
            if self.settings.game_active:
                self.ship.update()
                self.bullets.update()
                self.target.update()
                self._update_bullets()
            self._update_screen()

    def _start_game(self):
        self.settings.game_active = True
        self.misses = 0
        self.hits = 0
        self.bullets.empty()
        self.ship.rect.midleft = self.screen.get_rect().midleft
        self.target.rect.centery = self.screen.get_rect().centery

        # Restart target at original speed
        self.settings.target_speed = 2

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
        button_clicked = self.play_button.collidepoint(mouse_pos)
        if button_clicked and not self.settings.game_active:
            self._start_game()

    def _check_keydown_events(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE and self.settings.game_active:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self.screen, self.ship, self.settings))

    def _update_bullets(self):
        for bullet in self.bullets.copy():
            if bullet.rect.left > self.screen.get_rect().right:
                self.bullets.remove(bullet)
                self.misses += 1
            elif bullet.rect.colliderect(self.target.rect):
                self.bullets.remove(bullet)
                self.hits += 1
                # Increase target speed on each hit
                self.settings.target_speed += self.settings.target_speed_increment

        if self.misses >= self.settings.misses_allowed:
            self.settings.game_active = False

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        self.target.blit(self.screen)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        hud = self.small_font.render(
            f"Hits: {self.hits}   Misses: {self.misses}/{self.settings.misses_allowed}   "
            f"Target Speed: {self.settings.target_speed:.1f}",
            True,
            (255, 255, 255),
        )
        self.screen.blit(hud, (10, 10))

        if not self.settings.game_active:
            self._draw_play_button()
            if self.misses >= self.settings.misses_allowed:
                msg = self.font.render("Game Over", True, (255, 80, 80))
                msg_rect = msg.get_rect(center=(self.screen.get_rect().centerx, 200))
                self.screen.blit(msg, msg_rect)

        pygame.display.flip()

    def _draw_play_button(self):
        pygame.draw.rect(self.screen, (0, 150, 0), self.play_button)
        text = self.font.render("Play", True, (255, 255, 255))
        text_rect = text.get_rect(center=self.play_button.center)
        self.screen.blit(text, text_rect)


if __name__ == "__main__":
    game = TargetPractice()
    game.run_game()