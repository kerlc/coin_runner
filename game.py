import pygame

from movement import get_keyboard_action
from ai import get_ai_action
from settings import FPS, WINDOW_SIZE
from coin_rush import CoinRush
from renderer import Renderer

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE[0], WINDOW_SIZE[1]))
    pygame.display.set_caption("Coin rush")
    clock = pygame.time.Clock()
    game = CoinRush()
    render = Renderer(screen)

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
                if event.key == pygame.K_r:
                    game.reset()

        # action = get_ai_action(game.get_state())
        action = get_keyboard_action()
        game.update(action)
        render.draw(game)
        pygame.display.flip()

if __name__ == "__main__":
    main()
