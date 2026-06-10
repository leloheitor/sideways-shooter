import json
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent


class GameStats:
    def __init__(self, ai_game):
        path = Path(str(ASSETS_DIR / "high_score.json"))
        self.settings = ai_game.settings
        self.reset_stats()
        try:
            self.high_score = json.loads(path.read_text())
        except (FileNotFoundError, ValueError):
            self.high_score = 0

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
