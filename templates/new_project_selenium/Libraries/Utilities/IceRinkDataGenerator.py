import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class IceRinkDataGenerator:
    """
    Robot Framework library for ice-rink test data: ice rinks, skates, skaters,
    session bookings, skating lessons, skate rentals, memberships and invoices.

    Examples:
    | ${rink}= | Generate Ice Rink | city=Riyadh |
    | ${skater}= | Generate Ice Skater | city=Riyadh |
    | ${booking}= | Generate Ice Rink Session Booking | rink=${rink} | skater=${skater} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SESSION_TYPES = ["Public Skate", "Family Skate", "Adults Only Skate", "Teen Skate", "Learn to Skate", "Figure Skating Practice", "Ice Hockey Practice", "Hockey Game", "Speed Skating", "Curling Session", "Private Session", "Disco on Ice", "Holiday Skate"]
    SKATE_TYPES = ["Rental Figure Skates", "Rental Hockey Skates", "Figure Skates", "Hockey Skates", "Speed Skates", "Kids Double-Blade Skates", "Adjustable Kids Skates", "Curling Shoes", "Bauer Hockey Skates", "Graf Figure Skates"]
    RINK_SURFACES = ["Indoor Ice", "Outdoor Ice", "Refrigerated Ice", "Natural Ice"]
    SKATE_BRANDS = ["Bauer", "CCM", "Graf", "Jackson Ultima", "Riedell", "Edea", "Risport", "K2", "Bladerunner"]
    SKATER_LEVELS = ["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced", "Figure Skater", "Hockey Player", "Speed Skater", "Pro"]
    LESSON_TYPES = ["Private Lesson", "Group Lesson", "Parent & Tot", "Kids Learn to Skate", "Adult Learn to Skate", "Figure Skating Lesson", "Hockey Skating Lesson", "Power Skating", "Edge Work", "Jump & Spin Clinic"]
    HOCKEY_LEAGUES = ["Youth Hockey", "Adult Recreational", "Men's League", "Women's League", "Corporate League", "Junior League", "Beer League"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    RINK_NAMES = ["Ice Kingdom", "Frosty Rink", "Riyadh Ice Arena", "Polar Ice Rink", "Snowflake Arena", "Glacier Ice Rink", "Winter Wonderland Rink", "The Ice Club"]
    COACHES = ["Coach Al-Harbi", "Coach Al-Qahtani", "Coach Al-Otaibi", "Coach Al-Ghamdi", "Coach Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(IceRinkDataGenerator.FIRST_NAMES)} {random.choice(IceRinkDataGenerator.LAST_NAMES)}"

    @keyword("Get Ice Rink Session Types")
    def get_ice_rink_session_types(self):
        """Returns supported ice rink session types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ice Rink Session Types |
        """
        return list(self.SESSION_TYPES)

    @keyword("Get Ice Rink Skate Types")
    def get_ice_rink_skate_types(self):
        """Returns supported ice skate types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ice Rink Skate Types |
        """
        return list(self.SKATE_TYPES)

    @keyword("Generate Ice Rink")
    def generate_ice_rink(self, name=None, city=None, status=None):
        """Generates an ice rink with surface, sessions, skate fleet, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rink_id``, ``rink_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``rink_count``, ``primary_rink_dimensions_m``, ``surface_type``, ``ice_thickness_cm``, ``ice_temperature_c``, ``ice_quality``, ``capacity``, ``seating_capacity``, ``session_types``, ``skate_types_available``, ``rental_skates_count``, ``skate_sizes``, ``helmets_count``, ``skate_aids_count``, ``locker_count``, ``zamboni_count``, ``skate_sharpening_service``, ``pro_shop``, ``cafe``, ``heated_warm_room``, ``party_rooms``, ``hockey_games_available``, ``learn_to_skate_program``, ``figure_skating_club``, ``speed_skating_club``, ``public_skate_price``, ``skate_rental_price``, ``helmet_rental_price``, ``lesson_price``, ``membership_monthly_price``, ``party_package_price``, ``skate_sharpening_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``coaches_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Rink |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.RINK_NAMES)} {city}"
        return {
            "rink_id": f"icrk_{secrets.token_hex(4)}",
            "rink_code": f"IC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@icerink.example.sa",
            "website": f"https://www.icerink_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2010, 2024),
            "rink_count": random.randint(1, 3),
            "primary_rink_dimensions_m": random.choice(["60x30", "56x26", "30x60", "40x20"]),
            "surface_type": random.choice(self.RINK_SURFACES),
            "ice_thickness_cm": round(random.uniform(3.5, 6.0), 1),
            "ice_temperature_c": round(random.uniform(-7.0, -2.0), 1),
            "ice_quality": random.choice(["excellent", "good", "good", "fair", "needs_resurfacing"]),
            "capacity": random.randint(80, 600),
            "seating_capacity": random.randint(50, 800),
            "session_types": random.sample(self.SESSION_TYPES, k=random.randint(5, 10)),
            "skate_types_available": random.sample(self.SKATE_TYPES, k=random.randint(4, 8)),
            "rental_skates_count": random.randint(40, 600),
            "skate_sizes": random.sample(["26", "28", "30", "32", "34", "36", "38", "40", "42", "44", "46", "48"], k=random.randint(8, 12)),
            "helmets_count": random.randint(10, 150),
            "skate_aids_count": random.randint(0, 40),
            "locker_count": random.randint(0, 180),
            "zamboni_count": random.randint(1, 3),
            "skate_sharpening_service": random.choice([True, True, False]),
            "pro_shop": random.choice([True, False]),
            "cafe": random.choice([True, True, False]),
            "heated_warm_room": random.choice([True, True, False]),
            "party_rooms": random.randint(0, 4),
            "hockey_games_available": random.choice([True, True, False]),
            "learn_to_skate_program": random.choice([True, True, True, False]),
            "figure_skating_club": random.choice([False, False, True]),
            "speed_skating_club": random.choice([False, False, True]),
            "public_skate_price": round(random.uniform(30, 75), 2),
            "skate_rental_price": round(random.uniform(15, 40), 2),
            "helmet_rental_price": round(random.uniform(5, 15), 2),
            "lesson_price": round(random.uniform(80, 300), 2),
            "membership_monthly_price": round(random.uniform(199, 599), 2),
            "party_package_price": round(random.uniform(500, 2200), 2),
            "skate_sharpening_price": round(random.uniform(20, 60), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 200),
            "staff_count": random.randint(8, 60),
            "coaches_count": random.randint(2, 15),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 3000),
            "opening_hours": random.choice(["08:00-23:00", "09:00-23:00", "09:00-00:00", "10:00-22:00", "07:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "seasonal", "renovation", "closed"]),
            "notes": random.choice(["", "New ice plant", "Great learn-to-skate program", "Family friendly", "Hockey league nights", "Figure skating club", "Skate sharpening on site"]),
        }

    @keyword("Generate Ice Skate")
    def generate_ice_skate(self, rink=None, skate_type=None, status=None):
        """Generates an ice skate inventory item with type, brand, size, blade, condition, rental and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skate_type`` (default ``None``): Optional skate type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``skate_id``, ``skate_code``, ``skate_type``, ``rink_id``, ``rink_name``, ``city``, ``brand``, ``model``, ``size_eu``, ``size_us``, ``width``, ``boot_color``, ``blade_type``, ``blade_brand``, ``blade_condition``, ``last_sharpened_date``, ``boot_condition``, ``lace_condition``, ``lining_condition``, ``rental_item``, ``price``, ``rental_price``, ``serial_number``, ``in_use``, ``rental_count``, ``last_sanitized_date``, ``last_inspection_date``, ``next_sharpening_due``, ``issue_reported``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Skate |
        """
        rink = rink or self.generate_ice_rink()
        skate_type = skate_type or random.choice(rink.get("skate_types_available", self.SKATE_TYPES))
        if skate_type not in self.SKATE_TYPES:
            skate_type = "Rental Figure Skates"
        size = random.choice(["26", "28", "30", "32", "34", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45", "46"])
        rental = "Rental" in skate_type or random.choice([False, False, True])
        return {
            "skate_id": f"icsk_{secrets.token_hex(4)}",
            "skate_code": f"IS-{random.randint(10000, 99999)}",
            "skate_type": skate_type,
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "brand": random.choice(self.SKATE_BRANDS),
            "model": random.choice(["Supreme", "Vapor", "Tacks", "Jetspeed", "Electra", "Piano", "Ice Fly", "Flair", "Classic"]),
            "size_eu": size,
            "size_us": str(int(size) - 33) if size.isdigit() else size,
            "width": random.choice(["Narrow", "Regular", "Wide"]),
            "boot_color": random.choice(["White", "Black", "Grey", "Pink", "Blue", "Purple"]),
            "blade_type": random.choice(["Figure blade", "Hockey blade", "Speed blade", "Recreational blade", "Double runner"]),
            "blade_brand": random.choice(["Jackson", "Ultima", "MK", "Graf", "Bauer", "Step Steel", "Matrix"]),
            "blade_condition": random.choice(["freshly sharpened", "good", "good", "needs_sharpening", "rusty"]),
            "last_sharpened_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "boot_condition": random.choice(["excellent", "good", "good", "fair", "worn", "needs_repair"]),
            "lace_condition": random.choice(["new", "good", "worn", "needs_replacement"]),
            "lining_condition": random.choice(["clean", "clean", "damp", "worn"]),
            "rental_item": rental,
            "price": round(random.uniform(200, 3500), 2),
            "rental_price": round(float(rink.get("skate_rental_price", 25)) * random.uniform(0.9, 1.15), 2) if rental else None,
            "serial_number": f"ICS-{secrets.token_hex(4).upper()}",
            "in_use": random.choice([False, False, False, True]),
            "rental_count": random.randint(0, 600),
            "last_sanitized_date": (date.today() - timedelta(days=random.randint(0, 5))).isoformat(),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_sharpening_due": (date.today() + timedelta(days=random.randint(1, 21))).isoformat(),
            "issue_reported": random.choice([None, None, None, "Blade loose", "Boot stitching torn", "Rust on blade", "Lace broken", "Tongue ripped"]),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "rented", "reserved", "sharpening", "maintenance", "retired", "missing"]),
            "notes": random.choice(["", "Freshly sharpened", "Great for beginners", "Kids favorite", "Narrow fit", "Hockey skate", "Popular size"]),
        }

    @keyword("Generate Ice Skater")
    def generate_ice_skater(self, name=None, skill_level=None, city=None, status=None):
        """Generates an ice skater with level, discipline, gear, lessons, contacts, stats and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``skater_id``, ``skater_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``discipline``, ``years_skating``, ``skate_size_eu``, ``preferred_skate_type``, ``owns_own_skates``, ``own_skate_brand``, ``owns_own_helmet``, ``needs_gear_rental``, ``can_skate_backwards``, ``can_stop_confidently``, ``can_spin``, ``can_jump``, ``confidence_level``, ``lessons_taken``, ``current_coach``, ``favorite_session``, ``preferred_day``, ``sessions_attended``, ``hockey_team``, ``hockey_jersey_number``, ``hockey_position``, ``figure_level``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``birthday``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Ice Skater |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.SKATER_LEVELS)
        if skill_level not in self.SKATER_LEVELS:
            skill_level = "Beginner"
        city = city or random.choice(self.CITIES)
        age = random.randint(4, 68)
        return {
            "skater_id": f"icskr_{secrets.token_hex(4)}",
            "skater_number": f"ISK-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"skater_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "skill_level": skill_level,
            "discipline": random.choice(["Recreational", "Figure Skating", "Ice Hockey", "Speed Skating", "Synchronized Skating", "Curling", "Casual"]),
            "years_skating": round(random.uniform(0, 25), 1),
            "skate_size_eu": random.choice(["26", "28", "30", "32", "34", "36", "38", "40", "42", "44", "46"]),
            "preferred_skate_type": random.choice(self.SKATE_TYPES),
            "owns_own_skates": random.choice([False, False, True]),
            "own_skate_brand": random.choice(self.SKATE_BRANDS) if random.choice([False, True]) else None,
            "owns_own_helmet": random.choice([False, False, True]),
            "needs_gear_rental": random.choice([True, True, False]),
            "can_skate_backwards": random.choice([False, False, True]),
            "can_stop_confidently": random.choice([False, False, True]),
            "can_spin": random.choice([False, False, True]),
            "can_jump": random.choice([False, False, True]),
            "confidence_level": random.choice(["Nervous", "Cautious", "Confident", "Very confident"]),
            "lessons_taken": random.randint(0, 100),
            "current_coach": random.choice(self.COACHES) if random.choice([False, False, True]) else None,
            "favorite_session": random.choice(self.SESSION_TYPES),
            "preferred_day": random.choice(["Weekend", "Weekday", "Friday", "Saturday", "Morning", "Evening"]),
            "sessions_attended": random.randint(0, 300),
            "hockey_team": random.choice([None, "Desert Wolves", "Polar Bears", "Ice Kings", "Falcons"]) if random.choice([False, True]) else None,
            "hockey_jersey_number": random.randint(1, 99) if random.choice([False, True]) else None,
            "hockey_position": random.choice(["Forward", "Defense", "Goalie", "Winger", "Center"]) if random.choice([False, True]) else None,
            "figure_level": random.choice(["Pre-Bronze", "Bronze", "Silver", "Gold", "Pre-Preliminary"]) if random.choice([False, True]) else None,
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Junior", "Hockey"]) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 3000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "School", "Hockey club", "Birthday party"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Hockey player", "Figure skating lessons", "First time on ice", "Needs rental skates", "Confident skater", "Family sessions"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Ice Rink Session Booking")
    def generate_ice_rink_session_booking(self, rink=None, skater=None, session_type=None, days_from_now=None, status=None):
        """Generates an ice rink session booking with schedule, skaters, rentals, gear, pricing and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``skater_phone``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``skaters_count``, ``adults_count``, ``children_count``, ``skate_rentals``, ``skate_type_requested``, ``skate_sizes``, ``helmet_rentals``, ``skate_aid_requested``, ``locker_rented``, ``admission_per_person``, ``admission_total``, ``rental_fee``, ``helmet_fee``, ``locker_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``waiver_signed``, ``hockey_equipment``, ``checked_in``, ``checked_in_at``, ``skated``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Ice Rink Session Booking |
        """
        rink = rink or self.generate_ice_rink()
        skater = skater or self.generate_ice_skater(city=rink.get("city"))
        session_type = session_type or random.choice(rink.get("session_types", self.SESSION_TYPES))
        if session_type not in self.SESSION_TYPES:
            session_type = "Public Skate"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21])
        duration = random.choice([60, 90, 120])
        skaters = random.randint(1, 6)
        admission = float(rink.get("public_skate_price", 50))
        admission_total = round(admission * skaters, 2)
        rentals = random.randint(0, skaters)
        rental_fee = round(rentals * float(rink.get("skate_rental_price", 25)), 2)
        helmets = random.randint(0, skaters)
        helmet_fee = round(helmets * float(rink.get("helmet_rental_price", 10)), 2)
        locker_fee = round(random.uniform(0, 30), 2) if random.choice([False, True]) else 0.0
        subtotal = round(admission_total + rental_fee + helmet_fee + locker_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"icbk_{secrets.token_hex(5)}",
            "booking_reference": f"ICB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "skater_phone": skater.get("phone"),
            "session_type": session_type,
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "skaters_count": skaters,
            "adults_count": random.randint(1, skaters),
            "children_count": random.randint(0, max(0, skaters - 1)),
            "skate_rentals": rentals,
            "skate_type_requested": random.choice(["Figure", "Hockey", "Kids Double-Blade", "Any"]),
            "skate_sizes": random.sample(["34", "36", "38", "40", "42", "44"], k=random.randint(1, min(3, skaters))),
            "helmet_rentals": helmets,
            "skate_aid_requested": random.choice([False, False, True]),
            "locker_rented": locker_fee > 0,
            "admission_per_person": admission,
            "admission_total": admission_total,
            "rental_fee": rental_fee,
            "helmet_fee": helmet_fee,
            "locker_fee": locker_fee,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "ICE10", "FAMILY15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Phone", "WhatsApp", "Member Portal"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "hockey_equipment": random.choice([False, False, True]) if "Hockey" in session_type else False,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 40))) if day <= date.today() and random.choice([False, True]) else None,
            "skated": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First time on ice", "Family skate", "Hockey practice", "Needs double-blade skates", "Skate aid requested", "Birthday group"]),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "active", "completed", "completed", "cancelled", "no_show", "rescheduled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Ice Skating Lesson")
    def generate_ice_skating_lesson(self, rink=None, skater=None, lesson_type=None, days_from_now=None, status=None):
        """Generates an ice skating lesson with coach, level, skills, schedule, pricing, progress and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``lesson_type`` (default ``None``): Optional lesson type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``skater_age``, ``skater_phone``, ``guardian_phone``, ``coach_name``, ``coach_certification``, ``lesson_type``, ``lesson_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``level``, ``focus_skills``, ``skates_provided``, ``helmet_provided``, ``level_before``, ``level_after``, ``skills_mastered``, ``progress_notes``, ``homework``, ``fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``attended``, ``coach_rating``, ``next_lesson_recommended``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Skating Lesson |
        """
        rink = rink or self.generate_ice_rink()
        skater = skater or self.generate_ice_skater(city=rink.get("city"))
        lesson_type = lesson_type or random.choice(self.LESSON_TYPES)
        if lesson_type not in self.LESSON_TYPES:
            lesson_type = "Private Lesson"
        coach = skater.get("current_coach") or random.choice(self.COACHES)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(8, 20)
        duration = random.choice([30, 45, 60])
        fee = round(float(rink.get("lesson_price", 150)) * (duration / 60.0) * random.uniform(0.9, 1.2), 2)
        discount = round(fee * random.choice([0.0, 0.0, 0.05]), 2)
        vat = round((fee - discount) * 0.15, 2)
        total = round(fee - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "lesson_id": f"icls_{secrets.token_hex(5)}",
            "lesson_number": f"ICL-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "skater_age": skater.get("age"),
            "skater_phone": skater.get("phone"),
            "guardian_phone": skater.get("guardian_phone"),
            "coach_name": coach,
            "coach_certification": random.choice(["USFS Certified Coach", "Learn to Skate USA Instructor", "Hockey Skills Coach", "Figure Skating Coach", "Power Skating Coach", "Junior Coach"]),
            "lesson_type": lesson_type,
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "level": skater.get("skill_level", random.choice(self.SKATER_LEVELS)),
            "focus_skills": random.sample(["Forward skating", "Backward skating", "Stopping", "Crossovers", "Turns", "Spins", "Jumps", "Edge control", "Power skating", "Balance", "Hockey stops", "Falling safely"], k=random.randint(2, 4)),
            "skates_provided": random.choice([True, True, False]),
            "helmet_provided": random.choice([True, True, False]),
            "level_before": random.choice(["Very beginner", "Beginner", "Intermediate", "Advanced"]),
            "level_after": random.choice([None, "Beginner", "Intermediate", "Advanced", "Confident"]),
            "skills_mastered": random.sample(["Forward glide", "Backward glide", "Snowplow stop", "Hockey stop", "Crossovers", "3-turn", "Spin", "Waltz jump"], k=random.randint(0, 3)),
            "progress_notes": random.choice(["", "Good balance improvement", "Needs more confidence on stops", "Excellent edges", "Ready for next level", "Nervous but improving"]),
            "homework": random.choice(["", "Practice balance at home", "Work on backward skating", "Watch edge tutorial", "Try one-foot glide", "Practice falling safely"]),
            "fee": fee,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Phone", "WhatsApp"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "coach_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "next_lesson_recommended": (day + timedelta(days=random.choice([7, 14]))).isoformat() if random.choice([False, True]) else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "First lesson", "Parent watching", "Hockey player", "Figure skating path", "Needs rental skates", "Confidence building"]),
        }

    @keyword("Generate Ice Skate Rental")
    def generate_ice_skate_rental(self, rink=None, skater=None, skate_type=None, status=None):
        """Generates an ice skate rental with skate, size, deposit, fee, condition, return and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``skate_type`` (default ``None``): Optional skate type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``phone``, ``skate_type``, ``skate_code``, ``brand``, ``size_eu``, ``size_us``, ``blade_condition``, ``rented_at``, ``returned_at``, ``returned``, ``condition_out``, ``condition_in``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``late_fee``, ``helmet_rented``, ``helmet_fee``, ``skate_aid_rented``, ``socks_sold``, ``payment_method``, ``payment_status``, ``currency``, ``staff_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Skate Rental |
        """
        rink = rink or self.generate_ice_rink()
        skater = skater or self.generate_ice_skater(city=rink.get("city"))
        skate_type = skate_type or random.choice(rink.get("skate_types_available", self.SKATE_TYPES))
        if skate_type not in self.SKATE_TYPES:
            skate_type = "Rental Figure Skates"
        size = skater.get("skate_size_eu") or random.choice(["34", "36", "38", "40", "42", "44"])
        rented = self._now() - timedelta(minutes=random.randint(30, 240))
        returned = random.choice([False, False, False, True])
        fee = round(float(rink.get("skate_rental_price", 25)) * random.uniform(0.9, 1.15), 2)
        deposit = round(random.uniform(0, 120), 2)
        return {
            "rental_id": f"icrt_{secrets.token_hex(5)}",
            "rental_number": f"ICR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "phone": skater.get("phone"),
            "skate_type": skate_type,
            "skate_code": f"IS-{random.randint(10000, 99999)}",
            "brand": random.choice(self.SKATE_BRANDS),
            "size_eu": size,
            "size_us": str(int(size) - 33) if str(size).isdigit() else str(size),
            "blade_condition": random.choice(["freshly sharpened", "good", "good", "needs_sharpening"]),
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 180))) if returned else None,
            "returned": returned,
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "worn", "damaged"]),
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 120), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Blade chipped", "Lace broken", "Boot scuffed", "Rust on blade"]),
            "late_fee": round(random.uniform(0, 25), 2) if not returned and random.choice([False, True]) else 0.0,
            "helmet_rented": random.choice([False, False, True]),
            "helmet_fee": round(random.uniform(5, 15), 2) if random.choice([False, True]) else 0.0,
            "skate_aid_rented": random.choice([False, False, True]),
            "socks_sold": random.choice([False, False, True]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "staff_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["rented", "rented", "rented", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Kids double-blade", "Customer requested half size smaller", "Hockey skates", "Returned on time", "Skate aid rented"]),
        }

    @keyword("Generate Ice Rink Membership")
    def generate_ice_rink_membership(self, rink=None, skater=None, tier=None, status=None):
        """Generates an ice rink membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_sessions_included``, ``free_sessions_used``, ``discount_percent``, ``free_skate_rental``, ``priority_session_booking``, ``free_skate_sharpening``, ``lesson_discount_percent``, ``hockey_dropin_discount``, ``figure_club_access``, ``free_guest_passes``, ``locker_discount``, ``birthday_skate_free``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Junior``, ``Hockey``.

        Example:
        | ${result}= | Generate Ice Rink Membership |
        """
        rink = rink or self.generate_ice_rink()
        skater = skater or self.generate_ice_skater(city=rink.get("city"))
        tier = tier or random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Junior", "Hockey"])
        price_map = {"Basic": 149, "Silver": 299, "Gold": 499, "VIP": 899, "Family": 699, "Student": 99, "Junior": 89, "Hockey": 799}
        price = round(float(price_map.get(tier, 299)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"icms_{secrets.token_hex(5)}",
            "membership_number": f"ICM-{random.randint(100000, 999999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "phone": skater.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_sessions_included": {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 999, "Family": 6, "Student": 2, "Junior": 2, "Hockey": 4}.get(tier, 2),
            "free_sessions_used": random.randint(0, 4),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Junior": 10, "Hockey": 15}.get(tier, 10),
            "free_skate_rental": tier in ("Gold", "VIP", "Family", "Junior") or random.choice([False, True]),
            "priority_session_booking": tier in ("Gold", "VIP", "Family", "Hockey"),
            "free_skate_sharpening": tier in ("Gold", "VIP", "Hockey") or random.choice([False, False, True]),
            "lesson_discount_percent": random.choice([0, 10, 15, 20]),
            "hockey_dropin_discount": random.choice([0, 10, 15, 20]) if tier == "Hockey" else 0,
            "figure_club_access": random.choice([False, False, True]),
            "free_guest_passes": random.randint(0, 3),
            "locker_discount": random.choice([False, True]),
            "birthday_skate_free": random.choice([True, True, False]),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1600), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Hockey player", "Figure skating family", "Family membership", "VIP member", "Regular weekend skater", "Learn to skate student"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Ice Rink Invoice")
    def generate_ice_rink_invoice(self, rink=None, skater=None, booking=None, discount_percent=None, status=None):
        """Generates an ice rink invoice with admission, rentals, lessons, discount, VAT, payment and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``skater_phone``, ``booking_id``, ``booking_reference``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``member_discount_applied``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Rink Invoice |
        """
        rink = rink or self.generate_ice_rink()
        skater = skater or self.generate_ice_skater(city=rink.get("city"))
        booking = booking or self.generate_ice_rink_session_booking(rink=rink, skater=skater)
        lines = []
        if booking.get("admission_total") is not None:
            lines.append({"description": f"{booking.get('session_type')} admission x {booking.get('skaters_count')} ({booking.get('session_date')})", "quantity": 1, "unit_price": float(booking.get("admission_total", 0)), "line_total": round(float(booking.get("admission_total", 0)), 2)})
        else:
            lines.append({"description": f"{booking.get('lesson_type')} - {booking.get('duration_minutes')} min ({booking.get('lesson_date')})", "quantity": 1, "unit_price": float(booking.get("fee", 0)), "line_total": round(float(booking.get("fee", 0)), 2)})
        rental_fee = float(booking.get("rental_fee", 0) or 0)
        if rental_fee > 0:
            lines.append({"description": "Skate rentals", "quantity": 1, "unit_price": rental_fee, "line_total": rental_fee})
        helmet_fee = float(booking.get("helmet_fee", 0) or 0)
        if helmet_fee > 0:
            lines.append({"description": "Helmet rentals", "quantity": 1, "unit_price": helmet_fee, "line_total": helmet_fee})
        locker_fee = float(booking.get("locker_fee", 0) or 0)
        if locker_fee > 0:
            lines.append({"description": "Locker rental", "quantity": 1, "unit_price": locker_fee, "line_total": locker_fee})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"icinv_{secrets.token_hex(5)}",
            "invoice_number": f"ICI-{today.year}-{random.randint(100000, 999999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "skater_phone": skater.get("phone"),
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference") or booking.get("lesson_number"),
            "invoice_date": today.isoformat(),
            "due_date": today.isoformat(),
            "service_date": booking.get("session_date") or booking.get("lesson_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": booking.get("promo_code"),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Member Account"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial"]),
            "deposit_applied": float(booking.get("deposit_paid", 0) or 0),
            "member_discount_applied": random.choice([False, False, True]),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for skating with us", "Member discount applied", "Lesson package billed", "Paid in full", "Skate rental included"]),
        }
