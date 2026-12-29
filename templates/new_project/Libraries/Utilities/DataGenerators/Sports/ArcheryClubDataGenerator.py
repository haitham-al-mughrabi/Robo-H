import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ArcheryClubDataGenerator:
    """
    Robot Framework library for archery club test data: clubs, coaches, members,
    ranges, classes, equipment rentals, scorecards and tournaments.

    Examples:
    | ${club}= | Generate Archery Club | city=Riyadh |
    | ${member}= | Generate Archery Member | bow_type=Recurve |
    | ${scorecard}= | Generate Archery Scorecard | member=${member} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BOW_TYPES = ["Recurve", "Compound", "Barebow", "Traditional", "Longbow", "Olympic Recurve", "Horsebow", "Crossbow"]
    DISCIPLINES = ["Target Archery", "Field Archery", "3D Archery", "Indoor Archery", "Outdoor Archery", "Para Archery", "Traditional Archery", "Clout Archery", "Flight Archery"]
    CLASS_LEVELS = ["Intro to Archery", "Beginner", "Beginner Plus", "Intermediate", "Advanced", "Competitive", "Kids Class", "Women's Class", "Family Class", "Coach Certification", "Traditional Bow"]
    MEMBER_STATUSES = ["active", "active", "active", "vip", "paused", "expired", "cancelled", "banned"]
    SCORE_STATUSES = ["draft", "submitted", "verified", "verified", "record", "disqualified"]
    TOURNAMENT_STATUSES = ["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"]
    AGE_GROUPS = ["U10", "U12", "U15", "U18", "Senior", "Master 50+", "Master 60+"]
    GENDERS = ["Male", "Female"]
    RANGE_TYPES = ["Indoor 18m Range", "Outdoor 70m Range", "Outdoor 50m Range", "Field Range", "3D Course", "Kids Range", "Warm-up Range", "Long Distance Range"]
    EQUIPMENT_TYPES = ["Recurve Bow", "Compound Bow", "Barebow", "Longbow", "Quiver", "Arrows Set", "Arm Guard", "Finger Tab", "Chest Guard", "Release Aid", "Bow Stand", "Sight", "Arrow Rest", "Bow Case"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Archery Club", "Desert Archers", "Al Noor Archery", "Green Arrow Club", "Kingdom Archers", "Oasis Archery Club", "Precision Archery", "Target Riyadh"]
    EVENT_NAMES = ["Riyadh Open", "Desert Cup", "Kingdom Championship", "Winter Indoor Cup", "Summer Field Classic", "Junior Archery Cup", "National Ranking Event", "Club League"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ArcheryClubDataGenerator.FIRST_NAMES)} {random.choice(ArcheryClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Archery Bow Types")
    def get_archery_bow_types(self):
        """Returns supported archery bow types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Archery Bow Types |
        """
        return list(self.BOW_TYPES)

    @keyword("Get Archery Class Levels")
    def get_archery_class_levels(self):
        """Returns supported archery class levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Archery Class Levels |
        """
        return list(self.CLASS_LEVELS)

    @keyword("Generate Archery Club")
    def generate_archery_club(self, name=None, city=None, status=None):
        """Generates an archery club with ranges, disciplines, coaches, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``founded_year``, ``disciplines``, ``bow_types``, ``ranges_count``, ``indoor_range``, ``outdoor_range``, ``max_distance_m``, ``lanes_count``, ``largest_range_m``, ``covered_range``, ``floodlights``, ``air_conditioned``, ``equipment_rental``, ``bows_available``, ``arrows_available``, ``clubhouse``, ``cafe``, ``pro_shop``, ``parking_spaces``, ``coaches_count``, ``members_count``, ``classes_offered``, ``membership_fee_monthly``, ``drop_in_fee``, ``class_price``, ``private_coach_rate``, ``equipment_rental_price``, ``currency``, ``affiliations``, ``tournament_host``, ``kids_programs``, ``women_sessions``, ``para_archery``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        return {
            "club_id": f"archc_{secrets.token_hex(4)}",
            "club_code": f"AC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@archeryclub.example.sa",
            "founded_year": random.randint(2008, 2023),
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(3, 6)),
            "bow_types": random.sample(self.BOW_TYPES, k=random.randint(3, 6)),
            "ranges_count": random.randint(1, 4),
            "indoor_range": random.choice([True, True, False]),
            "outdoor_range": random.choice([True, True, False]),
            "max_distance_m": random.choice([18, 30, 50, 70, 90]),
            "lanes_count": random.randint(4, 30),
            "largest_range_m": random.choice([18, 25, 30, 50, 70, 90]),
            "covered_range": random.choice([True, False]),
            "floodlights": random.choice([True, True, False]),
            "air_conditioned": random.choice([True, True, False]),
            "equipment_rental": random.choice([True, True, True, False]),
            "bows_available": random.randint(5, 80),
            "arrows_available": random.randint(50, 800),
            "clubhouse": random.choice([True, False]),
            "cafe": random.choice([False, False, True]),
            "pro_shop": random.choice([True, False]),
            "parking_spaces": random.randint(10, 200),
            "coaches_count": random.randint(2, 15),
            "members_count": random.randint(20, 800),
            "classes_offered": random.sample(self.CLASS_LEVELS, k=random.randint(4, 8)),
            "membership_fee_monthly": round(random.uniform(100, 600), 2),
            "drop_in_fee": round(random.uniform(40, 150), 2),
            "class_price": round(random.uniform(100, 350), 2),
            "private_coach_rate": round(random.uniform(150, 600), 2),
            "equipment_rental_price": round(random.uniform(30, 120), 2),
            "currency": "SAR",
            "affiliations": random.sample(["National Archery Federation", "World Archery", "Regional Sports Federation", "School Sports Program", "None"], k=random.randint(0, 3)),
            "tournament_host": random.choice([True, True, False]),
            "kids_programs": random.choice([True, True, False]),
            "women_sessions": random.choice([True, True, False]),
            "para_archery": random.choice([False, False, True]),
            "opening_hours": random.choice(["08:00-22:00", "09:00-23:00", "10:00-23:00", "06:00-21:00", "24/7"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1200),
            "status": status or random.choice(["open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Olympic-standard range", "Great for beginners", "Hosts national events", "New indoor range", "Strong junior program"]),
        }

    @keyword("Generate Archery Coach")
    def generate_archery_coach(self, club=None, name=None, specialty=None, status=None):
        """Generates an archery coach with certifications, specialties, rates, availability and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``name``, ``gender``, ``club_id``, ``club_name``, ``city``, ``phone``, ``email``, ``specialty``, ``bow_types_taught``, ``disciplines``, ``certifications``, ``certification_expiry``, ``experience_years``, ``languages``, ``teaches_kids``, ``teaches_women``, ``teaches_beginners``, ``teaches_competitive``, ``teaches_para``, ``group_rate``, ``private_rate``, ``commission_percent``, ``max_students_group``, ``students_active``, ``classes_taught``, ``competition_experience``, ``own_equipment``, ``work_days``, ``shifts``, ``rating``, ``reviews_count``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Coach |
        """
        club = club or self.generate_archery_club()
        name = name or self._person()
        specialty = specialty or random.choice(self.BOW_TYPES)
        if specialty not in self.BOW_TYPES:
            specialty = "Recurve"
        return {
            "coach_id": f"archco_{secrets.token_hex(4)}",
            "coach_code": f"CO-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(self.GENDERS),
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"coach_{secrets.token_hex(3)}@archeryclub.example.sa",
            "specialty": specialty,
            "bow_types_taught": list(dict.fromkeys([specialty] + random.sample(self.BOW_TYPES, k=random.randint(1, 3)))),
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(2, 4)),
            "certifications": random.sample(["World Archery Level 1 Coach", "World Archery Level 2 Coach", "World Archery Level 3 Coach", "National Coach License", "First Aid & CPR", "Youth Sports Coach", "Para Archery Coaching"], k=random.randint(2, 4)),
            "certification_expiry": (date.today() + timedelta(days=random.randint(-20, 900))).isoformat(),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "teaches_kids": random.choice([True, True, False]),
            "teaches_women": random.choice([True, True, False]),
            "teaches_beginners": random.choice([True, True, False]),
            "teaches_competitive": random.choice([True, False]),
            "teaches_para": random.choice([False, False, True]),
            "group_rate": round(random.uniform(100, 350), 2),
            "private_rate": round(random.uniform(150, 600), 2),
            "commission_percent": random.choice([30, 35, 40, 45, 50]),
            "max_students_group": random.randint(4, 14),
            "students_active": random.randint(0, 80),
            "classes_taught": random.randint(10, 2500),
            "competition_experience": random.choice(["Local", "Regional", "National", "International", "Olympic trials", "None"]),
            "own_equipment": random.choice([True, True, False]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(3, 6)),
            "shifts": random.sample(["Morning", "Afternoon", "Evening", "Weekend"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "availability": random.choice(["available", "available", "busy", "on_leave", "training", "inactive"]),
            "status": status or random.choice(["active", "active", "active", "volunteer", "on_leave", "inactive"]),
            "notes": random.choice(["", "Great with kids", "Competitive recurve coach", "Certified World Archery Level 2", "Weekend classes", "Available for private lessons"]),
        }

    @keyword("Generate Archery Member")
    def generate_archery_member(self, club=None, name=None, bow_type=None, status=None):
        """Generates an archery club member with bow type, level, membership, goals and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``bow_type`` (default ``None``): Optional bow type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``member_number``, ``name``, ``gender``, ``age``, ``age_group``, ``date_of_birth``, ``club_id``, ``club_name``, ``city``, ``phone``, ``email``, ``guardian_name``, ``guardian_phone``, ``bow_type``, ``discipline``, ``level``, ``membership_type``, ``membership_start``, ``membership_expiry``, ``handedness``, ``draw_length_inch``, ``bow_draw_weight_lb``, ``owns_equipment``, ``equipment_rented``, ``has_coach``, ``coach_name``, ``classes_enrolled``, ``sessions_attended``, ``best_score_18m``, ``best_score_50m``, ``best_score_70m``, ``personal_best_distance_m``, ``competition_experience``, ``goal``, ``waiver_signed``, ``medical_notes``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``loyalty_points``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Member |
        """
        club = club or self.generate_archery_club()
        name = name or self._person()
        bow_type = bow_type or random.choice(self.BOW_TYPES)
        if bow_type not in self.BOW_TYPES:
            bow_type = "Recurve"
        age = random.randint(8, 75)
        return {
            "member_id": f"archm_{secrets.token_hex(4)}",
            "member_number": f"AM-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(self.GENDERS),
            "age": age,
            "age_group": random.choice(["U10", "U12", "U15", "U18", "Senior", "Master 50+", "Master 60+"]),
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"member_{secrets.token_hex(3)}@example.sa",
            "guardian_name": self._person() if age < 18 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 18 else None,
            "bow_type": bow_type,
            "discipline": random.choice(self.DISCIPLINES),
            "level": random.choice(self.CLASS_LEVELS),
            "membership_type": random.choice(["Monthly", "Quarterly", "Annual", "Family", "Student", "VIP", "Drop-in"]),
            "membership_start": (date.today() - timedelta(days=random.randint(0, 400))).isoformat(),
            "membership_expiry": (date.today() + timedelta(days=random.randint(-20, 400))).isoformat(),
            "handedness": random.choice(["Right-handed", "Left-handed"]),
            "draw_length_inch": round(random.uniform(22, 32), 1),
            "bow_draw_weight_lb": random.randint(15, 65),
            "owns_equipment": random.choice([True, True, False]),
            "equipment_rented": random.choice([False, True]),
            "has_coach": random.choice([True, True, False]),
            "coach_name": self._person() if random.choice([True, False]) else None,
            "classes_enrolled": random.randint(0, 3),
            "sessions_attended": random.randint(0, 100),
            "best_score_18m": random.randint(100, 300) if bow_type not in ("Crossbow",) else None,
            "best_score_50m": random.randint(150, 350) if random.choice([True, False]) else None,
            "best_score_70m": random.randint(120, 320) if random.choice([True, False]) else None,
            "personal_best_distance_m": random.choice([18, 30, 50, 70, 90]),
            "competition_experience": random.choice(["None", "Club events", "Regional", "National", "International"]),
            "goal": random.choice(["Hit the target consistently", "Improve group size", "Compete regionally", "Join national team", "Relaxation and hobby", "Win club league", "Learn traditional bow"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "medical_notes": random.choice(["", "", "Shoulder injury history", "Wrist support needed", "Wears glasses", "Mild back pain"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Friend", "Google", "Instagram", "School", "Walk-in", "Event"]),
            "loyalty_points": random.randint(0, 1000),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 500))),
            "status": status or random.choice(self.MEMBER_STATUSES),
            "notes": random.choice(["", "Very consistent", "New to archery", "Aims for competition", "Prefers morning practice", "Left-handed"]),
        }

    @keyword("Generate Archery Range")
    def generate_archery_range(self, club=None, range_type=None, status=None):
        """Generates an archery range with distances, lanes, targets, lighting, safety and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``range_type`` (default ``None``): Optional range type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``range_id``, ``range_code``, ``name``, ``club_id``, ``club_name``, ``city``, ``range_type``, ``indoor``, ``max_distance_m``, ``lanes_count``, ``targets_count``, ``target_faces_available``, ``distance_markers``, ``lighting``, ``night_accessible``, ``covered``, ``net_backstop``, ``side_nets``, ``safety_zones``, ``wheelchair_accessible``, ``seating_area``, ``spectator_area``, ``equipment_storage``, ``lane_numbers``, ``surface``, ``maintained_by``, ``last_inspection_date``, ``next_inspection_date``, ``safety_rating``, ``capacity_archers``, ``reservation_required``, ``hourly_rate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Range |
        """
        club = club or self.generate_archery_club()
        range_type = range_type or random.choice(self.RANGE_TYPES)
        if range_type not in self.RANGE_TYPES:
            range_type = "Indoor 18m Range"
        lanes = random.randint(4, 30)
        return {
            "range_id": f"archr_{secrets.token_hex(4)}",
            "range_code": f"RG-{random.randint(100, 999)}",
            "name": random.choice(["Main Range", "Olympic Range", "Indoor Hall", "Outdoor Field", "Kids Range", "Warm-up Range", "Field Course"]),
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "range_type": range_type,
            "indoor": "Indoor" in range_type,
            "max_distance_m": random.choice([18, 25, 30, 50, 70, 90]),
            "lanes_count": lanes,
            "targets_count": lanes * random.randint(1, 2),
            "target_faces_available": lanes,
            "distance_markers": random.choice([True, True, False]),
            "lighting": random.choice(["LED floodlights", "Spotlights", "Daylight + lights", "Natural only"]),
            "night_accessible": random.choice([True, True, False]),
            "covered": random.choice([True, False]),
            "net_backstop": random.choice([True, True, True, False]),
            "side_nets": random.choice([True, True, False]),
            "safety_zones": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "seating_area": random.choice([True, True, False]),
            "spectator_area": random.choice([True, True, False]),
            "equipment_storage": random.choice([True, False]),
            "lane_numbers": list(range(1, lanes + 1)),
            "surface": random.choice(["Turf", "Artificial grass", "Gravel", "Wood", "Concrete", "Grass"]),
            "maintained_by": random.choice(["Club staff", "Contractor", "Volunteers"]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 120))).isoformat(),
            "safety_rating": random.choice(["A", "A", "B", "C"]),
            "capacity_archers": lanes * random.randint(1, 3),
            "reservation_required": random.choice([True, True, False]),
            "hourly_rate": round(random.uniform(80, 450), 2),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "in_use", "reserved", "maintenance", "closed"]),
            "notes": random.choice(["", "New target faces", "Great for 70m", "Indoor heating", "Needs lighting repair", "Hosts competitions"]),
        }

    @keyword("Generate Archery Class")
    def generate_archery_class(self, club=None, coach=None, level=None, days_from_now=None, status=None):
        """Generates an archery class with schedule, level, coach, range, capacity, enrolled members and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``title``, ``club_id``, ``club_name``, ``city``, ``coach_id``, ``coach_name``, ``level``, ``bow_type``, ``class_date``, ``start_time``, ``duration_minutes``, ``sessions_in_course``, ``session_number``, ``range_id``, ``range_name``, ``lanes_used``, ``capacity``, ``enrolled_count``, ``available_spots``, ``waitlist_count``, ``minimum_age``, ``maximum_age``, ``gender_restriction``, ``equipment_provided``, ``equipment_required``, ``focus``, ``price``, ``currency``, ``capacity_per_lane``, ``safety_briefing_required``, ``parent_observation``, ``assessment_included``, ``certificate_on_completion``, ``enrolled_members``, ``rating``, ``status``, ``notes``, ``name``, ``age``, ``paid``.

        Example:
        | ${result}= | Generate Archery Class |
        """
        club = club or self.generate_archery_club()
        coach = coach or self.generate_archery_coach(club=club)
        level = level or random.choice(self.CLASS_LEVELS)
        if level not in self.CLASS_LEVELS:
            level = "Beginner"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([9, 10, 11, 12, 16, 17, 18, 19, 20])
        capacity = random.randint(4, 12)
        enrolled = random.randint(0, capacity)
        bow_type = random.choice(coach.get("bow_types_taught", self.BOW_TYPES)) if isinstance(coach.get("bow_types_taught"), list) else "Recurve"
        return {
            "class_id": f"archcl_{secrets.token_hex(5)}",
            "class_code": f"CLS-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "title": f"{level} - {bow_type}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "level": level,
            "bow_type": bow_type,
            "class_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '30'])}",
            "duration_minutes": random.choice([45, 60, 75, 90, 120]),
            "sessions_in_course": random.choice([1, 1, 4, 6, 8]),
            "session_number": random.randint(1, 8),
            "range_id": f"archr_{secrets.token_hex(3)}",
            "range_name": random.choice(["Main Range", "Indoor Hall", "Olympic Range", "Kids Range", "Warm-up Range"]),
            "lanes_used": random.randint(2, 8),
            "capacity": capacity,
            "enrolled_count": enrolled,
            "available_spots": capacity - enrolled,
            "waitlist_count": random.randint(0, 4),
            "minimum_age": random.choice([7, 8, 10, 12, 16, 18]),
            "maximum_age": random.choice([12, 15, 17, 99, 99]),
            "gender_restriction": random.choice(["Mixed", "Mixed", "Mixed", "Women only", "Kids only"]),
            "equipment_provided": random.choice([True, True, True, False]),
            "equipment_required": random.sample(["Bow", "Arrows", "Arm guard", "Finger tab", "Chest guard", "Quiver", "Sight"], k=random.randint(2, 5)),
            "focus": random.sample(["Grip and stance", "Draw technique", "Anchor point", "Release", "Follow-through", "Scoring", "Bow maintenance", "Range safety"], k=random.randint(2, 4)),
            "price": float(coach.get("group_rate", random.uniform(100, 300))),
            "currency": "SAR",
            "capacity_per_lane": random.randint(1, 3),
            "safety_briefing_required": True,
            "parent_observation": random.choice([True, True, False]),
            "assessment_included": random.choice([False, False, True]),
            "certificate_on_completion": random.choice([False, False, True]),
            "enrolled_members": [{"name": self._person(), "age": random.randint(8, 50), "bow_type": random.choice(self.BOW_TYPES), "paid": random.choice([True, True, False])} for _ in range(min(3, max(0, enrolled)))],
            "rating": round(random.uniform(4.0, 5.0), 1) if day <= date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "full", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring water", "Equipment provided", "Arrive 10 min early", "Parents welcome", "Focus on form today"]),
        }

    @keyword("Generate Archery Equipment Rental")
    def generate_archery_equipment_rental(self, club=None, member=None, equipment_type=None, days=1, status=None):
        """Generates archery equipment rental with bow, arrows, deposit, fees, return condition and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``days`` (default ``1``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``club_id``, ``club_name``, ``member_id``, ``member_name``, ``member_level``, ``equipment_type``, ``equipment_code``, ``brand``, ``size``, ``draw_weight_lb``, ``arrows_count``, ``accessories_included``, ``condition_out``, ``condition_in``, ``rental_date``, ``due_date``, ``return_date``, ``days``, ``daily_rate``, ``rental_fee``, ``deposit_required``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``late_fee``, ``damage_notes``, ``currency``, ``payment_method``, ``payment_status``, ``approval_required``, ``approved_by``, ``safety_check_done``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Archery Equipment Rental |
        """
        club = club or self.generate_archery_club()
        member = member or self.generate_archery_member(club=club)
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        if equipment_type not in self.EQUIPMENT_TYPES:
            equipment_type = "Recurve Bow"
        rent_date = date.today() - timedelta(days=random.randint(0, 3))
        days = int(days) if days is not None else 1
        daily = round(random.uniform(25, 120), 2)
        rental_fee = round(daily * days, 2)
        deposit = round(random.uniform(50, 500), 2)
        damage_fee = round(random.uniform(0, 250), 2) if random.choice([False, False, False, True]) else 0.0
        late_fee = round(random.uniform(0, 80), 2) if random.choice([False, False, False, True]) else 0.0
        return {
            "rental_id": f"archrn_{secrets.token_hex(4)}",
            "rental_number": f"RNT-{rent_date.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "member_level": member.get("level"),
            "equipment_type": equipment_type,
            "equipment_code": f"EQ-{random.randint(1000, 9999)}",
            "brand": random.choice(["Hoyt", "Win&Win", "Mathews", "Easton", "Avalon", "Cartel", "PSE", "Samick", "Local Brand"]),
            "size": random.choice(["XS", "S", "M", "L", "XL", "Short", "Medium", "Long"]),
            "draw_weight_lb": random.randint(15, 60),
            "arrows_count": random.randint(6, 24) if "Bow" in equipment_type or "Arrows" in equipment_type else 0,
            "accessories_included": random.sample(["Arm guard", "Finger tab", "Chest guard", "Quiver", "Bow stand", "Sight"], k=random.randint(1, 4)),
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "damaged"]),
            "rental_date": rent_date.isoformat(),
            "due_date": (rent_date + timedelta(days=days)).isoformat(),
            "return_date": (rent_date + timedelta(days=days)).isoformat() if random.choice([True, False]) else None,
            "days": days,
            "daily_rate": daily,
            "rental_fee": rental_fee,
            "deposit_required": deposit,
            "deposit_paid": deposit if random.choice([True, False]) else 0.0,
            "deposit_refunded": deposit if random.choice([False, False, True]) else 0.0,
            "damage_fee": damage_fee,
            "late_fee": late_fee,
            "damage_notes": random.choice([None, None, None, "Scratched limb", "Broken nock", "Missing arrow", "Torn finger tab"]),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "pending", "refunded"]),
            "approval_required": random.choice([False, False, True]),
            "approved_by": self._person(),
            "safety_check_done": random.choice([True, True, False]),
            "notes": random.choice(["", "Member renting club bow", "First time using compound", "Returned next day", "Deposit held until return"]),
            "status": status or random.choice(["reserved", "picked_up", "out", "returned", "returned", "overdue", "damaged", "cancelled"]),
        }

    @keyword("Generate Archery Scorecard")
    def generate_archery_scorecard(self, member=None, event=None, bow_type=None, status=None):
        """Generates an archery scorecard with round, distance, ends, arrow scores, total and status.

        Arguments:
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``event`` (default ``None``): Optional event value; the default or a generated value is used when omitted.
        - ``bow_type`` (default ``None``): Optional bow type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``scorecard_id``, ``scorecard_number``, ``member_id``, ``member_name``, ``member_number``, ``club_name``, ``event_name``, ``bow_type``, ``discipline``, ``round_type``, ``distance_m``, ``arrows_per_end``, ``ends_count``, ``total_arrows``, ``ends``, ``total_score``, ``max_score``, ``percentage``, ``average_per_arrow``, ``tens``, ``nines``, ``misses``, ``x_count``, ``score_date``, ``scored_by``, ``verified_by``, ``equipment_used``, ``wind_conditions``, ``is_personal_best``, ``is_club_record``, ``ranking_points``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Scorecard |
        """
        member = member or self.generate_archery_member()
        bow_type = bow_type or member.get("bow_type", "Recurve")
        if bow_type not in self.BOW_TYPES:
            bow_type = "Recurve"
        distance = int(random.choice([18, 30, 50, 70]))
        arrows_per_end = 6
        ends_count = random.choice([6, 10, 12, 15, 20])
        ends = []
        total = 0
        for end_idx in range(1, ends_count + 1):
            scores = [random.choice([5, 6, 7, 7, 8, 8, 9, 9, 9, 10, 10, 10, 0, 0]) for _ in range(arrows_per_end)]
            end_total = sum(scores)
            total += end_total
            ends.append({"end": end_idx, "arrows": scores, "total": end_total})
        max_score = arrows_per_end * ends_count * 10
        return {
            "scorecard_id": f"archsc_{secrets.token_hex(5)}",
            "scorecard_number": f"SCR-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "member_number": member.get("member_number"),
            "club_name": member.get("club_name"),
            "event_name": event or random.choice([None, "Club League", "Practice", "Weekend Round", "Riyadh Open", "Indoor Cup"]),
            "bow_type": bow_type,
            "discipline": random.choice(self.DISCIPLINES),
            "round_type": random.choice(["Riyadh Round", "WA 18m", "WA 50m", "WA 70m", "FITA 1440", "Club 30m", "Field 24 Targets", "Vegas Round"]),
            "distance_m": distance,
            "arrows_per_end": arrows_per_end,
            "ends_count": ends_count,
            "total_arrows": arrows_per_end * ends_count,
            "ends": ends,
            "total_score": total,
            "max_score": max_score,
            "percentage": round(total * 100.0 / max(1, max_score), 1),
            "average_per_arrow": round(total / max(1, arrows_per_end * ends_count), 2),
            "tens": sum(1 for e in ends for s in e["arrows"] if s == 10),
            "nines": sum(1 for e in ends for s in e["arrows"] if s == 9),
            "misses": sum(1 for e in ends for s in e["arrows"] if s == 0),
            "x_count": random.randint(0, 20),
            "score_date": date.today().isoformat(),
            "scored_by": self._person(),
            "verified_by": self._person() if random.choice([True, True, False]) else None,
            "equipment_used": random.choice(["Club Bow", "Own Bow", "Own Compound", "Own Recurve", "Traditional Bow"]),
            "wind_conditions": random.choice(["indoor", "calm", "light wind", "gusty", "strong wind"]),
            "is_personal_best": random.choice([False, False, False, True]),
            "is_club_record": random.choice([False, False, False, True]),
            "ranking_points": random.randint(0, 100),
            "photos_count": random.randint(0, 4),
            "status": status or random.choice(self.SCORE_STATUSES),
            "notes": random.choice(["", "Consistent group", "Strong finish", "Wind affected last ends", "New personal best", "Great release today"]),
        }

    @keyword("Generate Archery Tournament")
    def generate_archery_tournament(self, club=None, days_from_now=None, status=None):
        """Generates an archery tournament with format, categories, schedule, entries, fees, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``club_id``, ``club_name``, ``city``, ``venue``, ``tournament_date``, ``start_time``, ``duration_days``, ``status``, ``format``, ``discipline``, ``bow_categories``, ``age_categories``, ``gender_categories``, ``rounds``, ``registration_deadline``, ``entry_fee``, ``currency``, ``max_entries``, ``entries_count``, ``waitlist_count``, ``teams_count``, ``clubs_represented``, ``athletes_registered``, ``judges_count``, ``coaches_count``, ``volunteers_count``, ``prize_pool``, ``medals_awarded``, ``cash_prizes``, ``trophies``, ``live_scoring``, ``live_stream``, ``spectators_allowed``, ``food_available``, ``parking_available``, ``sponsor``, ``weather``, ``organizer_name``, ``organizer_phone``, ``results_published``, ``photos_count``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tournament |
        """
        club = club or self.generate_archery_club()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        entries = random.randint(5, 150)
        fee = round(random.uniform(50, 350), 2)
        return {
            "tournament_id": f"archtn_{secrets.token_hex(4)}",
            "tournament_code": f"TNT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{random.choice(self.EVENT_NAMES)} {day.year}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "venue": f"{club.get('name')} Range",
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "14:00"]),
            "duration_days": random.choice([1, 1, 1, 2]),
            "status": status or ("completed" if day < date.today() else random.choice(self.TOURNAMENT_STATUSES)),
            "format": random.choice(["Elimination", "Round Robin", "Qualification + Elimination", "Team Match", "League", "Fun Shoot", "Clout"]),
            "discipline": random.choice(self.DISCIPLINES),
            "bow_categories": random.sample(self.BOW_TYPES, k=random.randint(2, 5)),
            "age_categories": random.sample(self.AGE_GROUPS, k=random.randint(2, 5)),
            "gender_categories": random.sample(self.GENDERS + ["Mixed Team"], k=min(len(self.GENDERS + ["Mixed Team"]), random.randint(1, 3))),
            "rounds": random.sample(["Qualification 70m", "Qualification 50m", "Qualification 18m", "Individual Elimination", "Team Elimination", "Mixed Team", "Final 70m", "Decider"], k=random.randint(2, 5)),
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "entry_fee": fee,
            "currency": "SAR",
            "max_entries": random.choice([48, 60, 80, 100, 120, 200]),
            "entries_count": entries,
            "waitlist_count": random.randint(0, 20),
            "teams_count": random.randint(2, 30) if random.choice([True, False]) else 0,
            "clubs_represented": random.randint(1, 20),
            "athletes_registered": entries + random.randint(0, 30),
            "judges_count": random.randint(2, 8),
            "coaches_count": random.randint(1, 12),
            "volunteers_count": random.randint(2, 20),
            "prize_pool": round(random.uniform(0, 60000), 2),
            "medals_awarded": random.randint(1, 18) if day <= date.today() else 0,
            "cash_prizes": random.choice([True, False]),
            "trophies": random.choice([True, True, False]),
            "live_scoring": random.choice([True, False]),
            "live_stream": random.choice([False, False, True]),
            "spectators_allowed": random.choice([True, True, False]),
            "food_available": random.choice([True, False]),
            "parking_available": random.choice([True, True, False]),
            "sponsor": random.choice(["Al Noor Archery", "Kingdom Sports", "Riyadh Sports Council", "Local Sponsor", "None"]),
            "weather": random.choice(["clear", "hot", "windy", "cool", "indoor"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "results_published": random.choice([False, False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 40) if day <= date.today() else 0,
            "notes": random.choice(["", "National ranking event", "Open to beginners", "Team event", "Bring own equipment", "International judges"]),
        }
