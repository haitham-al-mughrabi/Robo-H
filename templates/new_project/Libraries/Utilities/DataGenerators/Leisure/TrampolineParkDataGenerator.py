import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TrampolineParkDataGenerator:
    """
    Robot Framework library for trampoline-park test data: parks, zones, jumpers,
    session bookings, safety waivers, party bookings, memberships and incidents.

    Examples:
    | ${park}= | Generate Trampoline Park | city=Riyadh |
    | ${zone}= | Generate Trampoline Zone | park=${park} |
    | ${booking}= | Generate Trampoline Session Booking | park=${park} | jumper=${jumper} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ACTIVITIES = ["Free Jump", "Dodgeball", "Basketball Slam", "Foam Pit", "Ninja Course", "Kids Zone", "Tumble Track", "Climbing Wall", "Wipeout", "Battle Beam", "Aerial Silks", "Trapeze", "Obstacle Course", "Glow Jump", "Toddler Time", "Fitness Jump", "Birthday Party", "Summer Camp"]
    ZONE_TYPES = ["Open Jump Zone", "Dodgeball Court", "Basketball Courts", "Foam Pit Zone", "Ninja Warrior Course", "Kids Soft Play", "Toddler Zone", "Tumble Track", "Battle Beam", "Climbing Wall", "Slam Dunk Zone", "Birthday Party Zone", "Glow Zone", "Fitness Zone"]
    JUMPER_TYPES = ["Adult", "Teen", "Child", "Toddler", "Senior", "Family Group", "School Group", "Corporate Group"]
    SESSION_TYPES = ["Open Jump", "Toddler Time", "Glow Jump", "Family Session", "Group Session", "Birthday Party", "Ninja Class", "Fitness Jump", "School Trip", "Corporate Event", "Private Hire", "Camp"]
    WAIVER_STATUSES = ["pending", "signed", "signed", "signed", "expired", "declined"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "active", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Unlimited", "Toddler"]
    INCIDENT_TYPES = ["Minor Bounce", "Twisted Ankle", "Sprain", "Fall", "Collision", "Equipment Issue", "Rule Violation", "Lost Item", "Medical Emergency", "Other"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    KID_NAMES = ["Layan", "Abdullah", "Maha", "Yousef", "Jana", "Mohammed", "Aseel", "Ziad", "Rayan", "Tala", "Fahad", "Leen"]
    PARK_NAMES = ["Jump Zone", "Sky High Trampoline Park", "Bounce Kingdom", "Air Time Park", "Flip Out", "Jumpify", "Fly High", "The Bounce House"]
    SOCK_COLORS = ["Orange", "Blue", "Green", "Pink", "Yellow", "Red", "Black", "Purple"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TrampolineParkDataGenerator.FIRST_NAMES)} {random.choice(TrampolineParkDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _kid_name():
        return f"{random.choice(TrampolineParkDataGenerator.KID_NAMES)} {random.choice(TrampolineParkDataGenerator.LAST_NAMES)}"

    @keyword("Get Trampoline Park Activities")
    def get_trampoline_park_activities(self):
        """Returns supported trampoline park activities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Trampoline Park Activities |
        """
        return list(self.ACTIVITIES)

    @keyword("Get Trampoline Park Zones")
    def get_trampoline_park_zones(self):
        """Returns supported trampoline park zone types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Trampoline Park Zones |
        """
        return list(self.ZONE_TYPES)

    @keyword("Generate Trampoline Park")
    def generate_trampoline_park(self, name=None, city=None, status=None):
        """Generates a trampoline park with zones, activities, pricing, safety features, capacity and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``park_id``, ``park_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``max_capacity``, ``zones_count``, ``zones``, ``activities``, ``trampoline_count``, ``dodgeball_courts``, ``basketball_courts``, ``foam_pit``, ``foam_pit_depth_m``, ``ninja_course``, ``kids_zone``, ``toddler_zone``, ``climbing_wall``, ``battle_beam``, ``tumble_tracks``, ``glow_zone``, ``party_rooms``, ``party_room_capacity``, ``cafe``, ``restaurant``, ``lockers``, ``locker_count``, ``courtside_seating``, ``wifi``, ``shoe_rental_available``, ``grip_socks_required``, ``grip_socks_price``, ``grip_socks_colors``, ``session_length_minutes``, ``jump_price_per_hour``, ``toddler_price``, ``family_package_price``, ``party_package_price``, ``membership_monthly_price``, ``currency``, ``waiver_required``, ``digital_waiver``, ``trained_court_monitors``, ``first_aid_room``, ``defibrillator_on_site``, ``cctv``, ``soft_play_area``, ``air_conditioned``, ``parking_spaces``, ``wheelchair_accessible``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Trampoline Park |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.PARK_NAMES)} {city}"
        capacity = random.randint(80, 500)
        return {
            "park_id": f"tmpk_{secrets.token_hex(4)}",
            "park_code": f"TP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@trampoline.example.sa",
            "website": f"https://www.trampoline_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@jump_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2015, 2025),
            "area_sqm": round(random.uniform(1000, 9000), 1),
            "max_capacity": capacity,
            "zones_count": random.randint(4, 14),
            "zones": random.sample(self.ZONE_TYPES, k=random.randint(5, 10)),
            "activities": random.sample(self.ACTIVITIES, k=random.randint(8, 15)),
            "trampoline_count": random.randint(20, 160),
            "dodgeball_courts": random.randint(0, 3),
            "basketball_courts": random.randint(0, 4),
            "foam_pit": random.choice([True, True, True, False]),
            "foam_pit_depth_m": round(random.uniform(0.8, 1.5), 1) if random.choice([False, True]) else None,
            "ninja_course": random.choice([True, True, False]),
            "kids_zone": random.choice([True, True, True, False]),
            "toddler_zone": random.choice([True, True, False]),
            "climbing_wall": random.choice([False, False, True]),
            "battle_beam": random.choice([False, True]),
            "tumble_tracks": random.randint(0, 4),
            "glow_zone": random.choice([False, False, True]),
            "party_rooms": random.randint(0, 10),
            "party_room_capacity": random.choice([10, 15, 20, 25, 30, 40]),
            "cafe": random.choice([True, True, False]),
            "restaurant": random.choice([False, False, True]),
            "lockers": random.choice([True, True, False]),
            "locker_count": random.randint(0, 120),
            "courtside_seating": random.choice([True, True, False]),
            "wifi": random.choice([True, True, False]),
            "shoe_rental_available": False,
            "grip_socks_required": True,
            "grip_socks_price": round(random.uniform(10, 30), 2),
            "grip_socks_colors": random.sample(self.SOCK_COLORS, k=random.randint(2, 5)),
            "session_length_minutes": random.choice([60, 90, 120, 180]),
            "jump_price_per_hour": round(random.uniform(35, 90), 2),
            "toddler_price": round(random.uniform(25, 55), 2),
            "family_package_price": round(random.uniform(120, 350), 2),
            "party_package_price": round(random.uniform(600, 2500), 2),
            "membership_monthly_price": round(random.uniform(199, 699), 2),
            "currency": "SAR",
            "waiver_required": True,
            "digital_waiver": random.choice([True, True, False]),
            "trained_court_monitors": random.randint(3, 30),
            "first_aid_room": random.choice([True, True, False]),
            "defibrillator_on_site": random.choice([True, True, False]),
            "cctv": random.choice([True, True, False]),
            "soft_play_area": random.choice([True, False]),
            "air_conditioned": True,
            "parking_spaces": random.randint(20, 400),
            "wheelchair_accessible": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "staff_count": random.randint(12, 120),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 4000),
            "opening_hours": random.choice(["10:00-23:00", "10:00-00:00", "09:00-22:00", "11:00-23:00", "12:00-00:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Family favorite", "Great birthday parties", "Large ninja course", "Toddler mornings", "Glow jump weekends", "New foam pit"]),
        }

    @keyword("Generate Trampoline Zone")
    def generate_trampoline_zone(self, park=None, zone_type=None, status=None):
        """Generates a trampoline park zone with capacity, equipment, rules, supervision and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``zone_id``, ``zone_code``, ``name``, ``zone_type``, ``park_id``, ``park_name``, ``city``, ``area_sqm``, ``capacity``, ``trampoline_count``, ``equipment``, ``mat_count``, ``safety_netting``, ``foam_pit_depth_m``, ``min_age``, ``max_age``, ``max_weight_kg``, ``jumpers_per_trampoline``, ``supervision_required``, ``court_monitor_present``, ``height_requirement_cm``, ``socks_required``, ``waiver_required``, ``time_limit_minutes``, ``max_session_capacity``, ``lighting``, ``music``, ``rules``, ``temperature_controlled``, ``accessible``, ``last_inspection_date``, ``next_inspection_date``, ``inspection_passed``, ``capacity_remaining``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Trampoline Zone |
        """
        park = park or self.generate_trampoline_park()
        zone_type = zone_type or random.choice(park.get("zones", self.ZONE_TYPES))
        if zone_type not in self.ZONE_TYPES:
            zone_type = "Open Jump Zone"
        min_age = 3 if "Toddler" in zone_type or "Kids" in zone_type else random.choice([4, 5, 6, 7, 8, 10])
        max_age = 6 if "Toddler" in zone_type or "Kids" in zone_type else random.choice([12, 14, 16, 99])
        return {
            "zone_id": f"tmzn_{secrets.token_hex(4)}",
            "zone_code": f"ZN-{random.randint(1, 99):02d}",
            "name": f"{zone_type} {random.randint(1, 9)}",
            "zone_type": zone_type,
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "area_sqm": round(random.uniform(40, 800), 1),
            "capacity": random.randint(8, 80),
            "trampoline_count": random.randint(2, 40),
            "equipment": random.sample(["Trampolines", "Foam cubes", "Dodgeballs", "Basketball hoops", "Balance beam", "Climbing wall", "Battle beam", "Tumble track", "Airbag", "Obstacle barriers", "Soft mats", "Netting", "Aerial silks", "Slam ball", "Trapeze"], k=random.randint(2, 6)),
            "mat_count": random.randint(2, 60),
            "safety_netting": random.choice([True, True, False]),
            "foam_pit_depth_m": round(random.uniform(0.8, 1.5), 1) if "Foam" in zone_type else None,
            "min_age": min_age,
            "max_age": max_age if max_age != 99 else None,
            "max_weight_kg": random.choice([90, 100, 110, 120, 130]),
            "jumpers_per_trampoline": random.choice([1, 1, 1, 2]),
            "supervision_required": "Toddler" in zone_type or "Kids" in zone_type or random.choice([False, True]),
            "court_monitor_present": random.choice([True, True, False]),
            "height_requirement_cm": random.choice([None, 90, 100, 110, 120, 130]),
            "socks_required": True,
            "waiver_required": True,
            "time_limit_minutes": random.choice([30, 45, 60, 90, 120]),
            "max_session_capacity": random.randint(8, 60),
            "lighting": random.choice(["LED", "Glow lights", "Natural", "Party", "Spotlights"]),
            "music": random.choice(["Upbeat", "Kids", "Party", "Chill", "None"]),
            "rules": random.sample(["No shoes on trampolines", "One jumper per trampoline", "No double flips", "Grip socks required", "Empty pockets", "No food or drink", "No rough play", "Jump within ability"], k=random.randint(3, 6)),
            "temperature_controlled": random.choice([True, True, False]),
            "accessible": random.choice([False, True]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "inspection_passed": random.choice([True, True, True, False]),
            "capacity_remaining": random.randint(0, random.randint(5, 60)),
            "status": status or random.choice(["available", "available", "available", "active", "full", "maintenance", "closed"]),
            "notes": random.choice(["", "Kids love this zone", "Need to restock foam cubes", "Recently inspected", "Popular on weekends", "Glow sessions here"]),
        }

    @keyword("Generate Jumper")
    def generate_jumper(self, name=None, jumper_type=None, city=None, status=None):
        """Generates a trampoline park jumper with age, contact, waiver, sock size, visit history and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``jumper_type`` (default ``None``): Optional jumper type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``jumper_id``, ``jumper_number``, ``name``, ``jumper_type``, ``gender``, ``age``, ``date_of_birth``, ``is_minor``, ``guardian_name``, ``guardian_phone``, ``phone``, ``email``, ``city``, ``district``, ``height_cm``, ``weight_kg``, ``shoe_size``, ``sock_size``, ``owns_grip_socks``, ``preferred_sock_color``, ``waiver_status``, ``waiver_signed_date``, ``waiver_expiry_date``, ``medical_conditions``, ``has_pacemaker``, ``is_pregnant``, ``loves_activities``, ``skill_level``, ``can_do_flips``, ``fear_of_heights``, ``preferred_visit_time``, ``visits_count``, ``last_visit_date``, ``loyalty_points``, ``has_membership``, ``membership_tier``, ``referral_source``, ``emergency_contact``, ``emergency_phone``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Jumper |
        """
        jumper_type = jumper_type or random.choice(self.JUMPER_TYPES)
        if jumper_type not in self.JUMPER_TYPES:
            jumper_type = "Adult"
        age = random.randint(3, 12) if jumper_type in ("Child", "Toddler") else random.randint(18, 62) if jumper_type == "Adult" else random.randint(13, 17) if jumper_type == "Teen" else random.randint(60, 75) if jumper_type == "Senior" else random.randint(25, 45)
        name = name or (self._kid_name() if age < 16 else self._person())
        city = city or random.choice(self.CITIES)
        adult = age >= 18
        return {
            "jumper_id": f"tmjp_{secrets.token_hex(4)}",
            "jumper_number": f"JP-{random.randint(100000, 999999)}",
            "name": name,
            "jumper_type": jumper_type,
            "gender": random.choice(["male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "is_minor": age < 18,
            "guardian_name": self._person() if age < 18 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 18 else None,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if adult or random.choice([False, True]) else None,
            "email": f"jumper_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "height_cm": random.randint(95, 195),
            "weight_kg": random.randint(15, 110),
            "shoe_size": random.choice(["28", "30", "32", "34", "36", "38", "40", "42", "44", "46"]),
            "sock_size": random.choice(["XS", "S", "M", "L", "XL"]),
            "owns_grip_socks": random.choice([True, True, False]),
            "preferred_sock_color": random.choice(self.SOCK_COLORS),
            "waiver_status": random.choice(self.WAIVER_STATUSES),
            "waiver_signed_date": (date.today() - timedelta(days=random.randint(0, 365))).isoformat() if random.choice([False, True]) else None,
            "waiver_expiry_date": (date.today() + timedelta(days=random.randint(0, 365))).isoformat() if random.choice([False, True]) else None,
            "medical_conditions": random.sample(["None", "None", "Asthma", "Eczema", "Recent sprain", "Heart condition", "Pregnancy", "Back problems"], k=random.randint(1, 2)),
            "has_pacemaker": random.choice([False, False, False, True]),
            "is_pregnant": random.choice([False, False, False, True]),
            "loves_activities": random.sample(self.ACTIVITIES, k=random.randint(1, 4)),
            "skill_level": random.choice(["beginner", "beginner", "intermediate", "advanced", "athlete"]),
            "can_do_flips": random.choice([False, False, True]),
            "fear_of_heights": random.choice([False, False, False, True]),
            "preferred_visit_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend"]),
            "visits_count": random.randint(0, 80),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 180))).isoformat() if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 3000),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "School", "Birthday party"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "First time jumper", "Loves dodgeball", "Kids birthday party", "Needs grip socks", "Regular weekend visitor"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Trampoline Session Booking")
    def generate_trampoline_session_booking(self, park=None, jumper=None, session_type=None, days_from_now=None, status=None):
        """Generates a trampoline session booking with session, guests, socks, pricing, payment and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``jumper`` (default ``None``): Optional jumper value; the default or a generated value is used when omitted.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``park_id``, ``park_name``, ``city``, ``jumper_id``, ``jumper_name``, ``jumper_age``, ``guardian_phone``, ``phone``, ``booking_channel``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``jumpers_count``, ``adults_count``, ``children_count``, ``zone_preferences``, ``birthday_guest``, ``birthday_child_name``, ``party_room_requested``, ``cake_allowed``, ``grip_socks_count``, ``grip_socks_fee``, ``grip_socks_colors``, ``waiver_signed``, ``waiver_completed_for_all``, ``price_per_jumper``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``arrival_time``, ``checked_in``, ``checked_in_at``, ``locker_number``, ``safety_briefing``, ``safety_video_watched``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Trampoline Session Booking |
        """
        park = park or self.generate_trampoline_park()
        jumper = jumper or self.generate_jumper(city=park.get("city"))
        session_type = session_type or random.choice(self.SESSION_TYPES)
        if session_type not in self.SESSION_TYPES:
            session_type = "Open Jump"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(10, 22)
        duration = int(park.get("session_length_minutes", 90) or 90)
        jumpers = random.randint(1, 6)
        price_map = {"Toddler Time": float(park.get("toddler_price", 40)), "Family Session": float(park.get("family_package_price", 180)), "Birthday Party": float(park.get("party_package_price", 900)), "Private Hire": float(park.get("party_package_price", 900)) * 2}
        per_jumper = round(price_map.get(session_type, float(park.get("jump_price_per_hour", 60)) * (duration / 60.0)), 2)
        subtotal = round(per_jumper * jumpers, 2)
        socks = jumpers if not jumper.get("owns_grip_socks") or random.choice([False, True]) else 0
        socks_fee = round(socks * float(park.get("grip_socks_price", 15)), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + socks_fee - discount) * 0.15, 2)
        total = round(subtotal + socks_fee - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "booking_id": f"tmbk_{secrets.token_hex(5)}",
            "booking_reference": f"TB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "jumper_id": jumper.get("jumper_id"),
            "jumper_name": jumper.get("name"),
            "jumper_age": jumper.get("age"),
            "guardian_phone": jumper.get("guardian_phone"),
            "phone": jumper.get("phone"),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "WhatsApp", "Group Organizer", "Birthday Enquiry"]),
            "session_type": session_type,
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "jumpers_count": jumpers,
            "adults_count": random.randint(1, max(1, jumpers)),
            "children_count": random.randint(0, jumpers),
            "zone_preferences": random.sample(park.get("zones", self.ZONE_TYPES), k=min(len(park.get("zones", self.ZONE_TYPES)), random.randint(1, 3))),
            "birthday_guest": session_type == "Birthday Party",
            "birthday_child_name": self._kid_name() if session_type == "Birthday Party" else None,
            "party_room_requested": session_type in ("Birthday Party", "Private Hire"),
            "cake_allowed": random.choice([True, True, False]),
            "grip_socks_count": socks,
            "grip_socks_fee": socks_fee,
            "grip_socks_colors": random.sample(park.get("grip_socks_colors", self.SOCK_COLORS), k=min(len(park.get("grip_socks_colors", self.SOCK_COLORS)), random.randint(1, min(3, max(1, socks))))) if socks else [],
            "waiver_signed": random.choice([True, True, True, False]),
            "waiver_completed_for_all": random.choice([True, True, False]),
            "price_per_jumper": per_jumper,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "JUMP10", "FAMILY15", "TODDLER20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "arrival_time": (start - timedelta(minutes=random.choice([15, 20, 30]))).strftime("%H:%M"),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 60))) if day <= date.today() and random.choice([False, True]) else None,
            "locker_number": f"L-{random.randint(1, 120):03d}" if random.choice([False, True]) else None,
            "safety_briefing": random.choice([True, True, False]),
            "safety_video_watched": random.choice([True, True, False]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "First time jumpers", "Birthday group", "Parents jumping too", "Need extra socks", "Family of four", "School group"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Trampoline Safety Waiver")
    def generate_trampoline_safety_waiver(self, park=None, jumper=None, status=None):
        """Generates a trampoline park safety waiver with signer, rules, medical disclosures, signature and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``jumper`` (default ``None``): Optional jumper value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``waiver_id``, ``waiver_number``, ``park_id``, ``park_name``, ``city``, ``jumper_id``, ``jumper_name``, ``jumper_age``, ``jumper_is_minor``, ``signer_name``, ``signer_relationship``, ``signer_phone``, ``signer_email``, ``waiver_version``, ``waiver_language``, ``rules_acknowledged``, ``risk_acknowledged``, ``medical_disclosures``, ``uses_assistive_device``, ``photo_consent``, ``marketing_consent``, ``signature_type``, ``signature_captured``, ``signed_at``, ``ip_address``, ``device``, ``valid_from``, ``valid_until``, ``expiry_notified``, ``shared_with_guardian``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Trampoline Safety Waiver |
        """
        park = park or self.generate_trampoline_park()
        jumper = jumper or self.generate_jumper(city=park.get("city"))
        signed = random.choice([True, True, True, False])
        signer = self._person() if jumper.get("is_minor") else jumper.get("name")
        return {
            "waiver_id": f"tmwv_{secrets.token_hex(5)}",
            "waiver_number": f"WV-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "jumper_id": jumper.get("jumper_id"),
            "jumper_name": jumper.get("name"),
            "jumper_age": jumper.get("age"),
            "jumper_is_minor": jumper.get("is_minor"),
            "signer_name": signer,
            "signer_relationship": random.choice(["Self", "Father", "Mother", "Legal Guardian", "Group Leader"]) if jumper.get("is_minor") else "Self",
            "signer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "signer_email": f"signer_{secrets.token_hex(3)}@example.sa",
            "waiver_version": f"v{random.randint(1, 4)}.{random.randint(0, 9)}",
            "waiver_language": random.choice(["Arabic", "English", "Bilingual"]),
            "rules_acknowledged": random.sample(["No double flips", "One jumper per trampoline", "Grip socks required", "Follow court monitor instructions", "No rough play", "Jump within ability", "Remove jewelry", "Empty pockets"], k=random.randint(3, 6)),
            "risk_acknowledged": signed or random.choice([False, True]),
            "medical_disclosures": random.sample(["None", "None", "Asthma", "Eczema", "Recent injury", "Heart condition", "Pregnancy", "Back problems"], k=random.randint(1, 2)),
            "uses_assistive_device": random.choice([False, False, False, True]),
            "photo_consent": random.choice([True, True, False]),
            "marketing_consent": random.choice([True, True, False]),
            "signature_type": random.choice(["Digital", "Tablet Signature", "Paper Form", "Parent Portal"]),
            "signature_captured": signed,
            "signed_at": self._iso(self._now() - timedelta(hours=random.randint(1, 240))) if signed else None,
            "ip_address": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "device": random.choice(["iPhone", "Android", "Tablet Kiosk", "Desktop", "Paper Form"]),
            "valid_from": date.today().isoformat() if signed else None,
            "valid_until": (date.today() + timedelta(days=365)).isoformat() if signed else None,
            "expiry_notified": random.choice([False, False, True]),
            "shared_with_guardian": random.choice([True, True, False]) if jumper.get("is_minor") else False,
            "status": status or ("signed" if signed else random.choice(["pending", "signed", "expired", "declined"])),
            "notes": random.choice(["", "Parent signed on tablet", "Minor waiver confirmed", "Photo consent given", "Waiver sent by email", "Expires next month"]),
        }

    @keyword("Generate Trampoline Party Booking")
    def generate_trampoline_party_booking(self, park=None, host_name=None, days_from_now=None, status=None):
        """Generates a trampoline birthday party booking with guests, room, food, timing, pricing and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``host_name`` (default ``None``): Optional host name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``party_id``, ``party_number``, ``park_id``, ``park_name``, ``city``, ``host_name``, ``host_phone``, ``host_email``, ``birthday_child_name``, ``birthday_age``, ``party_date``, ``start_time``, ``start_at``, ``jump_time_start``, ``jump_time_end``, ``room_time_start``, ``room_time_end``, ``jump_duration_minutes``, ``room_duration_minutes``, ``total_duration_minutes``, ``package_name``, ``guests_included``, ``guests_confirmed``, ``adults_attending``, ``party_room``, ``party_theme``, ``decorations_included``, ``decorations_description``, ``food_menu``, ``drinks_menu``, ``cake_provided_by``, ``grip_socks_included``, ``party_host_assigned``, ``party_host_name``, ``waivers_received``, ``price_per_guest``, ``package_price``, ``extras``, ``extras_total``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``party_reminder_sent``, ``checked_in``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Trampoline Party Booking |
        """
        park = park or self.generate_trampoline_park()
        host_name = host_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 21, 30]))
        hour = random.choice([10, 11, 12, 13, 14, 15, 16, 17, 18, 19])
        jump_duration = random.choice([60, 90, 120])
        room_duration = random.choice([45, 60, 90])
        guests = random.randint(8, 30)
        package = random.choice(["Bronze Party", "Silver Party", "Gold Party", "Deluxe Party", "VIP Party"])
        per_guest = {"Bronze Party": 55, "Silver Party": 75, "Gold Party": 95, "Deluxe Party": 125, "VIP Party": 160}.get(package, 75)
        subtotal = round(per_guest * guests, 2)
        extras = []
        for desc, cost in random.sample([("Extra guest", per_guest), ("Extra 30 minutes", 250), ("Goodie bags", 300), ("Birthday cake", 350), ("Balloons decoration", 250), ("Party photographer", 500), ("Private court", 600), ("Pizza platters", 450)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        discount = round((subtotal + extras_total) * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + extras_total - discount) * 0.15, 2)
        total = round(subtotal + extras_total - discount + vat, 2)
        deposit = round(total * random.choice([0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        birthday_child = self._kid_name()
        return {
            "party_id": f"tmpy_{secrets.token_hex(5)}",
            "party_number": f"PTY-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "host_name": host_name,
            "host_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "host_email": f"party_{secrets.token_hex(3)}@example.sa",
            "birthday_child_name": birthday_child,
            "birthday_age": random.randint(4, 14),
            "party_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "jump_time_start": f"{hour:02d}:00",
            "jump_time_end": (start + timedelta(minutes=jump_duration)).strftime("%H:%M"),
            "room_time_start": (start + timedelta(minutes=jump_duration)).strftime("%H:%M"),
            "room_time_end": (start + timedelta(minutes=jump_duration + room_duration)).strftime("%H:%M"),
            "jump_duration_minutes": jump_duration,
            "room_duration_minutes": room_duration,
            "total_duration_minutes": jump_duration + room_duration,
            "package_name": package,
            "guests_included": guests,
            "guests_confirmed": random.randint(0, guests),
            "adults_attending": random.randint(2, 12),
            "party_room": random.choice(["Party Room A", "Party Room B", "Party Room C", "VIP Room", "Cafe Area"]),
            "party_theme": random.choice(["Superhero", "Princess", "Space", "Jungle", "Sports", "Neon Glow", "Unicorn", "Dinosaur", "No Theme"]),
            "decorations_included": random.choice([True, True, False]),
            "decorations_description": random.choice(["Balloon arch", "Table setup", "Themed backdrop", "Banner and balloons", "No decorations"]),
            "food_menu": random.sample(["Pizza", "Chicken nuggets", "Fries", "Hot dogs", "Fruit platter", "Juice boxes", "Cake", "Ice cream", "Popcorn", "Sandwiches"], k=random.randint(3, 6)),
            "drinks_menu": random.sample(["Juice", "Water", "Soft drinks", "Milkshakes", "Lemonade"], k=random.randint(1, 3)),
            "cake_provided_by": random.choice(["Park", "Family", "Not decided"]),
            "grip_socks_included": random.choice([True, True, False]),
            "party_host_assigned": random.choice([True, True, False]),
            "party_host_name": self._person() if random.choice([False, True]) else None,
            "waivers_received": random.choice([True, True, False]),
            "price_per_guest": per_guest,
            "package_price": subtotal,
            "extras": extras,
            "extras_total": extras_total,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "party_reminder_sent": random.choice([False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "deposit_paid", "confirmed", "completed", "cancelled"])),
            "notes": random.choice(["", "Birthday child loves dodgeball", "Parents will bring cake", "Allergy info received", "Needs extra socks", "VIP room requested", "School friends invited"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Trampoline Membership")
    def generate_trampoline_membership(self, park=None, jumper=None, tier=None, status=None):
        """Generates a trampoline park membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``jumper`` (default ``None``): Optional jumper value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``park_id``, ``park_name``, ``city``, ``jumper_id``, ``jumper_name``, ``guardian_phone``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``jump_visits_included``, ``jump_visits_used``, ``free_socks``, ``discount_percent``, ``priority_booking``, ``party_discount_percent``, ``free_guest_passes``, ``access_to_all_zones``, ``toddler_morning_access``, ``fitness_class_included``, ``birthday_perk``, ``locker_discount``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Unlimited``, ``Toddler``.

        Example:
        | ${result}= | Generate Trampoline Membership |
        """
        park = park or self.generate_trampoline_park()
        jumper = jumper or self.generate_jumper(city=park.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 199, "Silver": 299, "Gold": 449, "VIP": 699, "Family": 599, "Student": 149, "Unlimited": 799, "Toddler": 129}
        price = round(float(price_map.get(tier, 299)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        visits = {"Basic": 2, "Silver": 4, "Gold": 8, "VIP": 999, "Family": 8, "Student": 4, "Unlimited": 999, "Toddler": 4}.get(tier, 4)
        return {
            "membership_id": f"tmms_{secrets.token_hex(5)}",
            "membership_number": f"TMM-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "jumper_id": jumper.get("jumper_id"),
            "jumper_name": jumper.get("name"),
            "guardian_phone": jumper.get("guardian_phone"),
            "phone": jumper.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "jump_visits_included": visits,
            "jump_visits_used": random.randint(0, min(visits if visits < 999 else 10, 10)),
            "free_socks": tier in ("Gold", "VIP", "Family", "Unlimited") or random.choice([False, True]),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Unlimited": 15, "Toddler": 10}.get(tier, 10),
            "priority_booking": tier in ("Gold", "VIP", "Unlimited"),
            "party_discount_percent": random.choice([0, 10, 15, 20]),
            "free_guest_passes": random.randint(0, 3),
            "access_to_all_zones": random.choice([True, True, False]),
            "toddler_morning_access": "Toddler" in tier or random.choice([False, True]),
            "fitness_class_included": tier in ("Gold", "VIP", "Unlimited") or random.choice([False, False, True]),
            "birthday_perk": random.choice([True, True, False]),
            "locker_discount": random.choice([False, False, True]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1500), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Family of five", "Loves dodgeball", "Visits every weekend", "VIP member", "Toddler morning regular", "Renewed last month"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Trampoline Park Incident")
    def generate_trampoline_park_incident(self, park=None, jumper=None, incident_type=None, status=None):
        """Generates a trampoline park incident report with zone, injury, care, notifications, witnesses and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``jumper`` (default ``None``): Optional jumper value; the default or a generated value is used when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``park_id``, ``park_name``, ``city``, ``jumper_id``, ``jumper_name``, ``jumper_age``, ``guardian_name``, ``guardian_phone``, ``incident_type``, ``incident_datetime``, ``zone``, ``location_description``, ``activity_at_time``, ``description``, ``injury_reported``, ``injury_type``, ``injury_severity``, ``body_part``, ``first_aid_given``, ``first_aid_by``, ``ice_applied``, ``paramedics_called``, ``hospital_transport``, ``hospital_name``, ``parent_notified``, ``parent_notified_at``, ``witness_names``, ``court_monitor_on_duty``, ``court_monitor_name``, ``cctv_available``, ``cctv_reviewed``, ``photos_taken``, ``witness_statements``, ``equipment_involved``, ``equipment_removed_from_service``, ``corrective_action``, ``insurance_claim``, ``insurance_claim_number``, ``report_filed_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Trampoline Park Incident |
        """
        park = park or self.generate_trampoline_park()
        jumper = jumper or self.generate_jumper(city=park.get("city"))
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        if incident_type not in self.INCIDENT_TYPES:
            incident_type = "Fall"
        occurred = self._now() - timedelta(hours=random.randint(1, 300))
        injured = incident_type in ("Twisted Ankle", "Sprain", "Fall", "Collision", "Medical Emergency", "Other") or random.choice([False, True])
        return {
            "incident_id": f"tmin_{secrets.token_hex(5)}",
            "incident_number": f"INC-{occurred.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "jumper_id": jumper.get("jumper_id"),
            "jumper_name": jumper.get("name"),
            "jumper_age": jumper.get("age"),
            "guardian_name": jumper.get("guardian_name"),
            "guardian_phone": jumper.get("guardian_phone"),
            "incident_type": incident_type,
            "incident_datetime": self._iso(occurred),
            "zone": random.choice(park.get("zones", self.ZONE_TYPES)),
            "location_description": random.choice(["Near foam pit edge", "Dodgeball court 1", "Basketball court 2", "Tumble track end", "Kids zone entrance", "Main court", "Ninja course"]),
            "activity_at_time": random.choice(self.ACTIVITIES),
            "description": random.choice(["Jumper landed awkwardly on ankle.", "Two jumpers collided in dodgeball.", "Jumper slipped near foam pit edge.", "Child tripped while running to next zone.", "Jumper landed on mat edge.", "Equipment mat shifted during jump."]),
            "injury_reported": injured,
            "injury_type": random.choice(["None", "Twisted ankle", "Sprained wrist", "Bruise", "Minor cut", "Nosebleed", "Head bump"]) if injured else "None",
            "injury_severity": random.choice(["minor", "minor", "minor", "moderate", "severe"]) if injured else "none",
            "body_part": random.choice(["Ankle", "Wrist", "Knee", "Elbow", "Head", "Back", "Shoulder", "None"]) if injured else "None",
            "first_aid_given": injured and random.choice([True, True, True, False]),
            "first_aid_by": self._person() if injured else None,
            "ice_applied": injured and random.choice([True, True, False]),
            "paramedics_called": injured and random.choice([False, False, False, True]),
            "hospital_transport": injured and random.choice([False, False, False, True]),
            "hospital_name": random.choice(["King Fahd Medical City", "Al Habib Hospital", "Dallah Hospital", "Saudi German Hospital"]) if injured and random.choice([False, True]) else None,
            "parent_notified": random.choice([True, True, False]) if jumper.get("is_minor") else None,
            "parent_notified_at": self._iso(occurred + timedelta(minutes=random.randint(5, 30))) if jumper.get("is_minor") and random.choice([False, True]) else None,
            "witness_names": random.sample(["Court Monitor 1", "Court Monitor 2", "Parent", "Another Jumper", "Cafe Staff"], k=random.randint(1, 3)),
            "court_monitor_on_duty": random.choice([True, True, False]),
            "court_monitor_name": self._person(),
            "cctv_available": random.choice([True, True, False]),
            "cctv_reviewed": random.choice([False, True]),
            "photos_taken": random.randint(0, 5),
            "witness_statements": random.randint(0, 3),
            "equipment_involved": incident_type == "Equipment Issue" or random.choice([False, False, True]),
            "equipment_removed_from_service": random.choice([False, False, True]),
            "corrective_action": random.choice(["Zone closed for inspection", "Additional court monitor placed", "Mat repositioned", "Safety briefing repeated", "No action required", "Equipment repaired"]),
            "insurance_claim": injured and random.choice([False, False, True]),
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if injured and random.choice([False, True]) else None,
            "report_filed_by": self._person(),
            "status": status or random.choice(["open", "investigating", "investigating", "closed", "closed", "insurance_pending"]),
            "notes": random.choice(["", "Parent present", "Jumper rested then resumed", "Referred to clinic", "CCTV under review", "Zone safety check completed", "Follow-up call made"]),
        }
