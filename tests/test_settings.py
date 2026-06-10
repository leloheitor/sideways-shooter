"""Testes das configurações (valores derivados e iniciais)."""


def test_superbullet_derivado_do_bullet(settings):
    # O super tiro é definido em função do tiro normal.
    assert settings.superbullet_width == settings.bullet_width * 5
    assert settings.superbullet_height == settings.bullet_height * 5
    assert settings.superbullet_speed == settings.bullet_speed * 3


def test_valores_iniciais(settings):
    assert settings.ship_limit == 3
    assert settings.bullet_allowed == 3
    assert settings.slowbullet_allowed == 2
    assert settings.superbullet_allowed == 0
