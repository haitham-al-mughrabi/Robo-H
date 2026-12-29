import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PadelCourtDataGenerator:
    """
    Robot Framework library for padel-club test data: clubs, players, coaches,
    courts, bookings, matches, tournaments, entries, training sessions,
    memberships and invoices.

    Generators are dynamic, derive booking totals, match results, tournament
    prize pools, training fees and invoice totals from linked records and accept
    optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Padel Club | city=Riyadh |
    | ${player}= | Generate Padel Player | level=Intermediate |
    | ${booking}= | Generate Padel Booking | duration_minutes=90 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Elite", "Junior", "Masters"]
    COURT_TYPES = ["Panoramic Indoor", "Standard Indoor", "Outdoor", "Center Court", "Single Court", "Training Court", "Show Court", "Covered Outdoor"]
    SURFACES = ["Artificial Grass", "Synthetic Turf", "Resin", "Concrete", "Asphalt", "Sand-Filled Turf"]
    MEMBERSHIP_TIERS = {"Social": 500.0, "Recreational": 1400.0, "Competitive": 3200.0, "Junior": 1200.0, "Elite": 5800.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Padel Club", "Smash Padel", "Padel Nation", "Wall Game", "Al Noor Padel", "Glass Court Club", "Padel Hub", "Desert Padel"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PadelCourtDataGenerator.FIRST_NAMES)} {random.choice(PadelCourtDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Padel Court Levels")
    def get_padel_court_levels(self):
        """Returns supported padel skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Padel Court Levels |
        """
        return list(self.LEVELS)

    @keyword("Get Padel Court Types")
    def get_padel_court_types(self):
        """Returns supported padel court types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Padel Court Types |
        """
        return list(self.COURT_TYPES)

    @keyword("Generate Padel Club")
    def generate_padel_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a padel club with courts, players, coaches, surfaces, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courts_count``, ``court_types``, ``surfaces``, ``panoramic_courts``, ``indoor_courts``, ``outdoor_courts``, ``players_count``, ``coaches_count``, ``members_count``, ``levels``, ``membership_tiers``, ``changing_rooms``, ``cafe``, ``pro_shop``, ``gym``, ``sauna``, ``padel_school``, ``social_nights``, ``spectator_area``, ``parking_spaces``, ``coaching_price_per_hour``, ``court_hourly_rate``, ``membership_annual``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"pad_{secrets.token_hex(4)}",
            "club_code": f"PAD-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@padelclub.example.sa",
            "website": f"https://www.padel_{secrets.token_hex(2)}.example.sa",
            "courts_count": random.randint(2, 24),
            "court_types": random.sample(self.COURT_TYPES, k=random.randint(2, 5)),
            "surfaces": random.sample(self.SURFACES, k=random.randint(1, 3)),
            "panoramic_courts": random.randint(0, 8),
            "indoor_courts": random.randint(0, 12),
            "outdoor_courts": random.randint(0, 12),
            "players_count": random.randint(40, 700),
            "coaches_count": random.randint(1, 16),
            "members_count": random.randint(50, 1000),
            "levels": random.sample(self.LEVELS, k=random.randint(3, 6)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "changing_rooms": True,
            "cafe": random.choice([True, True, False]),
            "pro_shop": random.choice([True, True, False]),
            "gym": random.choice([True, False]),
            "sauna": random.choice([True, False]),
            "padel_school": random.choice([True, True, False]),
            "social_nights": random.choice([True, True, False]),
            "spectator_area": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 300),
            "coaching_price_per_hour": round(random.uniform(100, 450), 2),
            "court_hourly_rate": round(random.uniform(80, 320), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "tournaments_per_year": random.randint(2, 16),
            "opening_hours": random.choice(["06:00-00:00", "07:00-01:00", "07:00-23:30", "24 hours"]),
            "staff_count": random.randint(5, 70),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "tournament_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Panoramic courts", "Padel school", "Pro shop on site", "Social nights every week"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Player")
    def generate_padel_player(self, club=None, name=None, level=None, position=None, status=None, overrides=None):
        """Generates a padel player with level, preferred side, rating, statistics and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``position``, ``dominant_hand``, ``rating``, ``age``, ``age_group``, ``gender``, ``racket_brand``, ``membership_tier``, ``matches_played``, ``wins``, ``losses``, ``win_percent``, ``club_ranking``, ``coach_name``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Player |
        """
        club = club or self.generate_padel_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        record = {
            "player_id": f"padp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "position": position or random.choice(["Left Side", "Right Side", "Left Side", "Right Side", "Flexible"]),
            "dominant_hand": random.choice(["Right", "Left"]),
            "rating": round(random.uniform(2.0, 7.0), 2),
            "age": random.randint(8, 68),
            "age_group": random.choice(["U12", "U14", "U16", "U18", "Senior", "Masters", "Open"]),
            "gender": random.choice(["Male", "Female"]),
            "racket_brand": random.choice(["Adidas", "Babolat", "Head", "Bullpadel", "Nox", "Siux", "Wilson", "Dunlop"]),
            "membership_tier": random.choice(["Social", "Recreational", "Competitive", "Junior", "Elite"]),
            "matches_played": random.randint(0, 500),
            "wins": 0,
            "losses": 0,
            "win_percent": 0.0,
            "club_ranking": random.randint(1, max(2, int(club.get("players_count", 100) or 100))),
            "coach_name": random.choice([None, self._person()]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 1800))).isoformat(),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "competing", "training", "injured", "inactive"]),
            "notes": random.choice(["", "Left-side specialist", "Tournament team", "Beginner clinic", "Junior academy"]),
        }
        played = int(record["matches_played"])
        wins = random.randint(0, played)
        record["wins"] = wins
        record["losses"] = played - wins
        record["win_percent"] = round(wins / played * 100.0, 1) if played else 0.0
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Coach")
    def generate_padel_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a padel coach with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Coach |
        """
        club = club or self.generate_padel_club()
        name = name or self._person()
        record = {
            "coach_id": f"padg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Bandeja", "Vibora", "Smash", "Net Play", "Wall Defense", "Serve", "Tactics", "Junior Development", "Physical Conditioning"]),
            "certifications": random.sample(["Padel Coach Level 1", "Padel Coach Level 2", "Padel Coach Level 3", "First Aid", "Junior Coach", "Fitness Coach"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "players_coached": random.randint(10, 600),
            "languages": random.sample(["Arabic", "English", "Spanish", "French", "Portuguese"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 250.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Bandeja specialist", "Junior coach", "Competition prep", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Court")
    def generate_padel_court(self, club=None, name=None, court_type=None, surface=None, status=None, overrides=None):
        """Generates a padel court with type, surface, dimensions, glass walls, lighting, rate and condition.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``court_type`` (default ``None``): Optional court type override; a realistic value is chosen when omitted.
        - ``surface`` (default ``None``): Optional surface value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``court_id``, ``court_code``, ``club_id``, ``club_name``, ``name``, ``court_type``, ``surface``, ``indoor``, ``covered``, ``panoramic``, ``length_m``, ``width_m``, ``glass_wall_height_m``, ``wall_height_m``, ``net_height_m``, ``lighting``, ``floodlights_count``, ``spectator_seats``, ``camera_streaming``, ``wheelchair_accessible``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Court |
        """
        club = club or self.generate_padel_club()
        court_type = court_type or random.choice(club.get("court_types", self.COURT_TYPES))
        surface = surface or random.choice(club.get("surfaces", self.SURFACES))
        name = name or f"Court {random.randint(1, 30)}"
        last_maint = self._date_from_days(-random.randint(1, 120))
        is_indoor = "Indoor" in str(court_type) or "Center" in str(court_type) or "Show" in str(court_type) or "Training" in str(court_type)
        record = {
            "court_id": f"padc_{secrets.token_hex(4)}",
            "court_code": f"CRT-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "court_type": court_type,
            "surface": surface,
            "indoor": is_indoor,
            "covered": is_indoor or random.choice([True, False]),
            "panoramic": "Panoramic" in str(court_type) or "Show" in str(court_type) or random.choice([True, False]),
            "length_m": 20.0,
            "width_m": 10.0,
            "glass_wall_height_m": 3.0,
            "wall_height_m": random.choice([3.0, 4.0]),
            "net_height_m": 0.88,
            "lighting": random.choice([True, True, True, False]),
            "floodlights_count": random.randint(2, 12),
            "spectator_seats": random.randint(0, 80),
            "camera_streaming": random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, False]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "last_maintenance_date": last_maint.isoformat(),
            "next_maintenance_date": (last_maint + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "hourly_rate": float(club.get("court_hourly_rate", 140.0)),
            "bookings_this_month": random.randint(0, 260),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Panoramic view", "Show court", "Great lighting", "New turf"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Booking")
    def generate_padel_booking(self, club=None, court=None, player=None, booking_date=None, start_time=None, duration_minutes=None, status=None, overrides=None):
        """Generates a court booking with date, duration, hourly rate, subtotal, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``court_id``, ``court_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``players_count``, ``racket_rental``, ``ball_purchase``, ``lights_included``, ``payment_method``, ``paid``, ``club``, ``court``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Booking |
        """
        club = club or self.generate_padel_club()
        court = court or self.generate_padel_court(club=club)
        player = player or self.generate_padel_player(club=club)
        day = date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0)
        start_time = start_time or random.choice(["07:00", "09:00", "11:00", "16:00", "18:00", "20:00", "22:00"])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 90, 120])
        hourly = float(court.get("hourly_rate", 140.0))
        subtotal = round(hourly * duration / 60.0, 2)
        discount_pct = 10 if duration >= 120 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        record = {
            "booking_id": f"padb_{secrets.token_hex(4)}",
            "booking_code": f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "hourly_rate": hourly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "players_count": random.choice([2, 2, 4]),
            "racket_rental": random.choice([True, True, False]),
            "ball_purchase": random.choice([True, True, False]),
            "lights_included": True,
            "payment_method": random.choice(["Card", "Apple Pay", "Online", "Cash"]),
            "paid": random.choice([True, True, False]),
            "club": club,
            "court": court,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["booked", "booked", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Racket rental requested", "New balls included", "Evening match", "Competitive booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Match")
    def generate_padel_match(self, club=None, court=None, home_player=None, away_player=None, match_date=None, sets_home=None, sets_away=None, status=None, overrides=None):
        """Generates a padel match with players, court, sets, winner, duration and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``home_player`` (default ``None``): Optional home player value; the default or a generated value is used when omitted.
        - ``away_player`` (default ``None``): Optional away player value; the default or a generated value is used when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``sets_home`` (default ``None``): Optional sets home value; the default or a generated value is used when omitted.
        - ``sets_away`` (default ``None``): Optional sets away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``court_id``, ``court_name``, ``home_player_id``, ``home_player_name``, ``away_player_id``, ``away_player_name``, ``match_type``, ``date``, ``start_time``, ``sets_home``, ``sets_away``, ``total_sets``, ``winner``, ``result``, ``duration_minutes``, ``best_game``, ``referee_name``, ``streamed``, ``club``, ``court``, ``home_player``, ``away_player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Match |
        """
        club = club or self.generate_padel_club()
        court = court or self.generate_padel_court(club=club)
        home_player = home_player or self.generate_padel_player(club=club)
        away_player = away_player or self.generate_padel_player(club=club)
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(0)
        home = int(sets_home) if sets_home is not None else random.randint(0, 2)
        away = int(sets_away) if sets_away is not None else random.randint(0, 2)
        if home == away:
            home = 2
            away = random.choice([0, 1])
        record = {
            "match_id": f"padm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "home_player_id": home_player.get("player_id"),
            "home_player_name": home_player.get("name"),
            "away_player_id": away_player.get("player_id"),
            "away_player_name": away_player.get("name"),
            "match_type": random.choice(["Friendly", "Club League", "Ladder", "Tournament", "Coaching Match"]),
            "date": day.isoformat(),
            "start_time": random.choice(["17:00", "18:00", "19:00", "20:00", "21:00", "22:00"]),
            "sets_home": home,
            "sets_away": away,
            "total_sets": home + away,
            "winner": home_player.get("name") if home > away else away_player.get("name"),
            "result": "Home Win" if home > away else "Away Win",
            "duration_minutes": random.randint(35, 130),
            "best_game": random.choice(["6-0", "6-1", "6-2", "6-3", "6-4", "7-5", "7-6"]),
            "referee_name": self._person(),
            "streamed": random.choice([True, False]),
            "club": club,
            "court": court,
            "home_player": home_player,
            "away_player": away_player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "walkover", "cancelled"]),
            "notes": random.choice(["", "Close match", "League fixture", "Club social night", "Rematch requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Tournament")
    def generate_padel_tournament(self, club=None, name=None, category=None, start_date=None, days=None, teams=None, status=None, overrides=None):
        """Generates a tournament with category, dates, teams, entry fee, total fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``teams`` (default ``None``): Optional teams value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``category``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``players_count``, ``courts_used``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``referees_count``, ``ranking_points``, ``international``, ``live_streaming``, ``sponsors``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Tournament |
        """
        club = club or self.generate_padel_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        count = int(teams) if teams is not None else random.choice([8, 16, 24, 32, 64])
        entry = round(random.uniform(120, 600), 2)
        record = {
            "tournament_id": f"padt_{secrets.token_hex(4)}",
            "tournament_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Open', 'Junior', 'Masters', 'Club', 'National', 'Ramadan'])} Padel Championship",
            "category": category or random.choice(["Open", "Junior", "Masters", "Women", "Men", "Mixed", "Corporate"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "teams_count": count,
            "players_count": count * 2,
            "courts_used": random.randint(1, max(1, int(club.get("courts_count", 2) or 2))),
            "entry_fee": entry,
            "total_entry_fees": round(entry * count, 2),
            "prize_pool": round(entry * count * random.uniform(0.25, 0.55), 2),
            "referees_count": random.randint(1, 10),
            "ranking_points": random.choice([100, 250, 500, 1000]),
            "international": random.choice([True, False]),
            "live_streaming": random.choice([True, True, False]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water"], k=random.randint(1, 3)),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Ranking event", "International teams", "Junior categories", "Live streaming"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Tournament Entry")
    def generate_padel_tournament_entry(self, club=None, tournament=None, player=None, entry_date=None, status=None, overrides=None):
        """Generates a tournament entry with seed, team name, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``team_name``, ``date``, ``seed``, ``category``, ``entry_fee``, ``paid``, ``payment_method``, ``waiver_signed``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Tournament Entry |
        """
        club = club or self.generate_padel_club()
        tournament = tournament or self.generate_padel_tournament(club=club)
        player = player or self.generate_padel_player(club=club)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record = {
            "entry_id": f"pade_{secrets.token_hex(4)}",
            "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "team_name": f"{player.get('name')} / {self._person()}",
            "date": day.isoformat(),
            "seed": random.randint(1, max(2, int(tournament.get("teams_count", 16) or 16))),
            "category": tournament.get("category"),
            "entry_fee": float(tournament.get("entry_fee", 200.0)),
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "waiver_signed": random.choice([True, True, False]),
            "club": club,
            "tournament": tournament,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "withdrawn", "no_show"]),
            "notes": random.choice(["", "Paid entry", "Seeded team", "Junior category", "Needs scheduling"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Training Session")
    def generate_padel_training_session(self, club=None, coach=None, court=None, player=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None):
        """Generates a training session with coach, court, schedule, attendees, costs, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``court_id``, ``court_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``drills_count``, ``intensity``, ``ball_machine``, ``video_analysis``, ``coaching_cost``, ``court_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``court``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Training Session |
        """
        club = club or self.generate_padel_club()
        coach = coach or self.generate_padel_coach(club=club)
        court = court or self.generate_padel_court(club=club)
        player = player or self.generate_padel_player(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        count = int(attendees) if attendees is not None else random.randint(1, 4)
        hourly = float(coach.get("hourly_rate", 250.0))
        court_rate = float(court.get("hourly_rate", 140.0))
        coaching_cost = round(hourly * duration / 60.0 * (1 if count == 1 else max(1, (count + 2) // 3)), 2)
        court_cost = round(court_rate * duration / 60.0, 2)
        subtotal = round(coaching_cost + court_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"padts_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": duration,
            "attendees": count,
            "focus": random.choice(["Bandeja", "Vibora", "Smash", "Net Play", "Wall Defense", "Serve", "Footwork", "Match Tactics", "Physical Conditioning"]),
            "drills_count": random.randint(3, 12),
            "intensity": random.choice(["Low", "Moderate", "High", "Very High"]),
            "ball_machine": random.choice([True, False]),
            "video_analysis": random.choice([True, False]),
            "coaching_cost": coaching_cost,
            "court_cost": court_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "club": club,
            "coach": coach,
            "court": court,
            "player": player,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring racket", "Focus on bandeja", "Court reserved", "Video review after"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Membership")
    def generate_padel_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a padel membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``court_hours_monthly``, ``coaching_included``, ``guest_passes``, ``tournament_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Membership |
        """
        club = club or self.generate_padel_club()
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
            "membership_id": f"padm2_{secrets.token_hex(4)}",
            "membership_number": f"PADM-{random.randint(100000, 999999)}",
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
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "court_hours_monthly": {"Social": 4, "Recreational": 8, "Competitive": 16, "Junior": 8, "Elite": 30}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Junior", "Elite"),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "tournament_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 5),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Court access included", "Coaching included", "Tournament discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Padel Club Invoice")
    def generate_padel_club_invoice(self, club=None, booking=None, tournament_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled padel invoice from bookings, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Padel Club Invoice |
        """
        club = club or self.generate_padel_club()
        items = []
        if booking:
            items.append({"description": f"Court booking {booking.get('court_name', '')} ({booking.get('duration_minutes', 0)} min)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if tournament_entry:
            items.append({"description": f"Tournament entry: {tournament_entry.get('tournament_name', '')}", "quantity": 1, "unit_price": float(tournament_entry.get("entry_fee", 0.0))})
        if training_session:
            items.append({"description": f"Training session: {training_session.get('focus', 'Coaching')}", "quantity": 1, "unit_price": float(training_session.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} padel membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Padel court booking", "quantity": 1, "unit_price": float(club.get("court_hourly_rate", 140.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"padi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PAD-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Court booking included", "Tournament entry included"]),
        }
        return self._merge_overrides(record, overrides)
