import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TriathlonClubDataGenerator:
    """
    Robot Framework library for triathlon-club test data: clubs, triathletes,
    coaches, training sessions, race events, race entries, results, bikes,
    memberships and invoices.

    Generators are dynamic, derive race distances, split totals and fees from
    parent records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${club}= | Generate Triathlon Club | city=Riyadh |
    | ${event}= | Generate Triathlon Race Event | discipline=Olympic |
    | ${result}= | Generate Triathlon Race Result | entry=${entry} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DISCIPLINES = ["Super Sprint", "Sprint", "Olympic", "Half Ironman", "Ironman", "Aquathlon", "Duathlon", "Relay", "Kids"]
    LEVELS = ["Beginner", "Intermediate", "Advanced", "Competitive", "Elite", "Junior", "Masters"]
    EQUIPMENT_CATEGORIES = ["Swim", "Bike", "Run", "Transition", "Nutrition", "Recovery", "Safety"]
    MEMBERSHIP_TIERS = {"Social": 700.0, "Recreational": 1800.0, "Competitive": 4200.0, "Elite": 7200.0, "Junior": 2200.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Corniche", "Sports City"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Tri Club", "Desert Endurance", "Red Sea Triathlon", "Iron Riders", "Swim Bike Run", "Coastal Multisport", "Peak Performance", "Tri Legends"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TriathlonClubDataGenerator.FIRST_NAMES)} {random.choice(TriathlonClubDataGenerator.LAST_NAMES)}"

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
    def _distances(discipline):
        return {
            "Super Sprint": (0.4, 10.0, 2.5),
            "Sprint": (0.75, 20.0, 5.0),
            "Olympic": (1.5, 40.0, 10.0),
            "Half Ironman": (1.9, 90.0, 21.1),
            "Ironman": (3.8, 180.0, 42.2),
            "Aquathlon": (1.0, 0.0, 5.0),
            "Duathlon": (0.0, 40.0, 10.0),
            "Relay": (0.75, 20.0, 5.0),
            "Kids": (0.1, 2.0, 1.0),
        }.get(discipline, (0.75, 20.0, 5.0))

    @keyword("Get Triathlon Club Disciplines")
    def get_triathlon_club_disciplines(self):
        """Returns supported triathlon disciplines and race distances.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Triathlon Club Disciplines |
        """
        return list(self.DISCIPLINES)

    @keyword("Get Triathlon Club Levels")
    def get_triathlon_club_levels(self):
        """Returns supported triathlete skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Triathlon Club Levels |
        """
        return list(self.LEVELS)

    @keyword("Generate Triathlon Club")
    def generate_triathlon_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a triathlon club with members, coaches, venues, facilities, tiers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``disciplines``, ``levels``, ``members_count``, ``coaches_count``, ``training_sessions_per_week``, ``swim_venues``, ``bike_routes``, ``run_routes``, ``pool_lanes``, ``transition_area``, ``bike_workshop``, ``gym``, ``physio_partner``, ``nutrition_consulting``, ``membership_tiers``, ``coaching_price_per_hour``, ``race_entry_discount_percent``, ``club_kit_store``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"trc_{secrets.token_hex(4)}",
            "club_code": f"TRC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "head_coach": self._person(),
            "club_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Corniche Road', 'Sports City Road', 'University Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@triathlonclub.example.sa",
            "website": f"https://www.triathlon_{secrets.token_hex(2)}.example.sa",
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(5, 8)),
            "levels": random.sample(self.LEVELS, k=random.randint(4, 7)),
            "members_count": random.randint(30, 600),
            "coaches_count": random.randint(2, 16),
            "training_sessions_per_week": random.randint(3, 15),
            "swim_venues": random.sample(["Olympic Pool", "50m Pool", "Open Water Beach", "Lake", "Aquatic Center"], k=random.randint(1, 3)),
            "bike_routes": random.sample(["Desert Highway", "Coastal Road", "Mountain Route", "City Loop", "Track"], k=random.randint(1, 3)),
            "run_routes": random.sample(["Corniche", "Park Loop", "Stadium Track", "Desert Trail", "Hills"], k=random.randint(1, 3)),
            "pool_lanes": random.randint(0, 10),
            "transition_area": random.choice([True, True, False]),
            "bike_workshop": random.choice([True, False]),
            "gym": random.choice([True, False]),
            "physio_partner": random.choice([True, False]),
            "nutrition_consulting": random.choice([True, False]),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "coaching_price_per_hour": round(random.uniform(150, 600), 2),
            "race_entry_discount_percent": 15,
            "club_kit_store": random.choice([True, False]),
            "opening_hours": random.choice(["05:00-21:00", "05:30-22:00", "06:00-20:00", "24 hours"]),
            "staff_count": random.randint(5, 50),
            "rating": round(random.uniform(4.1, 4.9), 1),
            "reviews_count": random.randint(10, 1000),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "training_camp", "race_week", "off_season", "closed"]),
            "notes": random.choice(["", "Open water swim sessions", "Race preparation camp", "Bike workshop on site", "Junior academy"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlete")
    def generate_triathlete(self, club=None, name=None, level=None, status=None, overrides=None):
        """Generates a triathlete profile with distance preference, disciplines, gear and membership.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``athlete_id``, ``athlete_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``favorite_distance``, ``weakest_discipline``, ``age_group``, ``age``, ``gender``, ``membership_tier``, ``swim_hours_week``, ``bike_hours_week``, ``run_hours_week``, ``races_completed``, ``podium_finishes``, ``bike_brand``, ``wetsuit_size``, ``heart_rate_monitor``, ``coach_name``, ``joined_date``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlete |
        """
        club = club or self.generate_triathlon_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        record = {
            "athlete_id": f"tra_{secrets.token_hex(4)}",
            "athlete_code": f"ATH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@triathlete.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level,
            "favorite_distance": random.choice(self.DISCIPLINES),
            "weakest_discipline": random.choice(["Swim", "Bike", "Run", "Transition"]),
            "age_group": random.choice(["U23", "Senior", "Masters", "Junior", "Open"]),
            "age": random.randint(14, 65),
            "gender": random.choice(["Male", "Female"]),
            "membership_tier": random.choice(list(self.MEMBERSHIP_TIERS.keys())),
            "swim_hours_week": random.randint(1, 8),
            "bike_hours_week": random.randint(1, 12),
            "run_hours_week": random.randint(1, 10),
            "races_completed": random.randint(0, 80),
            "podium_finishes": random.randint(0, 20),
            "bike_brand": random.choice(["Cervélo", "Trek", "Specialized", "Giant", "Canyon", "Scott", "BMC"]),
            "wetsuit_size": random.choice(["S", "M", "L", "XL", "Custom"]),
            "heart_rate_monitor": random.choice([True, True, False]),
            "coach_name": self._person(),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 2200))).isoformat(),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "training", "racing", "recovery", "inactive"]),
            "notes": random.choice(["", "Strong cyclist", "Improving swim", "Ironman goal", "Local podium contender"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Coach")
    def generate_triathlon_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a triathlon coach with specialty, certifications, experience and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``athletes_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Coach |
        """
        club = club or self.generate_triathlon_club()
        name = name or self._person()
        record = {
            "coach_id": f"trg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Swim Technique", "Bike Power", "Run Form", "Race Strategy", "Open Water", "Long Course", "Youth Development", "Strength & Conditioning"]),
            "certifications": random.sample(["IRONMAN Certified Coach", "Level 2 Triathlon Coach", "Swim Coach", "Cycling Coach", "Run Coach", "Nutrition Coach", "First Aid", "Open Water Safety"], k=random.randint(2, 5)),
            "experience_years": random.randint(1, 25),
            "athletes_coached": random.randint(5, 300),
            "languages": random.sample(["Arabic", "English", "French", "Afrikaans", "Spanish"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 300.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Ironman specialist", "Swim focused", "Bilingual", "Junior program lead"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Training Session")
    def generate_triathlon_training_session(self, club=None, coach=None, discipline=None, session_date=None, duration_minutes=None, attendees=None, status=None, overrides=None):
        """Generates a training session with discipline, schedule, location, distance, intensity and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``coach`` (default ``None``): Optional existing coach record to link or reuse.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``discipline``, ``date``, ``start_time``, ``duration_minutes``, ``distance_km``, ``location``, ``focus``, ``attendees``, ``intensity``, ``coach_fee``, ``club``, ``coach``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Training Session |
        """
        club = club or self.generate_triathlon_club()
        coach = coach or self.generate_triathlon_coach(club=club)
        discipline = discipline or random.choice(["Swim", "Bike", "Run", "Brick", "Transition", "Strength", "Open Water"])
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 75, 90, 120, 180])
        pace = {"Swim": 2.0, "Open Water": 2.2, "Bike": 2.0, "Run": 5.5, "Brick": 2.5, "Transition": 0.0, "Strength": 0.0}.get(discipline, 3.0)
        distance = round(duration / pace, 2) if pace else 0.0
        record = {
            "session_id": f"trs_{secrets.token_hex(4)}",
            "session_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "discipline": discipline,
            "date": day.isoformat(),
            "start_time": random.choice(["05:00", "05:30", "06:00", "16:00", "17:00", "18:00"]),
            "duration_minutes": duration,
            "distance_km": distance,
            "location": random.choice(["Olympic Pool", "Open Water", "Coastal Road", "Desert Highway", "Track", "Gym", "Transition Area"]),
            "focus": random.choice(["Endurance", "Intervals", "Technique", "Race Pace", "Recovery", "Strength", "Drills"]),
            "attendees": int(attendees) if attendees is not None else random.randint(3, 30),
            "intensity": random.choice(["Low", "Moderate", "High", "Very High"]),
            "coach_fee": round(float(coach.get("hourly_rate", 300.0)) * duration / 60.0, 2),
            "club": club,
            "coach": coach,
            "status": status or random.choice(["scheduled", "scheduled", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring hydration", "Brick session", "Open water safety vest", "Heart rate zone 2"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Race Event")
    def generate_triathlon_race_event(self, club=None, name=None, discipline=None, event_date=None, city=None, registration_limit=None, status=None, overrides=None):
        """Generates a race event with discipline distances, date, venue, capacity, fees and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``registration_limit`` (default ``None``): Optional registration limit value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``club_id``, ``club_name``, ``name``, ``discipline``, ``date``, ``city``, ``venue``, ``swim_km``, ``bike_km``, ``run_km``, ``total_distance_km``, ``registration_limit``, ``registered_count``, ``entry_fee``, ``registration_deadline``, ``aquathlon``, ``open_water``, ``drafting_allowed``, ``timing_chip``, ``finisher_medal``, ``prize_money``, ``categories``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Race Event |
        """
        club = club or self.generate_triathlon_club()
        discipline = discipline or random.choice(self.DISCIPLINES)
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(random.randint(10, 90))
        city = city or club.get("city", random.choice(self.CITIES))
        capacity = int(registration_limit) if registration_limit is not None else random.choice([150, 300, 500, 800, 1500, 2500])
        swim, bike, run = self._distances(discipline)
        entry = round(random.uniform(80, 650) * (2.2 if discipline in ("Half Ironman", "Ironman") else 1.0) * (0.3 if discipline == "Kids" else 1.0), 2)
        record = {
            "event_id": f"tre_{secrets.token_hex(4)}",
            "event_code": f"EVT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{city} {discipline} Triathlon",
            "discipline": discipline,
            "date": day.isoformat(),
            "city": city,
            "venue": random.choice(["Corniche Beach", "Olympic Complex", "Desert Resort", "Marina", "Sports City", "Lake Park"]),
            "swim_km": swim,
            "bike_km": bike,
            "run_km": run,
            "total_distance_km": round(swim + bike + run, 2),
            "registration_limit": capacity,
            "registered_count": random.randint(20, capacity),
            "entry_fee": entry,
            "registration_deadline": (day - timedelta(days=random.randint(3, 21))).isoformat(),
            "aquathlon": discipline == "Aquathlon",
            "open_water": swim > 0,
            "drafting_allowed": False,
            "timing_chip": True,
            "finisher_medal": True,
            "prize_money": round(random.uniform(0, 35000), 2),
            "categories": random.sample(["Open", "Junior", "Masters", "Relay", "Age Group", "Elite"], k=random.randint(2, 5)),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "registration_open", "registration_open", "registration_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Spectator friendly", "Post-race meal included", "Course closed to traffic", "Finisher medal"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Race Entry")
    def generate_triathlon_race_entry(self, club=None, event=None, triathlete=None, category=None, entry_date=None, status=None, overrides=None):
        """Generates a race entry with bib number, category, entry fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``event`` (default ``None``): Optional existing event record to link or reuse.
        - ``triathlete`` (default ``None``): Optional existing triathlete record to link or reuse.
        - ``category`` (default ``None``): Category value override.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``event_id``, ``event_name``, ``event_date``, ``discipline``, ``athlete_id``, ``athlete_name``, ``bib_number``, ``category``, ``age_group``, ``entry_fee``, ``member_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``paid``, ``payment_method``, ``race_waiver_signed``, ``medical_notes``, ``whether_triathlon``, ``club``, ``event``, ``triathlete``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Race Entry |
        """
        club = club or self.generate_triathlon_club()
        event = event or self.generate_triathlon_race_event(club=club)
        triathlete = triathlete or self.generate_triathlete(club=club)
        category = category or random.choice(["Open", "Junior", "Masters", "Relay", "Age Group", "Elite"])
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        fee = float(event.get("entry_fee", 150.0))
        discount_pct = 15 if triathlete.get("membership_tier") not in (None, "Social") else 0
        discount = round(fee * discount_pct / 100.0, 2)
        vat = round((fee - discount) * 0.15, 2)
        record = {
            "entry_id": f"trr_{secrets.token_hex(4)}",
            "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "event_id": event.get("event_id"),
            "event_name": event.get("name"),
            "event_date": event.get("date"),
            "discipline": event.get("discipline"),
            "athlete_id": triathlete.get("athlete_id"),
            "athlete_name": triathlete.get("name"),
            "bib_number": random.randint(1, 2500),
            "category": category,
            "age_group": triathlete.get("age_group"),
            "entry_fee": fee,
            "member_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(fee - discount + vat, 2),
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "race_waiver_signed": random.choice([True, True, True, False]),
            "medical_notes": random.choice(["None", "Asthma", "Knee injury", "Heart condition", "Allergy"]),
            "whether_triathlon": event.get("discipline") in ("Super Sprint", "Sprint", "Olympic", "Half Ironman", "Ironman"),
            "club": club,
            "event": event,
            "triathlete": triathlete,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["registered", "confirmed", "confirmed", "checked_in", "completed", "dns", "dnf", "cancelled"]),
            "notes": random.choice(["", "Paid fee", "Needs rack sticker", "First triathlon", "Relay team member"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Race Result")
    def generate_triathlon_race_result(self, club=None, event=None, entry=None, triathlete=None, swim_minutes=None, bike_minutes=None, run_minutes=None, status=None, overrides=None):
        """Generates a race result with discipline splits, transitions, total time, pace and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``event`` (default ``None``): Optional existing event record to link or reuse.
        - ``entry`` (default ``None``): Optional existing race entry record to link or reuse.
        - ``triathlete`` (default ``None``): Optional existing triathlete record to link or reuse.
        - ``swim_minutes`` (default ``None``): Optional duration/value for swim minutes; generated when omitted.
        - ``bike_minutes`` (default ``None``): Optional duration/value for bike minutes; generated when omitted.
        - ``run_minutes`` (default ``None``): Optional duration/value for run minutes; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``result_id``, ``result_code``, ``event_id``, ``event_name``, ``discipline``, ``entry_id``, ``athlete_id``, ``athlete_name``, ``bib_number``, ``category``, ``swim_minutes``, ``t1_minutes``, ``bike_minutes``, ``t2_minutes``, ``run_minutes``, ``total_minutes``, ``total_time_formatted``, ``swim_pace_per_100m``, ``bike_speed_kmh``, ``run_pace_per_km``, ``overall_rank``, ``category_rank``, ``gender_rank``, ``podium``, ``personal_best``, ``club``, ``event``, ``entry``, ``triathlete``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Race Result |
        """
        club = club or self.generate_triathlon_club()
        event = event or self.generate_triathlon_race_event(club=club)
        entry = entry or self.generate_triathlon_race_entry(club=club, event=event)
        triathlete = triathlete or entry.get("triathlete") or self.generate_triathlete(club=club)
        swim_km = float(event.get("swim_km", 0.75) or 0.0)
        bike_km = float(event.get("bike_km", 20.0) or 0.0)
        run_km = float(event.get("run_km", 5.0) or 0.0)
        swim = float(swim_minutes) if swim_minutes is not None else round(swim_km * random.uniform(1.7, 2.8), 1)
        bike = float(bike_minutes) if bike_minutes is not None else round(bike_km * random.uniform(1.7, 2.6), 1)
        run = float(run_minutes) if run_minutes is not None else round(run_km * random.uniform(4.5, 6.8), 1)
        t1 = round(random.uniform(1.0, 4.0), 1)
        t2 = round(random.uniform(0.8, 3.0), 1)
        total = round(swim + t1 + bike + t2 + run, 1)
        overall = random.randint(1, max(10, int(event.get("registered_count", 100) or 100)))
        record = {
            "result_id": f"trz_{secrets.token_hex(4)}",
            "result_code": f"RES-{random.randint(100000, 999999)}",
            "event_id": event.get("event_id"),
            "event_name": event.get("name"),
            "discipline": event.get("discipline"),
            "entry_id": entry.get("entry_id"),
            "athlete_id": triathlete.get("athlete_id"),
            "athlete_name": triathlete.get("name"),
            "bib_number": entry.get("bib_number"),
            "category": entry.get("category"),
            "swim_minutes": swim,
            "t1_minutes": t1,
            "bike_minutes": bike,
            "t2_minutes": t2,
            "run_minutes": run,
            "total_minutes": total,
            "total_time_formatted": f"{int(total // 60)}:{int(total % 60):02d}",
            "swim_pace_per_100m": round(swim / max(0.01, swim_km * 10.0), 2) if swim_km else None,
            "bike_speed_kmh": round(bike_km / max(0.01, bike / 60.0), 1) if bike_km and bike else None,
            "run_pace_per_km": round(run / max(0.01, run_km), 2) if run_km else None,
            "overall_rank": overall,
            "category_rank": random.randint(1, max(1, overall)),
            "gender_rank": random.randint(1, max(1, overall)),
            "podium": overall <= 3,
            "personal_best": random.choice([True, False]),
            "club": club,
            "event": event,
            "entry": entry,
            "triathlete": triathlete,
            "status": status or random.choice(["provisional", "final", "final", "verified", "disqualified", "dnf"]),
            "notes": random.choice(["", "Strong bike split", "Fast transitions", "Personal best", "Hot conditions"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Bike")
    def generate_triathlon_bike(self, club=None, triathlete=None, bike_type=None, status=None, overrides=None):
        """Generates a triathlon bike with brand, type, frame size, groupset, price, service dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``triathlete`` (default ``None``): Optional existing triathlete record to link or reuse.
        - ``bike_type`` (default ``None``): Optional bike type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``bike_id``, ``bike_code``, ``club_id``, ``athlete_id``, ``athlete_name``, ``brand``, ``model``, ``bike_type``, ``size``, ``year``, ``frame_material``, ``aero_bars``, ``groupset``, ``wheels``, ``weight_kg``, ``purchase_price``, ``purchase_date``, ``mileage_km``, ``last_service_date``, ``next_service_date``, ``condition``, ``club``, ``triathlete``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Bike |
        """
        club = club or self.generate_triathlon_club()
        triathlete = triathlete or self.generate_triathlete(club=club)
        bike_type = bike_type or random.choice(["Triathlon / TT", "Road", "Gravel", "Cyclocross", "Track"])
        last_service = self._now().date() - timedelta(days=random.randint(10, 180))
        record = {
            "bike_id": f"trb_{secrets.token_hex(4)}",
            "bike_code": f"BIKE-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "athlete_id": triathlete.get("athlete_id"),
            "athlete_name": triathlete.get("name"),
            "brand": random.choice(["Cervélo", "Trek", "Specialized", "Giant", "Canyon", "Scott", "BMC", "Quintana Roo", "Argon 18"]),
            "model": f"{bike_type[:3].upper()}-{random.randint(100, 999)}",
            "bike_type": bike_type,
            "size": random.choice(["XS", "S", "M", "L", "XL", "52", "54", "56", "58"]),
            "year": random.randint(2015, 2026),
            "frame_material": random.choice(["Carbon", "Aluminum", "Titanium", "Steel", "Carbon/Alloy"]),
            "aero_bars": bike_type == "Triathlon / TT",
            "groupset": random.choice(["Shimano Dura-Ace", "Shimano Ultegra", "SRAM Red", "SRAM Force", "Campagnolo", "Shimano 105"]),
            "wheels": random.choice(["Carbon Disc", "Carbon 60mm", "Aluminum", "Race Wheels", "Training Wheels"]),
            "weight_kg": round(random.uniform(7.0, 11.5), 1),
            "purchase_price": round(random.uniform(3000, 65000), 2),
            "purchase_date": self._date_from_days(-random.randint(30, 1800)).isoformat(),
            "mileage_km": random.randint(100, 35000),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([60, 90, 180]))).isoformat(),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "club": club,
            "triathlete": triathlete,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "racing", "workshop", "stored", "retired"]),
            "notes": random.choice(["", "Race setup", "New wheels", "Bike fit completed", "Needs chain replacement"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Membership")
    def generate_triathlon_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a triathlon club membership with tier, fees, benefits, validity and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``sessions_included_weekly``, ``race_entry_discount_percent``, ``coaching_included``, ``open_water_access``, ``bike_workshop_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Membership |
        """
        club = club or self.generate_triathlon_club()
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
            "membership_id": f"trmm_{secrets.token_hex(4)}",
            "membership_number": f"TRM-{random.randint(100000, 999999)}",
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
            "sessions_included_weekly": {"Social": 1, "Recreational": 3, "Competitive": 6, "Elite": 9, "Junior": 4}.get(tier, 2),
            "race_entry_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 15, "Elite": 25, "Junior": 15}.get(tier, 5),
            "coaching_included": tier in ("Competitive", "Elite", "Junior"),
            "open_water_access": tier != "Social",
            "bike_workshop_discount_percent": {"Social": 0, "Recreational": 5, "Competitive": 10, "Elite": 20, "Junior": 5}.get(tier, 0),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes coached sessions", "Race discount applied", "Junior member", "Open water access"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Triathlon Club Invoice")
    def generate_triathlon_club_invoice(self, club=None, membership=None, race_entry=None, coaching_fee=None, equipment_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled triathlon-club invoice from memberships, race entries, coaching and equipment fees.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``race_entry`` (default ``None``): Optional race entry value; the default or a generated value is used when omitted.
        - ``coaching_fee`` (default ``None``): Optional coaching fee value; the default or a generated value is used when omitted.
        - ``equipment_fee`` (default ``None``): Optional equipment fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Triathlon Club Invoice |
        """
        club = club or self.generate_triathlon_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if race_entry:
            items.append({"description": f"Race entry: {race_entry.get('event_name', '')}", "quantity": 1, "unit_price": float(race_entry.get("entry_fee", 0.0))})
        if coaching_fee is not None:
            items.append({"description": "Coaching session", "quantity": 1, "unit_price": float(coaching_fee)})
        if equipment_fee is not None:
            items.append({"description": "Equipment and kit", "quantity": 1, "unit_price": float(equipment_fee)})
        if not items:
            items.append({"description": "Triathlon club recreational membership", "quantity": 1, "unit_price": self.MEMBERSHIP_TIERS["Recreational"]})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"tri_{secrets.token_hex(4)}",
            "invoice_number": f"INV-TRC-{random.randint(100000, 999999)}",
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
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Race fee included", "Coaching included"]),
        }
        return self._merge_overrides(record, overrides)
