import random
import secrets
from datetime import datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GameDataGenerator:
    """
    Robot Framework library for gaming test data: players, sessions, matches,
    leaderboard entries, achievements and in-game purchases.

    Examples:
    | ${player}= | Generate Player |
    | ${session}= | Generate Game Session | player=${player} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAMES = ["Chess", "Quiz", "Racing", "Puzzle", "Shooter", "Card", "Football", "Trivia"]
    LEAGUES = ["Bronze", "Silver", "Gold", "Platinum", "Diamond"]
    PLATFORMS = ["iOS", "Android", "Web", "Console"]
    RESULTS = ["win", "loss", "draw"]
    RARITIES = ["common", "common", "rare", "epic", "legendary"]
    ITEMS = ["Extra Life", "Double Coins", "Starter Pack", "Season Pass", "Skin Bundle", "Power Boost"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Game List")
    def get_game_list(self):
        """Returns supported game names."""
        return list(self.GAMES)

    @keyword("Get Leagues")
    def get_leagues(self):
        """Returns the ranked leagues."""
        return list(self.LEAGUES)

    @keyword("Generate Player")
    def generate_player(self, username=None, region=None):
        """Generates a player profile."""
        username = username or f"player_{secrets.token_hex(3)}"
        level = random.randint(1, 100)
        return {
            "player_id": f"ply_{secrets.token_hex(6)}",
            "username": username,
            "display_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.randint(10, 99)}",
            "level": level,
            "xp": random.randint(0, 50000),
            "league": random.choice(self.LEAGUES),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Egypt", "Jordan"]),
            "region": region or random.choice(["me-central", "me-west", "mena", "global"]),
            "platform": random.choice(self.PLATFORMS),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 700))),
            "last_active_at": self._iso(self._now() - timedelta(hours=random.randint(0, 72))),
        }

    @keyword("Generate Game Session")
    def generate_game_session(self, player=None, game=None, result=None):
        """Generates a game-play session."""
        player = player or self.generate_player()
        game = game or random.choice(self.GAMES)
        if game not in self.GAMES:
            raise ValueError(f"Unsupported game '{game}'")
        started = self._now() - timedelta(minutes=random.randint(5, 180))
        duration = random.randint(30, 3600)
        ended = started + timedelta(seconds=duration)
        return {
            "session_id": f"ses_{secrets.token_hex(6)}",
            "player_id": player.get("player_id"),
            "game": game,
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "duration_seconds": duration,
            "device": random.choice(["iPhone 15", "Samsung S24", "Pixel 9", "iPad", "Windows PC", "PlayStation"]),
            "platform": player.get("platform", random.choice(self.PLATFORMS)),
            "region": player.get("region", "global"),
            "result": result or random.choice(self.RESULTS),
            "score": random.randint(0, 100000),
        }

    @keyword("Generate Match Result")
    def generate_match_result(self, session=None, game=None):
        """Generates a match result with player/opponent scores and consistent result."""
        session = session or self.generate_game_session()
        player_score = int(session.get("score", random.randint(0, 100)))
        opponent_score = random.randint(0, 100)
        if player_score > opponent_score:
            result = "win"
        elif player_score < opponent_score:
            result = "loss"
        else:
            result = "draw"
        return {
            "match_id": f"mat_{secrets.token_hex(6)}",
            "session_id": session.get("session_id"),
            "game": game or session.get("game"),
            "player_id": session.get("player_id"),
            "opponent_id": f"ply_{secrets.token_hex(5)}",
            "player_score": player_score,
            "opponent_score": opponent_score,
            "result": result,
            "played_at": session.get("ended_at", self._iso(self._now())),
            "duration_seconds": int(session.get("duration_seconds", 120)),
        }

    @keyword("Generate Leaderboard Entry")
    def generate_leaderboard_entry(self, player=None, rank=None, score=None):
        """Generates a leaderboard entry for a player."""
        player = player or self.generate_player()
        return {
            "entry_id": f"lbe_{secrets.token_hex(5)}",
            "player_id": player.get("player_id"),
            "username": player.get("username"),
            "rank": int(rank) if rank is not None else random.randint(1, 10000),
            "score": int(score) if score is not None else random.randint(100, 500000),
            "league": player.get("league", random.choice(self.LEAGUES)),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate In Game Purchase")
    def generate_in_game_purchase(self, player=None, item_name=None, amount=None):
        """Generates an in-game purchase transaction."""
        player = player or self.generate_player()
        item = item_name or random.choice(self.ITEMS)
        return {
            "purchase_id": f"txn_{secrets.token_hex(6)}",
            "player_id": player.get("player_id"),
            "item_name": item,
            "amount": round(float(amount), 2) if amount is not None else round(random.choice([4.99, 9.99, 19.99, 49.99, 99.99]), 2),
            "currency": "SAR",
            "status": random.choice(["completed", "completed", "pending", "refunded", "failed"]),
            "platform": player.get("platform", random.choice(self.PLATFORMS)),
            "purchased_at": self._iso(self._now()),
        }

    @keyword("Generate Achievement")
    def generate_achievement(self, player=None, name=None):
        """Generates an unlocked achievement for a player."""
        player = player or self.generate_player()
        return {
            "achievement_id": f"ach_{secrets.token_hex(5)}",
            "player_id": player.get("player_id"),
            "name": name or random.choice(["First Win", "Level 10", "Sharpshooter", "Marathon", "Collector", "Speed Runner"]),
            "description": "Awarded for completing a special milestone.",
            "points": random.choice([10, 25, 50, 100, 250]),
            "rarity": random.choice(self.RARITIES),
            "unlocked_at": self._iso(self._now()),
        }

    @keyword("Generate Player Batch")
    def generate_player_batch(self, count=3, region=None):
        """Generates a list of player profiles."""
        return [self.generate_player(region=region) for _ in range(int(count))]
