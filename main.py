import pygame
import random

from movement import get_keyboard_action

WIDTH, HEIGHT = 1280, 720
FPS = 60
PLAYER_SPEED = 300
COIN_COUNT = 5

BACKGROUND = (35, 40, 50)
PLAYER_COLOR = (70, 170, 255)
COIN_COLOR = (245, 205, 45)
WALL_COLOR = (90, 95, 105)
FINISH_LOCKED = (110, 110, 110)
FINISH_OPEN = (70, 200, 100)
WHITE = (245, 245, 245)


class CoinRush:
    def __init__(self):
        self.player = pygame.Rect(55, HEIGHT // 2 - 16, 32, 32)
        self.finish = pygame.Rect(WIDTH - 100, HEIGHT // 2 - 55, 70, 110)
        self.coins = self.create_coins()
        self.finished = False

    def create_coins(self):
        coins = []
        while len(coins) < COIN_COUNT:
            coin = pygame.Rect(
                random.randint(120, WIDTH - 170),
                random.randint(50, HEIGHT - 70),
                18,
                18,
            )
            if coin.colliderect(self.player.inflate(80, 80)):
                continue
            if coin.colliderect(self.finish.inflate(50, 20)):
                continue
            if any(coin.colliderect(other.inflate(25, 25)) for other in coins):
                continue
            coins.append(coin)
        return coins

    def reset(self):
        self.__init__()

    def get_direction(self, action):
        directions = {
            0: pygame.Vector2(0, 0),
            1: pygame.Vector2(0, -1),
            2: pygame.Vector2(0, 1),
            3: pygame.Vector2(-1, 0),
            4: pygame.Vector2(1, 0),
            5: pygame.Vector2(-1, -1),
            6: pygame.Vector2(1, -1),
            7: pygame.Vector2(-1, 1),
            8: pygame.Vector2(1, 1),
        }

        return directions.get(action, pygame.Vector2(0, 0)) # Default no movement

    def move_player(self, direction, dt):
        horizontal_distance = round(direction.x * PLAYER_SPEED * dt)
        vertical_distance = round(direction.y * PLAYER_SPEED * dt)

        self.player.x += horizontal_distance
        self.player.y += vertical_distance
        self.player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

    def update(self, dt, action=None):
        if self.finished:
            return
        if action is None:
            direction = pygame.Vector2(0, 0)
        else:
            direction = self.get_direction(action)

        if direction.length_squared():
            direction = direction.normalize()

        self.move_player(direction, dt)

        self.coins = [
            coin
            for coin in self.coins
            if not self.player.colliderect(coin)
        ]

        if not self.coins and self.player.colliderect(self.finish):
            self.finish = True

    def draw(self, screen, font, big_font):
        screen.fill(BACKGROUND)

        finish_color = FINISH_OPEN if not self.coins else FINISH_LOCKED
        pygame.draw.rect(screen, finish_color, self.finish, border_radius=8)
        finish_text = "FINISH" if not self.coins else "LOCKED"
        text = font.render(finish_text, True, (10, 30, 15) if not self.coins else WHITE)
        screen.blit(text, text.get_rect(center=self.finish.center))

        for coin in self.coins:
            pygame.draw.circle(screen, COIN_COLOR, coin.center, 10)
            pygame.draw.circle(screen, (255, 240, 130), coin.center, 5, 2)

        pygame.draw.rect(screen, PLAYER_COLOR, self.player, border_radius=5)
        pygame.draw.circle(screen, WHITE, self.player.center, 5)

        instructions = font.render("WASD / arrows: move    Reach FINISH", True, WHITE)
        screen.blit(instructions, (20, HEIGHT - 38))

def main():
    print("Hello from coin-runner!")

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Coin rush")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 20)
    big_font = pygame.font.SysFont("arial", 52, bold=True)
    game = CoinRush()

    while True:
        dt = min(clock.tick(FPS) / 1000, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                if event.key == pygame.K_r:
                    game.reset

        action = get_keyboard_action()
        game.update(dt, action)
        game.draw(screen, font, big_font)
        pygame.display.flip()

if __name__ == "__main__":
    main()
