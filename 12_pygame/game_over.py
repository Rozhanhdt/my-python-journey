import sys
import pygame
from pygame.sprite import Sprite, Group


class Ship(Sprite):
    """A ship on the left side of the screen that moves up and down."""

    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        self.screen_rect = screen.get_rect()

        self.image = pygame.Surface((40, 60))
        self.image.fill((100, 200, 255))
        self.rect = self.image.get_rect()
        self.rect.midleft = self.screen_rect.midleft

        self.moving_up = False
        self.moving_down = False
        self.speed = 5

        # Health / hit counter
        self.hits = 0
        self.max_hits = 3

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


class Alien(Sprite):
    """A simple alien that moves left toward the ship."""

    def __init__(self, screen, y):
        super().__init__()
        self.screen = screen
        self.screen_rect = screen.get_rect()

        self.image = pygame.Surface((40, 40))
        self.image.fill((255, 80, 80))
        self.rect = self.image.get_rect()
        self.rect.x = self.screen_rect.right - 100
        self.rect.y = y

        self.speed = 2

    def update(self):
        self.rect.x -= self.speed


def run_game():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Exercise 13-6: Sideways Shooter - Game Over")
    font = pygame.font.SysFont(None, 36)

    ship = Ship(screen)
    bullets = Group()
    aliens = Group()

    # Spawn a column of aliens on the right side
    for i in range(5):
        alien = Alien(screen, 100 + i * 90)
        aliens.add(alien)

    aliens_hit = 0
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if not game_over:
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

        if not game_over:
            ship.update()
            bullets.update()
            aliens.update()

            # Remove bullets off screen
            for bullet in bullets.copy():
                if bullet.rect.left > screen.get_rect().right:
                    bullets.remove(bullet)

            # Bullet-Alien collisions
            collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
            if collisions:
                aliens_hit += len(collisions)

            # Alien-Ship collisions
            if pygame.sprite.spritecollideany(ship, aliens):
                ship.hits += 1
                # Remove the alien that hit the ship
                collided = pygame.sprite.spritecollide(ship, aliens, True)
                if collided:
                    pass

            # End conditions
            if ship.hits >= ship.max_hits:
                game_over = True
            elif len(aliens) == 0:
                game_over = True

        # Draw
        screen.fill((30, 30, 30))
        ship.blitme()
        for bullet in bullets.sprites():
            bullet.draw_bullet()
        aliens.draw(screen)

        # HUD text
        hud_text = f"Ship hits: {ship.hits}/{ship.max_hits}   Aliens hit: {aliens_hit}"
        hud_surface = font.render(hud_text, True, (255, 255, 255))
        screen.blit(hud_surface, (10, 10))

        if game_over:
            if ship.hits >= ship.max_hits:
                msg = "GAME OVER - Ship destroyed!"
            else:
                msg = "YOU WIN - All aliens destroyed!"
            msg_surface = font.render(msg, True, (255, 200, 0))
            screen.blit(msg_surface, (200, 300))

        pygame.display.flip()


if __name__ == "__main__":
    run_game()