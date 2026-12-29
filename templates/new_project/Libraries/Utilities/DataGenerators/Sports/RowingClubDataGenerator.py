import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RowingClubDataGenerator:
    """
    Robot Framework library for rowing-club test data: clubs, rowers, coaches,
    boats, training sessions, regattas, race entries, boat rentals, memberships
    and invoices.

    Generators are dynamic, derive seat counts, fees and totals from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${club}= | Generate Rowing Club | city=Riyadh |
    | ${boat}= | Generate Rowing Boat | boat_type=Eight |
    | ${rental}= | Generate Rowing Boat Rental | hours=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BOAT_TYPES = ["Single Scull", "Double Scull", "Pair", "Coxed Pair", "Quad", "Coxed Four", "Eight", "Coastal Rowing Boat", "Training Barge", "Ergometer"]
    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Masters", "Junior"]
    MEMBERSHIP_TIERS = {"Social": 1200.0, "Recreational": 3000.0, "Competitive": 6000.0, "Masters": 4500.0, "Coxswain": 1800.0, "Elite": 9000.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Corniche", "Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Marina", "Old Town"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Red Sea Rowing Club", "Desert Oars", "City Rowing Club", "Corniche Crew", "Blue Water Rowing", "Al Noor Rowing", "Wave Riders", "Riyadh Rowing"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RowingClubDataGenerator.FIRST_NAMES)} {random.choice(RowingClubDataGenerator.LAST_NAMES)}"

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

    @staticmethod
    def _seats_for_boat(boat_type):
        return {"Single Scull": 1, "Double Scull": 2, "Pair": 2, "Coxed Pair": 3, "Quad": 4, "Coxed Four": 5, "Eight": 9, "Coastal Rowing Boat": 4, "Training Barge": 8, "Ergometer": 1}.get(boat_type, 2)

    @keyword("Get Rowing Club Boat Types")
    def get_rowing_club_boat_types(self):
        """Returns supported rowing boat types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rowing Club Boat Types |
        """
        return list(self.BOAT_TYPES)

    @keyword("Get Rowing Club Levels")
    def get_rowing_club_levels(self):
        """Returns supported rower skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rowing Club Levels |
        """
        return list(self.LEVELS)

    @keyword("Generate Rowing Club")
    def generate_rowing_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a rowing club with boats, coaches, members, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``water_venue``, ``boathouse``, ``boathouse_bays``, ``boats_count``, ``boat_types``, ``rowers_count``, ``coaches_count``, ``members_count``, ``ergometers_count``, ``training_launch``, ``gym``, ``changing_rooms``, ``showers``, ``cafe``, ``parking_spaces``, ``membership_tiers``, ``coaching_price_per_hour``, ``boat_rental_hourly``, ``ergometer_hourly``, ``summer_camp``, ``adaptive_rowing``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        boats = random.randint(6, 80)
        record = {
            "club_id": f"rwc_{secrets.token_hex(4)}",
            "club_code": f"RWC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Corniche Road', 'Marina Road', 'Waterfront Road', 'Club Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@rowingclub.example.sa",
            "website": f"https://www.rowing_{secrets.token_hex(2)}.example.sa",
            "water_venue": random.choice(["Lake", "River", "Canal", "Coastal Bay", "Lagoon", "Reservoir"]),
            "boathouse": random.choice([True, True, False]),
            "boathouse_bays": random.randint(2, 20),
            "boats_count": boats,
            "boat_types": random.sample(self.BOAT_TYPES, k=random.randint(4, 8)),
            "rowers_count": random.randint(30, 500),
            "coaches_count": random.randint(2, 20),
            "members_count": random.randint(80, 1200),
            "ergometers_count": random.randint(2, 40),
            "training_launch": random.choice([True, True, False]),
            "gym": random.choice([True, False]),
            "changing_rooms": True,
            "showers": True,
            "cafe": random.choice([True, False]),
            "parking_spaces": random.randint(10, 250),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "coaching_price_per_hour": round(random.uniform(150, 600), 2),
            "boat_rental_hourly": round(random.uniform(80, 450), 2),
            "ergometer_hourly": round(random.uniform(30, 90), 2),
            "summer_camp": random.choice([True, True, False]),
            "adaptive_rowing": random.choice([True, False]),
            "opening_hours": random.choice(["05:30-21:00", "05:00-20:00", "06:00-22:00", "24 hours"]),
            "staff_count": random.randint(6, 80),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "training", "regatta_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Morning and evening sessions", "Junior academy", "Adaptive program", "Competitive squad"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rower")
    def generate_rower(self, club=None, name=None, level=None, status=None, overrides=None):
        """Generates a rower profile with level, side preference, events, membership and contact.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rower_id``, ``rower_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``side_preference``, ``age_group``, ``height_cm``, ``weight_kg``, ``member_type``, ``membership_tier``, ``joined_date``, ``sessions_completed``, ``regattas_entered``, ``podium_finishes``, ``preferred_boat``, ``medical_clearance``, ``swim_test_passed``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rower |
        """
        club = club or self.generate_rowing_club()
        name = name or self._person()
        level = level or random.choice(self.LEVELS)
        record = {
            "rower_id": f"rwr_{secrets.token_hex(4)}",
            "rower_code": f"ROW-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@rower.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "side_preference": random.choice(["Port", "Starboard", "Both", "Coxswain", "Sculler"]),
            "age_group": random.choice(["Junior", "Senior", "Masters", "U23"]),
            "height_cm": random.randint(155, 200),
            "weight_kg": round(random.uniform(48, 110), 1),
            "member_type": random.choice(["Recreational", "Competitive", "Junior", "Masters", "Adaptive", "Guest"]),
            "membership_tier": random.choice(list(self.MEMBERSHIP_TIERS.keys())),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 3000))).isoformat(),
            "sessions_completed": random.randint(5, 900),
            "regattas_entered": random.randint(0, 80),
            "podium_finishes": random.randint(0, 30),
            "preferred_boat": random.choice(club.get("boat_types", self.BOAT_TYPES)),
            "medical_clearance": random.choice([True, True, False]),
            "swim_test_passed": random.choice([True, True, False]),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "training", "competing", "on_leave", "inactive"]),
            "notes": random.choice(["", "Competitive squad", "Junior program", "Masters rower", "Coxswain"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Coach")
    def generate_rowing_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a rowing coach profile with specialty, certifications, experience and rating.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``athletes_coached``, ``regattas_coached``, ``hourly_rate``, ``rating``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Coach |
        """
        club = club or self.generate_rowing_club()
        name = name or self._person()
        record = {
            "coach_id": f"rwg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Sculling", "Sweep Rowing", "Junior Development", "Masters", "Coastal Rowing", "Conditioning", "Coxswain Training", "Adaptive Rowing"]),
            "certifications": random.sample(["Level 1 Rowing Coach", "Level 2 Rowing Coach", "First Aid", "Water Safety", "Strength & Conditioning", "Adaptive Rowing", "Boat Rescue"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "German", "Spanish"], k=random.randint(1, 3)),
            "athletes_coached": random.randint(10, 800),
            "regattas_coached": random.randint(0, 200),
            "hourly_rate": float(club.get("coaching_price_per_hour", 300.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Junior specialist", "Competitive coach", "Bilingual", "Boat safety certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Boat")
    def generate_rowing_boat(self, club=None, boat_type=None, name=None, year=None, status=None, overrides=None):
        """Generates a rowing boat with type, seats, weight, maker, condition, rental rate and service dates.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``boat_type`` (default ``None``): Optional boat type override; a realistic value is chosen when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``year`` (default ``None``): Optional vehicle model year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``boat_id``, ``boat_code``, ``club_id``, ``club_name``, ``name``, ``boat_type``, ``seats``, ``coxswain_seat``, ``sweep_or_scull``, ``manufacturer``, ``model``, ``year``, ``age_years``, ``hull_material``, ``length_m``, ``weight_kg``, ``max_crew_weight_kg``, ``oars_included``, ``condition``, ``usage_hours``, ``purchase_price``, ``hourly_rate``, ``last_service_date``, ``next_service_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Boat |
        """
        club = club or self.generate_rowing_club()
        boat_type = boat_type or random.choice(club.get("boat_types", self.BOAT_TYPES))
        name = name or f"{random.choice(['Swift', 'Arrow', 'Falcon', 'Wave', 'Victory', 'Breeze', 'Tiger', 'Oasis'])} {random.randint(1, 99)}"
        built = int(year) if year is not None else random.randint(2010, 2026)
        seats = self._seats_for_boat(boat_type)
        last_service = self._now().date() - timedelta(days=random.randint(5, 150))
        hourly = float(club.get("ergometer_hourly", 60.0)) if boat_type == "Ergometer" else float(club.get("boat_rental_hourly", 200.0))
        record = {
            "boat_id": f"rwb_{secrets.token_hex(4)}",
            "boat_code": f"BOAT-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "boat_type": boat_type,
            "seats": seats,
            "coxswain_seat": boat_type in ("Coxed Pair", "Coxed Four", "Eight"),
            "sweep_or_scull": "Sweep" if boat_type in ("Pair", "Coxed Pair", "Coxed Four", "Eight") else "Scull",
            "manufacturer": random.choice(["Vespoli", "Empacher", "Filippi", "Hudson", "Concept2", "Croker", "Fluid", "Swift"]),
            "model": f"{boat_type[:3].upper()}-{random.randint(100, 999)}",
            "year": built,
            "age_years": max(0, self._now().year - built),
            "hull_material": random.choice(["Carbon Fiber", "Fiberglass", "Wood", "Aluminum", "Composite"]),
            "length_m": round(seats * random.uniform(1.4, 2.2) if boat_type != "Ergometer" else 2.4, 1),
            "weight_kg": round(seats * random.uniform(14, 28) if boat_type != "Ergometer" else 30.0, 1),
            "max_crew_weight_kg": round(seats * 95.0, 1),
            "oars_included": boat_type != "Ergometer",
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair", "Needs repair"]),
            "usage_hours": random.randint(20, 4500),
            "purchase_price": round(random.uniform(4000, 65000), 2),
            "hourly_rate": hourly,
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "reserved", "maintenance", "retired"]),
            "notes": random.choice(["", "Competitive boat", "Beginner friendly", "New oars", "Recently repaired"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Training Session")
    def generate_rowing_training_session(self, club=None, coach=None, boat=None, session_date=None, start_time=None, duration_minutes=None, status=None, overrides=None):
        """Generates a training session with coach, boat, schedule, distance, load and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``boat`` (default ``None``): Optional boat value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``club_name``, ``coach_id``, ``coach_name``, ``boat_id``, ``boat_name``, ``boat_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``participants``, ``seats_available``, ``session_type``, ``water_conditions``, ``distance_km``, ``avg_split_per_500m``, ``intensity``, ``warmup_minutes``, ``safety_boat``, ``club``, ``coach``, ``boat``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Training Session |
        """
        club = club or self.generate_rowing_club()
        coach = coach or self.generate_rowing_coach(club=club)
        boat = boat or self.generate_rowing_boat(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        start_time = start_time or random.choice(["05:30", "06:00", "06:30", "16:00", "17:00", "18:00"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 75, 90, 120])
        participants = random.randint(1, max(1, int(boat.get("seats", 4) or 4)))
        pace = round(random.uniform(2.0, 3.0), 1)
        distance = round(duration / pace / 500.0, 2) if duration else 0.0
        record = {
            "session_id": f"rws_{secrets.token_hex(4)}",
            "session_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "boat_id": boat.get("boat_id"),
            "boat_name": boat.get("name"),
            "boat_type": boat.get("boat_type"),
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "participants": participants,
            "seats_available": max(0, int(boat.get("seats", 4) or 4) - participants),
            "session_type": random.choice(["Technique", "Endurance", "Intervals", "Race Prep", "Beginner Lesson", "Ergometer", "Water Safety"]),
            "water_conditions": random.choice(["Calm", "Calm", "Light chop", "Windy", "Strong current"]),
            "distance_km": distance,
            "avg_split_per_500m": pace if boat.get("boat_type") != "Ergometer" else round(random.uniform(1.5, 2.4), 1),
            "intensity": random.choice(["Low", "Moderate", "High", "Race pace"]),
            "warmup_minutes": random.choice([10, 15, 20]),
            "safety_boat": random.choice([True, True, False]),
            "club": club,
            "coach": coach,
            "boat": boat,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "cancelled", "weather_hold"]),
            "notes": random.choice(["", "Early morning water", "Focus on timing", "Bring water bottle", "Video review after"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Regatta")
    def generate_rowing_regatta(self, club=None, name=None, start_date=None, days=None, status=None, overrides=None):
        """Generates a regatta with schedule, events, entries, fees, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``regatta_id``, ``regatta_code``, ``club_id``, ``club_name``, ``name``, ``start_date``, ``end_date``, ``days``, ``venue``, ``events_count``, ``boat_classes``, ``categories``, ``clubs_participating``, ``entries_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``umpires_count``, ``spectator_entries``, ``livestream``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Regatta |
        """
        club = club or self.generate_rowing_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        events = random.randint(4, 24)
        entry_fee = round(random.uniform(100, 600), 2)
        entries = random.randint(events * 3, events * 20)
        record = {
            "regatta_id": f"rwe_{secrets.token_hex(4)}",
            "regatta_code": f"REG-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or random.choice(["Spring Regatta", "Open Water Championship", "Club Sprint Cup", "Coastal Classic", "Junior Invitational", "Masters Challenge"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "venue": club.get("water_venue"),
            "events_count": events,
            "boat_classes": random.sample(self.BOAT_TYPES, k=random.randint(4, 7)),
            "categories": random.sample(["Open", "Junior", "U23", "Masters", "Novice", "Adaptive", "Coastal", "Mixed"], k=random.randint(3, 6)),
            "clubs_participating": random.randint(4, 40),
            "entries_count": entries,
            "entry_fee": entry_fee,
            "total_entry_fees": round(entries * entry_fee, 2),
            "prize_pool": round(random.uniform(5000, 80000), 2),
            "umpires_count": random.randint(4, 25),
            "spectator_entries": random.randint(0, 5000),
            "livestream": random.choice([True, False]),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "draw_published", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "International entries", "Junior focus", "Live results online", "Volunteers needed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Race Entry")
    def generate_rowing_race_entry(self, club=None, regatta=None, rower=None, boat=None, category=None, status=None, overrides=None):
        """Generates a race entry with crew, boat class, category, seed, fee and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``regatta`` (default ``None``): Optional regatta value; the default or a generated value is used when omitted.
        - ``rower`` (default ``None``): Optional rower value; the default or a generated value is used when omitted.
        - ``boat`` (default ``None``): Optional boat value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_number``, ``regatta_id``, ``regatta_name``, ``club_id``, ``club_name``, ``rower_id``, ``rower_name``, ``boat_id``, ``boat_name``, ``boat_type``, ``category``, ``event_name``, ``crew_size``, ``lane``, ``seed_rank``, ``entry_fee``, ``paid``, ``boat_inspection_passed``, ``club``, ``regatta``, ``rower``, ``boat``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Race Entry |
        """
        club = club or self.generate_rowing_club()
        regatta = regatta or self.generate_rowing_regatta(club=club)
        rower = rower or self.generate_rower(club=club)
        boat = boat or self.generate_rowing_boat(club=club)
        category = category or random.choice(["Open", "Junior", "U23", "Masters", "Novice", "Adaptive", "Coastal", "Mixed"])
        event_fee = float(regatta.get("entry_fee", 250.0))
        record = {
            "entry_id": f"rwx_{secrets.token_hex(4)}",
            "entry_number": f"ENT-{random.randint(1000, 9999)}",
            "regatta_id": regatta.get("regatta_id"),
            "regatta_name": regatta.get("name"),
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "rower_id": rower.get("rower_id"),
            "rower_name": rower.get("name"),
            "boat_id": boat.get("boat_id"),
            "boat_name": boat.get("name"),
            "boat_type": boat.get("boat_type"),
            "category": category,
            "event_name": f"{category} {boat.get('boat_type', '')}",
            "crew_size": int(boat.get("seats", 1) or 1),
            "lane": random.randint(1, 6),
            "seed_rank": random.randint(1, 30),
            "entry_fee": event_fee,
            "paid": random.choice([True, True, False]),
            "boat_inspection_passed": random.choice([True, True, False]),
            "club": club,
            "regatta": regatta,
            "rower": rower,
            "boat": boat,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "seeded", "racing", "finished", "withdrawn"]),
            "notes": random.choice(["", "Crew confirmed", "New boat", "First regatta", "Seeded entry"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Boat Rental")
    def generate_rowing_boat_rental(self, club=None, boat=None, renter_name=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a boat rental with duration, hourly rate, deposit, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``boat`` (default ``None``): Optional boat value; the default or a generated value is used when omitted.
        - ``renter_name`` (default ``None``): Optional renter name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``club_id``, ``boat_id``, ``boat_name``, ``boat_type``, ``renter_name``, ``renter_phone``, ``date``, ``start_time``, ``hours``, ``hourly_rate``, ``subtotal``, ``deposit``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``due_now``, ``oars_issued``, ``life_jacket_issued``, ``safety_briefing``, ``club``, ``boat``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Boat Rental |
        """
        club = club or self.generate_rowing_club()
        boat = boat or self.generate_rowing_boat(club=club)
        renter_name = renter_name or self._person()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else random.choice([1.0, 1.5, 2.0, 3.0, 4.0])
        hourly = float(boat.get("hourly_rate", 200.0))
        subtotal = round(hourly * duration, 2)
        deposit = round(subtotal * random.uniform(0.5, 1.5), 2)
        discount_pct = 10 if duration >= 3 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "rental_id": f"rwl_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "boat_id": boat.get("boat_id"),
            "boat_name": boat.get("name"),
            "boat_type": boat.get("boat_type"),
            "renter_name": renter_name,
            "renter_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "15:00", "16:00", "17:00"]),
            "hours": duration,
            "hourly_rate": hourly,
            "subtotal": subtotal,
            "deposit": deposit,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "due_now": round(subtotal - discount + vat + deposit, 2),
            "oars_issued": bool(boat.get("oars_included")),
            "life_jacket_issued": True,
            "safety_briefing": True,
            "club": club,
            "boat": boat,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["reserved", "confirmed", "active", "completed", "completed", "overdue", "cancelled"]),
            "notes": random.choice(["", "Renter experienced", "Calm water", "Boat returned clean", "Deposit refundable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Membership")
    def generate_rowing_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a rowing club membership with tier, fees, benefits, validity dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``sessions_per_week``, ``boat_types_allowed``, ``coaching_included``, ``regatta_entry_discount``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Membership |
        """
        club = club or self.generate_rowing_club()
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
            "membership_id": f"rwmem_{secrets.token_hex(4)}",
            "membership_number": f"RWM-{random.randint(100000, 999999)}",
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
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "sessions_per_week": {"Social": 0, "Recreational": 2, "Competitive": 6, "Masters": 4, "Coxswain": 3, "Elite": 9}.get(tier, 2),
            "boat_types_allowed": random.sample(self.BOAT_TYPES, k=random.randint(2, 5)),
            "coaching_included": tier in ("Competitive", "Elite", "Masters"),
            "regatta_entry_discount": {"Social": 0, "Recreational": 10, "Competitive": 25, "Masters": 15, "Coxswain": 10, "Elite": 30}.get(tier, 0),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes coaching", "Regatta discount applied", "Family plan", "Renewal due soon"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Rowing Club Invoice")
    def generate_rowing_club_invoice(self, club=None, rental=None, membership=None, race_entry=None, coaching_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled rowing-club invoice from rentals, memberships, race entries and coaching fees.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``race_entry`` (default ``None``): Optional race entry value; the default or a generated value is used when omitted.
        - ``coaching_fee`` (default ``None``): Optional coaching fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``rental``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rowing Club Invoice |
        """
        club = club or self.generate_rowing_club()
        items = []
        if rental:
            items.append({"description": f"{rental.get('boat_type', 'Boat')} rental ({rental.get('hours', 1)} h)", "quantity": 1, "unit_price": float(rental.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if race_entry:
            items.append({"description": f"Regatta entry: {race_entry.get('event_name', 'Race')}", "quantity": 1, "unit_price": float(race_entry.get("entry_fee", 0.0))})
        if coaching_fee is not None:
            items.append({"description": "Coaching session", "quantity": 1, "unit_price": float(coaching_fee)})
        if not items:
            items.append({"description": "Rowing club recreational membership", "quantity": 1, "unit_price": 3000.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"rwi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-RWC-{random.randint(100000, 999999)}",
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
            "rental": rental,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Regatta fee included", "Deposit excluded"]),
        }
        return self._merge_overrides(record, overrides)
