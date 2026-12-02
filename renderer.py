import pygame
import time

from settings import WINDOW_SIZE, COLORS, COIN_COUNT

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("arial", 20)
        self.big_font = pygame.font.SysFont("arial", 52, bold=True)

    def draw(self, game):
        self.screen.fill(COLORS["background"])

        finish_color = COLORS["finish_open"] if not game.coins else COLORS["finish_locked"]
        pygame.draw.rect(self.screen, finish_color, game.finish, border_radius=8)
        finish_text = "FINISH" if not game.coins else "LOCKED"
        text = self.font.render(finish_text, True, (10, 30, 15) if not game.coins else COLORS["white"])
        self.screen.blit(text, text.get_rect(center=game.finish.center))

        for coin in game.coins:
            pygame.draw.circle(self.screen, COLORS["coin_color"], coin.center, 10)
            pygame.draw.circle(self.screen, (255, 240, 130), coin.center, 5, 2)

        pygame.draw.rect(self.screen, COLORS["player_color"], game.player, border_radius=5)
        pygame.draw.circle(self.screen, COLORS["white"], game.player.center, 5)

        elapsed = game.finish_time if game.finished else game.elapsed()
        hud = self.font.render(
            f"Coins: {COIN_COUNT - len(game.coins)}/{COIN_COUNT}    Time: {elapsed:.2f}s",
            True,
            COLORS["white"],
        )
        self.screen.blit(hud, (20, 20))
        instructions = self.font.render("WASD / arrows: move    Collect all coins, then reach FINISH", True, COLORS["white"])
        self.screen.blit(instructions, (20, WINDOW_SIZE[1] - 38))