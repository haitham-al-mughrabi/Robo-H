import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SquashClubDataGenerator:
    """
    Robot Framework library for squash-club test data: clubs, players, coaches,
    courts, matches, tournaments, entries, training sessions, memberships and
    invoices.

    Generators are dynamic, derive match winners, court totals and fees from
    parent records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${club}= | Generate Squash Club | city=Riyadh |
    | ${player}= | Generate Squash Player | level=Advanced |
    | ${match}= | Generate Squash Match | games_home=3 | games_away=1 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Professional", "Junior", "Masters"]
    COURT_TYPES = ["Glass Court", "Standard Court", "Hardball Court", "Squash57 Court", "Doubles Court", "Outdoor Court"]
    MEMBERSHIP_TIERS = {"Social": 800.0, "Recreational": 2000.0, "Competitive": 4500.0, "Junior": 2200.0, "Elite": 7200.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Squash Club", "Desert Racquet", "Glass Court Club", "City Squash", "Al Noor Squash", "Champions Court", "Smash Point", "Elite Squash"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SquashClubDataGenerator.FIRST_NAMES)} {random.choice(SquashClubDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Squash Club Levels")
    def get_squash_club_levels(self):
        """Returns supported squash skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Squash Club Levels |
        """
        return list(self.LEVELS)

    @keyword("Get Squash Club Court Types")
    def get_squash_club_court_types(self):
        """Returns supported squash court types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Squash Club Court Types |
        """
        return list(self.COURT_TYPES)

    @keyword("Generate Squash Club")
    def generate_squash_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a squash club with courts, players, coaches, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courts_count``, ``court_types``, ``glass_courts``, ``players_count``, ``coaches_count``, ``members_count``, ``levels``, ``membership_tiers``, ``gym``, ``changing_rooms``, ``sauna``, ``cafe``, ``pro_shop``, ``spectator_seating``, ``parking_spaces``, ``coaching_price_per_hour``, ``court_hourly_rate``, ``membership_annual``, ``junior_academy``, ``league_night``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"sqc_{secrets.token_hex(4)}",
            "club_code": f"SQC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@squashclub.example.sa",
            "website": f"https://www.squash_{secrets.token_hex(2)}.example.sa",
            "courts_count": random.randint(1, 16),
            "court_types": random.sample(self.COURT_TYPES, k=random.randint(1, 3)),
            "glass_courts": random.randint(0, 4),
            "players_count": random.randint(30, 400),
            "coaches_count": random.randint(1, 14),
            "members_count": random.randint(50, 1000),
            "levels": random.sample(self.LEVELS, k=random.randint(3, 6)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "gym": random.choice([True, False]),
            "changing_rooms": True,
            "sauna": random.choice([True, False]),
            "cafe": random.choice([True, False]),
            "pro_shop": random.choice([True, False]),
            "spectator_seating": random.randint(20, 500),
            "parking_spaces": random.randint(20, 300),
            "coaching_price_per_hour": round(random.uniform(120, 500), 2),
            "court_hourly_rate": round(random.uniform(60, 260), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "junior_academy": random.choice([True, True, False]),
            "league_night": random.choice([True, True, False]),
            "tournaments_per_year": random.randint(2, 18),
            "opening_hours": random.choice(["06:00-23:00", "07:00-00:00", "05:30-22:30", "24 hours"]),
            "staff_count": random.randint(6, 70),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "match_day", "training", "maintenance", "closed"]),
            "notes": random.choice(["", "Glass show court", "Junior academy", "Pro shop on site", "Club league nights"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Player")
    def generate_squash_player(self, club=None, name=None, level=None, status=None, overrides=None):
        """Generates a squash player with level, ranking, handedness, membership and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``handedness``, ``age_group``, ``age``, ``gender``, ``club_ranking``, ``national_ranking``, ``membership_tier``, ``preferred_court``, ``racket_brand``, ``sessions_per_week``, ``matches_played``, ``wins``, ``losses``, ``joined_date``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Player |
        """
        club = club or self.generate_squash_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        record = {
            "player_id": f"sqp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "handedness": random.choice(["Right", "Left"]),
            "age_group": random.choice(["U13", "U15", "U17", "U19", "Senior", "Masters", "Open"]),
            "age": random.randint(8, 70),
            "gender": random.choice(["Male", "Female"]),
            "club_ranking": random.randint(1, max(2, int(club.get("players_count", 100) or 100))),
            "national_ranking": random.randint(1, 500),
            "membership_tier": random.choice(["Junior", "Recreational", "Competitive", "Elite"]),
            "preferred_court": random.choice(club.get("court_types", self.COURT_TYPES)),
            "racket_brand": random.choice(["Dunlop", "Head", "Tecnifibre", "Prince", "Wilson", "Harrow", "Eye"]),
            "sessions_per_week": random.randint(1, 7),
            "matches_played": random.randint(0, 400),
            "wins": 0,
            "losses": 0,
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 2200))).isoformat(),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "competing", "training", "injured", "inactive"]),
            "notes": random.choice(["", "Competitive team", "Junior prospect", "League player", "Loves glass court"]),
        }
        total = record["matches_played"]
        record["wins"] = random.randint(0, total)
        record["losses"] = total - record["wins"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Coach")
    def generate_squash_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a squash coach with specialty, certifications, experience and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Coach |
        """
        club = club or self.generate_squash_club()
        name = name or self._person()
        record = {
            "coach_id": f"sqg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Technique", "Footwork", "Fitness", "Junior Development", "Match Tactics", "Mental Game", "Doubles", "Strength & Conditioning"]),
            "certifications": random.sample(["Level 1 Squash Coach", "Level 2 Squash Coach", "Level 3 Squash Coach", "First Aid", "Strength & Conditioning", "Junior Coach", "Referee"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 30),
            "players_coached": random.randint(5, 300),
            "languages": random.sample(["Arabic", "English", "French", "Egyptian Arabic", "Spanish"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 250.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Egyptian coaching style", "Junior specialist", "Bilingual", "Fitness focus"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Court")
    def generate_squash_court(self, club=None, name=None, court_type=None, status=None, overrides=None):
        """Generates a squash court with type, glass wall, dimensions, seating, condition and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``court_type`` (default ``None``): Optional court type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``court_id``, ``court_code``, ``club_id``, ``club_name``, ``name``, ``court_type``, ``glass_back_wall``, ``glass_side_wall``, ``four_glass_walls``, ``length_m``, ``width_m``, ``front_wall_height_m``, ``back_wall_height_m``, ``tin_height_m``, ``floor_material``, ``wall_material``, ``air_conditioned``, ``ventilation``, ``lighting``, ``spectator_seats``, ``live_stream_camera``, ``last_maintenance_date``, ``condition``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Court |
        """
        club = club or self.generate_squash_club()
        court_type = court_type or random.choice(club.get("court_types", self.COURT_TYPES))
        name = name or f"Court {random.randint(1, 16)}"
        record = {
            "court_id": f"sqct_{secrets.token_hex(4)}",
            "court_code": f"CRT-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "court_type": court_type,
            "glass_back_wall": court_type == "Glass Court" or random.choice([True, False]),
            "glass_side_wall": random.choice([True, False]),
            "four_glass_walls": court_type == "Glass Court",
            "length_m": 9.75,
            "width_m": 6.4,
            "front_wall_height_m": 4.57,
            "back_wall_height_m": 2.13,
            "tin_height_m": 0.48,
            "floor_material": random.choice(["Maple Wood", "Synthetic", "Sprung Wood", "Vinyl"]),
            "wall_material": random.choice(["Plaster", "Glass", "Composite", "Concrete"]),
            "air_conditioned": random.choice([True, True, False]),
            "ventilation": random.choice(["Good", "Good", "Fair"]),
            "lighting": random.choice(["LED", "Halogen", "LED dimmable"]),
            "spectator_seats": random.randint(0, 300),
            "live_stream_camera": random.choice([True, False]),
            "last_maintenance_date": self._date_from_days(-random.randint(5, 120)).isoformat(),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "hourly_rate": float(club.get("court_hourly_rate", 120.0)),
            "bookings_this_month": random.randint(0, 160),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Show court", "Great lighting", "Recently resurfaced", "Live streaming ready"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Match")
    def generate_squash_match(self, club=None, court=None, home_player=None, away_player=None, match_date=None, match_format=None, games_home=None, games_away=None, status=None, overrides=None):
        """Generates a squash match with players, court, format, games, winner, duration and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``home_player`` (default ``None``): Optional home player value; the default or a generated value is used when omitted.
        - ``away_player`` (default ``None``): Optional away player value; the default or a generated value is used when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``match_format`` (default ``None``): Optional match format value; the default or a generated value is used when omitted.
        - ``games_home`` (default ``None``): Optional games home value; the default or a generated value is used when omitted.
        - ``games_away`` (default ``None``): Optional games away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``court_id``, ``court_name``, ``home_player_id``, ``home_player_name``, ``away_player_id``, ``away_player_name``, ``match_format``, ``date``, ``start_time``, ``games_home``, ``games_away``, ``total_games``, ``winner``, ``result``, ``duration_minutes``, ``referee_name``, ``attendance``, ``streamed``, ``club``, ``court``, ``home_player``, ``away_player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Match |
        """
        club = club or self.generate_squash_club()
        court = court or self.generate_squash_court(club=club)
        home_player = home_player or self.generate_squash_player(club=club)
        away_player = away_player or self.generate_squash_player(club=club)
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(None)
        home = int(games_home) if games_home is not None else random.randint(0, 3)
        away = int(games_away) if games_away is not None else random.randint(0, 3)
        if home == away:
            home = 3 if random.choice([True, False]) else home
            away = 3 if home != 3 else 2
        record = {
            "match_id": f"sqm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "home_player_id": home_player.get("player_id"),
            "home_player_name": home_player.get("name"),
            "away_player_id": away_player.get("player_id"),
            "away_player_name": away_player.get("name"),
            "match_format": match_format or random.choice(["Best of 3", "Best of 5", "League", "Friendly", "Tournament Final", "Club Ladder"]),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00", "21:00"]),
            "games_home": home,
            "games_away": away,
            "total_games": home + away,
            "winner": home_player.get("name") if home > away else away_player.get("name"),
            "result": "Home Win" if home > away else "Away Win",
            "duration_minutes": random.randint(25, 95),
            "referee_name": self._person(),
            "attendance": random.randint(5, max(10, int(court.get("spectator_seats", 100) or 100))),
            "streamed": random.choice([True, False]),
            "club": club,
            "court": court,
            "home_player": home_player,
            "away_player": away_player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "walkover", "cancelled"]),
            "notes": random.choice(["", "Close five-game match", "League fixture", "Friendly match", "Rematch requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Tournament")
    def generate_squash_tournament(self, club=None, name=None, category=None, start_date=None, days=None, players=None, status=None, overrides=None):
        """Generates a squash tournament with category, dates, player count, entry fee, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``category``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``draw_size``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``courts_used``, ``referees_count``, ``ranking_points``, ``international``, ``livestream``, ``sponsors``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Tournament |
        """
        club = club or self.generate_squash_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3, 5])
        count = int(players) if players is not None else random.choice([16, 32, 64, 128])
        entry = round(random.uniform(50, 500), 2)
        record = {
            "tournament_id": f"sqt_{secrets.token_hex(4)}",
            "tournament_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Open', 'Junior', 'Masters', 'Club', 'National', 'Ramadan'])} Squash Championship",
            "category": category or random.choice(["Open", "Junior", "Masters", "Women", "Men", "Team", "Handicap"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "players_count": count,
            "draw_size": count,
            "entry_fee": entry,
            "total_entry_fees": round(entry * count, 2),
            "prize_pool": round(entry * count * random.uniform(0.25, 0.6), 2),
            "courts_used": random.randint(1, max(1, int(club.get("courts_count", 2) or 2))),
            "referees_count": random.randint(2, 12),
            "ranking_points": random.choice([100, 250, 500, 1000]),
            "international": random.choice([True, False]),
            "livestream": random.choice([True, False]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water"], k=random.randint(1, 3)),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "draw_published", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Ranking event", "International entries", "Junior categories", "Glass show court"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Tournament Entry")
    def generate_squash_tournament_entry(self, club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None):
        """Generates a tournament entry with seed, entry fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional existing player record to link or reuse.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``date``, ``seed``, ``category``, ``entry_fee``, ``paid``, ``payment_method``, ``ranking_points_eligible``, ``waiver_signed``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Tournament Entry |
        """
        club = club or self.generate_squash_club()
        tournament = tournament or self.generate_squash_tournament(club=club)
        player = player or self.generate_squash_player(club=club)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        fee = float(tournament.get("entry_fee", 150.0))
        record = {
            "entry_id": f"sqe_{secrets.token_hex(4)}",
            "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "seed": random.randint(1, max(2, int(tournament.get("players_count", 32) or 32))),
            "category": tournament.get("category"),
            "entry_fee": fee,
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "ranking_points_eligible": tournament.get("category") != "Handicap",
            "waiver_signed": random.choice([True, True, False]),
            "club": club,
            "tournament": tournament,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "withdrawn", "no_show"]),
            "notes": random.choice(["", "Paid entry", "Seeded player", "Junior category", "Needs scheduling"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Training Session")
    def generate_squash_training_session(self, club=None, coach=None, court=None, session_date=None, duration_minutes=None, focus=None, attendees=None, status=None, overrides=None):
        """Generates a squash training session with coach, court, schedule, focus, attendees and fee.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``coach`` (default ``None``): Optional existing coach record to link or reuse.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``focus`` (default ``None``): Optional lesson focus override.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``court_id``, ``court_name``, ``date``, ``start_time``, ``duration_minutes``, ``focus``, ``attendees``, ``level``, ``drills_count``, ``intensity``, ``video_analysis``, ``fitness_component``, ``subtotal``, ``vat_amount``, ``total``, ``club``, ``coach``, ``court``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Training Session |
        """
        club = club or self.generate_squash_club()
        coach = coach or self.generate_squash_coach(club=club)
        court = court or self.generate_squash_court(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 75, 90, 120])
        count = int(attendees) if attendees is not None else random.randint(1, 8)
        hourly = float(coach.get("hourly_rate", 250.0))
        subtotal = round(hourly * duration / 60.0 * (1 if count == 1 else max(1, (count + 1) // 2)), 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"sqts_{secrets.token_hex(4)}",
            "session_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["06:30", "07:00", "16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": duration,
            "focus": focus or random.choice(["Footwork", "Drives", "Boasts", "Drop Shots", "Service", "Match Play", "Fitness", "Volleys", "Tactics"]),
            "attendees": count,
            "level": random.choice(club.get("levels", self.LEVELS)),
            "drills_count": random.randint(3, 10),
            "intensity": random.choice(["Low", "Moderate", "High", "Very High"]),
            "video_analysis": random.choice([True, False]),
            "fitness_component": random.choice([True, False]),
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "coach": coach,
            "court": court,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring water", "Focus on footwork", "Court booked", "Video review after"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Membership")
    def generate_squash_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a squash club membership with tier, fees, benefits, validity and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``court_hours_monthly``, ``coaching_included``, ``tournament_discount_percent``, ``guest_passes``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Membership |
        """
        club = club or self.generate_squash_club()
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
            "membership_id": f"sqmm_{secrets.token_hex(4)}",
            "membership_number": f"SQM-{random.randint(100000, 999999)}",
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
            "court_hours_monthly": {"Social": 0, "Recreational": 6, "Competitive": 16, "Junior": 10, "Elite": 30}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Elite", "Junior"),
            "tournament_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 5),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Court access included", "Coaching included", "Tournament discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Squash Club Invoice")
    def generate_squash_club_invoice(self, club=None, membership=None, tournament_entry=None, coaching_fee=None, court_booking_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled squash-club invoice from memberships, tournament entries, coaching and court fees.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``coaching_fee`` (default ``None``): Optional coaching fee value; the default or a generated value is used when omitted.
        - ``court_booking_fee`` (default ``None``): Optional court booking fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Squash Club Invoice |
        """
        club = club or self.generate_squash_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if tournament_entry:
            items.append({"description": f"Tournament entry: {tournament_entry.get('tournament_name', '')}", "quantity": 1, "unit_price": float(tournament_entry.get("entry_fee", 0.0))})
        if coaching_fee is not None:
            items.append({"description": "Squash coaching", "quantity": 1, "unit_price": float(coaching_fee)})
        if court_booking_fee is not None:
            items.append({"description": "Court booking", "quantity": 1, "unit_price": float(court_booking_fee)})
        if not items:
            items.append({"description": "Squash club recreational membership", "quantity": 1, "unit_price": self.MEMBERSHIP_TIERS["Recreational"]})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sqi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SQC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Court fee included", "Tournament entry included"]),
        }
        return self._merge_overrides(record, overrides)
