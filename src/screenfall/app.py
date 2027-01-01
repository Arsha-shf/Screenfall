"""Window and main loop."""

import pygame

from screenfall.config import load_config
from screenfall.system.dpi import make_dpi_aware

BACKGROUND = (0, 0, 0)


def run() -> None:
    make_dpi_aware()  # must come before the window
    config = load_config()["window"]

    pygame.init()
    screen = pygame.display.set_mode((config["width"], config["height"]))
    pygame.display.set_caption("Screenfall")
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        screen.fill(BACKGROUND)
        pygame.display.flip()
        clock.tick(config["fps"])

    pygame.quit()
