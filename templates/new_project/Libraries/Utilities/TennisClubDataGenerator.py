import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TennisClubDataGenerator:
    """
    Robot Framework library for tennis-club test data: clubs, courts, players,
    court bookings, coaching sessions, tournaments, equipment rentals and
    memberships.

    Examples:
    | ${club}= | Generate Tennis Club | city=Riyadh |
    | ${court}= | Generate Tennis Court | club=${club} |
    | ${booking}= | Generate Tennis Court Booking | club=${club} | court=${court} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    COURT_TYPES = ["Hard Court", "Clay Court", "Grass Court", "Indoor Court", "Air-Conditioned Indoor Court", "Synthetic Clay", "Padel Court", "Practice Wall", "Mini Tennis Court", "Centre Court"]
    PLAYER_LEVELS = ["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced", "Semi-Pro", "Pro"]
    SESSION_TYPES = ["Court Rental", "Singles Match", "Doubles Match", "Coaching Session", "Group Clinic", "Cardio Tennis", "Junior Tennis", "Ladies Morning", "League Match", "Tournament Match", "Private Lesson", "Serve Practice"]
    COACH_SPECIALTIES = ["Forehand", "Backhand", "Serve Technique", "Net Play", "Footwork", "Singles Strategy", "Doubles Tactics", "Junior Development", "Match Play", "Fitness", "Mental Game"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "Platinum", "Family", "Junior", "Student", "Corporate"]
    TOURNAMENT_FORMATS = ["Single Elimination", "Double Elimination", "Round Robin", "Compass Draw", "Team Tennis", "King of the Court", "Ladder"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Tennis Club", "Ace Tennis Academy", "Baseline Club", "Smash Tennis", "Royal Tennis Club", "Desert Tennis Club", "Grand Slam Academy", "Court One"]
    RACKET_BRANDS = ["Wilson", "Babolat", "Head", "Yonex", "Prince", "Dunlop", "Tecnifibre", "Volkl"]
    SHOES_BRANDS = ["Nike", "Adidas", "Asics", "K-Swiss", "New Balance", "Babolat", "Diadora"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TennisClubDataGenerator.FIRST_NAMES)} {random.choice(TennisClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Tennis Club Court Types")
    def get_tennis_club_court_types(self):
        """Returns supported tennis court types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tennis Club Court Types |
        """
        return list(self.COURT_TYPES)

    @keyword("Get Tennis Club Skill Levels")
    def get_tennis_club_skill_levels(self):
        """Returns supported tennis skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tennis Club Skill Levels |
        """
        return list(self.PLAYER_LEVELS)

    @keyword("Generate Tennis Club")
    def generate_tennis_club(self, name=None, city=None, status=None):
        """Generates a tennis club with courts, coaches, programs, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``club_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``founded_year``, ``courts_count``, ``court_types``, ``clay_courts``, ``hard_courts``, ``grass_courts``, ``indoor_courts``, ``air_conditioned``, ``covered_courts``, ``floodlights``, ``night_play``, ``seat_capacity``, ``locker_rooms``, ``showers``, ``sauna``, ``gym``, ``pro_shop``, ``cafe``, ``restaurant``, ``stringing_service``, ``ball_machine``, ``practice_wall``, ``padel_courts``, ``coaches_count``, ``programs``, ``junior_program``, ``adult_program``, ``league_teams``, ``tournaments_per_year``, ``peak_court_rate``, ``off_peak_court_rate``, ``indoor_court_rate``, ``coaching_rate``, ``membership_monthly_price``, ``junior_membership_price``, ``stringing_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``members_count``, ``staff_count``, ``parking_spaces``, ``wheelchair_accessible``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tennis Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        courts = random.randint(2, 20)
        return {
            "club_id": f"tncl_{secrets.token_hex(4)}",
            "club_code": f"TC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "club_manager": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@tennisclub.example.sa",
            "website": f"https://www.tennisclub_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(2000, 2023),
            "courts_count": courts,
            "court_types": random.sample(self.COURT_TYPES, k=random.randint(3, 7)),
            "clay_courts": random.randint(0, courts),
            "hard_courts": random.randint(0, courts),
            "grass_courts": random.randint(0, 2),
            "indoor_courts": random.randint(0, max(1, courts // 2)),
            "air_conditioned": random.choice([True, True, False]),
            "covered_courts": random.randint(0, max(1, courts // 2)),
            "floodlights": random.choice([True, True, True, False]),
            "night_play": random.choice([True, True, False]),
            "seat_capacity": random.randint(20, 400),
            "locker_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "sauna": random.choice([False, False, True]),
            "gym": random.choice([True, False]),
            "pro_shop": random.choice([True, True, False]),
            "cafe": random.choice([True, True, False]),
            "restaurant": random.choice([False, False, True]),
            "stringing_service": random.choice([True, True, False]),
            "ball_machine": random.choice([True, True, False]),
            "practice_wall": random.choice([True, False]),
            "padel_courts": random.randint(0, 4),
            "coaches_count": random.randint(2, 15),
            "programs": random.sample(["Junior Academy", "Adult Clinics", "Cardio Tennis", "Ladies Morning", "Senior Tennis", "Performance Academy", "League Teams", "Summer Camps", "Wheelchair Tennis"], k=random.randint(3, 7)),
            "junior_program": random.choice([True, True, False]),
            "adult_program": random.choice([True, True, False]),
            "league_teams": random.randint(0, 8),
            "tournaments_per_year": random.randint(0, 15),
            "peak_court_rate": round(random.uniform(100, 250), 2),
            "off_peak_court_rate": round(random.uniform(60, 140), 2),
            "indoor_court_rate": round(random.uniform(140, 350), 2),
            "coaching_rate": round(random.uniform(150, 500), 2),
            "membership_monthly_price": round(random.uniform(250, 1000), 2),
            "junior_membership_price": round(random.uniform(150, 500), 2),
            "stringing_price": round(random.uniform(40, 120), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "members_count": random.randint(30, 1200),
            "staff_count": random.randint(8, 60),
            "parking_spaces": random.randint(10, 200),
            "wheelchair_accessible": random.choice([True, True, False]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "opening_hours": random.choice(["06:00-23:00", "06:00-22:00", "07:00-23:00", "06:00-00:00", "08:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great clay courts", "Strong junior academy", "Floodlit night play", "Friendly coaching staff", "Tournament venue", "Air-conditioned indoor courts"]),
        }

    @keyword("Generate Tennis Court")
    def generate_tennis_court(self, club=None, court_type=None, status=None):
        """Generates a tennis court with surface, dimensions, lighting, condition, rates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``court_type`` (default ``None``): Optional court type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``court_id``, ``court_code``, ``court_number``, ``name``, ``court_type``, ``club_id``, ``club_name``, ``city``, ``surface``, ``surface_color``, ``surface_condition``, ``indoor``, ``air_conditioned``, ``covered``, ``floodlights``, ``lighting_lux``, ``length_m``, ``width_m``, ``net_height_center_cm``, ``net_condition``, ``line_condition``, ``fence_height_m``, ``windscreen``, ``bench_available``, ``ball_hopper``, ``court_sweeper``, ``clay_brushing_required``, ``last_resurfaced_date``, ``last_inspection_date``, ``next_maintenance_date``, ``maintenance_required``, ``maintenance_notes``, ``peak_hour_rate``, ``off_peak_rate``, ``member_discount_percent``, ``coaching_allowed``, ``tournament_grade``, ``booked_now``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tennis Court |
        """
        club = club or self.generate_tennis_club()
        court_type = court_type or random.choice(club.get("court_types", self.COURT_TYPES))
        if court_type not in self.COURT_TYPES:
            court_type = "Hard Court"
        number = random.randint(1, int(club.get("courts_count", 8) or 8))
        peak = float(club.get("peak_court_rate", 150))
        off_peak = float(club.get("off_peak_court_rate", 90))
        return {
            "court_id": f"tnct_{secrets.token_hex(4)}",
            "court_code": f"CT-{number:02d}",
            "court_number": number,
            "name": f"Court {number}",
            "court_type": court_type,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "surface": random.choice(["Acrylic hard", "Clay", "Synthetic clay", "Grass", "Carpet", "Padel turf", "Concrete"]) if "Indoor" not in court_type else random.choice(["Acrylic hard", "Carpet", "Synthetic"]),
            "surface_color": random.choice(["Blue/Green", "Blue/Blue", "Green/Green", "Red clay", "Terracotta", "Grey"]),
            "surface_condition": random.choice(["excellent", "good", "good", "fair", "needs_maintenance"]),
            "indoor": "Indoor" in court_type,
            "air_conditioned": bool(club.get("air_conditioned", False)) and "Indoor" in court_type,
            "covered": "Indoor" in court_type or random.choice([False, False, True]),
            "floodlights": bool(club.get("floodlights", True)),
            "lighting_lux": random.randint(200, 800),
            "length_m": 23.77,
            "width_m": 10.97 if "Doubles" not in court_type else 10.97,
            "net_height_center_cm": random.choice([91.4, 91.5, 92]),
            "net_condition": random.choice(["good", "tight", "loose", "needs_replacement"]),
            "line_condition": random.choice(["fresh", "good", "faded"]),
            "fence_height_m": round(random.uniform(2.5, 4.0), 1),
            "windscreen": random.choice([True, True, False]),
            "bench_available": random.choice([True, True, False]),
            "ball_hopper": random.choice([True, True, False]),
            "court_sweeper": random.choice([True, False]),
            "clay_brushing_required": "Clay" in court_type or "clay" in court_type,
            "last_resurfaced_date": (date.today() - timedelta(days=random.randint(30, 1200))).isoformat() if random.choice([False, True]) else None,
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 45))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Crack near baseline", "Net cord worn", "Lights flicker", "Clay uneven", "Fence dent"]),
            "peak_hour_rate": round(peak * random.uniform(0.95, 1.15), 2),
            "off_peak_rate": round(off_peak * random.uniform(0.95, 1.15), 2),
            "member_discount_percent": random.choice([0, 10, 15, 20]),
            "coaching_allowed": random.choice([True, True, False]),
            "tournament_grade": random.choice([False, False, True]),
            "booked_now": random.choice([False, False, False, True]),
            "status": status or random.choice(["available", "available", "available", "available", "booked", "cleaning", "maintenance", "closed"]),
            "notes": random.choice(["", "Centre court", "Great clay surface", "Near pro shop", "Indoor court", "New nets", "Popular evening court"]),
        }

    @keyword("Generate Tennis Player")
    def generate_tennis_player(self, name=None, skill_level=None, city=None, status=None):
        """Generates a tennis player with level, playing hand, style, equipment, stats, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``playing_hand``, ``backhand_type``, ``playing_style``, ``favorite_surface``, ``preferred_discipline``, ``years_playing``, ``racket_brand``, ``racket_model``, ``racket_grip_size``, ``string_tension_lbs``, ``string_brand``, ``shoe_size_eu``, ``owns_racket``, ``owns_shoes``, ``owns_bag``, ``serves_per_match``, ``first_serve_percent``, ``aces_per_match``, ``forehand_rating``, ``backhand_rating``, ``serve_rating``, ``net_rating``, ``movement_rating``, ``matches_played``, ``matches_won``, ``win_rate_percent``, ``ranking_points``, ``local_ranking``, ``favorite_player``, ``coaching_enrolled``, ``coach_name``, ``preferred_time``, ``sessions_per_week``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``injuries``, ``birthday``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Tennis Player |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.PLAYER_LEVELS)
        if skill_level not in self.PLAYER_LEVELS:
            skill_level = "Intermediate"
        city = city or random.choice(self.CITIES)
        age = random.randint(6, 70)
        return {
            "player_id": f"tnpl_{secrets.token_hex(4)}",
            "player_number": f"TP-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"player_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "skill_level": skill_level,
            "playing_hand": random.choice(["Right", "Right", "Right", "Left"]),
            "backhand_type": random.choice(["One-handed", "Two-handed", "Two-handed", "Slice"]),
            "playing_style": random.choice(["Baseline", "Attacking", "All-court", "Serve and volley", "Counter-puncher", "Defensive", "Aggressive"]),
            "favorite_surface": random.choice(["Hard", "Clay", "Grass", "Indoor", "Synthetic"]),
            "preferred_discipline": random.choice(["Singles", "Doubles", "Mixed Doubles", "Both"]),
            "years_playing": random.randint(0, 35),
            "racket_brand": random.choice(self.RACKET_BRANDS),
            "racket_model": random.choice(["Pro Staff", "Pure Drive", "Speed MP", "EZONE", "Blade 98", "Gravity", "Phantom"]),
            "racket_grip_size": random.choice(["G1", "G2", "G3", "G4"]),
            "string_tension_lbs": random.randint(44, 62),
            "string_brand": random.choice(["Luxilon", "Babolat", "Solinco", "Head", "Wilson", "Tecnifibre"]),
            "shoe_size_eu": random.randint(34, 47),
            "owns_racket": random.choice([False, False, True]),
            "owns_shoes": random.choice([True, True, False]),
            "owns_bag": random.choice([False, True]),
            "serves_per_match": random.randint(20, 120),
            "first_serve_percent": round(random.uniform(45, 75), 1),
            "aces_per_match": random.randint(0, 20),
            "forehand_rating": random.choice(["weak", "developing", "solid", "strong", "weapon"]),
            "backhand_rating": random.choice(["weak", "developing", "solid", "strong", "weapon"]),
            "serve_rating": random.choice(["weak", "developing", "solid", "strong", "weapon"]),
            "net_rating": random.choice(["weak", "developing", "solid", "strong", "weapon"]),
            "movement_rating": random.choice(["weak", "developing", "solid", "strong", "weapon"]),
            "matches_played": random.randint(0, 500),
            "matches_won": random.randint(0, 350),
            "win_rate_percent": round(random.uniform(25, 85), 1),
            "ranking_points": random.randint(0, 10000) if skill_level in ("Semi-Pro", "Pro") else random.randint(0, 1000),
            "local_ranking": random.randint(1, 200) if random.choice([False, True]) else None,
            "favorite_player": random.choice(["Novak Djokovic", "Carlos Alcaraz", "Jannik Sinner", "Rafael Nadal", "Iga Swiatek", "Aryna Sabalenka", "Coco Gauff", "Daniil Medvedev"]),
            "coaching_enrolled": random.choice([False, False, True]),
            "coach_name": self._person() if random.choice([False, True]) else None,
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Night", "Weekend"]),
            "sessions_per_week": random.randint(1, 6),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 4000),
            "injuries": random.sample(["None", "None", "None", "Tennis elbow", "Shoulder pain", "Knee pain", "Ankle sprain", "Wrist pain", "Back pain"], k=random.randint(1, 2)),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Tournament", "School", "Online Booking"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Strong server", "Loves clay", "Doubles specialist", "Junior academy", "Tournament player", "Needs backhand coaching"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Tennis Court Booking")
    def generate_tennis_court_booking(self, club=None, court=None, player=None, days_from_now=None, status=None):
        """Generates a tennis court booking with schedule, players, court, pricing, payment and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``club_id``, ``club_name``, ``city``, ``court_id``, ``court_number``, ``court_type``, ``player_id``, ``player_name``, ``player_phone``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``peak_hour``, ``players_count``, ``players_names``, ``match_type``, ``level_required``, ``court_fee``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``floodlights_requested``, ``ball_machine_requested``, ``coach_requested``, ``checked_in``, ``checked_in_at``, ``played``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Tennis Court Booking |
        """
        club = club or self.generate_tennis_club()
        court = court or self.generate_tennis_court(club)
        player = player or self.generate_tennis_player(city=club.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(6, 21)
        duration = random.choice([60, 60, 90, 120])
        peak = 16 <= hour <= 21 or 6 <= hour <= 8
        rate = float(court.get("peak_hour_rate" if peak else "off_peak_rate", 120))
        court_fee = round(rate * (duration / 60.0), 2)
        players_count = 2 if random.choice([True, False]) else 4
        extras = []
        for desc, cost in random.sample([("Racket rental", 40), ("Ball can (3)", 35), ("Ball machine", 100), ("Coaching add-on", 180), ("Towel rental", 10), ("Locker", 15)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(court_fee + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"tnbk_{secrets.token_hex(5)}",
            "booking_reference": f"TCB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "court_id": court.get("court_id"),
            "court_number": court.get("court_number"),
            "court_type": court.get("court_type"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "player_phone": player.get("phone"),
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "peak_hour": peak,
            "players_count": players_count,
            "players_names": [self._person() for _ in range(max(0, players_count - 1))],
            "match_type": random.choice(["Singles", "Doubles", "Mixed Doubles", "Practice", "Coaching", "League Match"]),
            "level_required": random.choice(self.PLAYER_LEVELS),
            "court_fee": court_fee,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "TENNIS10", "MEMBER15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "Member Portal", "WhatsApp"]),
            "floodlights_requested": random.choice([False, False, True]) if hour >= 18 else False,
            "ball_machine_requested": random.choice([False, False, True]),
            "coach_requested": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 40))) if day <= date.today() and random.choice([False, True]) else None,
            "played": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "Singles match", "Doubles with friends", "Needs racket rental", "Evening game", "Coaching before match"]),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show", "rescheduled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Tennis Coaching Session")
    def generate_tennis_coaching_session(self, club=None, player=None, coach_name=None, specialty=None, days_from_now=None, status=None):
        """Generates a tennis coaching session with coach, focus, drills, schedule, pricing and progress.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``coach_name`` (default ``None``): Optional coach name override; a realistic value is chosen when omitted.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``player_level``, ``coach_name``, ``coach_certification``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``focus_area``, ``focus_points``, ``drills``, ``participants_count``, ``balls_used``, ``ball_machine_used``, ``video_analysis``, ``player_rating_before``, ``player_rating_after``, ``homework``, ``progress_notes``, ``fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``attended``, ``coach_rating``, ``next_session_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tennis Coaching Session |
        """
        club = club or self.generate_tennis_club()
        player = player or self.generate_tennis_player(city=club.get("city"))
        coach_name = coach_name or self._person()
        specialty = specialty or random.choice(self.COACH_SPECIALTIES)
        if specialty not in self.COACH_SPECIALTIES:
            specialty = "Forehand"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(7, 20)
        duration = random.choice([45, 60, 60, 90, 120])
        fee = round(float(club.get("coaching_rate", 250)) * (duration / 60.0) * random.uniform(0.9, 1.2), 2)
        discount = round(fee * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((fee - discount) * 0.15, 2)
        total = round(fee - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "session_id": f"tncs_{secrets.token_hex(5)}",
            "session_number": f"TNCO-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "player_level": player.get("skill_level"),
            "coach_name": coach_name,
            "coach_certification": random.choice(["PTR Certified", "USPTA Certified", "ITF Level 2", "ITF Level 3", "Former ATP Player", "Junior Coach"]),
            "session_type": random.choice(["Private Lesson", "Semi-Private Lesson", "Group Clinic", "Cardio Tennis", "Junior Clinic", "Match Analysis", "Serve Clinic"]),
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "focus_area": specialty,
            "focus_points": random.sample(["Forehand", "Backhand", "Serve Technique", "Net Play", "Footwork", "Singles Strategy", "Doubles Tactics", "Match Play", "Fitness", "Mental Game"], k=random.randint(2, 4)),
            "drills": random.sample(["Cross-court forehands", "Baseline rally", "Serve baskets", "Return of serve", "Volley drills", "Split-step ladder", "Approach shots", "Slice backhand", "Match simulation", "Footwork cones"], k=random.randint(2, 5)),
            "participants_count": 1 if random.choice([True, False]) else random.randint(2, 6),
            "balls_used": random.randint(20, 120),
            "ball_machine_used": random.choice([False, False, True]),
            "video_analysis": random.choice([False, False, True]),
            "player_rating_before": random.randint(1, 5),
            "player_rating_after": random.choice([None, 2, 3, 4, 5]),
            "homework": random.choice(["", "100 serves daily", "Shadow swings 10 min", "Footwork ladder 3x week", "Wall rally 100 hits", "Watch serve video", "Practice second serve"]),
            "progress_notes": random.choice(["", "Good forehand improvement", "Serve toss more consistent", "Needs better movement", "Backhand still weak", "Ready for match play"]),
            "fee": fee,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "Coach Booking"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "coach_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "next_session_date": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat() if random.choice([False, True]) else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "First lesson", "Tournament preparation", "Junior player", "Needs racket advice", "Working on serve", "Parent watching"]),
        }

    @keyword("Generate Tennis Tournament")
    def generate_tennis_tournament(self, club=None, days_from_now=None, status=None):
        """Generates a tennis tournament with categories, format, entries, schedule, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``club_id``, ``club_name``, ``city``, ``tournament_date``, ``start_time``, ``duration_days``, ``format``, ``categories``, ``categories_count``, ``courts_used``, ``entries_max``, ``entries_count``, ``waitlist_count``, ``entry_fee``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``certificates``, ``ranking_points``, ``sanctioned``, ``sanctioning_body``, ``ball_brand``, ``balls_per_match``, ``referees_count``, ``umpires_count``, ``min_age``, ``skill_level``, ``registration_deadline``, ``spectators_allowed``, ``live_scoring``, ``live_stream``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``winner_name``, ``runner_up_name``, ``results_published``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tennis Tournament |
        """
        club = club or self.generate_tennis_club()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        categories = random.sample(["Men's Singles", "Women's Singles", "Men's Doubles", "Women's Doubles", "Mixed Doubles", "Boys U14", "Girls U14", "Boys U18", "Girls U18", "Junior Beginners", "Open Doubles", "Veterans 40+"], k=random.randint(2, 5))
        entries = random.randint(8, 96)
        fee = round(random.uniform(60, 300), 2)
        return {
            "tournament_id": f"tntn_{secrets.token_hex(4)}",
            "tournament_code": f"TNT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{club.get('name')} {random.choice(['Open Championship', 'Club Cup', 'Riyadh Open', 'Ace Masters', 'Junior Open', 'Grand Prix'])} {day.year}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "14:00", "16:00"]),
            "duration_days": random.choice([1, 2, 3]),
            "format": random.choice(self.TOURNAMENT_FORMATS),
            "categories": categories,
            "categories_count": len(categories),
            "courts_used": random.randint(2, int(club.get("courts_count", 6) or 6)),
            "entries_max": entries * 2,
            "entries_count": entries,
            "waitlist_count": random.randint(0, 20),
            "entry_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(0, 50000), 2),
            "first_prize": round(random.uniform(0, 15000), 2),
            "second_prize": round(random.uniform(0, 7500), 2),
            "third_prize": round(random.uniform(0, 3000), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "certificates": random.choice([True, True, False]),
            "ranking_points": random.choice([0, 100, 250, 500, 1000]),
            "sanctioned": random.choice([False, False, True]),
            "sanctioning_body": random.choice([None, None, "Saudi Tennis Federation", "ITF", "Arab Tennis Association"]),
            "ball_brand": random.choice(["Wilson", "Dunlop", "Head", "Babolat", "Slazenger"]),
            "balls_per_match": random.choice([3, 4, 6]),
            "referees_count": random.randint(1, 8),
            "umpires_count": random.randint(2, 12),
            "min_age": random.choice([8, 10, 12, 14, 16, 18, 35]),
            "skill_level": random.choice(["All levels", "Beginner", "Intermediate", "Advanced", "Open"]),
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoring": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "sponsor": random.choice([None, "Local Sports Store", "Tennis Gear Co.", "Energy Drink Brand"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "winner_name": self._person() if day < date.today() else None,
            "runner_up_name": self._person() if day < date.today() else None,
            "results_published": random.choice([False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 60) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "All levels welcome", "Junior categories popular", "Prize money event", "Ranking points", "Spectators welcome", "Live scoring"]),
        }

    @keyword("Generate Tennis Equipment Rental")
    def generate_tennis_equipment_rental(self, club=None, player=None, item_type=None, status=None):
        """Generates tennis equipment rental with racket/ball machine, condition, deposit, fee and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``item_type`` (default ``None``): Optional item type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``item_type``, ``brand``, ``model``, ``size``, ``serial_number``, ``condition_out``, ``condition_in``, ``rented_at``, ``returned_at``, ``returned``, ``duration_minutes``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``balls_used``, ``late_fee``, ``payment_method``, ``payment_status``, ``currency``, ``staff_name``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tennis Equipment Rental |
        """
        club = club or self.generate_tennis_club()
        player = player or self.generate_tennis_player(city=club.get("city"))
        item_type = item_type or random.choice(["Racket Rental", "Ball Machine", "Ball Can", "Towel", "Locker", "Ball Basket"])
        rented = self._now() - timedelta(minutes=random.randint(30, 180))
        returned = random.choice([False, False, False, True])
        fee_map = {"Racket Rental": random.uniform(25, 60), "Ball Machine": random.uniform(70, 150), "Ball Can": random.uniform(25, 50), "Towel": random.uniform(5, 20), "Locker": random.uniform(10, 25), "Ball Basket": random.uniform(15, 40)}
        fee = round(float(fee_map.get(item_type, 30)), 2)
        deposit = round(random.uniform(0, 300), 2) if "Racket" in item_type or "Machine" in item_type else 0.0
        return {
            "rental_id": f"tnrt_{secrets.token_hex(5)}",
            "rental_number": f"TNR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "item_type": item_type,
            "brand": random.choice(self.RACKET_BRANDS) if "Racket" in item_type else random.choice(["Wilson", "Head", "Gamma", "Prince", "Club Brand"]),
            "model": random.choice(["Pro Staff", "Pure Drive", "Speed MP", "EZONE", "Ball Pro 2000", "Club Rental"]) if "Racket" in item_type or "Machine" in item_type else "Standard",
            "size": random.choice(["G1", "G2", "G3", "G4"]) if "Racket" in item_type else random.choice(["Standard", "Large", "One Size"]),
            "serial_number": f"TN-{secrets.token_hex(4).upper()}",
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "damaged"]),
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 180))) if returned else None,
            "returned": returned,
            "duration_minutes": random.choice([60, 90, 120]) if "Machine" in item_type else None,
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 200), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Broken string", "Grip torn", "Frame scratch", "Missing balls"]),
            "balls_used": random.randint(0, 120) if "Machine" in item_type or "Basket" in item_type or "Ball Can" in item_type else None,
            "late_fee": round(random.uniform(0, 30), 2) if not returned and random.choice([False, True]) else 0.0,
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "staff_name": self._person(),
            "status": status or ("returned" if returned else random.choice(["reserved", "picked_up", "out", "out", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Racket requested by beginner", "Grip size 2", "Ball machine with 60 balls", "Member discount applied", "Returned on time"]),
        }

    @keyword("Generate Tennis Club Membership")
    def generate_tennis_club_membership(self, club=None, player=None, tier=None, status=None):
        """Generates a tennis club membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_court_hours_included``, ``free_court_hours_used``, ``discount_percent``, ``coaching_discount_percent``, ``pro_shop_discount_percent``, ``priority_booking``, ``league_team_included``, ``tournament_discount_percent``, ``guest_passes``, ``free_ball_can_monthly``, ``ball_machine_discount_percent``, ``stringing_discount_percent``, ``locker_included``, ``guest_passes_used``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``Platinum``, ``Family``, ``Junior``, ``Student``, ``Corporate``.

        Example:
        | ${result}= | Generate Tennis Club Membership |
        """
        club = club or self.generate_tennis_club()
        player = player or self.generate_tennis_player(city=club.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 299, "Silver": 499, "Gold": 799, "Platinum": 1299, "Family": 1099, "Junior": 199, "Student": 249, "Corporate": 2499}
        price = round(float(price_map.get(tier, 499)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"tnms_{secrets.token_hex(5)}",
            "membership_number": f"TNM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_court_hours_included": {"Basic": 2, "Silver": 4, "Gold": 8, "Platinum": 999, "Family": 8, "Junior": 4, "Student": 4, "Corporate": 20}.get(tier, 4),
            "free_court_hours_used": random.randint(0, 8),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "Platinum": 20, "Family": 15, "Junior": 10, "Student": 10, "Corporate": 25}.get(tier, 10),
            "coaching_discount_percent": random.choice([0, 10, 15, 20]),
            "pro_shop_discount_percent": random.choice([0, 5, 10, 15]),
            "priority_booking": tier in ("Gold", "Platinum", "Family", "Corporate"),
            "league_team_included": tier in ("Platinum", "Corporate") or random.choice([False, False, True]),
            "tournament_discount_percent": random.choice([0, 10, 15, 20]),
            "guest_passes": random.randint(0, 4),
            "free_ball_can_monthly": random.choice([False, False, True]),
            "ball_machine_discount_percent": random.choice([0, 10, 20]),
            "stringing_discount_percent": random.choice([0, 10, 15]),
            "locker_included": tier in ("Platinum", "Corporate") or random.choice([False, True]),
            "guest_passes_used": random.randint(0, 2),
            "family_members_count": random.randint(2, 4) if tier == "Family" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1600), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves clay courts", "League team member", "Junior academy parent", "VIP member", "Family membership", "Plays doubles regularly"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
