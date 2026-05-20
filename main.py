# main.py

import pygame

from game import Game
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, FPS


def main():
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Block Combo Game")

    clock = pygame.time.Clock()

    game = Game(screen)

    while game.running:
        clock.tick(FPS)

        game.handle_events()
        game.update()
        game.draw()

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()