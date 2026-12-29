import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DartsClubDataGenerator:
    """
    Robot Framework library for darts-club test data: clubs, players, coaches,
    boards, board bookings, matches, tournaments, entries, practice sessions,
    memberships and invoices.

    Generators are dynamic, derive match winners, tournament prize pools,
    booking and practice totals and invoice totals from linked records and
    accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Darts Club | city=Riyadh |
    | ${player}= | Generate Darts Player | level=Intermediate |
    | ${match}= | Generate Darts Match | legs_home=4 | legs_away=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAME_TYPES = ["501", "301", "701", "Cricket", "Around the Clock", "Killer", "Shanghai", "Bob's 27", "Halve It", "Doubles"]
    BOARD_TYPES = ["Bristle", "Electronic Soft-Tip", "Steel-Tip", "Practice Board", "Tournament Stage", "Wall-Mounted", "Cabinet Board"]
    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Elite", "Junior", "Masters"]
    MEMBERSHIP_TIERS = {"Social": 300.0, "Recreational": 900.0, "Competitive": 2200.0, "Junior": 700.0, "Elite": 4200.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Darts Club", "Bullseye Darts", "Triple Twenty", "Checkout Club", "Al Noor Darts", "Oche Masters", "Flight Club", "Desert Darts"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DartsClubDataGenerator.FIRST_NAMES)} {random.choice(DartsClubDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Darts Club Game Types")
    def get_darts_club_game_types(self):
        """Returns supported darts game types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Darts Club Game Types |
        """
        return list(self.GAME_TYPES)

    @keyword("Get Darts Club Membership Tiers")
    def get_darts_club_membership_tiers(self):
        """Returns supported darts club membership tiers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Darts Club Membership Tiers |
        """
        return list(self.MEMBERSHIP_TIERS.keys())

    @keyword("Generate Darts Club")
    def generate_darts_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a darts club with boards, members, coaches, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``boards_count``, ``board_types``, ``electronic_boards``, ``stage_boards``, ``players_count``, ``coaches_count``, ``members_count``, ``game_types``, ``levels``, ``membership_tiers``, ``bar``, ``cafe``, ``pro_shop``, ``league_nights``, ``practice_area``, ``spectator_seating``, ``parking_spaces``, ``coaching_price_per_hour``, ``board_hourly_rate``, ``membership_annual``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"drc_{secrets.token_hex(4)}",
            "club_code": f"DRC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@dartsclub.example.sa",
            "website": f"https://www.darts_{secrets.token_hex(2)}.example.sa",
            "boards_count": random.randint(2, 36),
            "board_types": random.sample(self.BOARD_TYPES, k=random.randint(2, 4)),
            "electronic_boards": random.randint(0, 12),
            "stage_boards": random.randint(0, 4),
            "players_count": random.randint(30, 500),
            "coaches_count": random.randint(1, 10),
            "members_count": random.randint(50, 900),
            "game_types": random.sample(self.GAME_TYPES, k=random.randint(4, 8)),
            "levels": random.sample(self.LEVELS, k=random.randint(4, 7)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "bar": random.choice([True, True, False]),
            "cafe": random.choice([True, True, False]),
            "pro_shop": random.choice([True, False]),
            "league_nights": random.choice([True, True, False]),
            "practice_area": random.choice([True, True, False]),
            "spectator_seating": random.randint(10, 180),
            "parking_spaces": random.randint(10, 150),
            "coaching_price_per_hour": round(random.uniform(80, 350), 2),
            "board_hourly_rate": round(random.uniform(25, 120), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "tournaments_per_year": random.randint(3, 18),
            "opening_hours": random.choice(["12:00-01:00", "14:00-02:00", "16:00-00:00", "24 hours"]),
            "staff_count": random.randint(3, 40),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "league_night", "match_day", "maintenance", "closed"]),
            "notes": random.choice(["", "League nights weekly", "Electronic boards", "Pro shop on site", "Stage finals"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Player")
    def generate_darts_player(self, club=None, name=None, level=None, status=None, overrides=None):
        """Generates a darts player with level, throw style, averages, match stats and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``throw_hand``, ``throw_style``, ``dart_weight_g``, ``dart_brand``, ``preferred_game``, ``three_dart_average``, ``highest_checkout``, ``best_leg_darts``, ``matches_played``, ``wins``, ``losses``, ``win_percent``, ``180s``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Player |
        """
        club = club or self.generate_darts_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        record = {
            "player_id": f"drp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "throw_hand": random.choice(["Right", "Left"]),
            "throw_style": random.choice(["Classic", "Loop", "Side-arm", "Snatch", "High elbow", "Fast"]),
            "dart_weight_g": random.choice([18, 20, 21, 22, 23, 24, 26, 28]),
            "dart_brand": random.choice(["Unicorn", "Winmau", "Target", "Red Dragon", "Harrows", "Shot", "Bull's"]),
            "preferred_game": random.choice(club.get("game_types", self.GAME_TYPES)),
            "three_dart_average": round(random.uniform(35, 95), 2),
            "highest_checkout": random.choice([40, 60, 80, 100, 120, 140, 160, 170]),
            "best_leg_darts": random.randint(12, 45),
            "matches_played": random.randint(0, 450),
            "wins": 0,
            "losses": 0,
            "win_percent": 0.0,
            "180s": random.randint(0, 120),
            "membership_tier": random.choice(["Junior", "Social", "Recreational", "Competitive", "Elite"]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 1800))).isoformat(),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "competing", "practicing", "inactive"]),
            "notes": random.choice(["", "League team", "Checkout specialist", "High scorer", "Junior academy"]),
        }
        played = int(record["matches_played"])
        wins = random.randint(0, played)
        record["wins"] = wins
        record["losses"] = played - wins
        record["win_percent"] = round(wins / played * 100.0, 1) if played else 0.0
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Coach")
    def generate_darts_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a darts coach with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Coach |
        """
        club = club or self.generate_darts_club()
        name = name or self._person()
        record = {
            "coach_id": f"drg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Checkout Practice", "Scoring Consistency", "Doubles", "Cricket Strategy", "Throw Mechanics", "Match Preparation", "Junior Development", "Stage Nerves"]),
            "certifications": random.sample(["Darts Coach Level 1", "Darts Coach Level 2", "First Aid", "Youth Coaching", "Match Official", "Performance Analysis"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "players_coached": random.randint(10, 400),
            "languages": random.sample(["Arabic", "English", "German", "Dutch", "French"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 180.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Checkout specialist", "League coach", "Bilingual", "Performance analyst"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Board")
    def generate_darts_board(self, club=None, name=None, board_type=None, brand=None, status=None, overrides=None):
        """Generates a darts board with type, brand, condition, lighting, scoring and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``board_type`` (default ``None``): Optional board type override; a realistic value is chosen when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``board_id``, ``board_code``, ``club_id``, ``club_name``, ``name``, ``board_type``, ``brand``, ``model``, ``electronic``, ``electronic_scoring``, ``stage_ready``, ``diameter_mm``, ``rotatable``, ``lighting_included``, ``protector_ring``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Board |
        """
        club = club or self.generate_darts_club()
        board_type = board_type or random.choice(club.get("board_types", self.BOARD_TYPES))
        brand = brand or random.choice(["Winmau", "Unicorn", "Target", "Harrows", "Red Dragon", "Nodor", "Bull's"])
        name = name or f"Board {random.randint(1, 30)}"
        last_maint = self._date_from_days(-random.randint(1, 120))
        record = {
            "board_id": f"drb_{secrets.token_hex(4)}",
            "board_code": f"BRD-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "board_type": board_type,
            "brand": brand,
            "model": f"DB-{random.randint(100, 999)}",
            "electronic": "Electronic" in str(board_type) or "Soft-Tip" in str(board_type),
            "electronic_scoring": "Electronic" in str(board_type) or "Soft-Tip" in str(board_type),
            "stage_ready": "Stage" in str(board_type) or "Tournament" in str(board_type),
            "diameter_mm": 451,
            "rotatable": board_type in ("Bristle", "Steel-Tip", "Practice Board", "Cabinet Board"),
            "lighting_included": random.choice([True, True, False]),
            "protector_ring": random.choice([True, True, False]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "last_maintenance_date": last_maint.isoformat(),
            "next_maintenance_date": (last_maint + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "hourly_rate": float(club.get("board_hourly_rate", 50.0)),
            "bookings_this_month": random.randint(0, 180),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Stage board", "New sisal board", "Great lighting", "Electronic scoring"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Board Booking")
    def generate_darts_board_booking(self, club=None, board=None, player=None, booking_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a board booking with date, duration, hourly rate, subtotal, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``board`` (default ``None``): Optional board value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``board_id``, ``board_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``players_count``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``darts_provided``, ``flight_rental``, ``payment_method``, ``paid``, ``club``, ``board``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Board Booking |
        """
        club = club or self.generate_darts_club()
        board = board or self.generate_darts_board(club=club)
        player = player or self.generate_darts_player(club=club)
        day = date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 90, 120, 180])
        hourly = float(board.get("hourly_rate", 50.0))
        subtotal = round(hourly * duration / 60.0, 2)
        discount_pct = 10 if duration >= 120 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"drbk_{secrets.token_hex(4)}",
            "booking_code": f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "board_id": board.get("board_id"),
            "board_name": board.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["14:00", "16:00", "18:00", "19:00", "20:00", "21:00", "22:00"]),
            "duration_minutes": duration,
            "players_count": random.choice([1, 2, 2, 4]),
            "hourly_rate": hourly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "darts_provided": random.choice([True, True, False]),
            "flight_rental": random.choice([True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "paid": random.choice([True, True, False]),
            "club": club,
            "board": board,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["booked", "booked", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Practice session", "League warm-up", "Darts provided", "Evening booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Match")
    def generate_darts_match(self, club=None, board=None, home_player=None, away_player=None, game_type=None, match_date=None, legs_home=None, legs_away=None, status=None, overrides=None):
        """Generates a darts match with players, legs, winner, averages, duration and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``board`` (default ``None``): Optional board value; the default or a generated value is used when omitted.
        - ``home_player`` (default ``None``): Optional home player value; the default or a generated value is used when omitted.
        - ``away_player`` (default ``None``): Optional away player value; the default or a generated value is used when omitted.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``legs_home`` (default ``None``): Optional legs home value; the default or a generated value is used when omitted.
        - ``legs_away`` (default ``None``): Optional legs away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``board_id``, ``board_name``, ``home_player_id``, ``home_player_name``, ``away_player_id``, ``away_player_name``, ``game_type``, ``match_type``, ``date``, ``start_time``, ``legs_home``, ``legs_away``, ``total_legs``, ``winner``, ``result``, ``home_average``, ``away_average``, ``highest_checkout``, ``duration_minutes``, ``club``, ``board``, ``home_player``, ``away_player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Match |
        """
        club = club or self.generate_darts_club()
        board = board or self.generate_darts_board(club=club)
        home_player = home_player or self.generate_darts_player(club=club)
        away_player = away_player or self.generate_darts_player(club=club)
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(0)
        home = int(legs_home) if legs_home is not None else random.randint(0, 4)
        away = int(legs_away) if legs_away is not None else random.randint(0, 4)
        if home == away:
            home = 4
            away = random.choice([0, 1, 2, 3])
        record = {
            "match_id": f"drm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "board_id": board.get("board_id"),
            "board_name": board.get("name"),
            "home_player_id": home_player.get("player_id"),
            "home_player_name": home_player.get("name"),
            "away_player_id": away_player.get("player_id"),
            "away_player_name": away_player.get("name"),
            "game_type": game_type or home_player.get("preferred_game") or random.choice(club.get("game_types", self.GAME_TYPES)),
            "match_type": random.choice(["League", "Friendly", "Club Ladder", "Tournament", "Practice Match"]),
            "date": day.isoformat(),
            "start_time": random.choice(["18:00", "19:00", "20:00", "21:00", "22:00"]),
            "legs_home": home,
            "legs_away": away,
            "total_legs": home + away,
            "winner": home_player.get("name") if home > away else away_player.get("name"),
            "result": "Home Win" if home > away else "Away Win",
            "home_average": round(random.uniform(35, 95), 2),
            "away_average": round(random.uniform(35, 95), 2),
            "highest_checkout": random.choice([40, 60, 80, 100, 120, 140, 160, 170]),
            "duration_minutes": random.randint(25, 90),
            "club": club,
            "board": board,
            "home_player": home_player,
            "away_player": away_player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Close match", "League fixture", "High checkout", "Rematch requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Tournament")
    def generate_darts_tournament(self, club=None, name=None, game_type=None, start_date=None, days=None, players=None, status=None, overrides=None):
        """Generates a darts tournament with game type, dates, players, fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``game_type``, ``format``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``boards_used``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``referees_count``, ``ranking_points``, ``live_scoring``, ``sponsors``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Tournament |
        """
        club = club or self.generate_darts_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        count = int(players) if players is not None else random.choice([16, 32, 64, 128])
        entry = round(random.uniform(40, 300), 2)
        record = {
            "tournament_id": f"drt_{secrets.token_hex(4)}",
            "tournament_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Open', 'Club', 'League', 'National', 'Ramadan', 'Masters'])} Darts Championship",
            "game_type": game_type or random.choice(club.get("game_types", self.GAME_TYPES)),
            "format": random.choice(["Singles Knockout", "Double Elimination", "League + Playoffs", "Groups + Knockout", "Teams"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "players_count": count,
            "boards_used": random.randint(1, max(1, int(club.get("boards_count", 2) or 2))),
            "entry_fee": entry,
            "total_entry_fees": round(entry * count, 2),
            "prize_pool": round(entry * count * random.uniform(0.35, 0.65), 2),
            "referees_count": random.randint(1, 8),
            "ranking_points": random.choice([100, 250, 500, 1000]),
            "live_scoring": random.choice([True, True, False]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water"], k=random.randint(1, 3)),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Ranking event", "Stage finals", "Live scoring", "Sponsor prizes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Tournament Entry")
    def generate_darts_tournament_entry(self, club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None):
        """Generates a tournament entry with seed, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``waiver_signed``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Tournament Entry |
        """
        club = club or self.generate_darts_club()
        tournament = tournament or self.generate_darts_tournament(club=club)
        player = player or self.generate_darts_player(club=club)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record = {
            "entry_id": f"dre_{secrets.token_hex(4)}",
            "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "seed": random.randint(1, max(2, int(tournament.get("players_count", 32) or 32))),
            "entry_fee": float(tournament.get("entry_fee", 100.0)),
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "waiver_signed": random.choice([True, True, False]),
            "club": club,
            "tournament": tournament,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "withdrawn", "no_show"]),
            "notes": random.choice(["", "Paid entry", "Seeded player", "League ranking", "Needs board assignment"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Practice Session")
    def generate_darts_practice_session(self, club=None, coach=None, board=None, player=None, session_date=None, duration_minutes=None, darts_thrown=None, status=None, overrides=None):
        """Generates a practice session with coach, board, duration, darts thrown, costs, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``board`` (default ``None``): Optional board value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``darts_thrown`` (default ``None``): Optional darts thrown value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``board_id``, ``board_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``darts_thrown``, ``focus``, ``three_dart_average``, ``best_checkout``, ``bullseyes_hit``, ``coaching_cost``, ``board_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``board``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Practice Session |
        """
        club = club or self.generate_darts_club()
        coach = coach or self.generate_darts_coach(club=club)
        board = board or self.generate_darts_board(club=club)
        player = player or self.generate_darts_player(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        thrown = int(darts_thrown) if darts_thrown is not None else random.choice([50, 100, 150, 200, 300])
        coaching_cost = round(float(coach.get("hourly_rate", 180.0)) * duration / 60.0, 2)
        board_cost = round(float(board.get("hourly_rate", 50.0)) * duration / 60.0, 2)
        subtotal = round(coaching_cost + board_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"drts_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "board_id": board.get("board_id"),
            "board_name": board.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00", "21:00"]),
            "duration_minutes": duration,
            "darts_thrown": thrown,
            "focus": random.choice(["Doubles", "Checkout", "Scoring", "Cricket", "Bullseye", "Throw Mechanics", "Match Practice", "Finishing"]),
            "three_dart_average": round(random.uniform(35, 95), 2),
            "best_checkout": random.choice([40, 60, 80, 100, 120, 140, 160, 170]),
            "bullseyes_hit": random.randint(0, max(1, thrown // 20)),
            "coaching_cost": coaching_cost,
            "board_cost": board_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "coach": coach,
            "board": board,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Focus on doubles", "Checkout practice", "Board reserved", "Average improved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Membership")
    def generate_darts_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a darts membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``board_hours_monthly``, ``coaching_included``, ``guest_passes``, ``tournament_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Membership |
        """
        club = club or self.generate_darts_club()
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
            "membership_id": f"drmm_{secrets.token_hex(4)}",
            "membership_number": f"DRM-{random.randint(100000, 999999)}",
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
            "board_hours_monthly": {"Social": 4, "Recreational": 8, "Competitive": 16, "Junior": 6, "Elite": 30}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Junior", "Elite"),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "tournament_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 5),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Board access included", "Coaching included", "Tournament discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Darts Club Invoice")
    def generate_darts_club_invoice(self, club=None, booking=None, tournament_entry=None, practice_session=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled darts invoice from bookings, entries, practice sessions and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``practice_session`` (default ``None``): Optional practice session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Darts Club Invoice |
        """
        club = club or self.generate_darts_club()
        items = []
        if booking:
            items.append({"description": f"Board booking {booking.get('board_name', '')} ({booking.get('duration_minutes', 0)} min)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if tournament_entry:
            items.append({"description": f"Tournament entry: {tournament_entry.get('tournament_name', '')}", "quantity": 1, "unit_price": float(tournament_entry.get("entry_fee", 0.0))})
        if practice_session:
            items.append({"description": f"Practice session: {practice_session.get('focus', 'Coaching')}", "quantity": 1, "unit_price": float(practice_session.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} darts membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Darts board session", "quantity": 1, "unit_price": float(club.get("board_hourly_rate", 50.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"dri_{secrets.token_hex(4)}",
            "invoice_number": f"INV-DRC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Board booking included", "Tournament entry included"]),
        }
        return self._merge_overrides(record, overrides)
