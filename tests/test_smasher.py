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


def test_full_cycle_returns_to_idle():
    smasher = make_smasher()
    under = pygame.Rect(124, 200, 16, 24)
    away = pygame.Rect(400, 200, 16, 24)

    smasher.update(under)  # trigger the drop

    # Player leaves, then step until the smasher has gone all the way around
    states = ['idle', smasher._state]
    for _ in range(1000):
        smasher.update(away)
        if smasher._state != states[-1]:
            states.append(smasher._state)
        if smasher._state == 'idle':
            break

    assert states == ['idle', 'falling', 'impact', 'returning', 'recharge', 'idle']
    assert smasher.rect.top == SMASHER_Y  # back at its resting spot
