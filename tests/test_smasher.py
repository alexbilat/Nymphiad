import pygame

from smasher import Smasher

# Smasher hangs at (100, 100), so its 64x32 head covers x 100-164 and y 100-132
SMASHER_X, SMASHER_Y, FLOOR_Y = 100, 100, 300


def make_smasher():
    return Smasher(SMASHER_X, SMASHER_Y, FLOOR_Y)


def test_stays_idle_without_player_below():
    smasher = make_smasher()
    player_hitbox = pygame.Rect(400, 200, 16, 24)  # far off to the side, not in the column

    for _ in range(60):
        smasher.update(player_hitbox)

    assert smasher._state == 'idle'
    assert smasher.rect.top == SMASHER_Y  # never moved


def test_triggers_when_player_walks_beneath():
    smasher = make_smasher()
    player_hitbox = pygame.Rect(124, 200, 16, 24)  # right under the head, nothing in between

    smasher.update(player_hitbox)

    assert smasher._state == 'falling'
