import pygame

from box import Box


def test_substepped_falling_prevents_tunneling():
    # One tile thick floor (16px), and a 32px box falling onto it from just above
    floor = pygame.Rect(0, 200, 64, 16)
    box = Box(16, 158)  # bottom at 190, 10px above the floor

    # Way faster than normal. Moving 60px in one jump would put the box's top at 218,
    # completely past the floor (which ends at 216), so it would fall straight through
    box.MAX_GRAVITY = 100
    box.dy = 59.5  # gravity adds 0.5, so it tries to move 60px this frame

    box.apply_gravity([floor])

    assert box.rect.bottom == floor.top  # landed on the floor instead of tunneling
    assert box.dy == 0
