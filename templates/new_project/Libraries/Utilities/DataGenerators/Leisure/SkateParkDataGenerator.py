import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SkateParkDataGenerator:
    """
    Robot Framework library for skate-park test data: parks, skaters, coaches,
    features, sessions, competitions, entries, equipment rentals, memberships
    and invoices.

    Generators are dynamic, derive session fees, competition scores and totals
    from park and feature records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${park}= | Generate Skate Park | city=Riyadh |
    | ${skater}= | Generate Skater | discipline=Skateboarding |
    | ${session}= | Generate Skate Session | duration_minutes=90 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DISCIPLINES = ["Skateboarding", "BMX", "Inline Skating", "Scooter", "Roller Skating", "Longboard", "Surfskate"]
    FEATURES = ["Half Pipe", "Bowl", "Street Section", "Rails", "Stairs", "Funbox", "Quarter Pipe", "Mini Ramp", "Pump Track", "Manual Pad", "Grind Box", "Drop In Ramp"]
    SKILL_LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Pro", "Competitive", "Kids"]
    MEMBERSHIP_TIERS = {"Drop-in": 0.0, "Monthly": 150.0, "Quarterly": 400.0, "Annual": 1200.0, "Family": 2200.0, "Pro": 1800.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Corniche"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    PARK_NAMES = ["Riyadh Skate Park", "Desert Ramp", "Blue Rail Park", "City Bowl", "Youth Skate Plaza", "Coastal Skatepark", "Urban Flow", "Concrete Wave"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SkateParkDataGenerator.FIRST_NAMES)} {random.choice(SkateParkDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Skate Park Disciplines")
    def get_skate_park_disciplines(self):
        """Returns supported skate park disciplines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Skate Park Disciplines |
        """
        return list(self.DISCIPLINES)

    @keyword("Get Skate Park Features")
    def get_skate_park_features(self):
        """Returns supported skate park features.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Skate Park Features |
        """
        return list(self.FEATURES)

    @keyword("Generate Skate Park")
    def generate_skate_park(self, name=None, city=None, status=None, overrides=None):
        """Generates a skate park with features, size, lighting, safety, disciplines and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``park_id``, ``park_code``, ``name``, ``manager_name``, ``safety_officer``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``area_sqm``, ``indoor``, ``features_count``, ``features``, ``disciplines``, ``skill_levels``, ``max_capacity``, ``members_count``, ``coaches_count``, ``lights``, ``covered``, ``spectator_seating``, ``skate_rental``, ``helmet_rental``, ``safety_pads_rental``, ``snack_bar``, ``pro_shop``, ``first_aid_room``, ``cctv``, ``parking_spaces``, ``coaching_price_per_hour``, ``drop_in_fee``, ``membership_annual``, ``rental_hourly``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Park |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.PARK_NAMES)} {city}"
        features = random.randint(6, 30)
        record = {
            "park_id": f"skp_{secrets.token_hex(4)}",
            "park_code": f"SKP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "manager_name": self._person(),
            "safety_officer": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Sports City Road', 'Corniche Road', 'Park Road', 'King Fahd Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@skatepark.example.sa",
            "website": f"https://www.skatepark_{secrets.token_hex(2)}.example.sa",
            "area_sqm": random.randint(800, 15000),
            "indoor": random.choice([False, False, True]),
            "features_count": features,
            "features": random.sample(self.FEATURES, k=min(8, features)),
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(4, 7)),
            "skill_levels": random.sample(self.SKILL_LEVELS, k=random.randint(4, 7)),
            "max_capacity": random.randint(40, 500),
            "members_count": random.randint(50, 1200),
            "coaches_count": random.randint(2, 18),
            "lights": random.choice([True, True, False]),
            "covered": random.choice([False, False, True]),
            "spectator_seating": random.randint(20, 600),
            "skate_rental": random.choice([True, True, False]),
            "helmet_rental": random.choice([True, True, False]),
            "safety_pads_rental": random.choice([True, True, False]),
            "snack_bar": random.choice([True, False]),
            "pro_shop": random.choice([True, False]),
            "first_aid_room": True,
            "cctv": True,
            "parking_spaces": random.randint(20, 400),
            "coaching_price_per_hour": round(random.uniform(100, 450), 2),
            "drop_in_fee": round(random.uniform(15, 60), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Annual"],
            "rental_hourly": round(random.uniform(20, 80), 2),
            "opening_hours": random.choice(["08:00-23:00", "09:00-00:00", "07:00-22:00", "24 hours"]),
            "staff_count": random.randint(4, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1600),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "session", "competition", "maintenance", "closed"]),
            "notes": random.choice(["", "Floodlit night sessions", "Skate school available", "Competition-ready bowl", "Covered street section"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skater")
    def generate_skater(self, park=None, name=None, discipline=None, skill_level=None, status=None, overrides=None):
        """Generates a skater profile with discipline, skill level, stance, age, gear and contact details.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``skater_id``, ``skater_code``, ``park_id``, ``park_name``, ``name``, ``email``, ``phone``, ``discipline``, ``skill_level``, ``age``, ``age_group``, ``stance``, ``favorite_feature``, ``gear_brand``, ``helmet_owned``, ``own_skates``, ``sessions_attended``, ``competitions_entered``, ``membership_tier``, ``emergency_contact``, ``waiver_signed``, ``joined_date``, ``park``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skater |
        """
        park = park or self.generate_skate_park()
        name = name or self._person()
        discipline = discipline or random.choice(park.get("disciplines", self.DISCIPLINES))
        skill_level = skill_level or random.choice(park.get("skill_levels", self.SKILL_LEVELS))
        record = {
            "skater_id": f"skr_{secrets.token_hex(4)}",
            "skater_code": f"SK8-{random.randint(10000, 99999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@skater.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "discipline": discipline,
            "skill_level": skill_level,
            "age": random.randint(6, 55),
            "age_group": random.choice(["Kids", "Teen", "Adult", "Masters"]),
            "stance": random.choice(["Regular", "Goofy"]),
            "favorite_feature": random.choice(park.get("features", self.FEATURES)),
            "gear_brand": random.choice(["Element", "Almost", "Santa Cruz", "Powell Peralta", "GT Bicycles", "SFR", "Decathlon", "Custom"]),
            "helmet_owned": random.choice([True, True, False]),
            "own_skates": random.choice([True, True, False]),
            "sessions_attended": random.randint(0, 400),
            "competitions_entered": random.randint(0, 30),
            "membership_tier": random.choice(list(self.MEMBERSHIP_TIERS.keys())),
            "emergency_contact": self._person(),
            "waiver_signed": random.choice([True, True, True, False]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(5, 1800))).isoformat(),
            "park": park,
            "status": status or random.choice(["active", "active", "active", "competing", "training", "injured", "inactive"]),
            "notes": random.choice(["", "Competition team", "Skate school student", "Loves the bowl", "Parent brings kids"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Coach")
    def generate_skate_coach(self, park=None, name=None, discipline=None, status=None, overrides=None):
        """Generates a skate coach with discipline, certifications, experience, rate and rating.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``park_id``, ``park_name``, ``name``, ``email``, ``phone``, ``discipline``, ``certifications``, ``experience_years``, ``students_coached``, ``languages``, ``group_lesson_capacity``, ``hourly_rate``, ``rating``, ``park``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Coach |
        """
        park = park or self.generate_skate_park()
        name = name or self._person()
        record = {
            "coach_id": f"skg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "discipline": discipline or random.choice(park.get("disciplines", self.DISCIPLINES)),
            "certifications": random.sample(["First Aid", "Skate Instructor Level 1", "Skate Instructor Level 2", "BMX Coaching", "Child Safeguarding", "Park Safety", "Helmet Fitting"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "students_coached": random.randint(5, 800),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "group_lesson_capacity": random.randint(4, 15),
            "hourly_rate": float(park.get("coaching_price_per_hour", 200.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "park": park,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Kids coach", "Competition coach", "BMX specialist", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Feature")
    def generate_skate_feature(self, park=None, name=None, feature_type=None, status=None, overrides=None):
        """Generates a skate feature with type, dimensions, material, difficulty, condition and inspections.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``feature_type`` (default ``None``): Optional feature type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``feature_id``, ``feature_code``, ``park_id``, ``park_name``, ``name``, ``feature_type``, ``length_m``, ``width_m``, ``height_m``, ``surface_material``, ``coping``, ``difficulty``, ``lights``, ``covered``, ``condition``, ``last_inspection_date``, ``next_inspection_date``, ``safety_rail``, ``drainage``, ``slip_rating``, ``park``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Feature |
        """
        park = park or self.generate_skate_park()
        feature_type = feature_type or random.choice(park.get("features", self.FEATURES))
        name = name or f"{feature_type} {random.randint(1, 9)}"
        last_insp = self._now().date() - timedelta(days=random.randint(5, 120))
        record = {
            "feature_id": f"skf_{secrets.token_hex(4)}",
            "feature_code": f"FEAT-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "name": name,
            "feature_type": feature_type,
            "length_m": round(random.uniform(1.5, 30.0), 1),
            "width_m": round(random.uniform(1.0, 18.0), 1),
            "height_m": round(random.uniform(0.3, 6.0), 1),
            "surface_material": random.choice(["Concrete", "Steel", "Wood", "Composite", "Epoxy"]),
            "coping": random.choice(["Steel", "Concrete", "None"]),
            "difficulty": random.choice(self.SKILL_LEVELS),
            "lights": random.choice([True, True, False]),
            "covered": random.choice([False, False, True]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Worn", "Needs repair"]),
            "last_inspection_date": last_insp.isoformat(),
            "next_inspection_date": (last_insp + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "safety_rail": random.choice([True, True, False]),
            "drainage": random.choice(["Good", "Good", "Poor"]),
            "slip_rating": random.choice(["High", "Medium", "Low"]),
            "park": park,
            "status": status or random.choice(["open", "open", "open", "in_use", "maintenance", "closed", "retired"]),
            "notes": random.choice(["", "Competition feature", "Beginner friendly", "Recently resurfaced", "Slippery when wet"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Session")
    def generate_skate_session(self, park=None, coach=None, skater_name=None, discipline=None, session_date=None, start_time=None, duration_minutes=None, status=None, overrides=None):
        """Generates a skate session with discipline, coach, schedule, duration, fee, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``coach`` (default ``None``): Optional existing coach record to link or reuse.
        - ``skater_name`` (default ``None``): Optional skater name override; a realistic value is chosen when omitted.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``park_id``, ``park_name``, ``coach_id``, ``coach_name``, ``skater_name``, ``discipline``, ``session_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``feature_used``, ``skill_level``, ``capacity``, ``registered``, ``gear_rental``, ``helmet_required``, ``instructor_ratio``, ``fee``, ``vat_amount``, ``total``, ``weather``, ``indoor``, ``park``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Session |
        """
        park = park or self.generate_skate_park()
        coach = coach or self.generate_skate_coach(park=park)
        discipline = discipline or random.choice(park.get("disciplines", self.DISCIPLINES))
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        start_time = start_time or random.choice(["08:00", "10:00", "12:00", "15:00", "16:00", "17:00", "18:00", "19:00"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        session_type = random.choice(["Open Session", "Coaching", "Kids Class", "Beginner Clinic", "Competition Practice", "Girls Session", "BMX Session"])
        if session_type == "Coaching" or session_type == "Kids Class" or session_type == "Beginner Clinic":
            fee = round(float(coach.get("hourly_rate", 200.0)) * duration / 60.0, 2)
        else:
            fee = round(float(park.get("drop_in_fee", 30.0)) * max(1, duration // 60), 2)
        vat = round(fee * 0.15, 2)
        session_capacity = random.randint(8, max(8, int(park.get("max_capacity", 100) or 100)))
        registered = random.randint(1, min(40, session_capacity))
        record = {
            "session_id": f"sks_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "coach_id": coach.get("coach_id") if session_type in ("Coaching", "Kids Class", "Beginner Clinic") else None,
            "coach_name": coach.get("name") if session_type in ("Coaching", "Kids Class", "Beginner Clinic") else None,
            "skater_name": skater_name or self._person(),
            "discipline": discipline,
            "session_type": session_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "feature_used": random.choice(park.get("features", self.FEATURES)),
            "skill_level": random.choice(park.get("skill_levels", self.SKILL_LEVELS)),
            "capacity": session_capacity,
            "registered": registered,
            "gear_rental": random.choice([True, False]),
            "helmet_required": True,
            "instructor_ratio": random.choice(["1:5", "1:8", "1:10", "Open"]),
            "fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "weather": random.choice(["Clear", "Clear", "Hot", "Windy", "Cloudy"]),
            "indoor": bool(park.get("indoor")),
            "park": park,
            "coach": coach,
            "currency": park.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "in_progress", "completed", "completed", "cancelled", "weather_hold"]),
            "notes": random.choice(["", "Helmet required", "Bring pads", "Great session", "Coach requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Competition")
    def generate_skate_competition(self, park=None, name=None, discipline=None, start_date=None, registered_count=None, status=None, overrides=None):
        """Generates a skate competition with discipline, categories, schedule, fees, prizes and status.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``registered_count`` (default ``None``): Optional number of registered items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``competition_id``, ``competition_code``, ``park_id``, ``park_name``, ``name``, ``discipline``, ``date``, ``start_time``, ``categories``, ``capacity``, ``registered_count``, ``spots_available``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``judges_count``, ``format``, ``sponsors``, ``livestream``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Competition |
        """
        park = park or self.generate_skate_park()
        discipline = discipline or random.choice(park.get("disciplines", self.DISCIPLINES))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        capacity = random.choice([32, 48, 64, 96, 128])
        registered = int(registered_count) if registered_count is not None else random.randint(10, capacity)
        entry = round(random.uniform(30, 250), 2)
        record = {
            "competition_id": f"skc_{secrets.token_hex(4)}",
            "competition_code": f"COMP-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "name": name or f"{random.choice(['City', 'Desert', 'Riyadh', 'Youth', 'Street', 'Bowl'])} {discipline} Contest",
            "discipline": discipline,
            "date": day.isoformat(),
            "start_time": random.choice(["10:00", "12:00", "14:00", "16:00", "17:00"]),
            "categories": random.sample(["U12", "U16", "Open", "Women", "Masters", "Best Trick", "Beginner", "Team"], k=random.randint(3, 5)),
            "capacity": capacity,
            "registered_count": registered,
            "spots_available": capacity - registered,
            "entry_fee": entry,
            "total_entry_fees": round(entry * registered, 2),
            "prize_pool": round(entry * registered * random.uniform(0.2, 0.5), 2),
            "judges_count": random.randint(2, 5),
            "format": random.choice(["Jam Session", "Best Run", "Best Trick", "Head-to-Head", "Street League"]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water", "Skate Shop"], k=random.randint(1, 3)),
            "livestream": random.choice([True, False]),
            "park": park,
            "currency": park.get("currency", "SAR"),
            "status": status or random.choice(["planned", "registration_open", "registration_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Open to all levels", "Professional judges", "Best trick contest", "Live music"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Competition Entry")
    def generate_skate_competition_entry(self, park=None, competition=None, skater=None, category=None, entry_date=None, status=None, overrides=None):
        """Generates a competition entry with category, heat, entry fee, paid state, score and rank.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``competition`` (default ``None``): Optional competition value; the default or a generated value is used when omitted.
        - ``skater`` (default ``None``): Optional existing skater record to link or reuse.
        - ``category`` (default ``None``): Category value override.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``park_id``, ``competition_id``, ``competition_name``, ``discipline``, ``skater_id``, ``skater_name``, ``date``, ``category``, ``heat``, ``bib_number``, ``entry_fee``, ``paid``, ``payment_method``, ``waiver_signed``, ``best_score``, ``final_rank``, ``advanced``, ``park``, ``competition``, ``skater``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Competition Entry |
        """
        park = park or self.generate_skate_park()
        competition = competition or self.generate_skate_competition(park=park)
        skater = skater or self.generate_skater(park=park)
        category = category or random.choice(["U12", "U16", "Open", "Women", "Masters", "Best Trick", "Beginner", "Team"])
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        fee = float(competition.get("entry_fee", 80.0))
        score = round(random.uniform(40, 100), 2)
        record = {
            "entry_id": f"ske_{secrets.token_hex(4)}",
            "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "competition_id": competition.get("competition_id"),
            "competition_name": competition.get("name"),
            "discipline": competition.get("discipline"),
            "skater_id": skater.get("skater_id"),
            "skater_name": skater.get("name"),
            "date": day.isoformat(),
            "category": category,
            "heat": random.randint(1, 16),
            "bib_number": random.randint(1, 150),
            "entry_fee": fee,
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "waiver_signed": random.choice([True, True, False]),
            "best_score": score,
            "final_rank": random.randint(1, max(2, int(competition.get("registered_count", 40) or 40))),
            "advanced": score >= 75,
            "park": park,
            "competition": competition,
            "skater": skater,
            "currency": park.get("currency", "SAR"),
            "status": status or random.choice(["registered", "confirmed", "confirmed", "checked_in", "completed", "no_show", "cancelled"]),
            "notes": random.choice(["", "Paid fee", "Heat assigned", "First contest", "Advanced to final"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Equipment Rental")
    def generate_skate_equipment_rental(self, park=None, skater_name=None, equipment=None, rental_date=None, hours=None, status=None, overrides=None):
        """Generates an equipment rental with gear, hours, rate, deposit, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``skater_name`` (default ``None``): Optional skater name override; a realistic value is chosen when omitted.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``park_id``, ``park_name``, ``skater_name``, ``equipment``, ``size``, ``date``, ``start_time``, ``hours``, ``hourly_rate``, ``subtotal``, ``deposit``, ``vat_amount``, ``total``, ``due_now``, ``helmet_included``, ``condition_out``, ``condition_in``, ``damage_charge``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Equipment Rental |
        """
        park = park or self.generate_skate_park()
        skater_name = skater_name or self._person()
        day = date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else random.choice([1.0, 1.5, 2.0, 3.0, 4.0])
        rate = float(park.get("rental_hourly", 40.0))
        gear = equipment or random.choice(["Skateboard", "BMX Bikes", "Scooter", "Inline Skates", "Helmet", "Safety Pads Set", "Full Package"])
        gear_extra = 25.0 if gear == "Full Package" else 0.0
        subtotal = round((rate + gear_extra) * duration, 2)
        deposit = round(random.uniform(50, 300), 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "rental_id": f"skrnt_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "skater_name": skater_name,
            "equipment": gear,
            "size": random.choice(["XS", "S", "M", "L", "XL", "One size"]),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "15:00", "16:00", "17:00"]),
            "hours": duration,
            "hourly_rate": rate,
            "subtotal": subtotal,
            "deposit": deposit,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "due_now": round(subtotal + vat + deposit, 2),
            "helmet_included": gear in ("Full Package", "BMX Bikes", "Scooter", "Inline Skates"),
            "condition_out": random.choice(["New", "Excellent", "Good", "Fair"]),
            "condition_in": random.choice(["Excellent", "Good", "Good", "Damaged", "Pending"]),
            "damage_charge": 0.0,
            "park": park,
            "currency": park.get("currency", "SAR"),
            "status": status or random.choice(["reserved", "confirmed", "active", "returned", "returned", "overdue", "cancelled"]),
            "notes": random.choice(["", "ID held for deposit", "Helmet fitted", "Returned clean", "Deposit refundable"]),
        }
        if record["condition_in"] == "Damaged":
            record["damage_charge"] = round(random.uniform(30, 150), 2)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Park Membership")
    def generate_skate_park_membership(self, park=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a skate park membership with tier, fees, benefits, validity and status.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``park_id``, ``park_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``free_sessions_monthly``, ``coaching_discount_percent``, ``competition_discount_percent``, ``rental_discount_percent``, ``guest_passes``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Park Membership |
        """
        park = park or self.generate_skate_park()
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
            "membership_id": f"skmm_{secrets.token_hex(4)}",
            "membership_number": f"SKM-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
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
            "free_sessions_monthly": {"Drop-in": 0, "Monthly": 8, "Quarterly": 24, "Annual": 100, "Family": 120, "Pro": 120}.get(tier, 4),
            "coaching_discount_percent": {"Drop-in": 0, "Monthly": 5, "Quarterly": 10, "Annual": 15, "Family": 15, "Pro": 25}.get(tier, 0),
            "competition_discount_percent": {"Drop-in": 0, "Monthly": 5, "Quarterly": 10, "Annual": 15, "Family": 15, "Pro": 25}.get(tier, 0),
            "rental_discount_percent": {"Drop-in": 0, "Monthly": 5, "Quarterly": 10, "Annual": 15, "Family": 15, "Pro": 20}.get(tier, 0),
            "guest_passes": {"Drop-in": 0, "Monthly": 1, "Quarterly": 2, "Annual": 4, "Family": 6, "Pro": 4}.get(tier, 0),
            "park": park,
            "currency": park.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Member benefits active", "Competition discount", "Family plan", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Skate Park Invoice")
    def generate_skate_park_invoice(self, park=None, membership=None, session=None, equipment_rental=None, competition_entry=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled skate-park invoice from memberships, sessions, rentals and entries.

        Arguments:
        - ``park`` (default ``None``): Optional existing park record to link or reuse.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``equipment_rental`` (default ``None``): Optional equipment rental value; the default or a generated value is used when omitted.
        - ``competition_entry`` (default ``None``): Optional competition entry value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``park_id``, ``park_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``park``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Skate Park Invoice |
        """
        park = park or self.generate_skate_park()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if session:
            items.append({"description": f"{session.get('session_type', 'Skate session')} ({session.get('duration_minutes', 60)} min)", "quantity": 1, "unit_price": float(session.get("fee", 0.0))})
        if equipment_rental:
            items.append({"description": f"Equipment rental: {equipment_rental.get('equipment', 'gear')}", "quantity": 1, "unit_price": float(equipment_rental.get("subtotal", 0.0))})
        if competition_entry:
            items.append({"description": f"Competition entry: {competition_entry.get('competition_name', '')}", "quantity": 1, "unit_price": float(competition_entry.get("entry_fee", 0.0))})
        if not items:
            items.append({"description": "Skate park drop-in session", "quantity": 1, "unit_price": float(park.get("drop_in_fee", 30.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"ski_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SKP-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": park.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "park": park,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Session fee included", "Equipment rental included"]),
        }
        return self._merge_overrides(record, overrides)
