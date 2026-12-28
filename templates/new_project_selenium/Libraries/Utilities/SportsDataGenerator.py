import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SportsDataGenerator:
    """
    Robot Framework library for sports test data: teams, players, matches,
    match events, standings and tournaments.

    Examples:
    | ${match}= | Generate Match | sport=Football |
    | ${event}= | Generate Match Event | match=${match} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPORTS = ["Football", "Basketball", "Tennis", "Volleyball", "Handball", "Esports"]
    VENUES = ["Kingdom Arena", "King Fahd Stadium", "Jeddah Superdome", "Mrsool Park", "Prince Faisal bin Fahd Stadium"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    TEAM_NAMES = ["Al Hilal", "Al Nassr", "Al Ahli", "Al Ittihad", "Al Shabab", "Al Ettifaq", "Al Fateh", "Damac"]
    EVENT_TYPES = {
        "Football": ["Goal", "Yellow Card", "Red Card", "Substitution", "Penalty", "Corner"],
        "Basketball": ["Two Pointer", "Three Pointer", "Free Throw", "Foul", "Timeout", "Substitution"],
        "Tennis": ["Ace", "Double Fault", "Break Point", "Set Won", "Game Won"],
        "Volleyball": ["Ace", "Block", "Spike", "Serve Error", "Timeout"],
        "Handball": ["Goal", "Seven Meter", "Two Minute Suspension", "Timeout"],
        "Esports": ["Kill", "Objective", "Round Won", "Map Won", "Timeout"],
    }
    POSITIONS = {
        "Football": ["GK", "DF", "MF", "FW"],
        "Basketball": ["PG", "SG", "SF", "PF", "C"],
        "Volleyball": ["Setter", "Libero", "Outside Hitter", "Middle Blocker", "Opposite"],
        "Handball": ["Goalkeeper", "Left Wing", "Right Wing", "Back", "Pivot"],
        "Tennis": ["Player"],
        "Esports": ["Duelist", "Controller", "Initiator", "Sentinel", "Flex"],
    }

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Sports")
    def get_sports(self):
        """Returns supported sports names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sports |
        """
        return list(self.SPORTS)

    @keyword("Generate Team")
    def generate_team(self, name=None, sport=None):
        """Generates a sports team profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``sport`` (default ``None``): Optional sport value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``name``, ``sport``, ``city``, ``home_venue``, ``founded_year``, ``coach``, ``ranking``.

        Example:
        | ${result}= | Generate Team |
        """
        sport = sport or random.choice(self.SPORTS)
        if sport not in self.SPORTS:
            raise ValueError(f"Unsupported sport '{sport}'")
        return {
            "team_id": f"tm_{secrets.token_hex(4)}",
            "name": name or random.choice(self.TEAM_NAMES),
            "sport": sport,
            "city": random.choice(self.CITIES),
            "home_venue": random.choice(self.VENUES),
            "founded_year": random.randint(1940, 2015),
            "coach": f"Coach {random.choice(['Ahmed', 'Khalid', 'Omar', 'Sami', 'Nasser'])}",
            "ranking": random.randint(1, 100),
        }

    @keyword("Generate Player")
    def generate_player(self, sport=None, team=None):
        """Generates an athlete/player profile optionally linked to a team.

        Arguments:
        - ``sport`` (default ``None``): Optional sport value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``name``, ``sport``, ``position``, ``team_id``, ``jersey_number``, ``age``, ``nationality``, ``height_cm``, ``status``.

        Example:
        | ${result}= | Generate Player |
        """
        sport = sport or (team or {}).get("sport") or random.choice(self.SPORTS)
        positions = self.POSITIONS.get(sport, ["Player"])
        return {
            "player_id": f"ath_{secrets.token_hex(5)}",
            "name": f"{random.choice(['Ahmed', 'Salem', 'Fahad', 'Nasser', 'Yasser', 'Saad', 'Ali', 'Mohammed'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Dosari', 'Al-Otaibi', 'Al-Ghamdi', 'Al-Zahrani'])}",
            "sport": sport,
            "position": random.choice(positions),
            "team_id": (team or {}).get("team_id"),
            "jersey_number": random.randint(1, 99),
            "age": random.randint(17, 38),
            "nationality": random.choice(["Saudi", "Saudi", "UAE", "Egypt", "Brazil", "Spain", "France"]),
            "height_cm": random.randint(160, 210),
            "status": random.choice(["active", "active", "active", "injured", "suspended"]),
        }

    @keyword("Generate Match")
    def generate_match(self, home_team=None, away_team=None, sport=None, status=None):
        """Generates a match fixture/result with consistent scores and status.

        Arguments:
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``sport`` (default ``None``): Optional sport value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``sport``, ``competition``, ``home_team``, ``away_team``, ``home_score``, ``away_score``, ``status``, ``venue``, ``city``, ``scheduled_at``, ``attendance``.

        Example:
        | ${result}= | Generate Match |
        """
        sport = sport or (home_team or {}).get("sport") or (away_team or {}).get("sport") or random.choice(self.SPORTS)
        if home_team is None:
            home_team = {
                "team_id": f"tm_{secrets.token_hex(4)}",
                "name": random.choice(self.TEAM_NAMES),
                "sport": sport,
            }
        if away_team is None:
            away_team = {
                "team_id": f"tm_{secrets.token_hex(4)}",
                "name": random.choice([n for n in self.TEAM_NAMES if n != home_team.get("name")]),
                "sport": sport,
            }
        status = status or random.choice(["scheduled", "live", "finished", "finished", "canceled"])
        max_score = 6 if sport == "Football" else (120 if sport == "Basketball" else 5)
        if status == "scheduled":
            home_score = away_score = None
        else:
            home_score = random.randint(0, max_score)
            away_score = random.randint(0, max_score)
        start = self._now() + timedelta(days=random.randint(-10, 30))
        return {
            "match_id": f"mat_{secrets.token_hex(5)}",
            "sport": sport,
            "competition": random.choice(["League", "Cup", "Friendly", "Tournament"]),
            "home_team": home_team,
            "away_team": away_team,
            "home_score": home_score,
            "away_score": away_score,
            "status": status,
            "venue": random.choice(self.VENUES),
            "city": random.choice(self.CITIES),
            "scheduled_at": self._iso(start),
            "attendance": random.randint(0, 25000) if status == "finished" else None,
        }

    @keyword("Generate Match Event")
    def generate_match_event(self, match=None, event_type=None, minute=None):
        """Generates a timeline event for a match.

        Arguments:
        - ``match`` (default ``None``): Optional match value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``minute`` (default ``None``): Optional minute value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``match_id``, ``sport``, ``event_type``, ``team_id``, ``team_name``, ``player_id``, ``minute``, ``period``, ``timestamp``.

        Example:
        | ${result}= | Generate Match Event |
        """
        match = match or self.generate_match()
        sport = match.get("sport", "Football")
        event_type = event_type or random.choice(self.EVENT_TYPES.get(sport, ["Event"]))
        team = random.choice([match.get("home_team", {}), match.get("away_team", {})])
        return {
            "event_id": f"evt_{secrets.token_hex(4)}",
            "match_id": match.get("match_id"),
            "sport": sport,
            "event_type": event_type,
            "team_id": team.get("team_id"),
            "team_name": team.get("name"),
            "player_id": f"ath_{secrets.token_hex(4)}",
            "minute": int(minute) if minute is not None else random.randint(1, 90 if sport == "Football" else 48),
            "period": random.choice(["1st Half", "2nd Half"]) if sport == "Football" else random.choice(["Q1", "Q2", "Q3", "Q4"]),
            "timestamp": self._iso(self._now()),
        }

    @keyword("Generate Standings Entry")
    def generate_standings_entry(self, team=None):
        """Generates a league standings row with consistent points calculation.

        Arguments:
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_name``, ``played``, ``wins``, ``draws``, ``losses``, ``goals_for``, ``goals_against``, ``goal_difference``, ``points``.

        Example:
        | ${result}= | Generate Standings Entry |
        """
        team = team or self.generate_team(sport="Football")
        played = random.randint(10, 30)
        wins = random.randint(0, played)
        draws = random.randint(0, played - wins)
        losses = played - wins - draws
        goals_for = random.randint(5, 70)
        goals_against = random.randint(5, 70)
        return {
            "team_id": team.get("team_id"),
            "team_name": team.get("name"),
            "played": played,
            "wins": wins,
            "draws": draws,
            "losses": losses,
            "goals_for": goals_for,
            "goals_against": goals_against,
            "goal_difference": goals_for - goals_against,
            "points": wins * 3 + draws,
        }

    @keyword("Generate Standings Table")
    def generate_standings_table(self, team_count=6, sport="Football"):
        """Generates a sorted standings table where teams are ordered by points.

        Arguments:
        - ``team_count`` (default ``6``): Optional number of team items; randomized when omitted.
        - ``sport`` (default ``'Football'``): Optional sport value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Standings Table |
        """
        teams = [self.generate_team(sport=sport) for _ in range(int(team_count))]
        rows = [self.generate_standings_entry(team=team) for team in teams]
        rows.sort(key=lambda row: (-row["points"], -row["goal_difference"]))
        for index, row in enumerate(rows, start=1):
            row["position"] = index
        return rows

    @keyword("Generate Tournament")
    def generate_tournament(self, name=None, sport=None, team_count=8):
        """Generates a tournament with participating teams and schedule info.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``sport`` (default ``None``): Optional sport value; the default or a generated value is used when omitted.
        - ``team_count`` (default ``8``): Optional number of team items; randomized when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``name``, ``sport``, ``teams``, ``format``, ``start_date``, ``end_date``, ``status``.

        Example:
        | ${result}= | Generate Tournament |
        """
        sport = sport or random.choice(self.SPORTS)
        teams = [self.generate_team(sport=sport) for _ in range(int(team_count))]
        start = self._now() + timedelta(days=random.randint(1, 30))
        return {
            "tournament_id": f"trn_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(self.CITIES)} {sport} Championship",
            "sport": sport,
            "teams": teams,
            "format": random.choice(["single_elimination", "double_elimination", "round_robin", "group_stage"]),
            "start_date": start.date().isoformat(),
            "end_date": (start + timedelta(days=random.randint(3, 20))).date().isoformat(),
            "status": random.choice(["draft", "registration_open", "active", "completed"]),
        }
