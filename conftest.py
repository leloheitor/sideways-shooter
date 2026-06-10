import os
import sys

# Drivers "dummy": permitem rodar pygame sem janela nem placa de som
# (essencial para testes headless e CI). Precisa vir antes de importar pygame.
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

# Garante que os módulos do jogo (settings.py, game_stats.py, ...) sejam importáveis.
sys.path.insert(0, os.path.dirname(__file__))

import types

import pygame
import pytest


@pytest.fixture(scope="session", autouse=True)
def _pygame_init():
    """Inicializa o pygame uma vez para toda a sessão de testes."""
    pygame.init()
    yield
    pygame.quit()


@pytest.fixture
def settings():
    """Uma instância real de Settings (carrega os sons via driver dummy)."""
    from settings import Settings
    return Settings()


@pytest.fixture
def stub_game(settings):
    """Objeto mínimo no lugar do AlienInvasion: o GameStats só precisa de .settings."""
    return types.SimpleNamespace(settings=settings)
