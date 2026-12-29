import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TableTennisClubDataGenerator:
    """
    Robot Framework library for table-tennis club test data: clubs, players,
    coaches, tables, matches, tournaments, entries, training sessions,
    memberships and invoices.

    Generators are dynamic, derive match winners, training totals and fees from
    club and player records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Table Tennis Club | city=Riyadh |
    | ${player}= | Generate Table Tennis Player | level=Advanced |
    | ${match}= | Generate Table Tennis Match | games_home=3 | games_away=1 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Pro", "Junior", "Masters"]
    RUBBER_TYPES = ["Inverted", "Short Pips", "Long Pips", "Anti-Spin", "Hybrid"]
    TABLE_TYPES = ["Indoor Competition", "Indoor Training", "Outdoor", "Robot Practice", "Show Court", "Kids Table"]
    MEMBERSHIP_TIERS = {"Social": 600.0, "Recreational": 1600.0, "Competitive": 3800.0, "Junior": 1900.0, "Elite": 6500.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Table Tennis Club", "Spin Masters", "Top Spin Club", "Ping Pong Hub", "Smash Academy", "City Table Tennis", "Loop Club", "Fast Paddle"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TableTennisClubDataGenerator.FIRST_NAMES)} {random.choice(TableTennisClubDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Table Tennis Club Levels")
    def get_table_tennis_club_levels(self):
        """Returns supported table tennis skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Table Tennis Club Levels |
        """
        return list(self.LEVELS)

    @keyword("Get Table Tennis Club Rubber Types")
    def get_table_tennis_club_rubber_types(self):
        """Returns supported table tennis rubber types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Table Tennis Club Rubber Types |
        """
        return list(self.RUBBER_TYPES)

    @keyword("Generate Table Tennis Club")
    def generate_table_tennis_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a table-tennis club with tables, players, coaches, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tables_count``, ``table_types``, ``players_count``, ``coaches_count``, ``members_count``, ``levels``, ``membership_tiers``, ``robot_tables``, ``barriers_count``, ``spectator_seating``, ``changing_rooms``, ``cafe``, ``pro_shop``, ``video_analysis``, ``fitness_area``, ``parking_spaces``, ``coaching_price_per_hour``, ``table_hourly_rate``, ``membership_annual``, ``junior_academy``, ``league_night``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"ttc_{secrets.token_hex(4)}",
            "club_code": f"TTC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'University Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@tabletennisclub.example.sa",
            "website": f"https://www.tabletennis_{secrets.token_hex(2)}.example.sa",
            "tables_count": random.randint(2, 40),
            "table_types": random.sample(self.TABLE_TYPES, k=random.randint(2, 4)),
            "players_count": random.randint(30, 300),
            "coaches_count": random.randint(1, 12),
            "members_count": random.randint(50, 800),
            "levels": random.sample(self.LEVELS, k=random.randint(3, 6)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "robot_tables": random.randint(0, 6),
            "barriers_count": random.randint(2, 20),
            "spectator_seating": random.randint(20, 400),
            "changing_rooms": True,
            "cafe": random.choice([True, False]),
            "pro_shop": random.choice([True, True, False]),
            "video_analysis": random.choice([True, False]),
            "fitness_area": random.choice([True, False]),
            "parking_spaces": random.randint(20, 250),
            "coaching_price_per_hour": round(random.uniform(100, 450), 2),
            "table_hourly_rate": round(random.uniform(40, 180), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "junior_academy": random.choice([True, True, False]),
            "league_night": random.choice([True, True, False]),
            "tournaments_per_year": random.randint(2, 16),
            "opening_hours": random.choice(["06:00-23:00", "07:00-00:00", "08:00-22:00", "24 hours"]),
            "staff_count": random.randint(4, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1100),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "match_day", "training", "maintenance", "closed"]),
            "notes": random.choice(["", "Robot training tables", "Junior academy", "Pro shop on site", "Club league nights"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Player")
    def generate_table_tennis_player(self, club=None, name=None, level=None, rating=None, status=None, overrides=None):
        """Generates a table tennis player with grip, handedness, equipment, rating, wins and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``rating``, ``handedness``, ``grip``, ``playing_style``, ``blade_brand``, ``forehand_rubber``, ``backhand_rubber``, ``age``, ``age_group``, ``gender``, ``membership_tier``, ``sessions_per_week``, ``matches_played``, ``wins``, ``losses``, ``club_ranking``, ``joined_date``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Player |
        """
        club = club or self.generate_table_tennis_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        player_rating = int(rating) if rating is not None else random.randint(600, 2600)
        record = {
            "player_id": f"ttp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "rating": player_rating,
            "handedness": random.choice(["Right", "Left"]),
            "grip": random.choice(["Shakehand", "Penhold", "Seemiller"]),
            "playing_style": random.choice(["Attacker", "Defender", "All-round", "Blocker", "Chopper", "Counter-driver"]),
            "blade_brand": random.choice(["Butterfly", "Stiga", "DHS", "Tibhar", "Nittaku", "Donic", "Joola", "Yasaka"]),
            "forehand_rubber": random.choice(self.RUBBER_TYPES),
            "backhand_rubber": random.choice(self.RUBBER_TYPES),
            "age": random.randint(7, 70),
            "age_group": random.choice(["U11", "U13", "U15", "U17", "U19", "Senior", "Masters", "Open"]),
            "gender": random.choice(["Male", "Female"]),
            "membership_tier": random.choice(["Junior", "Recreational", "Competitive", "Elite"]),
            "sessions_per_week": random.randint(1, 7),
            "matches_played": random.randint(0, 350),
            "wins": 0,
            "losses": 0,
            "club_ranking": random.randint(1, max(2, int(club.get("players_count", 100) or 100))),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 2000))).isoformat(),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "competing", "training", "injured", "inactive"]),
            "notes": random.choice(["", "Attacking player", "Penhold specialist", "Junior talent", "Team player"]),
        }
        total = record["matches_played"]
        record["wins"] = random.randint(0, total)
        record["losses"] = total - record["wins"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Coach")
    def generate_table_tennis_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a table tennis coach with specialty, certifications, experience and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Coach |
        """
        club = club or self.generate_table_tennis_club()
        name = name or self._person()
        record = {
            "coach_id": f"ttg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Forehand Loop", "Backhand Technique", "Service", "Footwork", "Junior Development", "Match Tactics", "Fitness", "Penhold Style"]),
            "certifications": random.sample(["ITTF Level 1 Coach", "ITTF Level 2 Coach", "ITTF Level 3 Coach", "First Aid", "Junior Coach", "Fitness Coach"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 28),
            "players_coached": random.randint(5, 250),
            "languages": random.sample(["Arabic", "English", "Chinese", "French", "Swedish"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 250.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Chinese coaching style", "Junior specialist", "Bilingual", "Service expert"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Table")
    def generate_table_tennis_table(self, club=None, name=None, table_type=None, status=None, overrides=None):
        """Generates a table-tennis table with type, brand, dimensions, surface, condition and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``table_type`` (default ``None``): Optional table type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``table_id``, ``table_code``, ``club_id``, ``club_name``, ``name``, ``table_type``, ``brand``, ``model``, ``indoor``, ``length_m``, ``width_m``, ``height_m``, ``net_height_m``, ``surface_color``, ``surface_material``, ``wheeled``, ``folding``, ``robot_attached``, ``lights``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Table |
        """
        club = club or self.generate_table_tennis_club()
        table_type = table_type or random.choice(club.get("table_types", self.TABLE_TYPES))
        name = name or f"Table {random.randint(1, 40)}"
        last_maint = self._date_from_days(-random.randint(1, 120))
        record = {
            "table_id": f"ttt_{secrets.token_hex(4)}",
            "table_code": f"TBL-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "table_type": table_type,
            "brand": random.choice(["Butterfly", "Stiga", "DHS", "Cornilleau", "Joola", "Kettler", "Killerspin", "Tibhar"]),
            "model": f"TT-{random.randint(100, 999)}",
            "indoor": table_type != "Outdoor",
            "length_m": 2.74,
            "width_m": 1.525,
            "height_m": 0.76,
            "net_height_m": 0.1525,
            "surface_color": random.choice(["Blue", "Green", "Black", "Red", "Gray"]),
            "surface_material": random.choice(["Melamine", "Aluminum", "Concrete", "Composite"]),
            "wheeled": table_type in ("Indoor Competition", "Indoor Training", "Show Court"),
            "folding": table_type in ("Indoor Competition", "Indoor Training"),
            "robot_attached": table_type == "Robot Practice",
            "lights": random.choice([True, True, False]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "last_maintenance_date": last_maint.isoformat(),
            "next_maintenance_date": (last_maint + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "hourly_rate": float(club.get("table_hourly_rate", 80.0)),
            "bookings_this_month": random.randint(0, 140),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Show table", "New surface", "Great lighting", "Robot practice ready"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Match")
    def generate_table_tennis_match(self, club=None, table=None, home_player=None, away_player=None, match_date=None, match_format=None, games_home=None, games_away=None, status=None, overrides=None):
        """Generates a match with players, table, format, games, winner, duration and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``home_player`` (default ``None``): Optional home player value; the default or a generated value is used when omitted.
        - ``away_player`` (default ``None``): Optional away player value; the default or a generated value is used when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``match_format`` (default ``None``): Optional match format value; the default or a generated value is used when omitted.
        - ``games_home`` (default ``None``): Optional games home value; the default or a generated value is used when omitted.
        - ``games_away`` (default ``None``): Optional games away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``table_id``, ``table_name``, ``home_player_id``, ``home_player_name``, ``away_player_id``, ``away_player_name``, ``match_format``, ``date``, ``start_time``, ``games_home``, ``games_away``, ``total_games``, ``winner``, ``result``, ``duration_minutes``, ``referee_name``, ``attendance``, ``streamed``, ``club``, ``table``, ``home_player``, ``away_player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Match |
        """
        club = club or self.generate_table_tennis_club()
        table = table or self.generate_table_tennis_table(club=club)
        home_player = home_player or self.generate_table_tennis_player(club=club)
        away_player = away_player or self.generate_table_tennis_player(club=club)
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(None)
        home = int(games_home) if games_home is not None else random.randint(0, 3)
        away = int(games_away) if games_away is not None else random.randint(0, 3)
        if home == away:
            home = 3 if random.choice([True, False]) else home
            away = 3 if home != 3 else 2
        record = {
            "match_id": f"ttm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "table_id": table.get("table_id"),
            "table_name": table.get("name"),
            "home_player_id": home_player.get("player_id"),
            "home_player_name": home_player.get("name"),
            "away_player_id": away_player.get("player_id"),
            "away_player_name": away_player.get("name"),
            "match_format": match_format or random.choice(["Best of 3", "Best of 5", "Best of 7", "League", "Friendly", "Club Ladder"]),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00", "21:00"]),
            "games_home": home,
            "games_away": away,
            "total_games": home + away,
            "winner": home_player.get("name") if home > away else away_player.get("name"),
            "result": "Home Win" if home > away else "Away Win",
            "duration_minutes": random.randint(20, 75),
            "referee_name": self._person(),
            "attendance": random.randint(5, max(10, int(club.get("spectator_seating", 100) or 100))),
            "streamed": random.choice([True, False]),
            "club": club,
            "table": table,
            "home_player": home_player,
            "away_player": away_player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "walkover", "cancelled"]),
            "notes": random.choice(["", "Close five-game match", "League fixture", "Friendly match", "Rematch requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Tournament")
    def generate_table_tennis_tournament(self, club=None, name=None, category=None, start_date=None, days=None, players=None, status=None, overrides=None):
        """Generates a tournament with category, dates, player count, entry fee, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``category``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``tables_used``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``referees_count``, ``ranking_points``, ``international``, ``sponsors``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Tournament |
        """
        club = club or self.generate_table_tennis_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        count = int(players) if players is not None else random.choice([16, 32, 64, 128])
        entry = round(random.uniform(40, 400), 2)
        record = {
            "tournament_id": f"tttny_{secrets.token_hex(4)}",
            "tournament_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Open', 'Junior', 'Masters', 'Club', 'National', 'Ramadan'])} Table Tennis Championship",
            "category": category or random.choice(["Open", "Junior", "Masters", "Women", "Men", "Team", "Handicap"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "players_count": count,
            "tables_used": random.randint(1, max(1, int(club.get("tables_count", 2) or 2))),
            "entry_fee": entry,
            "total_entry_fees": round(entry * count, 2),
            "prize_pool": round(entry * count * random.uniform(0.25, 0.55), 2),
            "referees_count": random.randint(2, 12),
            "ranking_points": random.choice([100, 250, 500, 1000]),
            "international": random.choice([True, False]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water"], k=random.randint(1, 3)),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "draw_published", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Ranking event", "International entries", "Junior categories", "Live streaming"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Tournament Entry")
    def generate_table_tennis_tournament_entry(self, club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None):
        """Generates a tournament entry with seed, entry fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``date``, ``seed``, ``category``, ``entry_fee``, ``paid``, ``payment_method``, ``ranking_points_eligible``, ``waiver_signed``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Tournament Entry |
        """
        club = club or self.generate_table_tennis_club()
        tournament = tournament or self.generate_table_tennis_tournament(club=club)
        player = player or self.generate_table_tennis_player(club=club)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        fee = float(tournament.get("entry_fee", 100.0))
        record = {
            "entry_id": f"tte_{secrets.token_hex(4)}",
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

    @keyword("Generate Table Tennis Training Session")
    def generate_table_tennis_training_session(self, club=None, coach=None, table=None, session_date=None, duration_minutes=None, focus=None, attendees=None, status=None, overrides=None):
        """Generates a training session with coach, table, schedule, focus, attendees and total fee.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``focus`` (default ``None``): Optional lesson focus override.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``table_id``, ``table_name``, ``date``, ``start_time``, ``duration_minutes``, ``focus``, ``attendees``, ``level``, ``drills_count``, ``intensity``, ``multi_ball``, ``robot_session``, ``video_analysis``, ``subtotal``, ``vat_amount``, ``total``, ``club``, ``coach``, ``table``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Training Session |
        """
        club = club or self.generate_table_tennis_club()
        coach = coach or self.generate_table_tennis_coach(club=club)
        table = table or self.generate_table_tennis_table(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 75, 90, 120])
        count = int(attendees) if attendees is not None else random.randint(1, 8)
        hourly = float(coach.get("hourly_rate", 250.0))
        subtotal = round(hourly * duration / 60.0 * (1 if count == 1 else max(1, (count + 1) // 2)), 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"ttts_{secrets.token_hex(4)}",
            "session_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "table_id": table.get("table_id"),
            "table_name": table.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": duration,
            "focus": focus or random.choice(["Forehand Loop", "Backhand Drive", "Service", "Footwork", "Blocking", "Match Play", "Fitness", "Multi-ball"]),
            "attendees": count,
            "level": random.choice(club.get("levels", self.LEVELS)),
            "drills_count": random.randint(3, 10),
            "intensity": random.choice(["Low", "Moderate", "High", "Very High"]),
            "multi_ball": random.choice([True, True, False]),
            "robot_session": table.get("table_type") == "Robot Practice",
            "video_analysis": random.choice([True, False]),
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "coach": coach,
            "table": table,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring paddle", "Focus on footwork", "Table reserved", "Video review after"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Membership")
    def generate_table_tennis_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a table tennis club membership with tier, fees, benefits, validity and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``table_hours_monthly``, ``coaching_included``, ``tournament_discount_percent``, ``guest_passes``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Membership |
        """
        club = club or self.generate_table_tennis_club()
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
            "membership_id": f"ttmm_{secrets.token_hex(4)}",
            "membership_number": f"TTM-{random.randint(100000, 999999)}",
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
            "table_hours_monthly": {"Social": 0, "Recreational": 6, "Competitive": 16, "Junior": 10, "Elite": 30}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Elite", "Junior"),
            "tournament_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 5),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Table access included", "Coaching included", "Tournament discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Table Tennis Club Invoice")
    def generate_table_tennis_club_invoice(self, club=None, membership=None, tournament_entry=None, coaching_fee=None, table_booking_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled table-tennis invoice from memberships, entries, coaching and table fees.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``coaching_fee`` (default ``None``): Optional coaching fee value; the default or a generated value is used when omitted.
        - ``table_booking_fee`` (default ``None``): Optional table booking fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Table Tennis Club Invoice |
        """
        club = club or self.generate_table_tennis_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if tournament_entry:
            items.append({"description": f"Tournament entry: {tournament_entry.get('tournament_name', '')}", "quantity": 1, "unit_price": float(tournament_entry.get("entry_fee", 0.0))})
        if coaching_fee is not None:
            items.append({"description": "Table tennis coaching", "quantity": 1, "unit_price": float(coaching_fee)})
        if table_booking_fee is not None:
            items.append({"description": "Table booking", "quantity": 1, "unit_price": float(table_booking_fee)})
        if not items:
            items.append({"description": "Table tennis club recreational membership", "quantity": 1, "unit_price": self.MEMBERSHIP_TIERS["Recreational"]})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"tti_{secrets.token_hex(4)}",
            "invoice_number": f"INV-TTC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Table fee included", "Tournament entry included"]),
        }
        return self._merge_overrides(record, overrides)
