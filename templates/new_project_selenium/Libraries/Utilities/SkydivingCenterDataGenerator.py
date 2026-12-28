import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SkydivingCenterDataGenerator:
    """
    Robot Framework library for skydiving-center test data: drop zones,
    instructors, skydivers, jump bookings, jump logs, parachute rigs,
    memberships and invoices.

    Examples:
    | ${center}= | Generate Skydiving Center | city=Riyadh |
    | ${instructor}= | Generate Skydiving Instructor | center=${center} |
    | ${booking}= | Generate Skydiving Jump Booking | center=${center} | skydiver=${skydiver} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    JUMP_TYPES = ["Tandem Skydive", "Accelerated Freefall (AFF)", "Static Line", "Tandem Package", "Solo Jump", "Formation Skydiving (FS)", "Freefly", "Wingsuit", "Canopy Piloting", "Night Jump", "Helicopter Jump", "Balloon Jump", "Hop and Pop", "Coach Jump", "AFF Level 1", "AFF Level 2"]
    LICENSE_LEVELS = ["Student", "AFF Student", "A License", "B License", "C License", "D License", "Tandem Student", "Pro", "Tandem Master", "Instructor"]
    AIRCRAFT_TYPES = ["Cessna Caravan", "Cessna 182", "De Havilland Twin Otter", "Pilatus Porter", "King Air", "MI-8 Helicopter", "Hot Air Balloon"]
    RIG_TYPES = ["Tandem Rig", "Student Rig", "Main Rig", "Packing Rig", "AFF Rig", "Wingsuit Rig", "Demo Rig"]
    RIG_BRANDS = ["Vector", "Javelin", "Curv", "Icon", "Atom", "Mirage", "Sigma", "Paratec"]
    CANOPY_BRANDS = ["Performance Designs", "Icarus", "Fluid", "NZ Aerosports", "Icarus World", "Aerodyne", "Valkyrie"]
    WEATHER_TYPES = ["Clear", "Partly Cloudy", "Windy", "Gusty", "Cloudy", "Hazy", "Hot", "Dusty"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CENTER_NAMES = ["Sky High Drop Zone", "Desert Skydive", "Riyadh Skydiving Club", "Freefall Arabia", "Blue Sky Drop Zone", "Oasis Skydive", "Altitude Drop Zone", "Sky Fall Adventures"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SkydivingCenterDataGenerator.FIRST_NAMES)} {random.choice(SkydivingCenterDataGenerator.LAST_NAMES)}"

    @keyword("Get Skydiving Jump Types")
    def get_skydiving_jump_types(self):
        """Returns supported skydiving jump types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Skydiving Jump Types |
        """
        return list(self.JUMP_TYPES)

    @keyword("Get Skydiving License Levels")
    def get_skydiving_license_levels(self):
        """Returns supported skydiving license levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Skydiving License Levels |
        """
        return list(self.LICENSE_LEVELS)

    @keyword("Generate Skydiving Center")
    def generate_skydiving_center(self, name=None, city=None, status=None):
        """Generates a skydiving center with drop zone, aircraft, instructors, rigs, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``center_id``, ``center_code``, ``name``, ``owner_name``, ``chief_instructor``, ``safety_officer``, ``city``, ``district``, ``drop_zone_name``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``dropzone_area_sqm``, ``landing_area_sqm``, ``altitude_ft``, ``freefall_seconds``, ``aircraft_count``, ``aircraft_types``, ``tandem_instructors``, ``aff_instructors``, ``coaches_count``, ``packers_count``, ``pilots_count``, ``rigs_count``, ``tandem_rigs``, ``student_rigs``, ``main_rigs``, ``jump_types``, ``tandem_jump_price``, ``deluxe_tandem_price``, ``aff_level_price``, ``coach_jump_price``, ``video_package_price``, ``night_jump_price``, ``currency``, ``video_available``, ``freefall_photos_available``, ``training_facility``, ``packing_area``, ``wind_tunnel``, ``gear_shop``, ``cafe``, ``camping_area``, ``swimming_pool``, ``showers``, ``lockers``, ``spectator_area``, ``go_pro_offer``, ``solo_licensed_jumpers_welcome``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``parking_spaces``, ``wheelchair_accessible``, ``weather_dependent``, ``operating_days``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skydiving Center |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CENTER_NAMES)} {city}"
        return {
            "center_id": f"skdc_{secrets.token_hex(4)}",
            "center_code": f"SD-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "chief_instructor": self._person(),
            "safety_officer": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "drop_zone_name": random.choice(["Desert Drop Zone", "Oasis Airfield", "Red Sands DZ", "Mountain View DZ", "Coastal DZ"]),
            "address": f"{random.choice(['Airport Road', 'Highway 40', 'Desert Road', 'King Fahd Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"fly_{secrets.token_hex(3)}@skydive.example.sa",
            "website": f"https://www.skydive_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2010, 2024),
            "dropzone_area_sqm": round(random.uniform(50000, 500000), 1),
            "landing_area_sqm": round(random.uniform(5000, 60000), 1),
            "altitude_ft": random.choice([10000, 12000, 13000, 14000, 15000, 16000]),
            "freefall_seconds": random.choice([40, 45, 50, 55, 60, 65, 70]),
            "aircraft_count": random.randint(1, 5),
            "aircraft_types": random.sample(self.AIRCRAFT_TYPES, k=random.randint(1, 3)),
            "tandem_instructors": random.randint(2, 20),
            "aff_instructors": random.randint(1, 10),
            "coaches_count": random.randint(1, 12),
            "packers_count": random.randint(1, 10),
            "pilots_count": random.randint(1, 6),
            "rigs_count": random.randint(5, 80),
            "tandem_rigs": random.randint(2, 25),
            "student_rigs": random.randint(0, 15),
            "main_rigs": random.randint(0, 30),
            "jump_types": random.sample(self.JUMP_TYPES, k=random.randint(3, 8)),
            "tandem_jump_price": round(random.uniform(600, 1800), 2),
            "deluxe_tandem_price": round(random.uniform(900, 2500), 2),
            "aff_level_price": round(random.uniform(1000, 2200), 2),
            "coach_jump_price": round(random.uniform(150, 350), 2),
            "video_package_price": round(random.uniform(150, 450), 2),
            "night_jump_price": round(random.uniform(800, 2000), 2),
            "currency": "SAR",
            "video_available": random.choice([True, True, False]),
            "freefall_photos_available": random.choice([True, True, False]),
            "training_facility": random.choice([True, True, False]),
            "packing_area": random.choice([True, True, False]),
            "wind_tunnel": random.choice([False, False, True]),
            "gear_shop": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "camping_area": random.choice([False, False, True]),
            "swimming_pool": random.choice([False, False, True]),
            "showers": random.choice([True, True, False]),
            "lockers": random.choice([True, True, False]),
            "spectator_area": random.choice([True, True, False]),
            "go_pro_offer": random.choice([True, True, False]),
            "solo_licensed_jumpers_welcome": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 300),
            "wheelchair_accessible": random.choice([True, True, False]),
            "weather_dependent": True,
            "operating_days": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], k=random.randint(4, 7)),
            "opening_hours": random.choice(["06:00-18:00", "07:00-18:00", "06:00-20:00", "08:00-17:00", "05:30-19:00"]),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(10, 3000),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "weather_hold", "seasonal", "closed"]),
            "notes": random.choice(["", "Tandem specialists", "AFF academy", "Spectacular desert views", "Night jumps monthly", "New aircraft", "Video package popular"]),
        }

    @keyword("Generate Skydiving Instructor")
    def generate_skydiving_instructor(self, center=None, name=None, status=None):
        """Generates a skydiving instructor with ratings, experience, jump stats, languages and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``name``, ``gender``, ``age``, ``center_id``, ``center_name``, ``city``, ``phone``, ``email``, ``role``, ``ratings``, ``license_level``, ``license_number``, ``license_expiry``, ``experience_years``, ``total_jumps``, ``tandem_jumps``, ``aff_jumps``, ``instructor_jumps``, ``favorite_discipline``, ``languages``, ``years_at_center``, ``jumps_per_week``, ``students_total``, ``safety_record_clean``, ``medical_valid``, ``canopy_course``, ``video_rating``, ``reviews_count``, ``rating``, ``emergency_contact``, ``emergency_phone``, ``work_days``, ``shift``, ``availability``, ``hourly_rate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skydiving Instructor |
        """
        center = center or self.generate_skydiving_center()
        name = name or self._person()
        jumps = random.randint(500, 12000)
        return {
            "instructor_id": f"skst_{secrets.token_hex(4)}",
            "instructor_code": f"SDI-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(23, 55),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"instructor_{secrets.token_hex(3)}@skydive.example.sa",
            "role": random.choice(["Tandem Instructor", "AFF Instructor", "Coach", "Static Line Instructor", "Chief Instructor", "Wingsuit Coach"]),
            "ratings": random.sample(["Tandem Instructor", "AFF Instructor", "Coach", "Static Line Instructor", "Wingsuit Instructor", "Canopy Coach", "Night Jump"], k=random.randint(2, 5)),
            "license_level": random.choice(["D License", "Tandem Master", "Instructor", "Examiner"]),
            "license_number": f"SDI-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 700))).isoformat(),
            "experience_years": random.randint(2, 30),
            "total_jumps": jumps,
            "tandem_jumps": random.randint(50, int(jumps)),
            "aff_jumps": random.randint(0, int(jumps)),
            "instructor_jumps": random.randint(0, int(jumps * 0.7)),
            "favorite_discipline": random.choice(["Tandem", "Freefly", "Formation Skydiving", "Wingsuit", "Canopy Piloting", "AFF Training"]),
            "languages": random.sample(["Arabic", "English", "French", "Tagalog", "Hindi"], k=random.randint(1, 2)),
            "years_at_center": round(random.uniform(0.5, 15), 1),
            "jumps_per_week": random.randint(5, 60),
            "students_total": random.randint(20, 3000),
            "safety_record_clean": random.choice([True, True, True, False]),
            "medical_valid": random.choice([True, True, True, False]),
            "canopy_course": random.choice([False, False, True]),
            "video_rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(0, 600),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "work_days": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], k=random.randint(3, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Full Day", "Weekend"]),
            "availability": random.choice(["available", "available", "busy", "on_leave", "weather_hold"]),
            "hourly_rate": round(random.uniform(150, 500), 2),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "jumping", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Great with nervous first-timers", "Tandem specialist", "AFF instructor", "High-energy coach", "Veteran jumper", "Excellent video skills"]),
        }

    @keyword("Generate Skydiver")
    def generate_skydiver(self, name=None, license_level=None, city=None, status=None):
        """Generates a skydiver with license, jump history, goals, preferences, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``license_level`` (default ``None``): Optional license level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``skydiver_id``, ``skydiver_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``license_level``, ``license_number``, ``license_expiry``, ``total_jumps``, ``last_jump_date``, ``jumps_last_12_months``, ``tandem_jumps``, ``aff_jumps``, ``freefall_time_minutes``, ``max_altitude_ft``, ``preferred_discipline``, ``goal``, ``fear_level``, ``motion_sickness``, ``medical_conditions``, ``weight_kg``, ``height_cm``, ``video_package``, ``photo_package``, ``own_gear``, ``owns_altimeter``, ``owns_helmet``, ``owns_jumpsuit``, ``favorite_drop_zone``, ``preferred_jump_time``, ``language``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Skydiver |
        """
        name = name or self._person()
        license_level = license_level or random.choice(self.LICENSE_LEVELS)
        if license_level not in self.LICENSE_LEVELS:
            license_level = "Tandem Student"
        city = city or random.choice(self.CITIES)
        age = random.randint(18, 70)
        jumps = random.randint(0, 600)
        if license_level == "Tandem Student":
            jumps = 0
        return {
            "skydiver_id": f"skdv_{secrets.token_hex(4)}",
            "skydiver_number": f"SDV-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"skydiver_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "license_level": license_level,
            "license_number": f"SKY-{random.randint(100000, 999999)}" if license_level not in ("Student", "AFF Student", "Tandem Student") else None,
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 700))).isoformat() if license_level not in ("Student", "AFF Student", "Tandem Student") else None,
            "total_jumps": jumps,
            "last_jump_date": (date.today() - timedelta(days=random.randint(1, 400))).isoformat() if jumps else None,
            "jumps_last_12_months": random.randint(0, 150),
            "tandem_jumps": random.randint(1, 10) if jumps else 0,
            "aff_jumps": random.randint(0, 25),
            "freefall_time_minutes": round(random.uniform(0, 600), 1),
            "max_altitude_ft": random.choice([10000, 12000, 14000, 15000, 16000]) if jumps else None,
            "preferred_discipline": random.choice(["Tandem", "AFF", "Freefly", "Formation", "Wingsuit", "Canopy", "Fun Jumps"]),
            "goal": random.choice(["Complete first tandem", "Get A License", "Get B License", "Become instructor", "Wingsuit flying", "100th jump", "Compete in FS", "Overcome fear of heights"]),
            "fear_level": random.choice(["Excited", "Nervous", "Very nervous", "Fearless", "Calm"]),
            "motion_sickness": random.choice([False, False, False, True]),
            "medical_conditions": random.sample(["None", "None", "None", "Heart condition", "Epilepsy", "Back injury", "Pregnancy", "Recent surgery", "Asthma"], k=random.randint(1, 2)),
            "weight_kg": random.randint(45, 110),
            "height_cm": random.randint(150, 198),
            "video_package": random.choice([False, True]),
            "photo_package": random.choice([False, True]),
            "own_gear": random.choice([False, False, True]),
            "owns_altimeter": random.choice([False, False, True]),
            "owns_helmet": random.choice([False, False, True]),
            "owns_jumpsuit": random.choice([False, False, True]),
            "favorite_drop_zone": random.choice(self.CENTER_NAMES),
            "preferred_jump_time": random.choice(["Sunrise", "Morning", "Afternoon", "Sunset", "Night"]),
            "language": random.choice(["Arabic", "English", "French"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Friend", "Instagram", "Gift voucher", "Google", "YouTube", "Corporate event"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "student", "inactive"]),
            "notes": random.choice(["", "First tandem booked", "Working toward AFF", "Loves freefly", "Nervous first-timer", "Gift voucher holder", "Regular fun jumper"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Skydiving Jump Booking")
    def generate_skydiving_jump_booking(self, center=None, skydiver=None, instructor=None, jump_type=None, days_from_now=None, status=None):
        """Generates a skydiving jump booking with jump type, instructor, schedule, weather, pricing and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``skydiver`` (default ``None``): Optional skydiver value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``jump_type`` (default ``None``): Optional jump type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``center_id``, ``center_name``, ``city``, ``skydiver_id``, ``skydiver_name``, ``skydiver_phone``, ``instructor_id``, ``instructor_name``, ``jump_type``, ``tandem_jump``, ``booking_date``, ``start_time``, ``start_at``, ``slots_count``, ``altitude_ft``, ``freefall_seconds``, ``aircraft_type``, ``weight_kg``, ``height_cm``, ``waiver_signed``, ``medical_declaration_signed``, ``age_verified``, ``weight_verified``, ``training_completed``, ``weather_forecast``, ``wind_speed_knots``, ``cloud_ceiling_ft``, ``weather_status``, ``video_package``, ``photo_package``, ``video_fee``, ``photo_fee``, ``extras``, ``extras_total``, ``jump_price``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``rescheduled``, ``reschedule_reason``, ``checked_in``, ``jumped``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Skydiving Jump Booking |
        """
        center = center or self.generate_skydiving_center()
        skydiver = skydiver or self.generate_skydiver(city=center.get("city"))
        instructor = instructor or self.generate_skydiving_instructor(center)
        jump_type = jump_type or random.choice(center.get("jump_types", self.JUMP_TYPES))
        if jump_type not in self.JUMP_TYPES:
            jump_type = "Tandem Skydive"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([6, 7, 8, 9, 10, 11, 12, 14, 15, 16])
        tandem = "Tandem" in jump_type
        price_map = {"Tandem Skydive": center.get("tandem_jump_price", 900), "Tandem Package": center.get("deluxe_tandem_price", 1200), "AFF Level 1": center.get("aff_level_price", 1500), "AFF Level 2": center.get("aff_level_price", 1500), "Accelerated Freefall (AFF)": center.get("aff_level_price", 1500), "Solo Jump": center.get("coach_jump_price", 220), "Coach Jump": center.get("coach_jump_price", 220), "Night Jump": center.get("night_jump_price", 1200), "Helicopter Jump": center.get("deluxe_tandem_price", 1200), "Balloon Jump": center.get("deluxe_tandem_price", 1200)}
        base = float(price_map.get(jump_type, center.get("coach_jump_price", 220)))
        video = random.choice([False, True])
        video_fee = float(center.get("video_package_price", 250)) if video else 0.0
        photos_fee = round(random.uniform(0, 150), 2) if random.choice([False, True]) else 0.0
        extras = []
        for desc, cost in random.sample([("Additional video editing", 100), ("Freefall photo package", 150), ("Merchandise T-shirt", 80), ("Jump certificate frame", 60), ("Observer ride", 200)], k=random.randint(0, 2)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(base + video_fee + photos_fee + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"skbk_{secrets.token_hex(5)}",
            "booking_reference": f"SDB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "skydiver_id": skydiver.get("skydiver_id"),
            "skydiver_name": skydiver.get("name"),
            "skydiver_phone": skydiver.get("phone"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "jump_type": jump_type,
            "tandem_jump": tandem,
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "slots_count": random.randint(1, 4),
            "altitude_ft": int(center.get("altitude_ft", 14000) or 14000),
            "freefall_seconds": int(center.get("freefall_seconds", 60) or 60),
            "aircraft_type": random.choice(center.get("aircraft_types", self.AIRCRAFT_TYPES)),
            "weight_kg": skydiver.get("weight_kg", random.randint(50, 100)),
            "height_cm": skydiver.get("height_cm", random.randint(150, 195)),
            "waiver_signed": random.choice([True, True, True, False]),
            "medical_declaration_signed": random.choice([True, True, True, False]),
            "age_verified": random.choice([True, True, True, False]),
            "weight_verified": random.choice([True, True, True, False]),
            "training_completed": random.choice([True, True, False]) if tandem else random.choice([True, False]),
            "weather_forecast": random.choice(self.WEATHER_TYPES),
            "wind_speed_knots": random.randint(0, 22),
            "cloud_ceiling_ft": random.randint(3500, 15000),
            "weather_status": random.choice(["GO", "GO", "GO", "HOLD", "NO_GO"]),
            "video_package": video,
            "photo_package": photos_fee > 0,
            "video_fee": video_fee,
            "photo_fee": photos_fee,
            "extras": extras,
            "extras_total": extras_total,
            "jump_price": base,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SKY10", "FIRSTJUMP15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "Gift Voucher", "Hotel Concierge"]),
            "rescheduled": random.choice([False, False, False, True]),
            "reschedule_reason": random.choice([None, None, None, "Weather", "Aircraft maintenance", "Instructor unavailable", "Customer request"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "jumped": random.choice([True, True, False]) if day < date.today() and random.choice([False, True]) else None,
            "satisfaction_rating": random.choice([None, None, 5, 5, 5, 4]) if day < date.today() else None,
            "notes": random.choice(["", "First skydive", "Gift voucher", "Wants video", "Nervous jumper", "BMI check done", "Weather backup date"]),
            "status": status or ("completed" if day < date.today() and random.choice([False, True]) else random.choice(["pending", "confirmed", "confirmed", "confirmed", "checked_in", "completed", "cancelled", "weather_cancelled", "no_show"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Skydiving Jump Log")
    def generate_skydiving_jump_log(self, skydiver=None, center=None, instructor=None, status=None):
        """Generates a skydiving jump log entry with altitude, freefall, canopy, landing, video and status.

        Arguments:
        - ``skydiver`` (default ``None``): Optional skydiver value; the default or a generated value is used when omitted.
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``jump_log_id``, ``jump_number``, ``center_id``, ``center_name``, ``city``, ``skydiver_id``, ``skydiver_name``, ``instructor_id``, ``instructor_name``, ``jump_type``, ``jump_datetime``, ``aircraft_type``, ``exit_altitude_ft``, ``deployment_altitude_ft``, ``freefall_seconds``, ``freefall_distance_m``, ``exit_weight_kg``, ``jumpsuit_type``, ``rig_type``, ``main_canopy``, ``main_canopy_size_sqft``, ``canopy_ride_seconds``, ``opening_shock``, ``canopy_maneuvers``, ``landing_standing``, ``landing_accuracy_m``, ``wind_speed_knots``, ``temperature_c``, ``weather``, ``formation_size``, ``video_recorded``, ``debate_notes``, ``instructor_signature``, ``student_signature``, ``logbook_stamped``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Skydiving Jump Log |
        """
        center = center or self.generate_skydiving_center()
        skydiver = skydiver or self.generate_skydiver(city=center.get("city"))
        instructor = instructor or self.generate_skydiving_instructor(center)
        jump_dt = self._now() - timedelta(days=random.randint(0, 30), hours=random.randint(0, 8))
        altitude = random.choice([10000, 12000, 14000, 15000, 16000])
        freefall = random.randint(35, 70)
        return {
            "jump_log_id": f"sklg_{secrets.token_hex(5)}",
            "jump_number": random.randint(1, 500),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "skydiver_id": skydiver.get("skydiver_id"),
            "skydiver_name": skydiver.get("name"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "jump_type": random.choice(self.JUMP_TYPES),
            "jump_datetime": self._iso(jump_dt),
            "aircraft_type": random.choice(center.get("aircraft_types", self.AIRCRAFT_TYPES)),
            "exit_altitude_ft": altitude,
            "deployment_altitude_ft": random.choice([3500, 4000, 4500, 5000, 5500]),
            "freefall_seconds": freefall,
            "freefall_distance_m": round(freefall * random.uniform(45, 55), 1),
            "exit_weight_kg": random.randint(50, 110),
            "jumpsuit_type": random.choice(["Student suit", "Tandem suit", "Freefly suit", "Wingsuit", "FS suit"]),
            "rig_type": random.choice(self.RIG_TYPES),
            "main_canopy": random.choice(["Navigator 260", "Sabre 150", "Spectre 170", "Pilot 188", "Katana 107", "Storm 135"]),
            "main_canopy_size_sqft": random.choice([107, 135, 150, 170, 188, 210, 260]),
            "canopy_ride_seconds": random.randint(180, 420),
            "opening_shock": random.choice(["Soft", "Normal", "Hard", "Line twist", "Slider hesitation"]),
            "canopy_maneuvers": random.sample(["Braking turns", "360 turn", "S-turns", "Flare landing", "Pattern", "Holding area", "Crosswind landing"], k=random.randint(1, 4)),
            "landing_standing": random.choice([True, True, True, False]),
            "landing_accuracy_m": round(random.uniform(0, 25), 1),
            "wind_speed_knots": random.randint(0, 18),
            "temperature_c": round(random.uniform(15, 38), 1),
            "weather": random.choice(self.WEATHER_TYPES),
            "formation_size": random.choice([1, 1, 2, 4, 8, 12]),
            "video_recorded": random.choice([False, True]),
            "debate_notes": random.choice(["", "Great exit", "Clean opening", "Watch altitude awareness", "Good landing", "Line twist corrected", "Next jump can try freefly"]),
            "instructor_signature": random.choice([True, True, True, False]),
            "student_signature": True,
            "logbook_stamped": random.choice([True, True, False]),
            "currency": "SAR",
            "status": status or random.choice(["logged", "logged", "logged", "verified", "pending_signature", "void"]),
        }

    @keyword("Generate Skydiving Equipment Rig")
    def generate_skydiving_equipment_rig(self, center=None, rig_type=None, status=None):
        """Generates a parachute rig with containers, canopies, AAD, repack dates, condition and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``rig_type`` (default ``None``): Optional rig type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rig_id``, ``rig_code``, ``rig_type``, ``center_id``, ``center_name``, ``city``, ``container_brand``, ``container_model``, ``serial_number``, ``color``, ``sizes``, ``main_canopy_brand``, ``main_canopy_model``, ``main_canopy_size_sqft``, ``main_canopy_condition``, ``reserve_canopy_brand``, ``reserve_canopy_model``, ``reserve_canopy_size_sqft``, ``aad_brand``, ``aad_model``, ``aad_serial``, ``aad_expiry``, ``aad_cutaway_altitude_ft``, ``last_pack_date``, ``repack_due_date``, ``repack_overdue``, ``pack_cycle_days``, ``packer_name``, ``main_lines_condition``, ``riser_condition``, ``cutaway_handle_checked``, ``reserve_handle_checked``, ``total_jumps``, ``jumps_since_pack``, ``assigned_instructor``, ``assigned_student``, ``retirement_due_jumps``, ``reserve_repack_current``, ``currency``, ``replacement_value``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skydiving Equipment Rig |
        """
        center = center or self.generate_skydiving_center()
        rig_type = rig_type or random.choice(self.RIG_TYPES)
        if rig_type not in self.RIG_TYPES:
            rig_type = "Main Rig"
        last_pack = date.today() - timedelta(days=random.randint(1, 170))
        repack_due = last_pack + timedelta(days=180)
        return {
            "rig_id": f"skrg_{secrets.token_hex(4)}",
            "rig_code": f"RIG-{random.randint(1, 200):03d}",
            "rig_type": rig_type,
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "container_brand": random.choice(self.RIG_BRANDS),
            "container_model": random.choice(["Vector 3", "Javelin", "Curv 2.1", "Icon", "Atom", "Mirage G4", "Sigma"]),
            "serial_number": f"RG-{secrets.token_hex(4).upper()}",
            "color": random.choice(["Black", "Blue", "Red", "Grey", "Green", "Orange", "Camo"]),
            "sizes": random.choice(["XS", "S", "M", "L", "XL"]),
            "main_canopy_brand": random.choice(self.CANOPY_BRANDS),
            "main_canopy_model": random.choice(["Sabre 3", "Spectre", "Pilot", "Navigator", "Katana", "Storm", "NZ Aura"]),
            "main_canopy_size_sqft": random.choice([107, 135, 150, 170, 188, 210, 260]),
            "main_canopy_condition": random.choice(["excellent", "good", "good", "fair", "needs_line_check"]),
            "reserve_canopy_brand": random.choice(["Performance Designs", "Icarus", "Fluid", "Paratec"]),
            "reserve_canopy_model": random.choice(["Reserve", "PD Reserve", "Smart", "Nano", "Techno"]),
            "reserve_canopy_size_sqft": random.choice([143, 160, 176, 193, 218]),
            "aad_brand": random.choice(["Cypres", "Vigil", "M2", "Argus"]),
            "aad_model": random.choice(["Cypres 2", "Vigil 2", "M2", "Argus A2"]),
            "aad_serial": f"AAD-{random.randint(10000, 99999)}",
            "aad_expiry": (date.today() + timedelta(days=random.randint(30, 800))).isoformat(),
            "aad_cutaway_altitude_ft": random.choice([750, 840, 1000]),
            "last_pack_date": last_pack.isoformat(),
            "repack_due_date": repack_due.isoformat(),
            "repack_overdue": repack_due < date.today(),
            "pack_cycle_days": 180,
            "packer_name": self._person(),
            "main_lines_condition": random.choice(["good", "good", "excellent", "frayed"]),
            "riser_condition": random.choice(["excellent", "good", "good", "worn"]),
            "cutaway_handle_checked": random.choice([True, True, True, False]),
            "reserve_handle_checked": random.choice([True, True, True, False]),
            "total_jumps": random.randint(10, 3000),
            "jumps_since_pack": random.randint(0, 60),
            "assigned_instructor": self._person() if random.choice([False, True]) else None,
            "assigned_student": self._person() if random.choice([False, True]) else None,
            "retirement_due_jumps": random.randint(1000, 5000),
            "reserve_repack_current": not (repack_due < date.today()) and random.choice([True, True, False]),
            "currency": "SAR",
            "replacement_value": round(random.uniform(8000, 35000), 2),
            "status": status or random.choice(["available", "available", "available", "in_use", "packed", "needs_repack", "needs_inspection", "retired", "maintenance"]),
            "notes": random.choice(["", "Recently packed", "Repack due soon", "Tandem rig", "Student rig", "New main canopy", "AAD battery checked", "Backup rig"]),
        }

    @keyword("Generate Skydiving Membership")
    def generate_skydiving_membership(self, center=None, skydiver=None, tier=None, status=None):
        """Generates a skydiving membership with tier, price, jump credits, benefits, dates and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``skydiver`` (default ``None``): Optional skydiver value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``center_id``, ``center_name``, ``city``, ``skydiver_id``, ``skydiver_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_jumps_included``, ``free_jumps_used``, ``jump_discount_percent``, ``video_discount_percent``, ``priority_booking``, ``free_gear_rental``, ``free_packing``, ``free_altimeter_rental``, ``coaching_discount_percent``, ``night_jump_discount_percent``, ``guest_pass``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Bronze``, ``Silver``, ``Gold``, ``Platinum``, ``Student``, ``Team``, ``Unlimited``.

        Example:
        | ${result}= | Generate Skydiving Membership |
        """
        center = center or self.generate_skydiving_center()
        skydiver = skydiver or self.generate_skydiver(city=center.get("city"))
        tier = tier or random.choice(["Basic", "Bronze", "Silver", "Gold", "Platinum", "Student", "Team", "Unlimited"])
        price_map = {"Basic": 299, "Bronze": 599, "Silver": 999, "Gold": 1799, "Platinum": 2999, "Student": 199, "Team": 1499, "Unlimited": 4999}
        price = round(float(price_map.get(tier, 999)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"skms_{secrets.token_hex(5)}",
            "membership_number": f"SKM-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "skydiver_id": skydiver.get("skydiver_id"),
            "skydiver_name": skydiver.get("name"),
            "phone": skydiver.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Annual", "Quarterly", "Seasonal"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_jumps_included": {"Basic": 0, "Bronze": 1, "Silver": 2, "Gold": 4, "Platinum": 8, "Student": 1, "Team": 4, "Unlimited": 999}.get(tier, 2),
            "free_jumps_used": random.randint(0, 4),
            "jump_discount_percent": {"Basic": 5, "Bronze": 10, "Silver": 15, "Gold": 20, "Platinum": 25, "Student": 10, "Team": 20, "Unlimited": 20}.get(tier, 10),
            "video_discount_percent": random.choice([0, 10, 15, 20]),
            "priority_booking": tier in ("Gold", "Platinum", "Unlimited"),
            "free_gear_rental": tier in ("Gold", "Platinum", "Team", "Unlimited") or random.choice([False, True]),
            "free_packing": tier in ("Platinum", "Unlimited") or random.choice([False, False, True]),
            "free_altimeter_rental": random.choice([False, False, True]),
            "coaching_discount_percent": random.choice([0, 10, 15, 20]),
            "night_jump_discount_percent": random.choice([0, 10, 15]),
            "guest_pass": random.randint(0, 2),
            "loyalty_points": random.randint(0, 5000),
            "total_saved": round(random.uniform(0, 2500), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Fun jumper", "Working toward license", "Team member", "Platinum member", "Student discount", "Loves video packages"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Skydiving Invoice")
    def generate_skydiving_invoice(self, center=None, booking=None, skydiver=None, discount_percent=None, status=None):
        """Generates a skydiving invoice with jump, video, extras, discount, VAT, payment and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``skydiver`` (default ``None``): Optional skydiver value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``center_id``, ``center_name``, ``city``, ``booking_id``, ``booking_reference``, ``skydiver_id``, ``skydiver_name``, ``skydiver_phone``, ``invoice_date``, ``due_date``, ``jump_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``gift_voucher``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skydiving Invoice |
        """
        center = center or self.generate_skydiving_center()
        booking = booking or self.generate_skydiving_jump_booking(center=center)
        skydiver = skydiver or {"skydiver_id": booking.get("skydiver_id"), "name": booking.get("skydiver_name"), "phone": booking.get("skydiver_phone")}
        lines = [{"description": f"{booking.get('jump_type')} - {booking.get('booking_date')}", "quantity": int(booking.get("slots_count", 1) or 1), "unit_price": float(booking.get("jump_price", 0) or 0), "line_total": round(float(booking.get("jump_price", 0) or 0) * int(booking.get("slots_count", 1) or 1), 2)}]
        if float(booking.get("video_fee", 0) or 0) > 0:
            lines.append({"description": "Video package", "quantity": 1, "unit_price": float(booking.get("video_fee", 0)), "line_total": round(float(booking.get("video_fee", 0)), 2)})
        if float(booking.get("photo_fee", 0) or 0) > 0:
            lines.append({"description": "Photo package", "quantity": 1, "unit_price": float(booking.get("photo_fee", 0)), "line_total": round(float(booking.get("photo_fee", 0)), 2)})
        for extra in booking.get("extras", []) or []:
            lines.append({"description": extra.get("description", "Extra"), "quantity": 1, "unit_price": float(extra.get("price", 0)), "line_total": float(extra.get("price", 0))})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"skinv_{secrets.token_hex(5)}",
            "invoice_number": f"SKI-{today.year}-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "skydiver_id": skydiver.get("skydiver_id"),
            "skydiver_name": skydiver.get("name"),
            "skydiver_phone": skydiver.get("phone"),
            "invoice_date": today.isoformat(),
            "due_date": today.isoformat(),
            "jump_date": booking.get("booking_date"),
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
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "deposit_applied": float(booking.get("deposit_paid", 0) or 0),
            "gift_voucher": random.choice([False, False, False, True]),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Blue skies!", "Video package included", "Gift voucher redemption", "Payment received", "Weather reschedule credit"]),
        }
