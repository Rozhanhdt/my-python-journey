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
        self.score_scale = 1.5
        self.game_active = False

    def initialize_dynamic_settings(self):
        self.ship_speed = 5
        self.bullet_speed = 8
        self.alien_speed = 2
        self.alien_points = 50

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)


class GameStats:
    def __init__(self):
        self.reset_stats()
        self.high_score = 0

    def reset_stats(self):
        self.ships_left = 3
        self.score = 0
        self.level = 1


class Button:
    def __init__(self, screen, msg):
        self.screen = screen
        self.rect = pygame.Rect(0, 0, 200, 50)
        self.rect.center = screen.get_rect().center
        self.color = (0, 150, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 36)
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        self.screen.fill(self.color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)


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
    def __init__(self, screen, settings, y):
        super().__init__()
        self.screen = screen
        self.settings = settings
        self.image = pygame.Surface((40, 40))
        self.image.fill((255, 80, 80))
        self.rect = self.image.get_rect()
        self.rect.x = screen.get_rect().right - 100
        self.rect.y = y

    def update(self):
        self.rect.x -= self.settings.alien_speed


class SidewaysShooter:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.stats = GameStats()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Exercise 14-8: Sideways Shooter - Final")
        self.font = pygame.font.SysFont(None, 36)

        self.ship = Ship(self.screen, self.settings)
        self.bullets = Group()
        self.aliens = Group()
        self.play_button = Button(self.screen, "Play")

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
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        if self.play_button.rect.collidepoint(mouse_pos) and not self.settings.game_active:
            self._start_game()

    def _start_game(self):
        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.settings.game_active = True
        self.bullets.empty()
        self.aliens.empty()
        self.ship.rect.midleft = self.screen.get_rect().midleft
        self._create_fleet()

    def _create_fleet(self):
        for i in range(5):
            y = 100 + i * 90
            self.aliens.add(Alien(self.screen, self.settings, y))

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
            self.ship