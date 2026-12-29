import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ChessClubDataGenerator:
    """
    Robot Framework library for chess-club test data: clubs, players, coaches,
    tournaments, participants, games, training sessions, memberships, board
    bookings and invoices.

    Generators are dynamic, derive ratings, results and totals from player and
    tournament records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Chess Club | city=Riyadh |
    | ${player}= | Generate Chess Player | title=Master |
    | ${game}= | Generate Chess Game | result=1-0 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FORMATS = ["Classical", "Rapid", "Blitz", "Bullet", "Correspondence", "Simul", "Team League", "Arena"]
    TITLES = ["Beginner", "Club Player", "Expert", "Master", "FIDE Master", "International Master", "Grandmaster", "Candidate Master"]
    OPENINGS = ["Sicilian Defence", "French Defence", "Caro-Kann Defence", "Ruy Lopez", "Italian Game", "Queen's Gambit", "King's Indian Defence", "London System", "English Opening", "Scandinavian Defence"]
    MEMBERSHIP_TIERS = {"Social": 600.0, "Recreational": 1500.0, "Competitive": 3600.0, "Junior": 1800.0, "Master": 5400.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "University District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Chess Club", "Desert Knights", "Royal Gambit", "Al Noor Chess", "City Chess Center", "Checkmate Club", "Golden Pawn", "Strategic Minds"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ChessClubDataGenerator.FIRST_NAMES)} {random.choice(ChessClubDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Chess Club Formats")
    def get_chess_club_formats(self):
        """Returns supported chess game formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chess Club Formats |
        """
        return list(self.FORMATS)

    @keyword("Get Chess Club Titles")
    def get_chess_club_titles(self):
        """Returns supported chess player titles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chess Club Titles |
        """
        return list(self.TITLES)

    @keyword("Generate Chess Club")
    def generate_chess_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a chess club with boards, members, coaches, tournaments, facilities and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``club_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tables_count``, ``boards_count``, ``clocks_count``, ``members_count``, ``coaches_count``, ``rated_players``, ``average_rating``, ``formats``, ``tournaments_per_year``, ``training_rooms``, ``library``, ``cafe``, ``online_platform``, ``membership_tiers``, ``board_rental_hourly``, ``coaching_price_per_hour``, ``tournament_entry_fee``, ``junior_academy``, ``women_program``, ``online_events``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"chc_{secrets.token_hex(4)}",
            "club_code": f"CHC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "club_manager": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'University Road', 'Cultural District'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@chessclub.example.sa",
            "website": f"https://www.chess_{secrets.token_hex(2)}.example.sa",
            "tables_count": random.randint(4, 60),
            "boards_count": random.randint(10, 120),
            "clocks_count": random.randint(10, 120),
            "members_count": random.randint(30, 800),
            "coaches_count": random.randint(1, 10),
            "rated_players": random.randint(10, 300),
            "average_rating": random.randint(900, 1900),
            "formats": random.sample(self.FORMATS, k=random.randint(3, 7)),
            "tournaments_per_year": random.randint(2, 24),
            "training_rooms": random.randint(1, 6),
            "library": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "online_platform": random.choice(["Chess.com", "Lichess", "Club Portal", "Tournament Manager"]),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "board_rental_hourly": round(random.uniform(15, 50), 2),
            "coaching_price_per_hour": round(random.uniform(100, 600), 2),
            "tournament_entry_fee": round(random.uniform(50, 300), 2),
            "junior_academy": random.choice([True, True, False]),
            "women_program": random.choice([True, True, False]),
            "online_events": random.choice([True, True, False]),
            "opening_hours": random.choice(["16:00-23:00", "10:00-22:00", "09:00-00:00", "24 hours"]),
            "staff_count": random.randint(3, 40),
            "rating": round(random.uniform(4.1, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "tournament_day", "training", "maintenance", "closed"]),
            "notes": random.choice(["", "FIDE-rated tournaments", "Junior academy", "Women's program", "Online blitz nights"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Player")
    def generate_chess_player(self, club=None, name=None, title=None, rating=None, status=None, overrides=None):
        """Generates a chess player with FIDE ID, title, ratings, age, membership and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``title`` (default ``None``): Optional title override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``player_id``, ``fide_id``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``title``, ``classical_rating``, ``rapid_rating``, ``blitz_rating``, ``peak_rating``, ``age``, ``age_group``, ``gender``, ``membership_tier``, ``favorite_opening``, ``preferred_format``, ``games_played``, ``wins``, ``draws``, ``losses``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Player |
        """
        club = club or self.generate_chess_club()
        name = name or self._person()
        classical = int(rating) if rating is not None else random.randint(700, 2700)
        title = title or ("Grandmaster" if classical >= 2500 else ("Master" if classical >= 2200 else ("Expert" if classical >= 2000 else "Club Player")))
        record = {
            "player_id": f"chp_{secrets.token_hex(4)}",
            "fide_id": f"FIDE-{random.randint(1000000, 9999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@chessplayer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "title": title,
            "classical_rating": classical,
            "rapid_rating": classical - random.randint(-50, 150),
            "blitz_rating": classical - random.randint(-80, 200),
            "peak_rating": classical + random.randint(0, 180),
            "age": random.randint(6, 75),
            "age_group": random.choice(["U8", "U10", "U12", "U14", "U16", "U18", "Open", "Senior"]),
            "gender": random.choice(["Male", "Female"]),
            "membership_tier": random.choice(["Junior", "Recreational", "Competitive", "Master"]),
            "favorite_opening": random.choice(self.OPENINGS),
            "preferred_format": random.choice(self.FORMATS),
            "games_played": random.randint(5, 3000),
            "wins": 0,
            "draws": 0,
            "losses": 0,
            "club": club,
            "status": status or random.choice(["active", "active", "active", "competing", "training", "inactive"]),
            "notes": random.choice(["", "Attacking player", "Endgame specialist", "Junior talent", "Team captain", "Coach assistant"]),
        }
        total = record["games_played"]
        record["wins"] = random.randint(0, total)
        remaining = total - record["wins"]
        record["draws"] = random.randint(0, remaining)
        record["losses"] = remaining - record["draws"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Coach")
    def generate_chess_coach(self, club=None, name=None, title=None, specialty=None, status=None, overrides=None):
        """Generates a chess coach with title, rating, specialty, certifications and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``title`` (default ``None``): Optional title override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``title``, ``rating``, ``specialty``, ``certifications``, ``experience_years``, ``students_coached``, ``languages``, ``hourly_rate``, ``online_coaching``, ``rating_star``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Coach |
        """
        club = club or self.generate_chess_club()
        name = name or self._person()
        rating = random.randint(1800, 2750)
        title = title or ("Grandmaster" if rating >= 2500 else ("International Master" if rating >= 2400 else ("FIDE Master" if rating >= 2300 else "Master")))
        record = {
            "coach_id": f"chg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@chesscoach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "title": title,
            "rating": rating,
            "specialty": specialty or random.choice(["Openings", "Endgames", "Tactics", "Positional Play", "Youth Coaching", "Tournament Prep", "Rapid & Blitz", "Strategy"]),
            "certifications": random.sample(["FIDE Instructor", "FIDE Trainer", "FIDE Senior Trainer", "National Arbiter", "Arbiter", "First Aid"], k=random.randint(1, 3)),
            "experience_years": random.randint(1, 30),
            "students_coached": random.randint(5, 800),
            "languages": random.sample(["Arabic", "English", "Russian", "French", "Spanish", "German"], k=random.randint(1, 4)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 250.0)),
            "online_coaching": random.choice([True, True, False]),
            "rating_star": round(random.uniform(4.2, 5.0), 1),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "FIDE certified", "Junior specialist", "Bilingual", "Online lessons available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Tournament")
    def generate_chess_tournament(self, club=None, name=None, tournament_format=None, start_date=None, rounds=None, max_players=None, status=None, overrides=None):
        """Generates a chess tournament with format, dates, rounds, time control, fees, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``tournament_format`` (default ``None``): Optional tournament format value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``rounds`` (default ``None``): Optional rounds value; the default or a generated value is used when omitted.
        - ``max_players`` (default ``None``): Maximum allowed value for max players.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``tournament_format``, ``start_date``, ``end_date``, ``rounds``, ``time_control``, ``max_players``, ``registered_players``, ``entry_fee``, ``prize_pool``, ``min_rating``, ``max_rating``, ``fide_rated``, ``chief_arbiter``, ``boards_used``, ``venue``, ``online``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Tournament |
        """
        club = club or self.generate_chess_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        tournament_format = tournament_format or random.choice(club.get("formats", self.FORMATS))
        round_count = int(rounds) if rounds is not None else random.choice([5, 7, 9, 11])
        capacity = int(max_players) if max_players is not None else random.choice([32, 50, 64, 100, 150, 200])
        entry = float(club.get("tournament_entry_fee", 150.0))
        time_control = {"Classical": "90+30", "Rapid": "15+10", "Blitz": "5+3", "Bullet": "2+1", "Correspondence": "7 days/move", "Simul": "Simultaneous", "Team League": "60+30", "Arena": "10+0"}.get(tournament_format, "15+10")
        record = {
            "tournament_id": f"cht_{secrets.token_hex(4)}",
            "tournament_code": f"CHT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Open', 'Junior', 'Rapid', 'Blitz', 'Club', 'Masters', 'Women', 'National'])} {tournament_format} Championship",
            "tournament_format": tournament_format,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=random.choice([0, 0, 1, 2]))).isoformat(),
            "rounds": round_count,
            "time_control": time_control,
            "max_players": capacity,
            "registered_players": random.randint(10, capacity),
            "entry_fee": entry,
            "prize_pool": round(entry * capacity * random.uniform(0.2, 0.5), 2),
            "min_rating": random.choice([0, 0, 800, 1000, 1200, 1400]),
            "max_rating": random.choice([None, None, 1600, 1800, 2000]),
            "fide_rated": tournament_format in ("Classical", "Rapid", "Blitz") and random.choice([True, True, False]),
            "chief_arbiter": self._person(),
            "boards_used": random.randint(10, max(10, min(capacity, int(club.get("boards_count", 60) or 60)))),
            "venue": club.get("name"),
            "online": tournament_format in ("Arena", "Bullet") and random.choice([True, False]),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "registration_open", "registration_closed", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "FIDE rated", "Open to all ratings", "Junior categories", "Live boards available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Tournament Participant")
    def generate_chess_tournament_participant(self, club=None, tournament=None, player=None, tournament_date=None, status=None, overrides=None):
        """Generates a tournament participant/registration with seed, rating, entry fee and payment state.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``tournament`` (default ``None``): Optional existing tournament record to link or reuse.
        - ``player`` (default ``None``): Optional existing player record to link or reuse.
        - ``tournament_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``registration_id``, ``registration_code``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``fide_id``, ``title``, ``rating``, ``date``, ``seed``, ``category``, ``entry_fee``, ``paid``, ``payment_method``, ``rating_report_submitted``, ``bye_requests``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Tournament Participant |
        """
        club = club or self.generate_chess_club()
        tournament = tournament or self.generate_chess_tournament(club=club)
        player = player or self.generate_chess_player(club=club)
        day = date.fromisoformat(str(tournament_date)) if tournament_date else self._date_from_days(0)
        entry_fee = float(tournament.get("entry_fee", 150.0))
        record = {
            "registration_id": f"chr_{secrets.token_hex(4)}",
            "registration_code": f"REG-{random.randint(100000, 999999)}",
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "fide_id": player.get("fide_id"),
            "title": player.get("title"),
            "rating": player.get("classical_rating"),
            "date": day.isoformat(),
            "seed": random.randint(1, max(1, int(tournament.get("registered_players", 40) or 40))),
            "category": random.choice(["Open", "U12", "U16", "Women", "Rating U1600", "Team"]),
            "entry_fee": entry_fee,
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "rating_report_submitted": True,
            "bye_requests": random.randint(0, 2),
            "club": club,
            "tournament": tournament,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "withdrawn", "no_show"]),
            "notes": random.choice(["", "Paid entry", "Needs rating verification", "Junior participant", "Seed updated"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Game")
    def generate_chess_game(self, club=None, tournament=None, white_player=None, black_player=None, game_format=None, game_date=None, result=None, status=None, overrides=None):
        """Generates a chess game with players, format, result, opening, moves and duration.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``tournament`` (default ``None``): Optional existing tournament record to link or reuse.
        - ``white_player`` (default ``None``): Optional white player value; the default or a generated value is used when omitted.
        - ``black_player`` (default ``None``): Optional black player value; the default or a generated value is used when omitted.
        - ``game_format`` (default ``None``): Optional game format value; the default or a generated value is used when omitted.
        - ``game_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``result`` (default ``None``): Optional result value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``tournament_id``, ``tournament_name``, ``club_id``, ``round``, ``board``, ``white_player_id``, ``white_player_name``, ``white_rating``, ``black_player_id``, ``black_player_name``, ``black_rating``, ``format``, ``date``, ``result``, ``white_points``, ``black_points``, ``winner``, ``opening``, ``moves``, ``duration_minutes``, ``termination``, ``pgn_available``, ``broadcast``, ``club``, ``tournament``, ``white_player``, ``black_player``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Game |
        """
        club = club or self.generate_chess_club()
        tournament = tournament or self.generate_chess_tournament(club=club)
        white_player = white_player or self.generate_chess_player(club=club)
        black_player = black_player or self.generate_chess_player(club=club)
        game_format = game_format or tournament.get("tournament_format", random.choice(self.FORMATS))
        day = date.fromisoformat(str(game_date)) if game_date else self._date_from_days(0)
        outcome = result or random.choice(["1-0", "0-1", "1/2-1/2", "1-0", "0-1", "1/2-1/2"])
        result_map = {"1-0": (1.0, 0.0), "0-1": (0.0, 1.0), "1/2-1/2": (0.5, 0.5)}
        white_points, black_points = result_map.get(outcome, (0.5, 0.5))
        moves = random.randint(18, 110)
        record = {
            "game_id": f"chg_{secrets.token_hex(4)}",
            "game_code": f"GAME-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("name"),
            "club_id": club.get("club_id"),
            "round": random.randint(1, int(tournament.get("rounds", 7) or 7)),
            "board": random.randint(1, 60),
            "white_player_id": white_player.get("player_id"),
            "white_player_name": white_player.get("name"),
            "white_rating": white_player.get("classical_rating"),
            "black_player_id": black_player.get("player_id"),
            "black_player_name": black_player.get("name"),
            "black_rating": black_player.get("classical_rating"),
            "format": game_format,
            "date": day.isoformat(),
            "result": outcome,
            "white_points": white_points,
            "black_points": black_points,
            "winner": white_player.get("name") if outcome == "1-0" else (black_player.get("name") if outcome == "0-1" else "Draw"),
            "opening": random.choice(self.OPENINGS),
            "moves": moves,
            "duration_minutes": random.randint(5, 240),
            "termination": random.choice(["Checkmate", "Resignation", "Timeout", "Draw agreement", "Stalemate", "Repetition", "Insufficient material", "50-move rule"]),
            "pgn_available": random.choice([True, True, False]),
            "broadcast": random.choice([True, False]),
            "club": club,
            "tournament": tournament,
            "white_player": white_player,
            "black_player": black_player,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "forfeited"]),
            "notes": random.choice(["", "Sharp opening", "Long endgame", "Time scramble", "Upset win", "Live board"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Training Session")
    def generate_chess_training_session(self, club=None, coach=None, player=None, topic=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None):
        """Generates a chess training session with coach, topic, schedule, attendees, fee and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``coach`` (default ``None``): Optional existing coach record to link or reuse.
        - ``player`` (default ``None``): Optional existing player record to link or reuse.
        - ``topic`` (default ``None``): Optional topic value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``lead_player_id``, ``lead_player_name``, ``date``, ``start_time``, ``duration_minutes``, ``topic``, ``format``, ``attendees``, ``level``, ``online``, ``materials_provided``, ``homework_given``, ``hourly_rate``, ``subtotal``, ``vat_amount``, ``total``, ``club``, ``coach``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Training Session |
        """
        club = club or self.generate_chess_club()
        coach = coach or self.generate_chess_coach(club=club)
        player = player or self.generate_chess_player(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        count = int(attendees) if attendees is not None else random.randint(1, 12)
        hourly = float(coach.get("hourly_rate", 250.0))
        subtotal = round(hourly * duration / 60.0 * max(1, count if count > 1 else 1), 2)
        if count == 1:
            subtotal = round(hourly * duration / 60.0, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"chts_{secrets.token_hex(4)}",
            "session_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "lead_player_id": player.get("player_id"),
            "lead_player_name": player.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": duration,
            "topic": topic or random.choice(["Openings", "Tactics Puzzles", "Endgame Technique", "Calculation", "Tournament Prep", "Blunder Review", "Positional Plan", "Time Management"]),
            "format": random.choice(self.FORMATS),
            "attendees": count,
            "level": random.choice(["Beginner", "Intermediate", "Advanced", "Master"]),
            "online": random.choice([True, False]),
            "materials_provided": random.choice([True, True, False]),
            "homework_given": random.choice([True, True, False]),
            "hourly_rate": hourly,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "coach": coach,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring scoresheets", "Puzzle set included", "Online link sent", "Review last tournament"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Club Membership")
    def generate_chess_club_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a chess club membership with tier, fees, benefits, validity and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``free_board_hours_monthly``, ``tournament_discount_percent``, ``coaching_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Club Membership |
        """
        club = club or self.generate_chess_club()
        member_name = member_name or self._person()
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.MEMBERSHIP_TIERS[tier]
        monthly = round(annual / 12.0, 2)
        subtotal = round(monthly * duration, 2)
        discount_pct = 15 if duration >= 12 else (5 if duration >= 6 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "membership_id": f"chmm_{secrets.token_hex(4)}",
            "membership_number": f"CHM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "member_name": member_name,
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "free_board_hours_monthly": {"Social": 4, "Recreational": 10, "Competitive": 20, "Junior": 12, "Master": 40}.get(tier, 8),
            "tournament_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Master": 30}.get(tier, 5),
            "coaching_discount_percent": {"Social": 0, "Recreational": 5, "Competitive": 10, "Junior": 10, "Master": 20}.get(tier, 0),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Board access included", "Tournament discount applied", "Junior member", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Board Booking")
    def generate_chess_board_booking(self, club=None, player_name=None, booking_date=None, hours=None, table_number=None, status=None, overrides=None):
        """Generates a board/table booking with duration, hourly rate, VAT, total and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``player_name`` (default ``None``): Optional player name override; a realistic value is chosen when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``table_number`` (default ``None``): Optional table number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``player_name``, ``date``, ``start_time``, ``hours``, ``table_number``, ``board_type``, ``clock_included``, ``hourly_rate``, ``subtotal``, ``vat_amount``, ``total``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Board Booking |
        """
        club = club or self.generate_chess_club()
        player_name = player_name or self._person()
        day = date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else random.choice([1.0, 1.5, 2.0, 3.0, 4.0])
        rate = float(club.get("board_rental_hourly", 25.0))
        subtotal = round(rate * duration, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "booking_id": f"chb_{secrets.token_hex(4)}",
            "booking_code": f"BRD-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "player_name": player_name,
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00", "21:00"]),
            "hours": duration,
            "table_number": int(table_number) if table_number is not None else random.randint(1, max(1, int(club.get("tables_count", 10) or 10))),
            "board_type": random.choice(["Standard Tournament", "Wooden", "Digital", "Electronic", "Outdoor Giant"]),
            "clock_included": random.choice([True, True, False]),
            "hourly_rate": rate,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["reserved", "reserved", "confirmed", "in_use", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring clock", "Quiet table requested", "Coaching session after", "Window seat"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chess Club Invoice")
    def generate_chess_club_invoice(self, club=None, membership=None, training=None, board_booking=None, tournament_registration=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled chess-club invoice from memberships, training, bookings and tournament entries.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``training`` (default ``None``): Optional training value; the default or a generated value is used when omitted.
        - ``board_booking`` (default ``None``): Optional board booking value; the default or a generated value is used when omitted.
        - ``tournament_registration`` (default ``None``): Optional tournament registration value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chess Club Invoice |
        """
        club = club or self.generate_chess_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if training:
            items.append({"description": f"{training.get('topic', 'Chess training')} ({training.get('duration_minutes', 60)} min)", "quantity": 1, "unit_price": float(training.get("subtotal", 0.0))})
        if board_booking:
            items.append({"description": f"Board booking ({board_booking.get('hours', 1)} h)", "quantity": 1, "unit_price": float(board_booking.get("subtotal", 0.0))})
        if tournament_registration:
            items.append({"description": f"Tournament entry: {tournament_registration.get('tournament_name', '')}", "quantity": 1, "unit_price": float(tournament_registration.get("entry_fee", 0.0))})
        if not items:
            items.append({"description": "Chess club recreational membership", "quantity": 1, "unit_price": self.MEMBERSHIP_TIERS["Recreational"]})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"chi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CHC-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": club.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "club": club,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Tournament fee included", "Training included"]),
        }
        return self._merge_overrides(record, overrides)
