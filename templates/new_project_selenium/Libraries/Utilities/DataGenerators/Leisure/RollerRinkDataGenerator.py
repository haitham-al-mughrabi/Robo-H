import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RollerRinkDataGenerator:
    """
    Robot Framework library for roller-rink test data: rinks, roller skates,
    skaters, session bookings, skating lessons, skate rentals, memberships and
    party bookings.

    Examples:
    | ${rink}= | Generate Roller Rink | city=Riyadh |
    | ${skater}= | Generate Roller Skater | city=Riyadh |
    | ${booking}= | Generate Roller Rink Session Booking | rink=${rink} | skater=${skater} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SKATE_TYPES = ["Quad Skates", "Inline Skates", "Speed Skates", "Artistic Skates", "Rental Quad Skates", "Rental Inline Skates", "Kids Skates", "Adjustable Kids Skates", "Roller Derby Skates", "Dance Skates"]
    SESSION_TYPES = ["Open Skate", "Family Session", "Adults Only Skate", "Disco Night", "Roller Derby Practice", "Beginner Skate Class", "Kids Skate Camp", "Speed Skating", "Artistic Skating", "Private Session", "Couples Skate", "Glow Skate"]
    SKATER_LEVELS = ["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced", "Racer", "Artistic", "Pro"]
    RINK_SURFACES = ["Maple Wood", "Synthetic Tile", "Concrete", "Polyurethane", "Epoxy"]
    SKATE_BRANDS = ["Riedell", "Sure-Grip", "Bont", "Jackson", "Impala", "Moxi", "Rollerblade", "K2", "Powerslide", "Roces"]
    PARTY_THEMES = ["Glow Party", "Disco Party", "Princess Party", "Superhero Party", "Neon Party", "Retro Roller Party", "Sports Party", "Unicorn Party"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    RINK_NAMES = ["Roller Nights", "Skate City", "Neon Roller Rink", "Disco Wheels", "Roller Mania", "Glide Rink", "The Roller Club", "Spin City Roller Rink"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RollerRinkDataGenerator.FIRST_NAMES)} {random.choice(RollerRinkDataGenerator.LAST_NAMES)}"

    @keyword("Get Roller Rink Skate Types")
    def get_roller_rink_skate_types(self):
        """Returns supported roller skate types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Roller Rink Skate Types |
        """
        return list(self.SKATE_TYPES)

    @keyword("Get Roller Rink Session Types")
    def get_roller_rink_session_types(self):
        """Returns supported roller rink session types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Roller Rink Session Types |
        """
        return list(self.SESSION_TYPES)

    @keyword("Generate Roller Rink")
    def generate_roller_rink(self, name=None, city=None, status=None):
        """Generates a roller rink with floor, sessions, skate fleet, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rink_id``, ``rink_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``floor_area_sqm``, ``floor_surface``, ``floor_condition``, ``rink_shape``, ``capacity``, ``sessions_per_day``, ``session_length_minutes``, ``session_types``, ``quad_skates_count``, ``inline_skates_count``, ``kids_skates_count``, ``skate_sizes``, ``helmet_count``, ``protective_gear_sets``, ``skate_aid_rental``, ``locker_count``, ``dj_booth``, ``disco_ball``, ``lighting_mode``, ``sound_system``, ``cafe``, ``snack_bar``, ``arcade``, ``pro_shop``, ``party_rooms``, ``private_party_available``, ``speed_skating_team``, ``roller_derby_league``, ``skating_lessons``, ``skate_rental_price``, ``admission_price_adult``, ``admission_price_child``, ``family_pack_price``, ``party_package_price``, ``membership_monthly_price``, ``locker_rental_price``, ``helmet_rental_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roller Rink |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.RINK_NAMES)} {city}"
        return {
            "rink_id": f"rlrk_{secrets.token_hex(4)}",
            "rink_code": f"RR-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@rollerrink.example.sa",
            "website": f"https://www.rollerrink_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@roller_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2005, 2024),
            "floor_area_sqm": round(random.uniform(600, 4000), 1),
            "floor_surface": random.choice(self.RINK_SURFACES),
            "floor_condition": random.choice(["excellent", "good", "good", "fair"]),
            "rink_shape": random.choice(["Oval", "Rectangle", "L-shaped", "Custom"]),
            "capacity": random.randint(100, 800),
            "sessions_per_day": random.randint(2, 8),
            "session_length_minutes": random.choice([90, 120, 150, 180]),
            "session_types": random.sample(self.SESSION_TYPES, k=random.randint(4, 8)),
            "quad_skates_count": random.randint(30, 400),
            "inline_skates_count": random.randint(20, 300),
            "kids_skates_count": random.randint(10, 150),
            "skate_sizes": random.sample(["28", "30", "32", "34", "36", "38", "40", "42", "44", "46", "48"], k=random.randint(6, 11)),
            "helmet_count": random.randint(10, 150),
            "protective_gear_sets": random.randint(0, 100),
            "skate_aid_rental": random.choice([True, True, False]),
            "locker_count": random.randint(0, 180),
            "dj_booth": random.choice([True, True, False]),
            "disco_ball": random.choice([True, True, False]),
            "lighting_mode": random.choice(["Party lights", "Disco", "Glow", "Neon", "Standard"]),
            "sound_system": random.choice(["Bose", "JBL", "Yamaha", "Pioneer", "Local Pro Audio"]),
            "cafe": random.choice([True, True, False]),
            "snack_bar": random.choice([True, True, False]),
            "arcade": random.choice([False, False, True]),
            "pro_shop": random.choice([True, False]),
            "party_rooms": random.randint(0, 4),
            "private_party_available": random.choice([True, True, False]),
            "speed_skating_team": random.choice([False, False, True]),
            "roller_derby_league": random.choice([False, False, True]),
            "skating_lessons": random.choice([True, True, False]),
            "skate_rental_price": round(random.uniform(15, 35), 2),
            "admission_price_adult": round(random.uniform(25, 60), 2),
            "admission_price_child": round(random.uniform(15, 40), 2),
            "family_pack_price": round(random.uniform(80, 220), 2),
            "party_package_price": round(random.uniform(350, 1800), 2),
            "membership_monthly_price": round(random.uniform(99, 349), 2),
            "locker_rental_price": round(random.uniform(5, 15), 2),
            "helmet_rental_price": round(random.uniform(5, 15), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(10, 200),
            "staff_count": random.randint(6, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "opening_hours": random.choice(["10:00-23:00", "12:00-00:00", "10:00-01:00", "14:00-02:00", "11:00-23:30"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great DJ nights", "Kids party favorite", "New rental skates", "Beginner lessons available", "Retro disco vibe", "Family friendly"]),
        }

    @keyword("Generate Roller Skate")
    def generate_roller_skate(self, rink=None, skate_type=None, status=None):
        """Generates a roller skate inventory item with type, brand, size, condition, rental and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skate_type`` (default ``None``): Optional skate type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``skate_id``, ``skate_code``, ``skate_type``, ``rink_id``, ``rink_name``, ``city``, ``brand``, ``model``, ``size_eu``, ``size_us``, ``width``, ``color``, ``wheel_type``, ``wheel_hardness``, ``wheel_color``, ``bearing_type``, ``brake_present``, ``lace_condition``, ``boot_material``, ``condition``, ``rental_item``, ``price``, ``rental_price``, ``serial_number``, ``in_use``, ``rental_count``, ``last_cleaned_date``, ``last_maintenance_date``, ``next_maintenance_date``, ``issue_reported``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roller Skate |
        """
        rink = rink or self.generate_roller_rink()
        skate_type = skate_type or random.choice(self.SKATE_TYPES)
        if skate_type not in self.SKATE_TYPES:
            skate_type = "Rental Quad Skates"
        size = random.choice(["28", "30", "32", "34", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45", "46", "48"])
        rental_price = round(float(rink.get("skate_rental_price", 25)) * random.uniform(0.9, 1.15), 2)
        return {
            "skate_id": f"rlsk_{secrets.token_hex(4)}",
            "skate_code": f"SK-{random.randint(10000, 99999)}",
            "skate_type": skate_type,
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "brand": random.choice(self.SKATE_BRANDS),
            "model": random.choice(["Classic", "Pro", "Kids", "Speed", "Dance", "Artistic", "Outdoor", "Fitness"]),
            "size_eu": size,
            "size_us": str(int(size) - 33) if size.isdigit() else size,
            "width": random.choice(["Narrow", "Standard", "Wide"]),
            "color": random.choice(["White", "Black", "Pink", "Blue", "Red", "Purple", "Mint", "Yellow"]),
            "wheel_type": random.choice(["Indoor urethane", "Outdoor urethane", "Hybrid", "Light-up wheels", "Speed wheels"]),
            "wheel_hardness": random.choice(["78A", "82A", "85A", "88A", "92A", "95A"]),
            "wheel_color": random.choice(["White", "Black", "Pink", "Blue", "Glow", "Rainbow"]),
            "bearing_type": random.choice(["ABEC 3", "ABEC 5", "ABEC 7", "ABEC 9", "Swiss"]),
            "brake_present": random.choice([True, True, False]),
            "lace_condition": random.choice(["new", "good", "worn", "needs_replacement"]),
            "boot_material": random.choice(["Leather", "Vinyl", "Synthetic", "Canvas", "Carbon", "Suede"]),
            "condition": random.choice(["excellent", "good", "good", "fair", "worn", "needs_repair"]),
            "rental_item": "Rental" in skate_type or random.choice([False, False, True]),
            "price": round(random.uniform(150, 1800), 2),
            "rental_price": rental_price if "Rental" in skate_type or random.choice([False, True]) else None,
            "serial_number": f"RS-{secrets.token_hex(4).upper()}",
            "in_use": random.choice([False, False, False, True]),
            "rental_count": random.randint(0, 500),
            "last_cleaned_date": (date.today() - timedelta(days=random.randint(0, 7))).isoformat(),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "issue_reported": random.choice([None, None, None, "Wheel loose", "Brake worn", "Lace broken", "Boot stitching torn", "Bearing noisy"]),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "rented", "reserved", "maintenance", "retired", "missing"]),
            "notes": random.choice(["", "Comfortable fit", "Great for beginners", "Kids favorite", "New wheels", "Needs bearing check", "Popular size"]),
        }

    @keyword("Generate Roller Skater")
    def generate_roller_skater(self, name=None, skill_level=None, city=None, status=None):
        """Generates a roller skater with level, preferences, gear, stats, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``skater_id``, ``skater_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``skating_style``, ``preferred_skate_type``, ``skate_size_eu``, ``owns_own_skates``, ``own_skate_brand``, ``owns_helmet``, ``needs_gear_rental``, ``protective_gear_preference``, ``favorite_session``, ``preferred_day``, ``preferred_music_era``, ``sessions_attended``, ``years_skating``, ``can_skate_backwards``, ``can_spin``, ``loves_speed``, ``fear_of_falling``, ``best_trick``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``birthday``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Roller Skater |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.SKATER_LEVELS)
        if skill_level not in self.SKATER_LEVELS:
            skill_level = "Beginner"
        city = city or random.choice(self.CITIES)
        age = random.randint(5, 70)
        return {
            "skater_id": f"rlskr_{secrets.token_hex(4)}",
            "skater_number": f"RS-{random.randint(100000, 999999)}",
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
            "skating_style": random.choice(["Recreational", "Speed", "Artistic", "Dance", "Roller Derby", "Inline Fitness", "Aggressive", "Jam Skating"]),
            "preferred_skate_type": random.choice(self.SKATE_TYPES),
            "skate_size_eu": random.choice(["28", "30", "32", "34", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45", "46", "48"]),
            "owns_own_skates": random.choice([False, False, True]),
            "own_skate_brand": random.choice(self.SKATE_BRANDS) if random.choice([False, True]) else None,
            "owns_helmet": random.choice([False, False, True]),
            "needs_gear_rental": random.choice([True, True, False]),
            "protective_gear_preference": random.sample(["Helmet", "Knee pads", "Elbow pads", "Wrist guards", "None"], k=random.randint(1, 3)),
            "favorite_session": random.choice(self.SESSION_TYPES),
            "preferred_day": random.choice(["Weekend", "Weekday", "Friday", "Saturday", "Evening"]),
            "preferred_music_era": random.choice(["80s", "90s", "2000s", "Current Pop", "Arabic Pop", "Disco", "Mix"]),
            "sessions_attended": random.randint(0, 250),
            "years_skating": round(random.uniform(0, 30), 1),
            "can_skate_backwards": random.choice([False, False, True]),
            "can_spin": random.choice([False, False, True]),
            "loves_speed": random.choice([False, False, True]),
            "fear_of_falling": random.choice([False, False, True]),
            "best_trick": random.choice(["None", "Spin", "Backward skate", "One-foot glide", "Crossovers", "Toe stop spin", "Shoot the duck", "Hockey stop"]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Junior"]) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 3000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "TikTok", "School", "Birthday party"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Loves disco nights", "Fast learner", "Birthday party regular", "Speed skater", "Needs skate fitting", "Brings family"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Roller Rink Session Booking")
    def generate_roller_rink_session_booking(self, rink=None, skater=None, session_type=None, days_from_now=None, status=None):
        """Generates a roller rink session booking with schedule, skaters, rentals, pricing, payment and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``skater_phone``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``guests_count``, ``adults_count``, ``children_count``, ``skate_rentals``, ``skate_type_requested``, ``skate_sizes``, ``helmet_rentals``, ``protective_gear_rentals``, ``locker_rentals``, ``skate_aid_requested``, ``admission_per_person``, ``admission_total``, ``rental_fee``, ``gear_fee``, ``locker_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``waiver_signed``, ``glow_accessories``, ``checked_in``, ``checked_in_at``, ``skated``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Roller Rink Session Booking |
        """
        rink = rink or self.generate_roller_rink()
        skater = skater or self.generate_roller_skater(city=rink.get("city"))
        session_type = session_type or random.choice(rink.get("session_types", self.SESSION_TYPES))
        if session_type not in self.SESSION_TYPES:
            session_type = "Open Skate"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([10, 12, 14, 16, 18, 19, 20, 21])
        duration = int(rink.get("session_length_minutes", 120) or 120)
        guests = random.randint(1, 6)
        adult = random.choice([True, False])
        admission = float(rink.get("admission_price_adult" if adult else "admission_price_child", 40))
        admission_total = round(admission * guests, 2)
        rentals = random.randint(0, guests)
        rental_fee = round(rentals * float(rink.get("skate_rental_price", 25)), 2)
        gear = random.randint(0, min(3, guests))
        gear_fee = round(gear * float(rink.get("helmet_rental_price", 10)), 2)
        subtotal = round(admission_total + rental_fee + gear_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"rlbk_{secrets.token_hex(5)}",
            "booking_reference": f"RRB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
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
            "guests_count": guests,
            "adults_count": random.randint(1, guests),
            "children_count": random.randint(0, max(0, guests - 1)),
            "skate_rentals": rentals,
            "skate_type_requested": random.choice(["Quad", "Inline", "Kids", "Any"]),
            "skate_sizes": random.sample(["34", "36", "38", "40", "42", "44"], k=random.randint(1, min(3, guests))),
            "helmet_rentals": gear,
            "protective_gear_rentals": gear,
            "locker_rentals": random.randint(0, 2),
            "skate_aid_requested": random.choice([False, False, True]),
            "admission_per_person": admission,
            "admission_total": admission_total,
            "rental_fee": rental_fee,
            "gear_fee": gear_fee,
            "locker_fee": round(random.uniform(0, 20), 2),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "ROLL10", "FAMILY15", "GLOW20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Phone", "WhatsApp", "Member Portal"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "glow_accessories": random.choice([False, False, True]) if "Glow" in session_type or "Disco" in session_type else False,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 40))) if day <= date.today() and random.choice([False, True]) else None,
            "skated": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First time skating", "Family outing", "Birthday group", "Needs skate aid", "Prefers inline skates", "Glow night"]),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "active", "completed", "completed", "cancelled", "no_show", "rescheduled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Roller Skating Lesson")
    def generate_roller_skating_lesson(self, rink=None, skater=None, instructor_name=None, days_from_now=None, status=None):
        """Generates a roller skating lesson with instructor, level, focus, schedule, pricing, progress and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``instructor_name`` (default ``None``): Optional instructor name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``skater_age``, ``skater_phone``, ``guardian_phone``, ``instructor_name``, ``instructor_certification``, ``lesson_type``, ``level``, ``lesson_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``focus_skills``, ``skates_provided``, ``protective_gear_provided``, ``skater_level_before``, ``skater_level_after``, ``skills_mastered``, ``progress_notes``, ``homework``, ``fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``attended``, ``instructor_rating``, ``next_lesson_recommended``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roller Skating Lesson |
        """
        rink = rink or self.generate_roller_rink()
        skater = skater or self.generate_roller_skater(city=rink.get("city"))
        instructor_name = instructor_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(9, 20)
        duration = random.choice([30, 45, 60, 90])
        fee = round(random.uniform(70, 250) * (duration / 60.0), 2)
        vat = round(fee * 0.15, 2)
        total = round(fee + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "lesson_id": f"rlls_{secrets.token_hex(5)}",
            "lesson_number": f"RRL-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "skater_age": skater.get("age"),
            "skater_phone": skater.get("phone"),
            "guardian_phone": skater.get("guardian_phone"),
            "instructor_name": instructor_name,
            "instructor_certification": random.choice(["Certified Skating Instructor", "Roller Derby Coach", "Artistic Coach", "Speed Coach", "Instructor Level 2", "Junior Coach"]),
            "lesson_type": random.choice(["Private Lesson", "Semi-Private Lesson", "Group Class", "Beginner Lesson", "Kids Lesson", "Artistic Lesson", "Speed Lesson", "Roller Derby Intro"]),
            "level": skater.get("skill_level", random.choice(self.SKATER_LEVELS)),
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "focus_skills": random.sample(["Balance and posture", "Stopping", "Turning", "Crossovers", "Backward skating", "Spins", "Speed technique", "Falls safely", "Skating backwards", "Artistic moves", "Roller derby basics"], k=random.randint(2, 4)),
            "skates_provided": random.choice([True, True, False]),
            "protective_gear_provided": random.choice([True, True, False]),
            "skater_level_before": random.choice(["Very beginner", "Beginner", "Intermediate", "Advanced"]),
            "skater_level_after": random.choice([None, "Beginner", "Intermediate", "Advanced", "Confident"]),
            "skills_mastered": random.sample(["Standing", "Gliding", "Stopping", "Turning", "Crossovers", "Backward skating", "Spins"], k=random.randint(0, 3)),
            "progress_notes": random.choice(["", "Good balance improvement", "Needs more stopping practice", "Confident on turns", "Still nervous about falling", "Ready for intermediate class"]),
            "homework": random.choice(["", "Practice balance 10 min daily", "Work on stopping", "Try backward skating", "Watch beginner tutorial", "Practice falling safely"]),
            "fee": fee,
            "discount": round(fee * random.choice([0.0, 0.0, 0.05]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Phone", "WhatsApp"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "instructor_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "next_lesson_recommended": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat() if random.choice([False, True]) else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "First lesson", "Parent watching", "Kids class", "Wants speed skating", "Needs beginner skates", "Birthday gift lesson"]),
        }

    @keyword("Generate Roller Skate Rental")
    def generate_roller_skate_rental(self, rink=None, skater=None, skate_type=None, status=None):
        """Generates a roller skate rental record with skate, size, deposit, fee, return and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``skate_type`` (default ``None``): Optional skate type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``phone``, ``skate_type``, ``skate_code``, ``brand``, ``size_eu``, ``size_us``, ``wheel_type``, ``rented_at``, ``returned_at``, ``returned``, ``condition_out``, ``condition_in``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``late_fee``, ``helmet_rented``, ``helmet_fee``, ``protective_gear_rented``, ``socks_required``, ``socks_sold``, ``payment_method``, ``payment_status``, ``currency``, ``staff_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roller Skate Rental |
        """
        rink = rink or self.generate_roller_rink()
        skater = skater or self.generate_roller_skater(city=rink.get("city"))
        skate_type = skate_type or random.choice(self.SKATE_TYPES)
        if skate_type not in self.SKATE_TYPES:
            skate_type = "Rental Quad Skates"
        size = skater.get("skate_size_eu") or random.choice(["34", "36", "38", "40", "42", "44"])
        rented = self._now() - timedelta(minutes=random.randint(30, 240))
        returned = random.choice([False, False, False, True])
        fee = round(float(rink.get("skate_rental_price", 25)) * random.uniform(0.9, 1.15), 2)
        deposit = round(random.uniform(0, 100), 2)
        return {
            "rental_id": f"rlrt_{secrets.token_hex(5)}",
            "rental_number": f"RSR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "phone": skater.get("phone"),
            "skate_type": skate_type,
            "skate_code": f"SK-{random.randint(10000, 99999)}",
            "brand": random.choice(self.SKATE_BRANDS),
            "size_eu": size,
            "size_us": str(int(size) - 33) if str(size).isdigit() else str(size),
            "wheel_type": random.choice(["Indoor urethane", "Light-up wheels", "Outdoor urethane"]),
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 180))) if returned else None,
            "returned": returned,
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "worn", "damaged"]),
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 100), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Wheel chipped", "Brake worn", "Lace torn", "Scuff on boot"]),
            "late_fee": round(random.uniform(0, 25), 2) if not returned and random.choice([False, True]) else 0.0,
            "helmet_rented": random.choice([False, False, True]),
            "helmet_fee": round(random.uniform(5, 15), 2) if random.choice([False, True]) else 0.0,
            "protective_gear_rented": random.choice([False, False, True]),
            "socks_required": random.choice([True, False]),
            "socks_sold": random.choice([False, False, True]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "staff_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["rented", "rented", "rented", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Customer requested smaller size", "Kids skates", "Light-up wheels", "First time rental", "Returned on time"]),
        }

    @keyword("Generate Roller Rink Party Booking")
    def generate_roller_rink_party_booking(self, rink=None, host_name=None, days_from_now=None, status=None):
        """Generates a roller rink party booking with theme, guests, room, food, schedule, pricing and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``host_name`` (default ``None``): Optional host name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``party_id``, ``party_number``, ``rink_id``, ``rink_name``, ``city``, ``host_name``, ``host_phone``, ``host_email``, ``birthday_child_name``, ``birthday_age``, ``party_date``, ``start_time``, ``end_time``, ``start_at``, ``duration_minutes``, ``package_name``, ``party_theme``, ``guests_included``, ``guests_confirmed``, ``adults_attending``, ``party_room``, ``skate_rentals_included``, ``skate_rentals_count``, ``skate_sizes_needed``, ``skate_aid_included``, ``private_rink_time``, ``disco_time_included``, ``decorations_included``, ``food_menu``, ``cake_provided_by``, ``party_host_assigned``, ``party_host_name``, ``waivers_received``, ``package_price``, ``extras``, ``extras_total``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``reminder_sent``, ``checked_in``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Roller Rink Party Booking |
        """
        rink = rink or self.generate_roller_rink()
        host_name = host_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 21, 30]))
        hour = random.choice([11, 12, 13, 14, 15, 16, 17, 18, 19])
        duration = random.choice([120, 150, 180])
        guests = random.randint(8, 30)
        theme = random.choice(self.PARTY_THEMES)
        package = random.choice(["Bronze Party", "Silver Party", "Gold Party", "Deluxe Party", "VIP Party"])
        price = {"Bronze Party": 55, "Silver Party": 75, "Gold Party": 95, "Deluxe Party": 125, "VIP Party": 160}.get(package, 75)
        subtotal = round(price * guests, 2)
        extras = []
        for desc, cost in random.sample([("Extra guest", price), ("Party room 30 min", 250), ("Cake", 350), ("Balloons decor", 250), ("Photographer", 500), ("Pizza platters", 450), ("Goodie bags", 300), ("Private DJ", 600)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        discount = round((subtotal + extras_total) * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + extras_total - discount) * 0.15, 2)
        total = round(subtotal + extras_total - discount + vat, 2)
        deposit = round(total * random.choice([0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "party_id": f"rlpy_{secrets.token_hex(5)}",
            "party_number": f"RRP-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "rink_id": rink.get("rink_id"),
            "rink_name": rink.get("name"),
            "city": rink.get("city"),
            "host_name": host_name,
            "host_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "host_email": f"party_{secrets.token_hex(3)}@example.sa",
            "birthday_child_name": self._person(),
            "birthday_age": random.randint(4, 15),
            "party_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "end_time": (start + timedelta(minutes=duration)).strftime("%H:%M"),
            "start_at": self._iso(start),
            "duration_minutes": duration,
            "package_name": package,
            "party_theme": theme,
            "guests_included": guests,
            "guests_confirmed": random.randint(0, guests),
            "adults_attending": random.randint(2, 10),
            "party_room": random.choice(["Party Room A", "Party Room B", "VIP Room", "Cafe Area"]),
            "skate_rentals_included": random.choice([True, True, False]),
            "skate_rentals_count": guests if random.choice([False, True]) else 0,
            "skate_sizes_needed": random.sample(["30", "32", "34", "36", "38", "40", "42"], k=random.randint(2, 5)),
            "skate_aid_included": random.choice([False, False, True]),
            "private_rink_time": random.choice([False, False, True]),
            "disco_time_included": random.choice([True, True, False]),
            "decorations_included": random.choice([True, True, False]),
            "food_menu": random.sample(["Pizza", "Chicken nuggets", "Fries", "Hot dogs", "Popcorn", "Cake", "Ice cream", "Juice boxes", "Soft drinks"], k=random.randint(3, 6)),
            "cake_provided_by": random.choice(["Rink", "Family", "Not decided"]),
            "party_host_assigned": random.choice([True, True, False]),
            "party_host_name": self._person(),
            "waivers_received": random.choice([True, True, False]),
            "package_price": subtotal,
            "extras": extras,
            "extras_total": extras_total,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "reminder_sent": random.choice([False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "deposit_paid", "completed", "cancelled"])),
            "notes": random.choice(["", "Glow party theme", "Parents will bring cake", "Needs skate size list", "VIP room requested", "School friends invited", "Allergy info received"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Roller Rink Membership")
    def generate_roller_rink_membership(self, rink=None, skater=None, tier=None, status=None):
        """Generates a roller rink membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``rink`` (default ``None``): Optional rink value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional skater value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``rink_id``, ``rink_name``, ``city``, ``skater_id``, ``skater_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_sessions_included``, ``free_sessions_used``, ``discount_percent``, ``free_skate_rental``, ``priority_session_booking``, ``free_helmet_rental``, ``lesson_discount_percent``, ``party_discount_percent``, ``free_guest_passes``, ``locker_discount``, ``birthday_skate_free``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Junior``.

        Example:
        | ${result}= | Generate Roller Rink Membership |
        """
        rink = rink or self.generate_roller_rink()
        skater = skater or self.generate_roller_skater(city=rink.get("city"))
        tier = tier or random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Junior"])
        price_map = {"Basic": 99, "Silver": 199, "Gold": 349, "VIP": 599, "Family": 499, "Student": 79, "Junior": 69}
        price = round(float(price_map.get(tier, 199)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"rlms_{secrets.token_hex(5)}",
            "membership_number": f"RLM-{random.randint(100000, 999999)}",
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
            "free_sessions_included": {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 999, "Family": 6, "Student": 2, "Junior": 2}.get(tier, 2),
            "free_sessions_used": random.randint(0, 4),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Junior": 10}.get(tier, 10),
            "free_skate_rental": tier in ("Gold", "VIP", "Family", "Junior") or random.choice([False, True]),
            "priority_session_booking": tier in ("Gold", "VIP", "Family"),
            "free_helmet_rental": random.choice([False, True]),
            "lesson_discount_percent": random.choice([0, 10, 15, 20]),
            "party_discount_percent": random.choice([0, 10, 15, 20]),
            "free_guest_passes": random.randint(0, 3),
            "locker_discount": random.choice([False, True]),
            "birthday_skate_free": random.choice([True, True, False]),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1200), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves disco nights", "Family membership", "Junior skater", "VIP member", "Regular weekend skater", "Speed skating fan"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
