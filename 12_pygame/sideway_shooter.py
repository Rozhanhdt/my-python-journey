import sys
import pygame
from pygame.sprite import Sprite, Group


class Ship(Sprite):
    """A ship on the left side of the screen that moves up and down."""

    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Simple ship shape (rectangle). Replace with image later if desired.
        self.image = pygame.Surface((40, 60))
        self.image.fill((100, 200, 255))
        self.rect = self.image.get_rect()

        # Start at the left-center of the screen
        self.rect.midleft = self.screen_rect.midleft

        self.moving_up = False
        self.moving_down = False
        self.speed = 5

    def update(self):
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.speed

    def blitme(self):
        self.screen.blit(self.image, self.rect)


class Bullet(Sprite):
    """A bullet that travels to the right across the screen."""

    def __init__(self, screen, ship):
        super().__init__()
        self.screen = screen
        self.rect = pygame.Rect(0, 0, 15, 5)
        self.rect.midleft = ship.rect.midright
        self.color = (255, 255, 0)
        self.speed = 8

    def update(self):
        self.rect.x += self.speed

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)


def run_game():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Exercise 12-6: Sideways Shooter")

    ship = Ship(screen)
    bullets = Group()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    ship.moving_up = True
                elif event.key == pygame.K_DOWN:
                    ship.moving_down = True
                elif event.key == pygame.K_SPACE:
                    bullets.add(Bullet(screen, ship))
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    ship.moving_up = False
                elif event.key == pygame.K_DOWN:
                    ship.moving_down = False

        ship.update()
        bullets.update()

        # Remove bullets that have disappeared off the screen
        for bullet in bullets.copy():
            if bullet.rect.left > screen.get_rect().right:
                bullets.remove(bullet)

        screen.fill((30, 30, 30))
        ship.blitme()
        for bullet in bullets.sprites():
            bullet.draw_bullet()

        pygame.display.flip()


if __name__ == "__main__":
    run_game()