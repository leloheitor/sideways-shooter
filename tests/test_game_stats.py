"""Testes das estatísticas do jogo: reset e persistência do recorde."""
import json

from game_stats import GameStats


def test_reset_stats_zera_pontuacao_e_nivel(stub_game):
    stats = GameStats(stub_game)
    stats.score = 999
    stats.level = 7
    stats.ships_left = 0

    stats.reset_stats()

    assert stats.score == 0
    assert stats.level == 1
    assert stats.ships_left == stub_game.settings.ship_limit


def test_recorde_carregado_do_arquivo(stub_game, monkeypatch, tmp_path):
    # Aponta o GameStats para uma pasta temporária com um recorde conhecido.
    import game_stats
    monkeypatch.setattr(game_stats, "ASSETS_DIR", tmp_path)
    (tmp_path / "high_score.json").write_text(json.dumps(1234))

    stats = GameStats(stub_game)

    assert stats.high_score == 1234


def test_recorde_zero_quando_arquivo_nao_existe(stub_game, monkeypatch, tmp_path):
    # Pasta temporária vazia -> não deve crashar; recorde começa em 0.
    import game_stats
    monkeypatch.setattr(game_stats, "ASSETS_DIR", tmp_path)

    stats = GameStats(stub_game)

    assert stats.high_score == 0
