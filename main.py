import pygame
from random import randint
from config import *
from simulation import Simulation

# pygame setup
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game of life")
clock = pygame.time.Clock()


simulation = Simulation(SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE)
recent_keys = pygame.key.get_just_pressed()


def main():
    running = True
    FPS = 12
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    simulation.start()
                    pygame.display.set_caption("Game Of Life Is Running")
                elif event.key == pygame.K_SPACE:
                    simulation.stop()
                    pygame.display.set_caption("Game Of Life Has Stopped")
                elif event.key == pygame.K_f:
                    FPS += 2
                elif event.key == pygame.K_s:
                    if FPS > 5:
                        FPS -= 2


        simulation.update()
        screen.fill(GREY)
        simulation.draw(screen)
        clock.tick(FPS)

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()