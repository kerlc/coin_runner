import pygame
import random

from settings import WINDOW_SIZE, COIN_COUNT, PLAYER_SPEED, FPS

class CoinRush:
    def __init__(self):
        self.player = pygame.Rect(55, WINDOW_SIZE[1] // 2 - 16, 32, 32) # drawn player with int coords
        self.pos = pygame.Vector2(self.player.topleft) # logic player with float coords
        self.finish = pygame.Rect(WINDOW_SIZE[0] - 100, WINDOW_SIZE[1] // 2 - 55, 70, 110) # finish block
        self.coins = self.create_coins() # coins
        self.ticks = 0 # game timing
        self.finish_time = None # finished time
        self.finished = False # True if the player collected all coins and reached finish

    def create_coins(self): # Creates coins
        coins = []
        while len(coins) < COIN_COUNT:
            coin = pygame.Rect(
                random.randint(120, WINDOW_SIZE[0] - 170),
                random.randint(50, WINDOW_SIZE[1] - 70),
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

    def get_state(self):
        player_x = self.player.centerx / WINDOW_SIZE[0]
        player_y = self.player.centery / WINDOW_SIZE[1]

        finish_dx = (self.finish.centerx - self.player.centerx) / WINDOW_SIZE[0]
        finish_dy = (self.finish.centery - self.player.centery) / WINDOW_SIZE[1]

        if self.coins:
            nearest_coin = min(
                self.coins,
                key=lambda coin: pygame.Vector2(self.player.center).distance_to(coin.center),
            )
            coin_dx = (nearest_coin.centerx - self.player.centerx) / WINDOW_SIZE[0]
            coin_dy = (nearest_coin.centery - self.player.centery) / WINDOW_SIZE[1]
        else:
            coin_dx = 0
            coin_dy = 0

        coins_remaining = len(self.coins) / COIN_COUNT

        return [
            player_x,
            player_y,
            coin_dx,
            coin_dy,
            finish_dx,
            finish_dy,
            coins_remaining,
        ]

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

    def move_player(self, direction):
        self.pos.x += direction.x * PLAYER_SPEED / FPS
        self.pos.y += direction.y * PLAYER_SPEED / FPS

        self.pos.x = max(0, min(self.pos.x, WINDOW_SIZE[0] - self.player.width))
        self.pos.y = max(0, min(self.pos.y, WINDOW_SIZE[1] - self.player.height))

        self.player.x = round(self.pos.x)
        self.player.y = round(self.pos.y)

    def update(self, action=None):
        if self.finished:
            return
        else:
            self.ticks += 1
        if action is None:
            direction = pygame.Vector2(0, 0)
        else:
            direction = self.get_direction(action)

        if direction.length_squared():
            direction = direction.normalize()

        self.move_player(direction)

        self.coins = [
            coin
            for coin in self.coins
            if not self.player.colliderect(coin)
        ]

        if not self.coins and self.player.colliderect(self.finish):
            self.finish_time = self.ticks / FPS
            self.finished = True

    def get_time(self):
        return self.ticks / FPS if self.finished == False else self.finish_time