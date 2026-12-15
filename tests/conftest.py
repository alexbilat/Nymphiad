# Shared setup for the tests. Runs before any test file is imported.
import os
import sys

# No real window or sound card needed, so the tests can run anywhere
os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')

# The game loads images with paths like 'Images/...', so run from the repo root
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO_ROOT)

# The game modules import each other by name (from settings import *), so put Code/ on the path
sys.path.insert(0, os.path.join(REPO_ROOT, 'Code'))

import pygame  # noqa: E402

pygame.init()
pygame.display.set_mode((1, 1))  # convert_alpha() needs a display to exist
