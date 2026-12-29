import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SnookerClubDataGenerator:
    """
    Robot Framework library for snooker and pool club test data: clubs, players,
    coaches, tables, bookings, matches, tournaments, entries, practice sessions,
    memberships and invoices.

    Generators are dynamic, derive match winners, tournament prize pools,
    booking, practice and membership totals and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${club}= | Generate Snooker Club | city=Riyadh |
    | ${player}= | Generate Snooker Player | level=Intermediate |
    | ${match}= | Generate Snooker Match | frames_home=4 | frames_away=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAME_TYPES = ["Snooker", "8-Ball Pool", "9-Ball", "10-Ball", "Blackball", "English Pool", "Practice", "Tournament"]
    TABLE_TYPES = ["Full Size Snooker", "3/4 Size Snooker", "Pool Table", "American Pool", "Practice Table", "Match Table", "Star Table"]
    CLOTH_COLORS = ["Green", "Blue", "Burgundy", "Gray", "Black", "Red", "Tournament Blue"]
    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Elite", "Junior", "Masters"]
    MEMBERSHIP_TIERS = {"Social": 350.0, "Recreational": 1000.0, "Competitive": 2400.0, "Junior": 800.0, "Elite": 4500.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Snooker Club", "Cue Masters", "Pot Black", "Break Point Club", "Al Noor Cues", "147 Snooker", "Baize Club", "Desert Cue"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SnookerClubDataGenerator.FIRST_NAMES)} {random.choice(SnookerClubDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Snooker Club Game Types")
    def get_snooker_club_game_types(self):
        """Returns supported snooker and pool game types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Snooker Club Game Types |
        """
        return list(self.GAME_TYPES)

    @keyword("Get Snooker Club Table Types")
    def get_snooker_club_table_types(self):
        """Returns supported snooker and pool table types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Snooker Club Table Types |
        """
        return list(self.TABLE_TYPES)

    @keyword("Generate Snooker Club")
    def generate_snooker_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a snooker club with tables, players, coaches, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tables_count``, ``table_types``, ``snooker_tables``, ``pool_tables``, ``players_count``, ``coaches_count``, ``members_count``, ``game_types``, ``levels``, ``membership_tiers``, ``cafe``, ``pro_shop``, ``luxury_lounge``, ``tournament_area``, ``coaching_available``, ``spectator_seating``, ``parking_spaces``, ``coaching_price_per_hour``, ``table_hourly_rate``, ``membership_annual``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"snc_{secrets.token_hex(4)}",
            "club_code": f"SNC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@snookerclub.example.sa",
            "website": f"https://www.snooker_{secrets.token_hex(2)}.example.sa",
            "tables_count": random.randint(2, 30),
            "table_types": random.sample(self.TABLE_TYPES, k=random.randint(2, 5)),
            "snooker_tables": random.randint(0, 16),
            "pool_tables": random.randint(0, 16),
            "players_count": random.randint(30, 600),
            "coaches_count": random.randint(1, 10),
            "members_count": random.randint(50, 900),
            "game_types": random.sample(self.GAME_TYPES, k=random.randint(4, 8)),
            "levels": random.sample(self.LEVELS, k=random.randint(4, 7)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "cafe": random.choice([True, True, False]),
            "pro_shop": random.choice([True, True, False]),
            "luxury_lounge": random.choice([True, False]),
            "tournament_area": random.choice([True, True, False]),
            "coaching_available": random.choice([True, True, False]),
            "spectator_seating": random.randint(10, 120),
            "parking_spaces": random.randint(10, 120),
            "coaching_price_per_hour": round(random.uniform(80, 350), 2),
            "table_hourly_rate": round(random.uniform(35, 160), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "tournaments_per_year": random.randint(2, 16),
            "opening_hours": random.choice(["12:00-02:00", "14:00-03:00", "10:00-00:00", "24 hours"]),
            "staff_count": random.randint(3, 45),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "match_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Tournament tables", "Luxury lounge", "Pro shop on site", "Coaching available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Player")
    def generate_snooker_player(self, club=None, name=None, level=None, status=None, overrides=None):
        """Generates a snooker player with level, cue details, breaks, match stats and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``preferred_game``, ``playing_hand``, ``cue_brand``, ``cue_weight_oz``, ``highest_break``, ``best_frame_score``, ``matches_played``, ``wins``, ``losses``, ``win_percent``, ``centuries``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Player |
        """
        club = club or self.generate_snooker_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        record = {
            "player_id": f"snp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "preferred_game": random.choice(club.get("game_types", self.GAME_TYPES)),
            "playing_hand": random.choice(["Right", "Left"]),
            "cue_brand": random.choice(["Peradon", "Riley", "O'Min", "Predator", "Cuetec", "McDermott", "Custom"]),
            "cue_weight_oz": round(random.uniform(17.5, 20.0), 1),
            "highest_break": random.choice([20, 30, 50, 70, 100, 120, 147]),
            "best_frame_score": random.randint(40, 147),
            "matches_played": random.randint(0, 450),
            "wins": 0,
            "losses": 0,
            "win_percent": 0.0,
            "centuries": random.randint(0, 30),
            "membership_tier": random.choice(["Junior", "Social", "Recreational", "Competitive", "Elite"]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 1800))).isoformat(),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "competing", "practicing", "inactive"]),
            "notes": random.choice(["", "League team", "Break builder", "Safety specialist", "Junior academy"]),
        }
        played = int(record["matches_played"])
        wins = random.randint(0, played)
        record["wins"] = wins
        record["losses"] = played - wins
        record["win_percent"] = round(wins / played * 100.0, 1) if played else 0.0
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Coach")
    def generate_snooker_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a snooker coach with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Coach |
        """
        club = club or self.generate_snooker_club()
        name = name or self._person()
        record = {
            "coach_id": f"sng_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Break Building", "Safety Play", "Cue Action", "Positional Play", "Long Potting", "Match Tactics", "Junior Development", "Pool Fundamentals"]),
            "certifications": random.sample(["Snooker Coach Level 1", "Snooker Coach Level 2", "WPBSA Coach", "First Aid", "Youth Coaching", "Referee Certification"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "players_coached": random.randint(10, 400),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Chinese"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 180.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Break builder", "Safety expert", "Bilingual", "Junior coach"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Table")
    def generate_snooker_table(self, club=None, name=None, table_type=None, cloth_color=None, size_ft=None, status=None, overrides=None):
        """Generates a snooker or pool table with type, size, cloth, brand, condition and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``table_type`` (default ``None``): Optional table type override; a realistic value is chosen when omitted.
        - ``cloth_color`` (default ``None``): Optional cloth color value; the default or a generated value is used when omitted.
        - ``size_ft`` (default ``None``): Optional size ft value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``table_id``, ``table_code``, ``club_id``, ``club_name``, ``name``, ``table_type``, ``size_ft``, ``brand``, ``cloth_brand``, ``cloth_color``, ``cushion_type``, ``pocket_size_mm``, ``lighting_included``, ``scoreboard``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Table |
        """
        club = club or self.generate_snooker_club()
        table_type = table_type or random.choice(club.get("table_types", self.TABLE_TYPES))
        size = float(size_ft) if size_ft is not None else random.choice([7.0, 8.0, 9.0, 10.0, 12.0])
        name = name or f"Table {random.randint(1, 30)}"
        last_maint = self._date_from_days(-random.randint(1, 120))
        record = {
            "table_id": f"snt_{secrets.token_hex(4)}",
            "table_code": f"TBL-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "table_type": table_type,
            "size_ft": size,
            "brand": random.choice(["Riley", "Strachan", "Shender", "Star", "Brunswick", "Diamond", "Olhausen", "Custom"]),
            "cloth_brand": random.choice(["Strachan 6811", "Simonis 860", "Championship", "Hainsworth"]),
            "cloth_color": cloth_color or random.choice(self.CLOTH_COLORS),
            "cushion_type": random.choice(["Steel Block", "Wool", "Rubber", "Tournament"]),
            "pocket_size_mm": random.choice([100, 105, 110, 115, 120]),
            "lighting_included": random.choice([True, True, False]),
            "scoreboard": random.choice([True, True, False]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "last_maintenance_date": last_maint.isoformat(),
            "next_maintenance_date": (last_maint + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "hourly_rate": float(club.get("table_hourly_rate", 80.0)),
            "bookings_this_month": random.randint(0, 200),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Tournament table", "New cloth", "Match table", "Practice table"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Table Booking")
    def generate_snooker_table_booking(self, club=None, table=None, player=None, booking_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a table booking with duration, hourly rate, subtotal, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``table_id``, ``table_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``players_count``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``cues_provided``, ``chalk_provided``, ``payment_method``, ``paid``, ``club``, ``table``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Table Booking |
        """
        club = club or self.generate_snooker_club()
        table = table or self.generate_snooker_table(club=club)
        player = player or self.generate_snooker_player(club=club)
        day = date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 90, 120, 180])
        hourly = float(table.get("hourly_rate", 80.0))
        subtotal = round(hourly * duration / 60.0, 2)
        discount_pct = 10 if duration >= 120 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"snbk_{secrets.token_hex(4)}",
            "booking_code": f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "table_id": table.get("table_id"),
            "table_name": table.get("name"),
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
            "cues_provided": random.choice([True, True, False]),
            "chalk_provided": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "paid": random.choice([True, True, False]),
            "club": club,
            "table": table,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["booked", "booked", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Practice session", "League warm-up", "Cues provided", "Evening booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Match")
    def generate_snooker_match(self, club=None, table=None, home_player=None, away_player=None, game_type=None, match_date=None, frames_home=None, frames_away=None, status=None, overrides=None):
        """Generates a snooker match with players, frames, winner, breaks, duration and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``home_player`` (default ``None``): Optional home player value; the default or a generated value is used when omitted.
        - ``away_player`` (default ``None``): Optional away player value; the default or a generated value is used when omitted.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``frames_home`` (default ``None``): Optional frames home value; the default or a generated value is used when omitted.
        - ``frames_away`` (default ``None``): Optional frames away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``table_id``, ``table_name``, ``home_player_id``, ``home_player_name``, ``away_player_id``, ``away_player_name``, ``game_type``, ``match_type``, ``date``, ``start_time``, ``frames_home``, ``frames_away``, ``total_frames``, ``winner``, ``result``, ``highest_break_home``, ``highest_break_away``, ``duration_minutes``, ``club``, ``table``, ``home_player``, ``away_player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Match |
        """
        club = club or self.generate_snooker_club()
        table = table or self.generate_snooker_table(club=club)
        home_player = home_player or self.generate_snooker_player(club=club)
        away_player = away_player or self.generate_snooker_player(club=club)
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(0)
        home = int(frames_home) if frames_home is not None else random.randint(0, 5)
        away = int(frames_away) if frames_away is not None else random.randint(0, 5)
        if home == away:
            home = 5
            away = random.choice([0, 1, 2, 3, 4])
        record = {
            "match_id": f"snm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "table_id": table.get("table_id"),
            "table_name": table.get("name"),
            "home_player_id": home_player.get("player_id"),
            "home_player_name": home_player.get("name"),
            "away_player_id": away_player.get("player_id"),
            "away_player_name": away_player.get("name"),
            "game_type": game_type or home_player.get("preferred_game") or random.choice(club.get("game_types", self.GAME_TYPES)),
            "match_type": random.choice(["League", "Friendly", "Club Ladder", "Tournament", "Practice Match"]),
            "date": day.isoformat(),
            "start_time": random.choice(["18:00", "19:00", "20:00", "21:00", "22:00"]),
            "frames_home": home,
            "frames_away": away,
            "total_frames": home + away,
            "winner": home_player.get("name") if home > away else away_player.get("name"),
            "result": "Home Win" if home > away else "Away Win",
            "highest_break_home": random.choice([20, 30, 40, 50, 60, 80, 100]),
            "highest_break_away": random.choice([20, 30, 40, 50, 60, 80, 100]),
            "duration_minutes": random.randint(45, 180),
            "club": club,
            "table": table,
            "home_player": home_player,
            "away_player": away_player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Close match", "League fixture", "High break", "Rematch requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Tournament")
    def generate_snooker_tournament(self, club=None, name=None, game_type=None, start_date=None, days=None, players=None, status=None, overrides=None):
        """Generates a snooker tournament with game type, dates, players, fees, prize pool and status.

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
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``game_type``, ``format``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``tables_used``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``referees_count``, ``ranking_points``, ``live_scoring``, ``sponsors``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Tournament |
        """
        club = club or self.generate_snooker_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        count = int(players) if players is not None else random.choice([16, 32, 64, 128])
        entry = round(random.uniform(50, 400), 2)
        record = {
            "tournament_id": f"snt2_{secrets.token_hex(4)}",
            "tournament_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Open', 'Club', 'League', 'National', 'Ramadan', 'Masters'])} Snooker Championship",
            "game_type": game_type or random.choice(club.get("game_types", self.GAME_TYPES)),
            "format": random.choice(["Knockout", "Double Elimination", "League + Playoffs", "Groups + Knockout", "Handicap"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "players_count": count,
            "tables_used": random.randint(1, max(1, int(club.get("tables_count", 2) or 2))),
            "entry_fee": entry,
            "total_entry_fees": round(entry * count, 2),
            "prize_pool": round(entry * count * random.uniform(0.3, 0.6), 2),
            "referees_count": random.randint(1, 10),
            "ranking_points": random.choice([100, 250, 500, 1000]),
            "live_scoring": random.choice([True, True, False]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water"], k=random.randint(1, 3)),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Ranking event", "Final on TV table", "Live scoring", "Sponsor prizes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Tournament Entry")
    def generate_snooker_tournament_entry(self, club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None):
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
        | ${result}= | Generate Snooker Tournament Entry |
        """
        club = club or self.generate_snooker_club()
        tournament = tournament or self.generate_snooker_tournament(club=club)
        player = player or self.generate_snooker_player(club=club)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record = {
            "entry_id": f"sne_{secrets.token_hex(4)}",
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
            "notes": random.choice(["", "Paid entry", "Seeded player", "League ranking", "Needs table assignment"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Practice Session")
    def generate_snooker_practice_session(self, club=None, coach=None, table=None, player=None, session_date=None, duration_minutes=None, balls_potted=None, status=None, overrides=None):
        """Generates a practice session with coach, table, duration, balls potted, costs, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``balls_potted`` (default ``None``): Optional balls potted value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``table_id``, ``table_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``balls_potted``, ``focus``, ``highest_break``, ``pot_success_percent``, ``coaching_cost``, ``table_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``table``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Practice Session |
        """
        club = club or self.generate_snooker_club()
        coach = coach or self.generate_snooker_coach(club=club)
        table = table or self.generate_snooker_table(club=club)
        player = player or self.generate_snooker_player(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        potted = int(balls_potted) if balls_potted is not None else random.choice([30, 50, 80, 120, 180])
        coaching_cost = round(float(coach.get("hourly_rate", 180.0)) * duration / 60.0, 2)
        table_cost = round(float(table.get("hourly_rate", 80.0)) * duration / 60.0, 2)
        subtotal = round(coaching_cost + table_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"snts_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "table_id": table.get("table_id"),
            "table_name": table.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00", "21:00"]),
            "duration_minutes": duration,
            "balls_potted": potted,
            "focus": random.choice(["Break Building", "Safety Play", "Long Potting", "Positional Play", "Cue Action", "Match Practice", "Snooker Tactics"]),
            "highest_break": random.choice([20, 30, 40, 50, 60, 80, 100]),
            "pot_success_percent": round(random.uniform(40, 92), 1),
            "coaching_cost": coaching_cost,
            "table_cost": table_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "coach": coach,
            "table": table,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Focus on break building", "Safety practice", "Table reserved", "Break improved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Membership")
    def generate_snooker_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a snooker membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``table_hours_monthly``, ``coaching_included``, ``guest_passes``, ``tournament_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Snooker Membership |
        """
        club = club or self.generate_snooker_club()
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
            "membership_id": f"snmm_{secrets.token_hex(4)}",
            "membership_number": f"SNM-{random.randint(100000, 999999)}",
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
            "table_hours_monthly": {"Social": 4, "Recreational": 8, "Competitive": 16, "Junior": 6, "Elite": 30}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Junior", "Elite"),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "tournament_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 5),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Table access included", "Coaching included", "Tournament discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Snooker Club Invoice")
    def generate_snooker_club_invoice(self, club=None, booking=None, tournament_entry=None, practice_session=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled snooker invoice from bookings, entries, practice sessions and memberships.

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
        | ${result}= | Generate Snooker Club Invoice |
        """
        club = club or self.generate_snooker_club()
        items = []
        if booking:
            items.append({"description": f"Table booking {booking.get('table_name', '')} ({booking.get('duration_minutes', 0)} min)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if tournament_entry:
            items.append({"description": f"Tournament entry: {tournament_entry.get('tournament_name', '')}", "quantity": 1, "unit_price": float(tournament_entry.get("entry_fee", 0.0))})
        if practice_session:
            items.append({"description": f"Practice session: {practice_session.get('focus', 'Coaching')}", "quantity": 1, "unit_price": float(practice_session.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} snooker membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Snooker table session", "quantity": 1, "unit_price": float(club.get("table_hourly_rate", 80.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sni_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SNC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Table booking included", "Tournament entry included"]),
        }
        return self._merge_overrides(record, overrides)
