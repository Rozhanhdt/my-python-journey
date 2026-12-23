import sys
import pygame
from pygame.sprite import Sprite, Group


class Star(Sprite):
    """A single star in the grid."""

    def __init__(self, screen, x, y):
        super().__init__()
        self.screen = screen

        # Simple star shape (yellow circle). Replace with image if you have star.png:
        # self.image = pygame.image.load('star.png')
        # self.rect = self.image.get_rect()
        self.image = pygame.Surface((30, 30))
        self.image.fill((30, 30, 30))
        pygame.draw.circle(self.image, (255, 255, 0), (15, 15), 10)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


def create_star_grid(screen, stars):
    """Create a regular grid of stars."""
    star_width = 30
    star_height = 30
    spacing_x = 50
    spacing_y = 50

    screen_rect = screen.get_rect()
    available_x = screen_rect.width - 2 * star_width
    available_y = screen_rect.height - 2 * star_height

    number_cols = available_x // spacing_x
    number_rows = available_y // spacing_y

    for row in range(number_rows):
        for col in range(number_cols):
            x = star_width + col * spacing_x
            y = star_height + row * spacing_y
            stars.add(Star(screen, x, y))


def run_game():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Exercise 13-1: Stars")

    stars = Group()
    create_star_grid(screen, stars)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        screen.fill((10, 10, 30))
        stars.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    run_game()