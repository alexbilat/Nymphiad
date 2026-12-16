# Checks that every file the game loads really exists, with the exact same
# upper/lower case. Windows and macOS ignore case, Linux doesn't, so a path
# like 'font/...' for the Font folder only breaks on Linux.
import ast
import os

import pytest

from settings import BASE_DIR, sounds

CODE_DIR = BASE_DIR / 'Code'


def exists_with_exact_case(*parts):
    """True if the path exists and every folder/file name matches its case exactly."""
    folder = BASE_DIR
    for part in parts:
        if part not in os.listdir(folder):
            return False
        folder = folder / part
    return True


def literal_asset_paths():
    """Find every asset_path('...', '...') call in Code/ whose parts are plain strings."""
    found = []
    for source_file in sorted(CODE_DIR.glob('*.py')):
        tree = ast.parse(source_file.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if (isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == 'asset_path'
                    and node.args
                    and all(isinstance(a, ast.Constant) and isinstance(a.value, str) for a in node.args)):
                found.append((source_file.name, tuple(a.value for a in node.args)))
    return found


LITERAL_PATHS = literal_asset_paths()


def test_finds_asset_paths_in_code():
    # If this drops to 0, the search above broke and the next test checks nothing
    assert len(LITERAL_PATHS) > 20


@pytest.mark.parametrize('source_file, parts', LITERAL_PATHS,
                         ids=[f'{f}:{"/".join(p)}' for f, p in LITERAL_PATHS])
def test_literal_asset_path_exists(source_file, parts):
    assert exists_with_exact_case(*parts), f'{source_file} loads {"/".join(parts)}, which is missing or has the wrong case'


@pytest.mark.parametrize('name', sorted(sounds))
def test_sound_file_exists(name):
    assert exists_with_exact_case('Audio', f'{name}.ogg')


@pytest.mark.parametrize('level', range(1, 9))  # LAST_LEVEL in main.py is level_8
def test_level_map_exists(level):
    assert exists_with_exact_case('Tiled', f'level_{level}.tmx')
