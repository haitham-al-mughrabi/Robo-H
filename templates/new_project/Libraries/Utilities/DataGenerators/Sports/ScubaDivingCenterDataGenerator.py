import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ScubaDivingCenterDataGenerator:
    """
    Robot Framework library for scuba-diving center test data: centers,
    instructors, divers, dive sites, trips, courses, equipment, bookings,
    memberships and invoices.

    Every generator is dynamic, derives related values from parent records and
    accepts optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${center}= | Generate Scuba Diving Center | city=Jeddah |
    | ${site}= | Generate Scuba Dive Site | max_depth_m=18 |
    | ${trip}= | Generate Scuba Dive Trip | capacity=12 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DIVE_SITES = ["Coral Garden", "Blue Hole", "Shipwreck Reef", "Turtle Bay", "Shark Point", "Canyon Wall", "Seven Sisters", "Lighthouse Reef", "Mermaid Cove", "Deep Canyon"]
    EQUIPMENT_TYPES = ["BCD", "Regulator", "Wetsuit", "Fins", "Mask & Snorkel", "Dive Computer", "Tank", "Torch", "Underwater Camera", "Weight Belt"]
    CERTIFICATION_LEVELS = ["Snorkeler", "Open Water", "Advanced Open Water", "Rescue Diver", "Divemaster", "Instructor", "Freediver", "Technical Diver"]
    CERTIFICATION_AGENCIES = ["PADI", "SSI", "NAUI", "CMAS", "SDI", "TDI", "RAID"]
    TRIP_TYPES = ["Reef Dive", "Wreck Dive", "Night Dive", "Deep Dive", "Drift Dive", "Boat Trip", "Shore Dive", "Snorkeling Trip", "Technical Dive"]
    COURSE_TYPES = ["Discover Scuba", "Open Water Course", "Advanced Course", "Rescue Course", "Divemaster", "Nitrox Specialty", "Night Specialty", "Wreck Specialty"]
    MEMBERSHIP_TIERS = {"Explorer": 199.0, "Diver": 399.0, "Master": 799.0, "VIP": 1499.0}
    CITIES = ["Jeddah", "Dammam", "Khobar", "Riyadh", "AlUla", "Yanbu", "Jazan", "Tabuk"]
    DISTRICTS = ["Al Hamra", "Al Rawdah", "Corniche", "Al Shati", "Al Malqa", "Al Olaya", "Marina", "Old Town"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CENTER_NAMES = ["Red Sea Divers", "Blue Reef Center", "Coral Bay Diving", "Deep Blue Aqua", "Saudi Dive Club", "Jeddah Scuba", "Pearl Diving Center", "Marine Explorers"]
    BOAT_NAMES = ["Sea Breeze", "Blue Horizon", "Coral Queen", "Dolphin 1", "Aqua Star", "Pearl Diver", "Marine Spirit"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ScubaDivingCenterDataGenerator.FIRST_NAMES)} {random.choice(ScubaDivingCenterDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Scuba Diving Sites")
    def get_scuba_diving_sites(self):
        """Returns supported scuba dive site names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Scuba Diving Sites |
        """
        return list(self.DIVE_SITES)

    @keyword("Get Scuba Diving Equipment Types")
    def get_scuba_diving_equipment_types(self):
        """Returns supported scuba equipment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Scuba Diving Equipment Types |
        """
        return list(self.EQUIPMENT_TYPES)

    @keyword("Get Scuba Diving Course Types")
    def get_scuba_diving_course_types(self):
        """Returns supported scuba diving course types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Scuba Diving Course Types |
        """
        return list(self.COURSE_TYPES)

    @keyword("Generate Scuba Diving Center")
    def generate_scuba_diving_center(self, name=None, city=None, status=None, overrides=None):
        """Generates a scuba diving center with boats, tanks, instructors, prices and services.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``center_id``, ``center_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``boats_count``, ``boat_names``, ``certification_agencies``, ``instructors_count``, ``dive_sites``, ``tank_count``, ``rental_equipment_sets``, ``nitrox_available``, ``technical_diving``, ``freediving``, ``shop``, ``repair_service``, ``try_dive_price``, ``two_tank_trip_price``, ``open_water_course_price``, ``equipment_rental_daily``, ``membership_fee``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Diving Center |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CENTER_NAMES)} {city}"
        boats = random.randint(1, 6)
        record = {
            "center_id": f"sdc_{secrets.token_hex(4)}",
            "center_code": f"SDC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Corniche Road', 'King Fahd Road', 'Olaya Street', 'Marina Drive'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"dive_{secrets.token_hex(3)}@scuba.example.sa",
            "website": f"https://www.dive_{secrets.token_hex(2)}.example.sa",
            "boats_count": boats,
            "boat_names": random.sample(self.BOAT_NAMES, k=min(boats, len(self.BOAT_NAMES))),
            "certification_agencies": random.sample(self.CERTIFICATION_AGENCIES, k=random.randint(1, 3)),
            "instructors_count": random.randint(2, 18),
            "dive_sites": random.sample(self.DIVE_SITES, k=random.randint(4, 8)),
            "tank_count": random.randint(20, 150),
            "rental_equipment_sets": random.randint(10, 80),
            "nitrox_available": random.choice([True, True, False]),
            "technical_diving": random.choice([True, False]),
            "freediving": random.choice([True, True, False]),
            "shop": random.choice([True, True, False]),
            "repair_service": random.choice([True, False]),
            "try_dive_price": round(random.uniform(250, 450), 2),
            "two_tank_trip_price": round(random.uniform(350, 650), 2),
            "open_water_course_price": round(random.uniform(1200, 2200), 2),
            "equipment_rental_daily": round(random.uniform(80, 200), 2),
            "membership_fee": self.MEMBERSHIP_TIERS["Diver"],
            "opening_hours": random.choice(["07:00-20:00", "08:00-21:00", "06:30-19:30", "09:00-22:00"]),
            "staff_count": random.randint(5, 40),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Weekend boat trips", "Nitrox certified", "Beginner friendly", "Technical diving center"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Diving Instructor")
    def generate_scuba_diving_instructor(self, center=None, name=None, certification_agency=None, status=None, overrides=None):
        """Generates a scuba instructor profile with certifications, languages and experience.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``certification_agency`` (default ``None``): Optional certification agency value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``center_id``, ``center_name``, ``name``, ``email``, ``phone``, ``certification_agency``, ``certification_grade``, ``languages``, ``specialties``, ``experience_years``, ``certifications_issued``, ``dives_logged``, ``max_depth_certified_m``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Diving Instructor |
        """
        center = center or self.generate_scuba_diving_center()
        name = name or self._person()
        record = {
            "instructor_id": f"sdi_{secrets.token_hex(4)}",
            "instructor_code": f"INS-{random.randint(10000, 99999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@diveinstructor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "certification_agency": certification_agency or random.choice(self.CERTIFICATION_AGENCIES),
            "certification_grade": random.choice(["Open Water Instructor", "Advanced Instructor", "Master Instructor", "Course Director", "Technical Instructor"]),
            "languages": random.sample(["Arabic", "English", "French", "German", "Italian", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "specialties": random.sample(["Nitrox", "Deep", "Wreck", "Night", "Freediving", "Technical", "First Aid", "Photography"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "certifications_issued": random.randint(10, 1500),
            "dives_logged": random.randint(100, 5000),
            "max_depth_certified_m": random.choice([30, 40, 50, 60, 80, 100]),
            "center": center,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Bilingual instructor", "Technical diving specialist", "Freediving coach", "Weekend trips"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Diver")
    def generate_scuba_diver(self, center=None, name=None, certification_level=None, status=None, overrides=None):
        """Generates a diver profile with certification, logged dives and preferences.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``certification_level`` (default ``None``): Optional certification level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``diver_id``, ``diver_code``, ``center_id``, ``center_name``, ``name``, ``email``, ``phone``, ``certification_level``, ``certification_agency``, ``certified_date``, ``dives_logged``, ``deepest_dive_m``, ``nitrox_certified``, ``favorite_site``, ``languages``, ``medical_cleared``, ``insurance_expiry``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Diver |
        """
        center = center or self.generate_scuba_diving_center()
        name = name or self._person()
        level = certification_level or random.choice(self.CERTIFICATION_LEVELS)
        dives = random.randint(0, 800 if level != "Snorkeler" else 50)
        record = {
            "diver_id": f"sdd_{secrets.token_hex(4)}",
            "diver_code": f"DIV-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@diver.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "certification_level": level,
            "certification_agency": random.choice(self.CERTIFICATION_AGENCIES),
            "certified_date": (self._now().date() - timedelta(days=random.randint(30, 3000))).isoformat(),
            "dives_logged": dives,
            "deepest_dive_m": round(random.uniform(5, 40 if level in ("Open Water", "Advanced Open Water") else 80), 1),
            "nitrox_certified": random.choice([True, False]),
            "favorite_site": random.choice(self.DIVE_SITES),
            "languages": random.sample(["Arabic", "English", "French", "German"], k=random.randint(1, 3)),
            "medical_cleared": random.choice([True, True, True, False]),
            "insurance_expiry": (self._now().date() + timedelta(days=random.randint(10, 365))).isoformat(),
            "center": center,
            "status": status or random.choice(["active", "active", "active", "expired_cert", "inactive", "suspended"]),
            "notes": random.choice(["", "Looking for weekend dives", "Needs rental gear", "Advanced diver", "Traveling group"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Dive Site")
    def generate_scuba_dive_site(self, center=None, site_name=None, difficulty=None, max_depth_m=None, status=None, overrides=None):
        """Generates a dive site with depth, difficulty, marine life and conditions.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``site_name`` (default ``None``): Optional site name override; a realistic value is chosen when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``max_depth_m`` (default ``None``): Maximum allowed value for max depth m.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``site_id``, ``site_code``, ``center_id``, ``center_name``, ``site_name``, ``region``, ``difficulty``, ``max_depth_m``, ``average_depth_m``, ``visibility_m``, ``water_temp_c``, ``current``, ``entry_type``, ``boat_ride_minutes``, ``marine_life``, ``wreck``, ``night_dive``, ``certification_required``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Dive Site |
        """
        center = center or self.generate_scuba_diving_center()
        site_name = site_name or random.choice(self.DIVE_SITES)
        difficulty = difficulty or random.choice(["Beginner", "Intermediate", "Intermediate", "Advanced", "Technical"])
        max_depth = float(max_depth_m) if max_depth_m is not None else round(random.uniform(8, 45), 1)
        record = {
            "site_id": f"sds_{secrets.token_hex(4)}",
            "site_code": f"SITE-{random.randint(1000, 9999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "site_name": site_name,
            "region": random.choice(["Red Sea", "Arabian Gulf", "Gulf of Aqaba", "Farasan Islands", "Al Lith"]),
            "difficulty": difficulty,
            "max_depth_m": max_depth,
            "average_depth_m": round(max_depth * random.uniform(0.45, 0.8), 1),
            "visibility_m": random.randint(8, 40),
            "water_temp_c": random.choice([24, 26, 27, 28, 29, 30]),
            "current": random.choice(["None", "Mild", "Moderate", "Strong"]),
            "entry_type": random.choice(["Boat", "Shore", "Liveaboard", "Drift"]),
            "boat_ride_minutes": random.randint(5, 90),
            "marine_life": random.sample(["Coral", "Turtles", "Reef Fish", "Sharks", "Rays", "Moray Eels", "Dolphins", "Nudibranchs", "Barracuda"], k=random.randint(3, 7)),
            "wreck": random.choice([False, False, True]),
            "night_dive": random.choice([True, False]),
            "certification_required": "Open Water" if max_depth <= 18 else ("Advanced Open Water" if max_depth <= 30 else "Deep Diver"),
            "center": center,
            "status": status or random.choice(["open", "open", "open", "weather_hold", "closed", "protected"]),
            "notes": random.choice(["", "Best in morning", "Strong current possible", "Popular with photographers", "Protected reef"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Dive Trip")
    def generate_scuba_dive_trip(self, center=None, site=None, instructor=None, start_date=None, capacity=None, trip_type=None, status=None, overrides=None):
        """Generates a dive trip with boat, schedule, capacity, booked seats and price.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``trip_type`` (default ``None``): Optional trip type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``trip_id``, ``trip_code``, ``center_id``, ``center_name``, ``site_id``, ``site_name``, ``lead_instructor_id``, ``lead_instructor_name``, ``trip_type``, ``date``, ``departure_at``, ``return_at``, ``duration_hours``, ``boat_name``, ``dives_count``, ``capacity``, ``booked_count``, ``seats_available``, ``price``, ``includes_equipment``, ``includes_lunch``, ``nitrox_available``, ``minimum_certification``, ``center``, ``site``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Dive Trip |
        """
        center = center or self.generate_scuba_diving_center()
        site = site or self.generate_scuba_dive_site(center=center)
        instructor = instructor or self.generate_scuba_diving_instructor(center=center)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        trip_type = trip_type or random.choice(self.TRIP_TYPES)
        cap = int(capacity) if capacity is not None else random.randint(6, 24)
        booked = random.randint(0, cap)
        departure = datetime(day.year, day.month, day.day, random.choice([6, 7, 8, 9, 13, 15]), random.choice([0, 30]), tzinfo=timezone.utc)
        duration_hours = random.choice([3.5, 4, 5, 6, 7, 8])
        price = round(random.uniform(220, 650), 2)
        record = {
            "trip_id": f"sdt_{secrets.token_hex(4)}",
            "trip_code": f"TRIP-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "site_id": site.get("site_id"),
            "site_name": site.get("site_name"),
            "lead_instructor_id": instructor.get("instructor_id"),
            "lead_instructor_name": instructor.get("name"),
            "trip_type": trip_type,
            "date": day.isoformat(),
            "departure_at": self._iso(departure),
            "return_at": self._iso(departure + timedelta(hours=duration_hours)),
            "duration_hours": duration_hours,
            "boat_name": random.choice(center.get("boat_names", self.BOAT_NAMES)),
            "dives_count": random.choice([1, 2, 2, 2, 3]),
            "capacity": cap,
            "booked_count": booked,
            "seats_available": cap - booked,
            "price": price,
            "includes_equipment": random.choice([True, False]),
            "includes_lunch": random.choice([True, False]),
            "nitrox_available": random.choice([True, False]),
            "minimum_certification": site.get("certification_required", "Open Water"),
            "center": center,
            "site": site,
            "instructor": instructor,
            "currency": center.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "weather_hold", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring certification card", "Meet at dive center 45 minutes early", "Weather dependent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Dive Equipment")
    def generate_scuba_dive_equipment(self, center=None, equipment_type=None, size=None, status=None, overrides=None):
        """Generates a rental scuba equipment item with size, condition, rate and deposit.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``center_id``, ``center_name``, ``equipment_type``, ``brand``, ``model``, ``size``, ``serial_number``, ``condition``, ``last_service_date``, ``next_service_date``, ``daily_rental_rate``, ``deposit``, ``available``, ``center``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Dive Equipment |
        """
        center = center or self.generate_scuba_diving_center()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        size = size or random.choice(["XS", "S", "M", "L", "XL", "XXL", "Standard", "10L", "12L", "15L"])
        daily = float(center.get("equipment_rental_daily", 120.0)) * random.uniform(0.4, 1.0)
        record = {
            "equipment_id": f"sde_{secrets.token_hex(4)}",
            "equipment_code": f"EQ-{random.randint(10000, 99999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "equipment_type": equipment_type,
            "brand": random.choice(["Scubapro", "Aqualung", "Mares", "Cressi", "Oceanic", "Shearwater", "Suunto", "Garmin"]),
            "model": f"{equipment_type[:3].upper()}-{random.randint(100, 999)}",
            "size": size,
            "serial_number": f"SCUBA-{secrets.token_hex(4).upper()}",
            "condition": random.choice(["Excellent", "Good", "Good", "Fair", "Needs service"]),
            "last_service_date": (self._now().date() - timedelta(days=random.randint(1, 180))).isoformat(),
            "next_service_date": (self._now().date() + timedelta(days=random.randint(10, 180))).isoformat(),
            "daily_rental_rate": round(daily, 2),
            "deposit": round(daily * random.uniform(3, 8), 2),
            "available": random.choice([True, True, True, False]),
            "center": center,
            "currency": center.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "rented", "reserved", "maintenance", "retired"]),
            "notes": random.choice(["", "Popular size", "New seals", "Annual service due", "Customer favorite"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Diving Course")
    def generate_scuba_diving_course(self, center=None, instructor=None, course_type=None, capacity=None, start_date=None, status=None, overrides=None):
        """Generates a diving course with level, dives required, schedule, capacity and fees.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``course_type`` (default ``None``): Optional course type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``center_id``, ``center_name``, ``instructor_id``, ``instructor_name``, ``course_type``, ``certification_agency``, ``level``, ``start_date``, ``end_date``, ``duration_days``, ``class_room_sessions``, ``pool_sessions``, ``open_water_dives``, ``confined_water_hours``, ``max_depth_m``, ``capacity``, ``enrolled_count``, ``seats_available``, ``fee``, ``materials_fee``, ``total_price``, ``e_learning_included``, ``certification_included``, ``minimum_age``, ``center``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Diving Course |
        """
        center = center or self.generate_scuba_diving_center()
        instructor = instructor or self.generate_scuba_diving_instructor(center=center)
        course_type = course_type or random.choice(self.COURSE_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        cap = int(capacity) if capacity is not None else random.randint(4, 12)
        days = random.choice([2, 3, 4, 5, 7]) if course_type not in ("Discover Scuba", "Open Water Course") else random.choice([1, 3, 4])
        fee = round(random.uniform(300, 2400), 2)
        materials = round(random.uniform(50, 350), 2)
        enrolled = random.randint(0, cap)
        record = {
            "course_id": f"sdx_{secrets.token_hex(4)}",
            "course_code": f"CRS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "course_type": course_type,
            "certification_agency": instructor.get("certification_agency", random.choice(self.CERTIFICATION_AGENCIES)),
            "level": random.choice(["Beginner", "Beginner", "Intermediate", "Advanced", "Professional"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=max(1, days) - 1)).isoformat(),
            "duration_days": days,
            "class_room_sessions": random.randint(1, 4),
            "pool_sessions": random.randint(1, 3),
            "open_water_dives": random.randint(2, 8) if course_type != "Discover Scuba" else 1,
            "confined_water_hours": random.choice([2, 3, 4, 6]),
            "max_depth_m": random.choice([5, 12, 18, 30, 40]),
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "fee": fee,
            "materials_fee": materials,
            "total_price": round(fee + materials, 2),
            "e_learning_included": random.choice([True, True, False]),
            "certification_included": course_type != "Discover Scuba",
            "minimum_age": random.choice([10, 12, 15, 18]),
            "center": center,
            "instructor": instructor,
            "currency": center.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Medical questionnaire required", "All gear included", "Weekend schedule", "E-learning before arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Diving Booking")
    def generate_scuba_diving_booking(self, center=None, trip=None, diver=None, equipment=None, participants=None, status=None, overrides=None):
        """Generates a dive trip booking with participants, gear rental, fees, VAT and total.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``trip`` (default ``None``): Optional trip dictionary used to link vessel and dates.
        - ``diver`` (default ``None``): Optional diver value; the default or a generated value is used when omitted.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``center_id``, ``center_name``, ``trip_id``, ``trip_code``, ``site_name``, ``diver_id``, ``diver_name``, ``participants``, ``booking_date``, ``trip_date``, ``trip_price_per_person``, ``trip_total``, ``equipment_id``, ``equipment_type``, ``equipment_daily_rate``, ``equipment_total``, ``subtotal``, ``member_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit``, ``currency``, ``payment_method``, ``center``, ``trip``, ``diver``, ``equipment``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Diving Booking |
        """
        center = center or self.generate_scuba_diving_center()
        trip = trip or self.generate_scuba_dive_trip(center=center)
        diver = diver or self.generate_scuba_diver(center=center)
        equipment = equipment or self.generate_scuba_dive_equipment(center=center)
        count = int(participants) if participants is not None else random.randint(1, 4)
        trip_total = round(float(trip.get("price", 350.0)) * count, 2)
        gear_total = round(float(equipment.get("daily_rental_rate", 80.0)) * count, 2) if random.choice([True, True, False]) else 0.0
        subtotal = round(trip_total + gear_total, 2)
        discount_pct = 10 if diver.get("certification_level") in ("Divemaster", "Instructor") else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"sdb_{secrets.token_hex(4)}",
            "booking_reference": f"SDB-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "trip_id": trip.get("trip_id"),
            "trip_code": trip.get("trip_code"),
            "site_name": trip.get("site_name"),
            "diver_id": diver.get("diver_id"),
            "diver_name": diver.get("name"),
            "participants": count,
            "booking_date": self._now().date().isoformat(),
            "trip_date": trip.get("date"),
            "trip_price_per_person": float(trip.get("price", 350.0)),
            "trip_total": trip_total,
            "equipment_id": equipment.get("equipment_id"),
            "equipment_type": equipment.get("equipment_type"),
            "equipment_daily_rate": float(equipment.get("daily_rental_rate", 80.0)),
            "equipment_total": gear_total,
            "subtotal": subtotal,
            "member_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "deposit": round((subtotal - discount + vat) * 0.3, 2),
            "currency": center.get("currency", "SAR"),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "center": center,
            "trip": trip,
            "diver": diver,
            "equipment": equipment,
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Needs rental gear", "Nitrox requested", "Bring certification card", "Hotel pickup requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Diving Membership")
    def generate_scuba_diving_membership(self, center=None, diver=None, tier=None, months=None, status=None, overrides=None):
        """Generates a diving club membership with tier, benefits, fees and validity dates.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``diver`` (default ``None``): Optional diver value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``center_id``, ``center_name``, ``diver_id``, ``diver_name``, ``tier``, ``months``, ``monthly_fee``, ``annual_fee``, ``total_fee``, ``discount_percent``, ``free_tank_refills``, ``free_dive_trips_monthly``, ``equipment_discount_percent``, ``start_date``, ``end_date``, ``auto_renew``, ``currency``, ``center``, ``diver``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Diving Membership |
        """
        center = center or self.generate_scuba_diving_center()
        diver = diver or self.generate_scuba_diver(center=center)
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier]
        total = round(monthly * duration, 2)
        start = self._now().date()
        record = {
            "membership_id": f"sdm_{secrets.token_hex(4)}",
            "membership_number": f"SDM-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "diver_id": diver.get("diver_id"),
            "diver_name": diver.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "annual_fee": round(monthly * 12, 2),
            "total_fee": total,
            "discount_percent": {"Explorer": 5, "Diver": 10, "Master": 15, "VIP": 25}.get(tier, 5),
            "free_tank_refills": {"Explorer": 0, "Diver": 2, "Master": 6, "VIP": 20}.get(tier, 0),
            "free_dive_trips_monthly": {"Explorer": 0, "Diver": 1, "Master": 2, "VIP": 4}.get(tier, 0),
            "equipment_discount_percent": {"Explorer": 5, "Diver": 10, "Master": 15, "VIP": 20}.get(tier, 5),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "currency": center.get("currency", "SAR"),
            "center": center,
            "diver": diver,
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "suspended"]),
            "notes": random.choice(["", "Priority trip booking", "Includes club events", "Tank refill discount"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Scuba Center Invoice")
    def generate_scuba_center_invoice(self, center=None, booking=None, course=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled scuba center invoice from a booking, course and/or membership.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``center_id``, ``center_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Scuba Center Invoice |
        """
        center = center or self.generate_scuba_diving_center()
        items = []
        if booking:
            items.append({"description": f"Dive trip {booking.get('site_name', '')} x {booking.get('participants', 1)}", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if course:
            items.append({"description": f"{course.get('course_type', 'Dive course')}", "quantity": 1, "unit_price": float(course.get("total_price", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Try scuba dive", "quantity": 1, "unit_price": float(center.get("try_dive_price", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sdf_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SDC-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": center.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "center": center,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Gear rental included"]),
        }
        return self._merge_overrides(record, overrides)
