import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BadmintonClubDataGenerator:
    """
    Robot Framework library for badminton-club test data: clubs, courts, players,
    court bookings, coaching sessions, tournaments, equipment rentals and
    memberships.

    Examples:
    | ${club}= | Generate Badminton Club | city=Riyadh |
    | ${court}= | Generate Badminton Court | club=${club} |
    | ${booking}= | Generate Badminton Court Booking | club=${club} | court=${court} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    COURT_TYPES = ["Indoor Wood Court", "Indoor Synthetic Court", "Indoor PVC Court", "Outdoor Court", "Air-Conditioned Court", "Tournament Court", "Training Court", "Multi-Purpose Court", "Junior Court"]
    SKILL_LEVELS = ["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced", "Advanced", "Professional", "Social Player"]
    PLAYER_CATEGORIES = ["Junior", "Youth", "Adult", "Senior", "Masters", "Veteran"]
    SESSION_TYPES = ["Casual Game", "Court Booking", "Coaching Session", "Group Coaching", "Sparring Session", "Tournament Match", "League Match", "Social Night", "Training Camp", "Beginner Clinic"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_play", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    TOURNAMENT_STATUSES = ["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "completed", "cancelled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Student", "Family", "Junior", "Annual Pass"]
    EQUIPMENT_ITEMS = ["Badminton Racket", "Shuttlecocks (Tube)", "Court Shoes", "Grip Tape", "Badminton Net", "Brass Shuttlecocks", "Feather Shuttlecocks", "Knee Support", "Wrist Band", "Sports Bag"]
    RACKET_BRANDS = ["Yonex", "Victor", "Li-Ning", "Babolat", "Carlton", "Wilson", "Kawasaki", "Apacs"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Smash Badminton Club", "Shuttle Zone", "Riyadh Shuttlers", "Ace Badminton Academy", "Feather Sports Club", "Court Kings", "Badminton House", "Net Rally Club"]
    COACH_SPECIALTIES = ["Footwork", "Smash Technique", "Net Play", "Doubles Tactics", "Singles Strategy", "Junior Development", "Physical Conditioning", "Serve & Return", "Mental Game", "Defense"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BadmintonClubDataGenerator.FIRST_NAMES)} {random.choice(BadmintonClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Badminton Club Court Types")
    def get_badminton_club_court_types(self):
        """Returns supported badminton court types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Badminton Club Court Types |
        """
        return list(self.COURT_TYPES)

    @keyword("Get Badminton Skill Levels")
    def get_badminton_skill_levels(self):
        """Returns supported badminton skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Badminton Skill Levels |
        """
        return list(self.SKILL_LEVELS)

    @keyword("Generate Badminton Club")
    def generate_badminton_club(self, name=None, city=None, status=None):
        """Generates a badminton club with courts, facilities, coaching, pricing, programs and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``manager_name``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``area_sqm``, ``courts_count``, ``court_types``, ``indoor_courts``, ``outdoor_courts``, ``air_conditioned``, ``lighting``, ``ceiling_height_m``, ``court_surface_brand``, ``changerooms``, ``showers``, ``lockers``, ``cafe``, ``pro_shop``, ``equipment_rental``, ``prayer_room``, ``seating_capacity``, ``parking_spaces``, ``wheelchair_accessible``, ``coaches_count``, ``coaching_programs``, ``junior_academy``, ``ladies_sessions``, ``social_nights``, ``league_teams``, ``tournaments_per_year``, ``peak_hour_rate``, ``off_peak_rate``, ``monthly_membership_price``, ``coaching_hourly_rate``, ``shuttlecock_tube_price``, ``racket_rental_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``members_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Badminton Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        courts = random.randint(2, 20)
        return {
            "club_id": f"bmcl_{secrets.token_hex(4)}",
            "club_code": f"BC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@badminton.example.sa",
            "website": f"https://www.badminton_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2010, 2024),
            "area_sqm": round(random.uniform(800, 6000), 1),
            "courts_count": courts,
            "court_types": random.sample(self.COURT_TYPES, k=random.randint(3, 6)),
            "indoor_courts": random.randint(max(1, courts // 2), courts),
            "outdoor_courts": random.randint(0, max(1, courts // 3)),
            "air_conditioned": random.choice([True, True, False]),
            "lighting": random.choice(["LED sports lighting", "Floodlights", "Standard", "Tournament lighting"]),
            "ceiling_height_m": random.choice([7, 8, 9, 10, 12]),
            "court_surface_brand": random.choice(["Yonex", "Victor", "Gerflor", "Taraflex", "Local Professional"]),
            "changerooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "lockers": random.randint(0, 160),
            "cafe": random.choice([True, True, False]),
            "pro_shop": random.choice([True, True, False]),
            "equipment_rental": random.choice([True, True, False]),
            "prayer_room": random.choice([True, True, False]),
            "seating_capacity": random.randint(20, 400),
            "parking_spaces": random.randint(10, 250),
            "wheelchair_accessible": random.choice([True, True, False]),
            "coaches_count": random.randint(1, 12),
            "coaching_programs": random.sample(self.COACH_SPECIALTIES, k=random.randint(3, 7)),
            "junior_academy": random.choice([True, True, False]),
            "ladies_sessions": random.choice([True, True, False]),
            "social_nights": random.choice([True, True, False]),
            "league_teams": random.randint(0, 6),
            "tournaments_per_year": random.randint(0, 12),
            "peak_hour_rate": round(random.uniform(80, 220), 2),
            "off_peak_rate": round(random.uniform(45, 120), 2),
            "monthly_membership_price": round(random.uniform(250, 900), 2),
            "coaching_hourly_rate": round(random.uniform(120, 350), 2),
            "shuttlecock_tube_price": round(random.uniform(45, 150), 2),
            "racket_rental_price": round(random.uniform(15, 50), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "members_count": random.randint(30, 1200),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "opening_hours": random.choice(["06:00-23:00", "07:00-23:00", "06:00-00:00", "08:00-23:00", "06:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Excellent courts", "Strong junior academy", "Friendly community", "Great coaches", "Ladies sessions available", "Tournament venue"]),
        }

    @keyword("Generate Badminton Court")
    def generate_badminton_court(self, club=None, court_type=None, status=None):
        """Generates a badminton court with surface, dimensions, lighting, nets, conditions, rates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``court_type`` (default ``None``): Optional court type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``court_id``, ``court_code``, ``court_number``, ``court_name``, ``court_type``, ``club_id``, ``club_name``, ``city``, ``indoor``, ``air_conditioned``, ``surface``, ``surface_condition``, ``length_m``, ``width_m``, ``ceiling_height_m``, ``net_brand``, ``net_height_center_cm``, ``net_height_post_cm``, ``net_condition``, ``line_markings_visible``, ``lighting_lux``, ``lighting_type``, ``glare_level``, ``floor_grip``, ``drainage``, ``wind_effect``, ``spectator_seating``, ``bench_available``, ``scoreboard``, ``clock_available``, ``shuttlecock_holder``, ``training_equipment``, ``peak_hour_rate``, ``off_peak_rate``, ``coaching_allowed``, ``tournament_grade``, ``last_inspected_date``, ``next_maintenance_date``, ``maintenance_required``, ``maintenance_notes``, ``reserved_now``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Badminton Court |
        """
        club = club or self.generate_badminton_club()
        court_type = court_type or random.choice(club.get("court_types", self.COURT_TYPES))
        if court_type not in self.COURT_TYPES:
            court_type = "Indoor Synthetic Court"
        number = random.randint(1, int(club.get("courts_count", 8) or 8))
        return {
            "court_id": f"bmct_{secrets.token_hex(4)}",
            "court_code": f"CT-{number:02d}",
            "court_number": number,
            "court_name": f"Court {number}",
            "court_type": court_type,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "indoor": "Outdoor" not in court_type,
            "air_conditioned": bool(club.get("air_conditioned", False)) if "Indoor" in court_type else False,
            "surface": random.choice(["Wood", "PVC", "Synthetic", "Vinyl", "Acrylic", "Mat"]),
            "surface_condition": random.choice(["excellent", "excellent", "good", "good", "fair", "needs_maintenance"]),
            "length_m": round(random.uniform(13.2, 13.4), 2),
            "width_m": random.choice([6.1, 6.1, 6.2, 6.3]),
            "ceiling_height_m": round(random.uniform(7.5, 12.0), 1) if "Indoor" in court_type else None,
            "net_brand": random.choice(["Yonex", "Victor", "Li-Ning", "Babolat", "Generic"]),
            "net_height_center_cm": random.choice([152, 152, 153, 154]),
            "net_height_post_cm": random.choice([155, 155, 156]),
            "net_condition": random.choice(["good", "good", "tight", "loose", "needs_replacement"]),
            "line_markings_visible": random.choice([True, True, True, False]),
            "lighting_lux": random.randint(300, 1200) if "Indoor" in court_type else None,
            "lighting_type": random.choice(["LED sports", "LED panel", "Floodlight", "Natural", "Mixed"]),
            "glare_level": random.choice(["low", "low", "medium", "high"]),
            "floor_grip": random.choice(["good", "good", "excellent", "slippery"]),
            "drainage": "Outdoor" in court_type or random.choice([False, True]),
            "wind_effect": "Outdoor" in court_type or random.choice([False, False, True]),
            "spectator_seating": random.choice([True, True, False]),
            "bench_available": random.choice([True, True, False]),
            "scoreboard": random.choice([True, False]),
            "clock_available": random.choice([True, True, False]),
            "shuttlecock_holder": random.choice([True, True, False]),
            "training_equipment": random.sample(["Cones", "Agility ladder", "Resistance bands", "Shuttlecock feeder", "Shadow drill markers", "Footwork ladder"], k=random.randint(0, 3)),
            "peak_hour_rate": round(float(club.get("peak_hour_rate", 120)) * random.uniform(0.95, 1.15), 2),
            "off_peak_rate": round(float(club.get("off_peak_rate", 70)) * random.uniform(0.95, 1.15), 2),
            "coaching_allowed": random.choice([True, True, False]),
            "tournament_grade": random.choice([False, True]) if "Tournament" in court_type else False,
            "last_inspected_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 45))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Net tension low", "Surface wear at baseline", "Light flicker", "Line paint fading"]),
            "reserved_now": random.choice([False, False, False, True]),
            "status": status or random.choice(["available", "available", "available", "available", "occupied", "reserved", "maintenance", "closed"]),
            "notes": random.choice(["", "Great lighting", "Tournament standard", "Centre court", "Good for beginners", "Near cafe", "New court surface"]),
        }

    @keyword("Generate Badminton Player")
    def generate_badminton_player(self, name=None, skill_level=None, city=None, status=None):
        """Generates a badminton player with level, playing style, equipment, rankings, history and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``category``, ``phone``, ``email``, ``city``, ``district``, ``skill_level``, ``years_playing``, ``preferred_discipline``, ``playing_style``, ``dominant_hand``, ``preferred_shuttle``, ``racket_brand``, ``racket_model``, ``racket_weight``, ``grip_size``, ``string_tension_lbs``, ``shoe_size_eu``, ``owns_equipment``, ``club_member``, ``membership_tier``, ``favorite_player``, ``ranking_points``, ``local_ranking``, ``matches_played``, ``matches_won``, ``win_rate_percent``, ``sessions_per_week``, ``preferred_days``, ``preferred_time``, ``coaching_enrolled``, ``favorite_coach``, ``injuries``, ``loyalty_points``, ``rating``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Badminton Player |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.SKILL_LEVELS)
        if skill_level not in self.SKILL_LEVELS:
            skill_level = "Intermediate"
        city = city or random.choice(self.CITIES)
        age = random.randint(8, 68)
        return {
            "player_id": f"bmpl_{secrets.token_hex(4)}",
            "player_number": f"BP-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "category": random.choice(self.PLAYER_CATEGORIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"player_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "skill_level": skill_level,
            "years_playing": random.randint(0, 30),
            "preferred_discipline": random.choice(["Singles", "Doubles", "Mixed Doubles", "Both Singles & Doubles"]),
            "playing_style": random.choice(["Attacking", "Defensive", "All-round", "Net specialist", "Smash heavy", "Control player", "Fast attacker"]),
            "dominant_hand": random.choice(["Right", "Right", "Right", "Left"]),
            "preferred_shuttle": random.choice(["Feather", "Feather", "Nylon", "Plastic"]),
            "racket_brand": random.choice(self.RACKET_BRANDS),
            "racket_model": random.choice(["Astrox 88D", "Arcsaber 11", "Thruster K", "Aerus Z", "Blade 900", "Aerosensa", "Z-Speed"]),
            "racket_weight": random.choice(["3U", "4U", "5U", "6U"]),
            "grip_size": random.choice(["G4", "G5", "G6"]),
            "string_tension_lbs": random.randint(20, 32),
            "shoe_size_eu": random.randint(35, 47),
            "owns_equipment": random.choice([True, True, False]),
            "club_member": random.choice([True, True, False]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "favorite_player": random.choice(["Lin Dan", "Lee Chong Wei", "Viktor Axelsen", "Tai Tzu-ying", "Chen Long", "Kento Momota", "PV Sindhu", "Carolina Marin"]),
            "ranking_points": random.randint(0, 12000) if skill_level in ("Advanced", "Professional") else random.randint(0, 1500),
            "local_ranking": random.randint(1, 200) if random.choice([False, True]) else None,
            "matches_played": random.randint(0, 800),
            "matches_won": random.randint(0, 600),
            "win_rate_percent": round(random.uniform(20, 85), 1),
            "sessions_per_week": random.randint(1, 7),
            "preferred_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(1, 4)),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Late Night", "Weekend"]),
            "coaching_enrolled": random.choice([False, False, True]),
            "favorite_coach": self._person() if random.choice([False, True]) else None,
            "injuries": random.sample(["None", "None", "None", "Knee pain", "Shoulder strain", "Ankle sprain", "Wrist pain", "Back pain"], k=random.randint(1, 2)),
            "loyalty_points": random.randint(0, 4000),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Tournament", "School", "Online Booking"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Strong smasher", "Loves doubles", "Training for tournament", "Junior academy", "Plays evenings", "Needs footwork coaching"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Badminton Court Booking")
    def generate_badminton_court_booking(self, club=None, court=None, player=None, session_type=None, days_from_now=None, status=None):
        """Generates a badminton court booking with schedule, players, court, pricing, payment and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``club_id``, ``club_name``, ``city``, ``court_id``, ``court_number``, ``court_type``, ``player_id``, ``player_name``, ``player_phone``, ``session_type``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``peak_hour``, ``players_count``, ``players_names``, ``discipline``, ``level_required``, ``shuttle_type``, ``shuttlecocks_needed``, ``bring_shuttlecocks``, ``racket_rental_count``, ``equipment``, ``equipment_total``, ``court_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``member_booking``, ``coach_requested``, ``sparring_partner_needed``, ``scoreboard_requested``, ``lighting_requested``, ``checked_in``, ``checked_in_at``, ``no_show_fee``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Badminton Court Booking |
        """
        club = club or self.generate_badminton_club()
        court = court or self.generate_badminton_court(club)
        player = player or self.generate_badminton_player(city=club.get("city"))
        session_type = session_type or random.choice(self.SESSION_TYPES)
        if session_type not in self.SESSION_TYPES:
            session_type = "Court Booking"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(6, 22)
        duration = random.choice([60, 60, 90, 120])
        players_count = 2 if session_type in ("Casual Game", "Court Booking", "Singles Match") else random.randint(2, 6)
        peak = 17 <= hour <= 22
        rate = float(court.get("peak_hour_rate" if peak else "off_peak_rate", 120))
        court_fee = round(rate * (duration / 60.0), 2)
        equipment = []
        for desc, cost in random.sample([("Racket rental", 30), ("Shuttlecocks tube", 80), ("Court shoes rental", 25), ("Grip tape", 15), ("Coaching add-on", 150)], k=random.randint(0, 3)):
            equipment.append({"description": desc, "price": float(cost)})
        equipment_total = round(sum(e["price"] for e in equipment), 2)
        subtotal = round(court_fee + equipment_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "booking_id": f"bmbk_{secrets.token_hex(5)}",
            "booking_reference": f"BMB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "court_id": court.get("court_id"),
            "court_number": court.get("court_number"),
            "court_type": court.get("court_type"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "player_phone": player.get("phone"),
            "session_type": session_type,
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "peak_hour": peak,
            "players_count": players_count,
            "players_names": [self._person() for _ in range(max(0, players_count - 1))],
            "discipline": random.choice(["Singles", "Doubles", "Mixed Doubles"]),
            "level_required": random.choice(self.SKILL_LEVELS),
            "shuttle_type": random.choice(["Feather", "Nylon", "Plastic"]),
            "shuttlecocks_needed": random.randint(1, 6),
            "bring_shuttlecocks": random.choice([True, True, False]),
            "racket_rental_count": random.randint(0, 2),
            "equipment": equipment,
            "equipment_total": equipment_total,
            "court_fee": court_fee,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "PLAY10", "MEMBER15", "JUNIOR20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "WhatsApp", "Club Member Portal"]),
            "member_booking": player.get("club_member", False),
            "coach_requested": random.choice([False, False, True]) if session_type in ("Coaching Session", "Group Coaching", "Training Camp", "Beginner Clinic") else False,
            "sparring_partner_needed": random.choice([False, False, True]),
            "scoreboard_requested": random.choice([False, False, True]),
            "lighting_requested": random.choice([False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 45))) if day <= date.today() and random.choice([False, True]) else None,
            "no_show_fee": round(total * 0.5, 2) if random.choice([False, False, True]) else 0.0,
            "notes": random.choice(["", "Regular doubles group", "Needs racket rental", "First time at club", "Tournament practice", "Bring own shuttles", "Prefers court near entrance"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Badminton Coaching Session")
    def generate_badminton_coaching_session(self, club=None, player=None, coach=None, specialty=None, days_from_now=None, status=None):
        """Generates a badminton coaching session with coach, focus, drills, schedule, pricing and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``player_level``, ``coach_id``, ``coach_name``, ``coach_specialty``, ``coach_certification``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``focus_area``, ``focus_points``, ``drills``, ``participants_count``, ``player_rating_before``, ``player_rating_after``, ``homework_assigned``, ``video_analysis``, ``equipment_provided``, ``shuttlecocks_used``, ``coach_feedback``, ``cancellation_notice_hours``, ``fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``attended``, ``coach_notes``, ``next_session_date``, ``status``.

        Example:
        | ${result}= | Generate Badminton Coaching Session |
        """
        club = club or self.generate_badminton_club()
        player = player or self.generate_badminton_player(city=club.get("city"))
        coach = coach or {"coach_id": f"bmch_{secrets.token_hex(3)}", "name": self._person(), "specialty": random.choice(self.COACH_SPECIALTIES), "hourly_rate": round(random.uniform(120, 350), 2), "certification": random.choice(["BWF Level 1", "BWF Level 2", "National Coach", "Junior Coach", "Fitness Coach"])}
        specialty = specialty or coach.get("specialty", random.choice(self.COACH_SPECIALTIES))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(7, 21)
        duration = random.choice([45, 60, 60, 90, 120])
        rate = float(coach.get("hourly_rate", 180) or 180)
        fee = round(rate * (duration / 60.0), 2)
        vat = round(fee * 0.15, 2)
        total = round(fee + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "session_id": f"bmcs_{secrets.token_hex(5)}",
            "session_number": f"CO-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "player_level": player.get("skill_level"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "coach_specialty": specialty,
            "coach_certification": coach.get("certification", random.choice(["BWF Level 1", "BWF Level 2", "National Coach"])),
            "session_type": random.choice(["One-on-One Coaching", "Group Coaching", "Junior Coaching", "Doubles Coaching", "Footwork Clinic", "Smash Clinic", "Assessment Session"]),
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "focus_area": specialty,
            "focus_points": random.sample(["Footwork", "Smash Technique", "Net Play", "Doubles Tactics", "Singles Strategy", "Serve & Return", "Defense", "Physical Conditioning", "Mental Game"], k=random.randint(2, 4)),
            "drills": random.sample(["Shadow footwork", "Multi-shuttle feeding", "Net kill drills", "Smash consistency", "Drop shot control", "Defense lifts", "Half-court singles", "Rally patterns", "Agility ladder", "Reaction drills"], k=random.randint(2, 5)),
            "participants_count": random.randint(1, 6),
            "player_rating_before": random.randint(1, 5),
            "player_rating_after": random.choice([None, 2, 3, 4, 5]),
            "homework_assigned": random.choice(["", "Shadow footwork 10 min daily", "Skipping 15 min daily", "Wall hitting 100 reps", "Smash drills 3x week", "Stretch routine nightly"]),
            "video_analysis": random.choice([False, False, True]),
            "equipment_provided": random.choice([True, True, False]),
            "shuttlecocks_used": random.randint(2, 8),
            "coach_feedback": random.choice(["", "Good progress on footwork", "Needs faster recovery", "Smash technique improving", "Focus on net control", "Great attitude"]),
            "cancellation_notice_hours": random.choice([0, 12, 24, 48]),
            "fee": fee,
            "discount": round(fee * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "WhatsApp", "Coach Booking"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "coach_notes": random.choice(["", "Player improving quickly", "Needs more repetition", "Excellent footwork", "Work on backhand", "Ready for match play"]),
            "next_session_date": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat() if random.choice([False, True]) else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
        }

    @keyword("Generate Badminton Tournament")
    def generate_badminton_tournament(self, club=None, days_from_now=None, status=None):
        """Generates a badminton tournament with categories, format, schedule, entries, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``club_id``, ``club_name``, ``city``, ``tournament_date``, ``start_time``, ``end_time``, ``duration_hours``, ``format``, ``categories``, ``categories_count``, ``courts_used``, ``max_entries``, ``entries_count``, ``waiting_list_count``, ``entry_fee``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``certificates``, ``shuttle_type``, ``shuttle_brand``, ``ranking_points``, ``sanctioned``, ``sanctioning_body``, ``min_age``, ``skill_level``, ``referees_count``, ``umpires_count``, ``volunteers_count``, ``registration_deadline``, ``checkin_minutes_before``, ``spectators_allowed``, ``live_scoring``, ``live_stream``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``results_published``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Badminton Tournament |
        """
        club = club or self.generate_badminton_club()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        categories = random.sample(["Men's Singles", "Women's Singles", "Men's Doubles", "Women's Doubles", "Mixed Doubles", "Junior U13", "Junior U17", "Masters 40+", "Beginner's Bracket", "Open Category"], k=random.randint(2, 5))
        entries = random.randint(8, 96)
        fee = round(random.uniform(50, 250), 2)
        return {
            "tournament_id": f"bmtn_{secrets.token_hex(4)}",
            "tournament_code": f"BMT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{club.get('name')} {random.choice(['Open Championship', 'Club Cup', 'Summer Smash', 'Riyadh Open', 'Shuttle Cup', 'Masters Open', 'Junior Open'])} {day.year}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "14:00", "16:00"]),
            "end_time": random.choice(["18:00", "20:00", "21:00", "22:00"]),
            "duration_hours": random.choice([6, 8, 10, 12]),
            "format": random.choice(["Single Elimination", "Double Elimination", "Round Robin + Knockout", "Group Stage + Finals", "Team Event", "Ladder", "King of the Court"]),
            "categories": categories,
            "categories_count": len(categories),
            "courts_used": random.randint(2, int(club.get("courts_count", 6) or 6)),
            "max_entries": random.choice([32, 48, 64, 96, 128]),
            "entries_count": entries,
            "waiting_list_count": random.randint(0, 15),
            "entry_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(0, 30000), 2),
            "first_prize": round(random.uniform(0, 10000), 2),
            "second_prize": round(random.uniform(0, 5000), 2),
            "third_prize": round(random.uniform(0, 2500), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "certificates": random.choice([True, True, False]),
            "shuttle_type": random.choice(["Feather", "Feather", "Nylon"]),
            "shuttle_brand": random.choice(["Yonex", "Victor", "Li-Ning", "Babolat"]),
            "ranking_points": random.choice([0, 100, 250, 500, 1000, 2000]),
            "sanctioned": random.choice([False, False, True]),
            "sanctioning_body": random.choice([None, None, "National Badminton Federation", "Regional Association"]),
            "min_age": random.choice([8, 10, 12, 16, 18, 35]),
            "skill_level": random.choice(["All levels", "Beginner", "Intermediate", "Advanced", "Professional"]),
            "referees_count": random.randint(2, 12),
            "umpires_count": random.randint(2, 20),
            "volunteers_count": random.randint(2, 20),
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "checkin_minutes_before": random.choice([15, 30, 45, 60]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoring": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "sponsor": random.choice(["Yonex", "Victor", "Local Sports Store", "Energy Drink Brand", "Telecom Partner", "None"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "results_published": random.choice([False, False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 60) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(self.TOURNAMENT_STATUSES)),
            "notes": random.choice(["", "Strong field expected", "Beginner bracket available", "Live scoring on app", "Junior categories popular", "National ranking event"]),
        }

    @keyword("Generate Badminton Equipment Rental")
    def generate_badminton_equipment_rental(self, club=None, player=None, equipment_type=None, days=1, status=None):
        """Generates a badminton equipment rental with item, brand, condition, deposit, fees and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``days`` (default ``1``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``equipment_type``, ``brand``, ``model``, ``serial_number``, ``size``, ``rental_date``, ``due_date``, ``return_date``, ``days``, ``daily_rate``, ``rental_fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``condition_out``, ``condition_in``, ``damage_fee``, ``damage_notes``, ``late_fee``, ``currency``, ``payment_method``, ``payment_status``, ``returned``, ``sanitized``, ``staff_name``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Badminton Equipment Rental |
        """
        club = club or self.generate_badminton_club()
        player = player or self.generate_badminton_player(city=club.get("city"))
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_ITEMS)
        if equipment_type not in self.EQUIPMENT_ITEMS:
            equipment_type = "Badminton Racket"
        rent_date = date.today() - timedelta(days=random.randint(0, 2))
        daily = 30.0 if "Racket" in equipment_type else 25.0 if "Shoe" in equipment_type else 80.0 if "Shuttle" in equipment_type else 15.0
        fee = round(daily * int(days), 2)
        deposit = round(random.uniform(0, 200), 2)
        returned = random.choice([False, False, False, True])
        return {
            "rental_id": f"bmrt_{secrets.token_hex(5)}",
            "rental_number": f"BMR-{rent_date.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "equipment_type": equipment_type,
            "brand": random.choice(self.RACKET_BRANDS) if equipment_type == "Badminton Racket" else random.choice(["Yonex", "Victor", "Li-Ning", "Generic"]),
            "model": random.choice(["Astrox 88D", "Arcsaber 11", "Thruster K", "Aerus Z", "Blade 900", "Aerosensa", "Club Rental"]) if equipment_type == "Badminton Racket" else "Club Standard",
            "serial_number": f"BM-{secrets.token_hex(4).upper()}",
            "size": random.choice(["G4", "G5", "G6"]) if equipment_type == "Badminton Racket" else random.choice(["S", "M", "L", "XL", "38", "40", "42", "44"]),
            "rental_date": rent_date.isoformat(),
            "due_date": (rent_date + timedelta(days=int(days))).isoformat(),
            "return_date": (rent_date + timedelta(days=int(days))).isoformat() if returned else None,
            "days": int(days),
            "daily_rate": daily,
            "rental_fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "worn", "damaged"]),
            "damage_fee": round(random.uniform(0, 150), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Broken string", "Grip torn", "Scratch on frame", "Sole separating"]),
            "late_fee": round(random.uniform(0, 40), 2) if not returned and random.choice([False, True]) else 0.0,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "pending", "refunded"]),
            "returned": returned,
            "sanitized": random.choice([True, True, False]),
            "staff_name": self._person(),
            "notes": random.choice(["", "Grip replaced", "String tension checked", "Returned next day", "Deposit held", "Customer bought own racket after"]),
            "status": status or ("returned" if returned else random.choice(["reserved", "picked_up", "out", "out", "overdue", "damaged", "cancelled"])),
        }

    @keyword("Generate Badminton Membership")
    def generate_badminton_membership(self, club=None, player=None, tier=None, status=None):
        """Generates a badminton club membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``discount_percent``, ``free_booking_hours_monthly``, ``free_booking_hours_used``, ``priority_booking``, ``free_racket_rental``, ``free_shuttle_loan``, ``free_coaching_trial``, ``free_guest_passes``, ``tournament_discount_percent``, ``coaching_discount_percent``, ``pro_shop_discount_percent``, ``locker_included``, ``guest_booking_allowed``, ``junior_academy_access``, ``ladies_session_access``, ``birthday_perk``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Student``, ``Family``, ``Junior``, ``Annual Pass``.

        Example:
        | ${result}= | Generate Badminton Membership |
        """
        club = club or self.generate_badminton_club()
        player = player or self.generate_badminton_player(city=club.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 299, "Silver": 499, "Gold": 799, "VIP": 1499, "Student": 199, "Family": 999, "Junior": 249, "Annual Pass": 2999}
        price = round(float(price_map.get(tier, 499)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"bmms_{secrets.token_hex(5)}",
            "membership_number": f"BMM-{random.randint(100000, 999999)}",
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
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Student": 10, "Family": 15, "Junior": 10, "Annual Pass": 25}.get(tier, 10),
            "free_booking_hours_monthly": {"Basic": 2, "Silver": 4, "Gold": 8, "VIP": 999, "Student": 4, "Family": 8, "Junior": 4, "Annual Pass": 999}.get(tier, 4),
            "free_booking_hours_used": random.randint(0, 8),
            "priority_booking": tier in ("Gold", "VIP", "Family", "Annual Pass"),
            "free_racket_rental": tier in ("Gold", "VIP", "Annual Pass") or random.choice([False, True]),
            "free_shuttle_loan": tier in ("VIP", "Annual Pass") or random.choice([False, False, True]),
            "free_coaching_trial": random.choice([True, True, False]),
            "free_guest_passes": random.randint(0, 4),
            "tournament_discount_percent": random.choice([0, 10, 15, 20]),
            "coaching_discount_percent": random.choice([0, 10, 15, 20]),
            "pro_shop_discount_percent": random.choice([0, 5, 10]),
            "locker_included": tier in ("Gold", "VIP", "Annual Pass") or random.choice([False, True]),
            "guest_booking_allowed": random.choice([True, True, False]),
            "junior_academy_access": tier in ("Junior", "Family") or random.choice([False, True]),
            "ladies_session_access": random.choice([True, True, False]),
            "birthday_perk": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1500), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Plays doubles weekly", "Junior academy parent", "Loves tournaments", "VIP member", "Family membership", "Annual pass holder"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
