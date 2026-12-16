# Runs the loading code from an empty temp folder, like double-clicking the game
# from somewhere else. Before asset_path, every load used the current folder,
# so this would fail with "No file 'Images/...' found".
import pygame
import pytmx  # type:ignore

from settings import asset_path, sounds
from MainMenu import MainMenu
from player import Player
from coin import Coin


def test_level_1_loads_from_another_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # nothing from the repo in here

    tmx_data = pytmx.load_pygame(asset_path('Tiled', 'level_1.tmx'))

    # Tiles from the tilesets loaded, and the level has floors to stand on
    assert any(tmx_data.get_tile_image_by_gid(gid)
               for layer in tmx_data.visible_layers
               if isinstance(layer, pytmx.TiledTileLayer)
               for _, _, gid in layer)
    assert any(layer.name == 'collisions' for layer in tmx_data.layers)


def test_menu_and_sprites_load_from_another_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    # Each of these loads its images (and the menu its font) when created
    MainMenu()
    player = Player(50, 50)
    coin = Coin(535, 190)

    assert isinstance(player.image, pygame.Surface)
    assert isinstance(coin.image, pygame.Surface)


def test_all_sounds_loaded():
    # settings.py loads the sounds on import, and returns None for any it can't find
    missing = [name for name, snd in sounds.items() if snd is None]
    assert missing == []
