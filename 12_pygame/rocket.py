import sys
import pygame


class Rocket:
    """A rocket that moves with the arrow keys and stays on screen."""

    def __init__(self, screen):
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Simple rocket shape (rectangle). Replace with an image later if you want:
        # self.image = pygame.image.load('rocket.png')
        self.image = pygame.Surface((50, 80))
        self.image.fill((200, 200, 255))
        self.rect = self.image.get_rect()

        # Start at the center of the screen
        self.rect.center = self.screen_rect.center

        # Movement flags
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self.speed = 5

    def update(self):
        """Update the rocket's position based on movement flags."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.rect.x += self.speed
        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.speed
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.speed

    def blitme(self):
        """Draw the rocket at its current location."""
        self.screen.blit(self.image, self.rect)


def run_game():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Exercise 12-4: Rocket")

    rocket = Rocket(screen)

    while True:
        # Event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    rocket.moving_right = True
                elif event.key == pygame.K_LEFT:
                    rocket.moving_left = True
                elif event.key == pygame.K_UP:
                    rocket.moving_up = True
                elif event.key == pygame.K_DOWN:
                    rocket.moving_down = True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    rocket.moving_right = False
                elif event.key == pygame.K_LEFT:
                    rocket.moving_left = False
                elif event.key == pygame.K_UP:
                    rocket.moving_up = False
                elif event.key == pygame.K_DOWN:
                    rocket.moving_down = False

        rocket.update()

        # Redraw screen
        screen.fill((30, 30, 30))
        rocket.blitme()
        pygame.display.flip()


if __name__ == "__main__":
    run_game()
