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
    font = pygame.font.SysFont("arial", 20)
    big_font = pygame.font.SysFont("arial", 52, bold=True)
    game = CoinRush()
    render = Renderer(screen)

    while True:
        dt = min(clock.tick(FPS) / 1000, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                if event.key == pygame.K_r:
                    game.reset()

        # action = get_ai_action(game.get_state())
        action = get_keyboard_action()
        game.update(dt, action)
        render.draw(game)
        pygame.display.flip()

if __name__ == "__main__":
    main()
