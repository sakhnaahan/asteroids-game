import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while screen:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        pygame.display.flip()

    version = pygame.version.ver
    screen_height = SCREEN_HEIGHT
    screen_width = SCREEN_WIDTH
    print(f"Starting Asteroids with pygame version: {version}")
    print(f"Screen width:", screen_width)
    print(f"Screen height:", screen_height)

if __name__ == "__main__":
    main()

