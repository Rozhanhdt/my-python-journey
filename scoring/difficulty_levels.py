import sys
import pygame
from pygame.sprite import Sprite, Group


class Settings:
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (30, 30, 30)

        # Defaults (will be overridden by difficulty)
        self.ship_speed = 5
        self.bullet_speed = 8
        self.bullet_width = 15
        self.bullet_height = 5
        self.bullet_color = (255, 255, 0)
        self.bullets_allowed = 5
        self.alien_speed = 2

        self.game_active = False

    def initialize_dynamic_settings(self, difficulty="medium"):
        if difficulty == "easy":
            self.ship_speed = 4
            self.bullet_speed = 6
            self.bullets_allowed = 7
            self.alien_speed = 1
        elif difficulty == "hard":
            self.ship_speed = 7
            self.bullet_speed = 10
            self.bullets_allowed = 3
            self.alien_speed = 4
        else:  # medium
            self.ship_speed = 5
            self.bullet_speed = 8
            self.bullets_allowed = 5
            self.alien_speed = 2


class Button:
    def __init__(self, screen, msg, y_offset):
        self.screen = screen
        self.rect = pygame.Rect(0, 0, 200, 50)
        self.rect.center = (
            screen.get_rect().centerx,
            screen.get_rect().centery + y_offset,
        )
        self.color = (0, 150, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 36)
        self.msg = msg
        self.prep_msg(msg)

    def prep_msg(self, msg):
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        self.screen.fill(self.color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)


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
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Exercise 14-4: Difficulty Levels")
        self.font = pygame.font.SysFont(None, 48)

        self.ship = Ship(self.screen, self.settings)
        self.bullets = Group()
        self.aliens = Group()

        # Difficulty buttons
        self.buttons = [
            Button(self.screen, "Easy", -80),
            Button(self.screen, "Medium", 0),
            Button(self.screen, "Hard", 80),
        ]

    def run_game(self):
        while True:
            self._check_events()
            if self.settings.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()

    def _start_game(self, difficulty):
        self.settings.initialize_dynamic_settings(difficulty)
        self.settings.game_active = True
        self.bullets.empty()
        self.aliens.empty()
        self.ship.rect.midleft = self.screen.get_rect().midleft
        self._create_fleet()

    def _create_fleet(self):
        alien = Alien(self.screen, self.settings)
        self.aliens.add(alien)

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
                self._check_buttons(mouse_pos)

    def _check_buttons(self, mouse_pos):
        if not self.settings.game_active:
            for button, difficulty in zip(self.buttons, ["easy", "medium", "hard"]):
                if button.rect.collidepoint(mouse_pos):
                    self._start_game(difficulty)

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
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.left > self.screen.get_rect().right:
                self.bullets.remove(bullet)
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )
        if not self.aliens:
            self._create_fleet()

    def _update_aliens(self):
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self.settings.game_active = False

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)

        if not self.settings.game_active:
            for button in self.buttons:
                button.draw_button()
            title = self.font.render("Choose Difficulty", True, (255, 255, 255))
            title_rect = title.get_rect(center=(self.screen.get_rect().centerx, 180))
            self.screen.blit(title, title_rect)

        pygame.display.flip()


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()