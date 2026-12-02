
def get_ai_action(state):
    coin_dx = state[2]
    coin_dy = state[3]
    finish_dx = state[4]
    finish_dy = state[5]
    coins_remaining = state[6]

    if coins_remaining > 0:
        target_dx = coin_dx
        target_dy = coin_dy
    else:
        target_dx = finish_dx
        target_dy = finish_dy

    horizontal = 0
    vertical = 0
    threshold = 0.01
    
    if abs(target_dx) < threshold and abs(target_dy) < threshold:
        horizontal = 0
        vertical = 0
    else:
        horizontal = 1 if target_dx > 0 else -1
        horizontal = horizontal if abs(target_dx) > threshold else 0 # for smooth horizontal movement

        vertical = 1 if target_dy > 0 else -1
        vertical = vertical if abs(target_dy) > threshold else 0 # for smooth vertical movement

    directions = {
        (0, 0): 0,
        (0, -1): 1,
        (0, 1): 2,
        (-1, 0): 3,
        (1, 0): 4,
        (-1, -1): 5,
        (1, -1): 6,
        (-1, 1): 7,
        (1, 1): 8,
    }

    return directions[(horizontal, vertical)]