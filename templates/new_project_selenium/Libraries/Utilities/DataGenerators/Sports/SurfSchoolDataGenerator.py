import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SurfSchoolDataGenerator:
    """
    Robot Framework library for surf-school test data: schools, instructors,
    students, surfboards, lessons, camps, surf conditions, bookings,
    memberships and invoices.

    Every generator is dynamic, derives related values from parent records and
    accepts optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${school}= | Generate Surf School | city=Jeddah |
    | ${board}= | Generate Surf Board | board_type=Longboard |
    | ${lesson}= | Generate Surf Lesson | capacity=6 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SURF_LEVELS = ["First Timer", "Beginner", "Intermediate", "Advanced", "Competitive", "Kids", "Adaptive"]
    BOARD_TYPES = ["Soft-top", "Longboard", "Shortboard", "Funboard", "Fish", "Gun", "Stand-up Paddle", "Foam Board"]
    CLASS_TYPES = ["Group Lesson", "Private Lesson", "Kids Camp", "Surf Camp", "Sunset Session", "Board Rental", "Video Analysis", "Competition Training"]
    BEACHES = ["Corniche Beach", "Silver Beach", "Yanbu Beach", "Jazan Beach", "Al Lith Beach", "Farasan Beach", "Dammam Beach", "Khobar Beach"]
    MEMBERSHIP_TIERS = {"Weekend": 299.0, "Monthly": 599.0, "Season": 1499.0, "VIP": 2499.0}
    CITIES = ["Jeddah", "Dammam", "Khobar", "Yanbu", "Jazan", "AlUla", "Tabuk", "Riyadh"]
    DISTRICTS = ["Al Hamra", "Al Rawdah", "Corniche", "Al Shati", "Al Malqa", "Al Olaya", "Marina", "Old Town"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SCHOOL_NAMES = ["Red Sea Surf", "Wave Riders", "Blue Ocean Surf School", "Corniche Surf Club", "Desert Wave Surf", "Jeddah Surf Academy", "Salt & Surf", "Coastal Riders"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SurfSchoolDataGenerator.FIRST_NAMES)} {random.choice(SurfSchoolDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Surf School Levels")
    def get_surf_school_levels(self):
        """Returns supported surf skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Surf School Levels |
        """
        return list(self.SURF_LEVELS)

    @keyword("Get Surf School Board Types")
    def get_surf_school_board_types(self):
        """Returns supported surfboard types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Surf School Board Types |
        """
        return list(self.BOARD_TYPES)

    @keyword("Get Surf School Class Types")
    def get_surf_school_class_types(self):
        """Returns supported surf class types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Surf School Class Types |
        """
        return list(self.CLASS_TYPES)

    @keyword("Generate Surf School")
    def generate_surf_school(self, name=None, city=None, status=None, overrides=None):
        """Generates a surf school with beaches, boards, instructors, classes and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``school_id``, ``school_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``beaches``, ``board_types``, ``class_types``, ``instructors_count``, ``boards_count``, ``wetsuits_count``, ``changing_rooms``, ``showers``, ``lockers``, ``cafe``, ``surf_shop``, ``group_lesson_price``, ``private_lesson_price``, ``board_rental_hourly``, ``camp_weekly_price``, ``membership_fee``, ``lifeguard_on_duty``, ``first_aid_certified_staff``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf School |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SCHOOL_NAMES)} {city}"
        record = {
            "school_id": f"sfs_{secrets.token_hex(4)}",
            "school_code": f"SFS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Corniche Road', 'King Fahd Road', 'Olaya Street', 'Marina Drive'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"aloha_{secrets.token_hex(3)}@surfschool.example.sa",
            "website": f"https://www.surf_{secrets.token_hex(2)}.example.sa",
            "beaches": random.sample(self.BEACHES, k=random.randint(1, 3)),
            "board_types": random.sample(self.BOARD_TYPES, k=random.randint(3, 6)),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(4, 8)),
            "instructors_count": random.randint(2, 15),
            "boards_count": random.randint(10, 120),
            "wetsuits_count": random.randint(10, 100),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "lockers": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "surf_shop": random.choice([True, True, False]),
            "group_lesson_price": round(random.uniform(150, 320), 2),
            "private_lesson_price": round(random.uniform(350, 750), 2),
            "board_rental_hourly": round(random.uniform(40, 100), 2),
            "camp_weekly_price": round(random.uniform(1800, 4500), 2),
            "membership_fee": self.MEMBERSHIP_TIERS["Monthly"],
            "lifeguard_on_duty": random.choice([True, True, False]),
            "first_aid_certified_staff": True,
            "opening_hours": random.choice(["06:00-18:00", "07:00-19:00", "08:00-18:00", "05:30-17:30"]),
            "staff_count": random.randint(4, 30),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "seasonal", "closed"]),
            "notes": random.choice(["", "Beginner friendly", "Summer camps", "Sunset sessions", "ISA certified instructors"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Instructor")
    def generate_surf_instructor(self, school=None, name=None, level=None, status=None, overrides=None):
        """Generates a surf instructor profile with certification, levels taught and experience.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``school_id``, ``school_name``, ``name``, ``email``, ``phone``, ``level``, ``certifications``, ``specialties``, ``languages``, ``experience_years``, ``max_students_per_group``, ``hourly_rate``, ``rating``, ``school``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Instructor |
        """
        school = school or self.generate_surf_school()
        name = name or self._person()
        level = level if level in self.SURF_LEVELS else random.choice(self.SURF_LEVELS)
        record = {
            "instructor_id": f"sfi_{secrets.token_hex(4)}",
            "instructor_code": f"INS-{random.randint(10000, 99999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@surfinstructor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "certifications": random.sample(["ISA Level 1", "ISA Level 2", "Lifeguard", "First Aid", "CPR", "Surf Rescue"], k=random.randint(1, 4)),
            "specialties": random.sample(["Longboard", "Shortboard", "Kids", "Competition", "Adaptive Surfing", "Big Wave", "SUP"], k=random.randint(1, 4)),
            "languages": random.sample(["Arabic", "English", "French", "German", "Tagalog"], k=random.randint(1, 3)),
            "experience_years": random.randint(1, 25),
            "max_students_per_group": random.choice([4, 6, 8, 10, 12]),
            "hourly_rate": round(random.uniform(80, 250), 2),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "school": school,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Kids specialist", "Competition coach", "Bilingual", "Surfboard repair skills"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Student")
    def generate_surf_student(self, school=None, name=None, level=None, status=None, overrides=None):
        """Generates a surf student profile with level, goals, visits and skills.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``student_id``, ``student_code``, ``school_id``, ``school_name``, ``name``, ``email``, ``phone``, ``level``, ``goal``, ``age_group``, ``can_swim_50m``, ``lessons_completed``, ``preferred_board``, ``preferred_time``, ``joined_date``, ``emergency_contact``, ``school``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Student |
        """
        school = school or self.generate_surf_school()
        name = name or self._person()
        level = level if level in self.SURF_LEVELS else random.choice(self.SURF_LEVELS)
        record = {
            "student_id": f"sfd_{secrets.token_hex(4)}",
            "student_code": f"STD-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@surfstudent.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "goal": random.choice(["Stand up on first wave", "Catch green waves", "Improve turns", "Competition prep", "Family activity", "Fitness"]),
            "age_group": random.choice(["Child", "Teen", "Adult", "Senior"]),
            "can_swim_50m": random.choice([True, True, True, False]),
            "lessons_completed": random.randint(0, 15),
            "preferred_board": random.choice(self.BOARD_TYPES),
            "preferred_time": random.choice(["Early morning", "Morning", "Afternoon", "Sunset"]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(1, 800))).isoformat(),
            "emergency_contact": self._person(),
            "school": school,
            "status": status or random.choice(["active", "active", "active", "enrolled", "on_hold", "completed", "inactive"]),
            "notes": random.choice(["", "First time surfing", "Needs beginner board", "Has own wetsuit", "Family booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Board")
    def generate_surf_board(self, school=None, board_type=None, length_ft=None, status=None, overrides=None):
        """Generates a surfboard inventory item with dimensions, volume, rental rate and condition.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``board_type`` (default ``None``): Optional board type override; a realistic value is chosen when omitted.
        - ``length_ft`` (default ``None``): Optional length ft value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``board_id``, ``board_code``, ``school_id``, ``school_name``, ``board_type``, ``brand``, ``model``, ``length_ft``, ``width_in``, ``thickness_in``, ``volume_l``, ``fin_setup``, ``condition``, ``serial_number``, ``rental_rate_hourly``, ``rental_rate_daily``, ``deposit``, ``last_repair_date``, ``school``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Board |
        """
        school = school or self.generate_surf_school()
        board_type = board_type or random.choice(self.BOARD_TYPES)
        length = round(float(length_ft) if length_ft is not None else random.uniform(6.5, 10.5), 1)
        volume = round(length * random.uniform(4.5, 8.5), 1)
        daily = round(float(school.get("board_rental_hourly", 60.0)) * random.uniform(2.5, 5.0), 2)
        record = {
            "board_id": f"sfb_{secrets.token_hex(4)}",
            "board_code": f"BRD-{random.randint(1000, 9999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "board_type": board_type,
            "brand": random.choice(["Torq", "Bic", "NSP", "Roxy", "Channel Islands", "Pyzel", "Firewire", "Softlite"]),
            "model": f"{board_type[:3].upper()}-{random.randint(100, 999)}",
            "length_ft": length,
            "width_in": round(random.uniform(19, 24), 1),
            "thickness_in": round(random.uniform(2.2, 3.4), 2),
            "volume_l": volume,
            "fin_setup": random.choice(["Thruster", "Single Fin", "Twin Fin", "Quad", "2+1"]),
            "condition": random.choice(["New", "Excellent", "Good", "Good", "Worn", "Needs repair"]),
            "serial_number": f"SB-{secrets.token_hex(4).upper()}",
            "rental_rate_hourly": float(school.get("board_rental_hourly", 60.0)),
            "rental_rate_daily": daily,
            "deposit": round(daily * random.uniform(1.5, 3.0), 2),
            "last_repair_date": (self._now().date() - timedelta(days=random.randint(1, 180))).isoformat(),
            "school": school,
            "currency": school.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "rented", "reserved", "repair", "retired"]),
            "notes": random.choice(["", "Great for beginners", "Fresh wax", "Ding repaired", "Competition board"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Lesson")
    def generate_surf_lesson(self, school=None, instructor=None, class_type=None, start_date=None, start_time=None, duration_minutes=None, capacity=None, status=None, overrides=None):
        """Generates a surf lesson with schedule, instructor, capacity, equipment and price.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_code``, ``school_id``, ``school_name``, ``instructor_id``, ``instructor_name``, ``class_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``beach``, ``capacity``, ``enrolled_count``, ``seats_available``, ``price``, ``equipment_included``, ``board_included``, ``wetsuit_included``, ``photo_video``, ``level``, ``school``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Lesson |
        """
        school = school or self.generate_surf_school()
        instructor = instructor or self.generate_surf_instructor(school=school)
        class_type = class_type or random.choice(self.CLASS_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["06:30", "07:00", "08:00", "09:00", "10:00", "15:00", "16:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 90, 120, 180])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        cap = int(capacity) if capacity is not None else int(instructor.get("max_students_per_group", 8) or 8)
        enrolled = random.randint(0, cap)
        if class_type == "Private Lesson":
            cap = 1
            enrolled = min(enrolled, 1)
        price = float(school.get("private_lesson_price", 500.0)) if class_type == "Private Lesson" else float(school.get("group_lesson_price", 220.0))
        record = {
            "lesson_id": f"sfl_{secrets.token_hex(4)}",
            "lesson_code": f"LES-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "class_type": class_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "beach": random.choice(school.get("beaches", self.BEACHES)),
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "price": price,
            "equipment_included": random.choice([True, True, False]),
            "board_included": random.choice([True, True, False]),
            "wetsuit_included": random.choice([True, False]),
            "photo_video": class_type == "Video Analysis",
            "level": random.choice(self.SURF_LEVELS),
            "school": school,
            "instructor": instructor,
            "currency": school.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled", "weather_hold"]),
            "notes": random.choice(["", "Bring swimwear", "Sunscreen recommended", "Meet at beach hut", "Weather dependent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Camp")
    def generate_surf_camp(self, school=None, instructor=None, start_date=None, days=None, capacity=None, status=None, overrides=None):
        """Generates a surf camp with duration, schedule, accommodation, meals and pricing.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``camp_id``, ``camp_code``, ``school_id``, ``school_name``, ``lead_instructor_id``, ``lead_instructor_name``, ``title``, ``start_date``, ``end_date``, ``days``, ``capacity``, ``enrolled_count``, ``seats_available``, ``daily_lessons``, ``lesson_duration_minutes``, ``accommodation_included``, ``meals_included``, ``airport_transfer``, ``equipment_included``, ``price_per_person``, ``deposit_percent``, ``deposit_amount``, ``school``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Camp |
        """
        school = school or self.generate_surf_school()
        instructor = instructor or self.generate_surf_instructor(school=school)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([3, 5, 7, 10, 14])
        cap = int(capacity) if capacity is not None else random.randint(6, 24)
        enrolled = random.randint(0, cap)
        weekly = float(school.get("camp_weekly_price", 2400.0))
        price = round(weekly * duration / 7.0, 2)
        record = {
            "camp_id": f"sfc_{secrets.token_hex(4)}",
            "camp_code": f"CAMP-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "lead_instructor_id": instructor.get("instructor_id"),
            "lead_instructor_name": instructor.get("name"),
            "title": random.choice(["Beginner Surf Camp", "Intermediate Progression Camp", "Kids Surf Camp", "Girls Surf Week", "Sunset Surf Retreat"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "daily_lessons": random.choice([1, 2, 2, 3]),
            "lesson_duration_minutes": random.choice([90, 120, 150]),
            "accommodation_included": random.choice([True, True, False]),
            "meals_included": random.choice([True, True, False]),
            "airport_transfer": random.choice([True, False]),
            "equipment_included": True,
            "price_per_person": price,
            "deposit_percent": 30,
            "deposit_amount": round(price * 0.30, 2),
            "school": school,
            "instructor": instructor,
            "currency": school.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "All levels welcome", "Beachfront accommodation", "Video analysis included", "Limited spots"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Condition Report")
    def generate_surf_condition_report(self, school=None, beach=None, report_date=None, wave_height_m=None, wind=None, status=None, overrides=None):
        """Generates a surf condition report with waves, wind, tide, temperature and rating.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``beach`` (default ``None``): Optional beach value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``wave_height_m`` (default ``None``): Optional wave height m value; the default or a generated value is used when omitted.
        - ``wind`` (default ``None``): Optional wind value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``school_id``, ``beach``, ``city``, ``date``, ``report_time``, ``wave_height_m``, ``wave_period_seconds``, ``wave_direction``, ``wind``, ``wind_speed_kmh``, ``tide``, ``water_temp_c``, ``air_temp_c``, ``visibility``, ``jellyfish_risk``, ``suitable_levels``, ``surf_rating``, ``lifeguard_on_duty``, ``school``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Condition Report |
        """
        school = school or self.generate_surf_school()
        beach = beach or random.choice(school.get("beaches", self.BEACHES))
        day = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0)
        wave = float(wave_height_m) if wave_height_m is not None else round(random.uniform(0.3, 2.8), 1)
        wind = wind or random.choice(["Offshore", "Cross-shore", "Onshore", "Light", "Strong"])
        score = max(1, min(10, round(10 - abs(wave - 1.5) * 2 + (1.5 if wind == "Offshore" else 0))))
        record = {
            "report_id": f"sfr_{secrets.token_hex(4)}",
            "report_code": f"COND-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "school_id": school.get("school_id"),
            "beach": beach,
            "city": school.get("city"),
            "date": day.isoformat(),
            "report_time": random.choice(["06:00", "07:00", "08:00", "12:00", "16:00"]),
            "wave_height_m": wave,
            "wave_period_seconds": random.randint(6, 16),
            "wave_direction": random.choice(["Left", "Right", "Both", "Closing out"]),
            "wind": wind,
            "wind_speed_kmh": random.randint(3, 35),
            "tide": random.choice(["Low", "Mid incoming", "Mid outgoing", "High"]),
            "water_temp_c": random.choice([24, 26, 27, 28, 29, 30]),
            "air_temp_c": random.choice([24, 28, 31, 34, 37]),
            "visibility": random.choice(["Good", "Good", "Moderate", "Poor"]),
            "jellyfish_risk": random.choice(["Low", "Low", "Medium", "High"]),
            "suitable_levels": [level for level, ok in zip(self.SURF_LEVELS, [wave <= 0.8, wave <= 1.2, wave <= 1.8, wave <= 2.5, True, wave <= 1.0, True]) if ok],
            "surf_rating": score / 10.0,
            "lifeguard_on_duty": random.choice([True, True, False]),
            "school": school,
            "status": status or random.choice(["published", "published", "updated", "advisory", "closed"]),
            "notes": random.choice(["", "Clean morning conditions", "Choppy afternoon expected", "Strong current warning", "Great for beginners"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf Lesson Booking")
    def generate_surf_lesson_booking(self, school=None, lesson=None, student=None, board=None, participants=None, status=None, overrides=None):
        """Generates a surf lesson booking with participants, board rental, fees, VAT and total.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``lesson`` (default ``None``): Optional lesson value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``board`` (default ``None``): Optional board value; the default or a generated value is used when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``school_id``, ``school_name``, ``lesson_id``, ``lesson_code``, ``lesson_type``, ``lesson_date``, ``student_id``, ``student_name``, ``participants``, ``lesson_price_per_person``, ``lesson_total``, ``board_id``, ``board_type``, ``board_rental_total``, ``subtotal``, ``loyalty_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``currency``, ``payment_method``, ``school``, ``lesson``, ``student``, ``board``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf Lesson Booking |
        """
        school = school or self.generate_surf_school()
        lesson = lesson or self.generate_surf_lesson(school=school)
        student = student or self.generate_surf_student(school=school)
        board = board or self.generate_surf_board(school=school)
        count = int(participants) if participants is not None else random.randint(1, 4)
        lesson_total = round(float(lesson.get("price", 220.0)) * count, 2)
        board_total = round(float(board.get("rental_rate_hourly", 60.0)) * 3 * count, 2) if random.choice([True, False]) else 0.0
        subtotal = round(lesson_total + board_total, 2)
        discount_pct = 10 if student.get("lessons_completed", 0) >= 3 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"sfk_{secrets.token_hex(4)}",
            "booking_reference": f"SFB-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "lesson_id": lesson.get("lesson_id"),
            "lesson_code": lesson.get("lesson_code"),
            "lesson_type": lesson.get("class_type"),
            "lesson_date": lesson.get("date"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "participants": count,
            "lesson_price_per_person": float(lesson.get("price", 220.0)),
            "lesson_total": lesson_total,
            "board_id": board.get("board_id"),
            "board_type": board.get("board_type"),
            "board_rental_total": board_total,
            "subtotal": subtotal,
            "loyalty_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": school.get("currency", "SAR"),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "school": school,
            "lesson": lesson,
            "student": student,
            "board": board,
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Board reserved", "Wetsuit requested", "First lesson", "Weather backup date"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf School Membership")
    def generate_surf_school_membership(self, school=None, student=None, tier=None, months=None, status=None, overrides=None):
        """Generates a surf school membership with tier, fees, benefits and validity dates.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``school_id``, ``school_name``, ``student_id``, ``student_name``, ``tier``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``included_lessons_monthly``, ``free_board_rentals``, ``start_date``, ``end_date``, ``auto_renew``, ``school``, ``student``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf School Membership |
        """
        school = school or self.generate_surf_school()
        student = student or self.generate_surf_student(school=school)
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier]
        if tier == "Weekend":
            monthly = round(monthly * 4.0, 2)
        total = round(monthly * duration, 2)
        start = self._now().date()
        record = {
            "membership_id": f"sfm_{secrets.token_hex(4)}",
            "membership_number": f"SFM-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": total,
            "discount_percent": {"Weekend": 10, "Monthly": 15, "Season": 25, "VIP": 35}.get(tier, 10),
            "included_lessons_monthly": {"Weekend": 2, "Monthly": 4, "Season": 6, "VIP": 10}.get(tier, 2),
            "free_board_rentals": {"Weekend": 2, "Monthly": 4, "Season": 8, "VIP": 20}.get(tier, 2),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "school": school,
            "student": student,
            "currency": school.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Priority lesson booking", "Free board storage", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Surf School Invoice")
    def generate_surf_school_invoice(self, school=None, booking=None, camp=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled surf-school invoice from bookings, camps and memberships.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``camp`` (default ``None``): Optional camp value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``school_id``, ``school_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``school``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surf School Invoice |
        """
        school = school or self.generate_surf_school()
        items = []
        if booking:
            items.append({"description": f"Surf lesson {booking.get('lesson_type', '')} x {booking.get('participants', 1)}", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if camp:
            items.append({"description": f"{camp.get('title', 'Surf camp')} ({camp.get('days', 1)} days)", "quantity": 1, "unit_price": float(camp.get("price_per_person", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Surf lesson", "quantity": 1, "unit_price": float(school.get("group_lesson_price", 220.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sfv_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SFS-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": school.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "school": school,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes equipment", "VAT 15%", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)
