# Coin Rush

A small 2D game built with pygame, made as an environment for a reinforcement learning agent. It is part of a high school graduation project (matura izdelek) in computer science.

## Goal

Collect all the coins, then reach the finish box as fast as possible. The finish stays locked until every coin is collected.

## Run

```
uv init
uv add pygame
uv run game.py
```

## Controls

| Key | Action |
|---|---|
| W A S D / arrow keys | Move |
| R | Restart |
| Esc | Quit |

## Project structure

| File | Purpose |
|---|---|
| `game.py` | Entry point and main loop |
| `coin_rush.py` | Game logic (state, movement, coins, finish) |
| `renderer.py` | Drawing only |
| `movement.py` | Keyboard input to action |
| `ai.py` | Rule-based baseline agent |
| `settings.py` | Window size, FPS, speed, coin count, colors |

## How it works

- The game runs in fixed ticks, so results do not depend on computer speed.
- The state is a vector of 7 values: player position, direction to the nearest coin, direction to the finish, and the share of coins remaining.
- There are 9 actions: stay still and 8 movement directions.

## Status

Work in progress. The learning method (Q-learning or NEAT) is not chosen yet. The rule-based agent in `ai.py` is the baseline to compare the learned agent against.