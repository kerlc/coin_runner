import pygame

def get_keyboard_action():
    keys = pygame.key.get_pressed()

    left = bool(keys[pygame.K_a] or keys[pygame.K_LEFT])
    right = bool(keys[pygame.K_d] or keys[pygame.K_RIGHT])
    up = bool(keys[pygame.K_w] or keys[pygame.K_UP])
    down = bool(keys[pygame.K_s] or keys[pygame.K_DOWN])

    direction = (
        int(right) - int(left),
        int(down) - int(up),
    )

    actions = {
        (0, 0): 0,      # still
        (0, -1): 1,     # up
        (0, 1): 2,      # down
        (-1, 0): 3,     # left
        (1, 0): 4,      # right
        (-1, -1): 5,    # up-left
        (1, -1): 6,     # up-right
        (-1, 1): 7,     # down-left
        (1, 1): 8,      # down-right
    }

    return actions.get(direction)