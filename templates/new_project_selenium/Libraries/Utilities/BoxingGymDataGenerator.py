import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BoxingGymDataGenerator:
    """
    Robot Framework library for boxing-gym test data: gyms, rings, boxers,
    coaches, classes, sparring sessions, fights and memberships.

    Examples:
    | ${gym}= | Generate Boxing Gym | city=Riyadh |
    | ${boxer}= | Generate Boxer | gym=${gym} |
    | ${booking}= | Generate Boxing Class Booking | gym=${gym} | boxer=${boxer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CLASS_TYPES = ["Boxing Fundamentals", "Beginner Boxing", "Intermediate Boxing", "Advanced Boxing", "Boxing Fitness", "Boxing Bootcamp", "Pad Work", "Bag Work", "Sparring Class", "Women's Boxing", "Kids Boxing", "Teen Boxing", "Competition Training", "Strength & Conditioning", "Technique Clinic", "Private Lesson"]
    WEIGHT_CLASSES = ["Flyweight", "Bantamweight", "Featherweight", "Lightweight", "Welterweight", "Middleweight", "Light Heavyweight", "Cruiserweight", "Heavyweight", "Super Heavyweight"]
    SKILL_LEVELS = ["Beginner", "Beginner", "Novice", "Intermediate", "Intermediate", "Advanced", "Amateur", "Professional"]
    STANCES = ["Orthodox", "Orthodox", "Orthodox", "Southpaw"]
    PUNCH_STYLES = ["Boxer", "Puncher", "Out-Boxer", "In-Fighter", "Counter-Puncher", "Swarmer", "Slugger"]
    MEMBERSHIP_TIERS = ["Basic", "Unlimited", "Fighter", "Competitor", "Family", "Student", "Kids", "VIP"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    GYM_NAMES = ["KO Boxing Club", "Riyadh Fight Factory", "Champion Boxing Gym", "Iron Fist Gym", "Kingdom Boxing", "Glove Up Gym", "Knockout Academy", "Warrior Boxing Club"]
    COACH_SPECIALTIES = ["Pad Work", "Footwork", "Power Punching", "Defense", "Ring Strategy", "Counter Punching", "Conditioning", "Amateur Competition", "Professional Training", "Kids Coaching"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BoxingGymDataGenerator.FIRST_NAMES)} {random.choice(BoxingGymDataGenerator.LAST_NAMES)}"

    @keyword("Get Boxing Gym Class Types")
    def get_boxing_gym_class_types(self):
        """Returns supported boxing gym class types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Boxing Gym Class Types |
        """
        return list(self.CLASS_TYPES)

    @keyword("Get Boxing Weight Classes")
    def get_boxing_weight_classes(self):
        """Returns supported boxing weight classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Boxing Weight Classes |
        """
        return list(self.WEIGHT_CLASSES)

    @keyword("Generate Boxing Gym")
    def generate_boxing_gym(self, name=None, city=None, status=None):
        """Generates a boxing gym with rings, bags, coaches, classes, pricing, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``gym_id``, ``gym_code``, ``name``, ``owner_name``, ``manager_name``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``rings_count``, ``ring_type``, ``heavy_bags``, ``speed_bags``, ``double_end_bags``, ``sparring_allowed``, ``sparring_ring``, ``boxers_count``, ``coaches_count``, ``classes_per_day``, ``class_types``, ``kids_program``, ``women_sessions``, ``private_training``, ``competition_team``, ``competition_team_size``, ``strength_area``, ``cardio_area``, ``changing_rooms``, ``showers``, ``lockers``, ``pro_shop``, ``cafe``, ``physio_room``, ``recovery_area``, ``sauna``, ``air_conditioned``, ``parking_spaces``, ``wheelchair_accessible``, ``drop_in_class_price``, ``monthly_membership_price``, ``unlimited_membership_price``, ``private_lesson_price``, ``fighter_team_price``, ``kids_monthly_price``, ``annual_membership_price``, ``currency``, ``class_pack_10_price``, ``bag_rental_price``, ``glove_rental_price``, ``wrap_rental_price``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boxing Gym |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.GYM_NAMES)} {city}"
        return {
            "gym_id": f"bxgm_{secrets.token_hex(4)}",
            "gym_code": f"BG-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@boxinggym.example.sa",
            "website": f"https://www.boxing_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@boxing_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2010, 2024),
            "area_sqm": round(random.uniform(150, 1800), 1),
            "rings_count": random.randint(1, 4),
            "ring_type": random.choice(["Competition ring", "Training ring", "Elevated ring", "Floor ring"]),
            "heavy_bags": random.randint(2, 20),
            "speed_bags": random.randint(1, 10),
            "double_end_bags": random.randint(0, 6),
            "sparring_allowed": random.choice([True, True, False]),
            "sparring_ring": random.choice([True, True, False]),
            "boxers_count": random.randint(30, 800),
            "coaches_count": random.randint(2, 20),
            "classes_per_day": random.randint(2, 12),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(6, 12)),
            "kids_program": random.choice([True, True, False]),
            "women_sessions": random.choice([True, True, False]),
            "private_training": random.choice([True, True, False]),
            "competition_team": random.choice([True, True, False]),
            "competition_team_size": random.randint(0, 25),
            "strength_area": random.choice([True, True, False]),
            "cardio_area": random.choice([True, True, False]),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "lockers": random.randint(0, 150),
            "pro_shop": random.choice([True, True, False]),
            "cafe": random.choice([False, False, True]),
            "physio_room": random.choice([False, False, True]),
            "recovery_area": random.choice([False, True]),
            "sauna": random.choice([False, False, True]),
            "air_conditioned": random.choice([True, True, False]),
            "parking_spaces": random.randint(5, 100),
            "wheelchair_accessible": random.choice([False, False, True]),
            "drop_in_class_price": round(random.uniform(40, 90), 2),
            "monthly_membership_price": round(random.uniform(250, 700), 2),
            "unlimited_membership_price": round(random.uniform(500, 1200), 2),
            "private_lesson_price": round(random.uniform(150, 450), 2),
            "fighter_team_price": round(random.uniform(400, 900), 2),
            "kids_monthly_price": round(random.uniform(180, 450), 2),
            "annual_membership_price": round(random.uniform(2000, 6000), 2),
            "currency": "SAR",
            "class_pack_10_price": round(random.uniform(350, 700), 2),
            "bag_rental_price": round(random.uniform(5, 20), 2),
            "glove_rental_price": round(random.uniform(10, 35), 2),
            "wrap_rental_price": round(random.uniform(5, 15), 2),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "staff_count": random.randint(5, 40),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "opening_hours": random.choice(["06:00-23:00", "06:00-22:00", "08:00-23:00", "07:00-00:00", "09:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Competition focused", "Great for beginners", "Women's classes popular", "Kids program", "Private coaching available", "New ring and bags"]),
        }

    @keyword("Generate Boxing Ring")
    def generate_boxing_ring(self, gym=None, ring_type=None, status=None):
        """Generates a boxing ring with dimensions, canvas, ropes, equipment, schedule, condition and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``ring_type`` (default ``None``): Optional ring type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ring_id``, ``ring_code``, ``ring_number``, ``name``, ``ring_type``, ``gym_id``, ``gym_name``, ``city``, ``size_m``, ``canvas_color``, ``canvas_material``, ``canvas_condition``, ``canvas_clean``, ``apron_color``, ``ropes_count``, ``rope_colors``, ``rope_condition``, ``turnbuckles``, ``corner_pads``, ``step_condition``, ``floor_mat``, ``ring_skirt``, ``overhead_lights``, ``overhead_light_lux``, ``seconds_chairs``, ``bell``, ``timer_clock``, ``scoreboard``, ``camera_setup``, ``sound_system``, ``first_aid_kit``, ``booking``, ``hourly_rate``, ``last_inspected_date``, ``next_inspection_date``, ``maintenance_required``, ``maintenance_notes``, ``available``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boxing Ring |
        """
        gym = gym or self.generate_boxing_gym()
        ring_type = ring_type or random.choice(["Competition Ring", "Training Ring", "Sparring Ring", "Elevated Ring", "Floor Ring"])
        number = random.randint(1, int(gym.get("rings_count", 2) or 2))
        return {
            "ring_id": f"bxrg_{secrets.token_hex(4)}",
            "ring_code": f"RING-{number:02d}",
            "ring_number": number,
            "name": f"Ring {number}",
            "ring_type": ring_type,
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "size_m": random.choice(["4.9x4.9", "6.1x6.1", "6.1x6.1", "7.3x7.3"]),
            "canvas_color": random.choice(["White", "Blue", "Red", "Black", "Grey", "White"]),
            "canvas_material": random.choice(["Canvas", "Vinyl", "Synthetic canvas"]),
            "canvas_condition": random.choice(["excellent", "good", "good", "fair", "worn"]),
            "canvas_clean": random.choice([True, True, True, False]),
            "apron_color": random.choice(["White", "Blue", "Red", "Black"]),
            "ropes_count": random.choice([3, 4, 4, 5]),
            "rope_colors": random.sample(["Red", "White", "Blue", "Black"], k=random.randint(2, 4)),
            "rope_condition": random.choice(["good", "tight", "tight", "loose", "worn"]),
            "turnbuckles": 4,
            "corner_pads": random.choice(["Red/Blue/White", "Blue", "Black", "Red"]),
            "step_condition": random.choice(["good", "good", "wobbly"]),
            "floor_mat": random.choice([True, True, False]),
            "ring_skirt": random.choice([True, True, False]),
            "overhead_lights": random.choice([True, True, False]),
            "overhead_light_lux": random.randint(300, 1000),
            "seconds_chairs": random.randint(1, 4),
            "bell": random.choice([True, True, False]),
            "timer_clock": random.choice([True, True, False]),
            "scoreboard": random.choice([False, False, True]),
            "camera_setup": random.choice([False, False, True]),
            "sound_system": random.choice([True, True, False]),
            "first_aid_kit": True,
            "booking": random.choice(["Open gym", "Class", "Private lesson", "Sparring", "Competition", "Maintenance"]),
            "hourly_rate": round(random.uniform(100, 350), 2),
            "last_inspected_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Rope loose", "Canvas tear", "Turnbuckle pad worn", "Steps squeak", "Lights flicker"]),
            "available": random.choice([True, True, True, False]),
            "status": status or random.choice(["available", "available", "in_use", "reserved", "maintenance", "closed"]),
            "notes": random.choice(["", "Competition ring", "Main training ring", "Popular sparring ring", "New canvas", "Great lighting", "Sparring ring"]),
        }

    @keyword("Generate Boxer")
    def generate_boxer(self, gym=None, name=None, weight_class=None, status=None):
        """Generates a boxer with record, weight class, stance, stats, training, contacts and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``weight_class`` (default ``None``): Optional weight class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``boxer_id``, ``boxer_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``gym_id``, ``gym_name``, ``weight_class``, ``weight_kg``, ``height_cm``, ``reach_cm``, ``stance``, ``punch_style``, ``skill_level``, ``competition_status``, ``fights_count``, ``wins``, ``losses``, ``draws``, ``knockouts``, ``knockout_rate_percent``, ``years_training``, ``training_days_per_week``, ``favorite_punch``, ``strengths``, ``weaknesses``, ``sparring_frequency``, ``sparring_sessions``, ``knockdowns_suffered``, ``injuries``, ``medical_cleared``, ``amateur_license``, ``license_number``, ``coach_name``, ``is_competition_team``, ``has_membership``, ``membership_tier``, ``preferred_class``, ``preferred_time``, ``owns_gloves``, ``owns_headgear``, ``owns_wraps``, ``glove_size_oz``, ``loyalty_points``, ``birthday``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Boxer |
        """
        gym = gym or self.generate_boxing_gym()
        name = name or self._person()
        weight_class = weight_class or random.choice(self.WEIGHT_CLASSES)
        if weight_class not in self.WEIGHT_CLASSES:
            weight_class = "Welterweight"
        age = random.randint(7, 45)
        return {
            "boxer_id": f"bxpl_{secrets.token_hex(4)}",
            "boxer_number": f"BXR-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"boxer_{secrets.token_hex(3)}@example.sa",
            "city": gym.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "weight_class": weight_class,
            "weight_kg": round(random.uniform(48, 110), 1),
            "height_cm": random.randint(145, 198),
            "reach_cm": random.randint(145, 205),
            "stance": random.choice(self.STANCES),
            "punch_style": random.choice(self.PUNCH_STYLES),
            "skill_level": random.choice(self.SKILL_LEVELS),
            "competition_status": random.choice(["Recreational", "Recreational", "Amateur", "Amateur", "Professional", "Semi-Pro"]),
            "fights_count": random.randint(0, 60),
            "wins": random.randint(0, 50),
            "losses": random.randint(0, 15),
            "draws": random.randint(0, 3),
            "knockouts": random.randint(0, 25),
            "knockout_rate_percent": round(random.uniform(0, 75), 1),
            "years_training": random.randint(0, 25),
            "training_days_per_week": random.randint(1, 6),
            "favorite_punch": random.choice(["Jab", "Cross", "Hook", "Uppercut", "Body shot", "Overhand right", "Left hook", "Double jab"]),
            "strengths": random.sample(["Fast hands", "Power", "Footwork", "Defense", "Jab", "Counter punching", "Conditioning", "Heart", "Ring IQ", "Body punching"], k=random.randint(2, 4)),
            "weaknesses": random.sample(["Head movement", "Jab defense", "Stamina", "Footwork", "Counter", "Keeping guard up", "Body defense", "Ring generalship"], k=random.randint(1, 3)),
            "sparring_frequency": random.choice(["Never", "Weekly", "Twice a week", "Monthly", "Intense"]),
            "sparring_sessions": random.randint(0, 200),
            "knockdowns_suffered": random.randint(0, 5),
            "injuries": random.sample(["None", "None", "None", "Hand injury", "Nose injury", "Shoulder pain", "Rib bruise", "Cut above eye", "Knee pain"], k=random.randint(1, 2)),
            "medical_cleared": random.choice([True, True, True, False]),
            "amateur_license": random.choice([False, False, True]),
            "license_number": f"BOX-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "coach_name": self._person(),
            "is_competition_team": random.choice([False, False, True]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "preferred_class": random.choice(self.CLASS_TYPES),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Night", "Weekend"]),
            "owns_gloves": random.choice([False, False, True]),
            "owns_headgear": random.choice([False, False, True]),
            "owns_wraps": random.choice([True, True, False]),
            "glove_size_oz": random.choice(["8oz", "10oz", "12oz", "14oz", "16oz"]),
            "loyalty_points": random.randint(0, 3000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "TikTok", "Competition", "School"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "injured", "inactive"]),
            "notes": random.choice(["", "Competition team", "Southpaw", "Strong puncher", "Fast hands", "Kids program", "Sparring regular", "Amateur champion"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Boxing Coach")
    def generate_boxing_coach(self, gym=None, name=None, specialty=None, status=None):
        """Generates a boxing coach with certifications, record, specialties, schedule, rates and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``name``, ``gender``, ``age``, ``gym_id``, ``gym_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``certifications``, ``experience_years``, ``pro_fights``, ``pro_wins``, ``pro_losses``, ``amateur_fights``, ``boxing_style``, ``stance``, ``languages``, ``works_with_kids``, ``works_with_women``, ``works_with_pros``, ``pad_work_rating``, ``conditioning_rating``, ``students_count``, ``active_competitors``, ``availability``, ``work_days``, ``shift``, ``hourly_rate``, ``private_lesson_rate``, ``group_class_rate``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boxing Coach |
        """
        gym = gym or self.generate_boxing_gym()
        name = name or self._person()
        specialty = specialty or random.choice(self.COACH_SPECIALTIES)
        if specialty not in self.COACH_SPECIALTIES:
            specialty = "Pad Work"
        wins = random.randint(0, 40)
        return {
            "coach_id": f"bxco_{secrets.token_hex(4)}",
            "coach_code": f"BC-{random.randint(100, 999)}",
            "name": f"Coach {name}",
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": random.randint(24, 62),
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"coach_{secrets.token_hex(3)}@boxinggym.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(self.COACH_SPECIALTIES, k=random.randint(1, 3)))),
            "certifications": random.sample(["Level 1 Boxing Coach", "Level 2 Boxing Coach", "AIBA Certified", "USA Boxing Coach", "Strength & Conditioning", "First Aid & CPR", "Safe Sport", "Youth Coach"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 35),
            "pro_fights": random.randint(0, 30),
            "pro_wins": wins,
            "pro_losses": random.randint(0, min(10, wins + 1)),
            "amateur_fights": random.randint(0, 80),
            "boxing_style": random.choice(self.PUNCH_STYLES),
            "stance": random.choice(self.STANCES),
            "languages": random.sample(["Arabic", "English", "French", "Tagalog", "Urdu"], k=random.randint(1, 2)),
            "works_with_kids": random.choice([True, True, False]),
            "works_with_women": random.choice([True, True, False]),
            "works_with_pros": random.choice([False, False, True]),
            "pad_work_rating": random.choice(["good", "good", "excellent", "expert"]),
            "conditioning_rating": random.choice(["good", "good", "excellent", "expert"]),
            "students_count": random.randint(5, 150),
            "active_competitors": random.randint(0, 15),
            "availability": random.choice(["available", "available", "busy", "limited", "off_duty"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Evening", "Full Day", "Split"]),
            "hourly_rate": round(random.uniform(100, 300), 2),
            "private_lesson_rate": round(random.uniform(150, 450), 2),
            "group_class_rate": round(random.uniform(80, 200), 2),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 500),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "training", "on_leave", "inactive"]),
            "notes": random.choice(["", "Great with beginners", "Competition coach", "Kids coach", "Ex-pro fighter", "Excellent pad work", "Women's classes"]),
        }

    @keyword("Generate Boxing Class Booking")
    def generate_boxing_class_booking(self, gym=None, boxer=None, class_type=None, days_from_now=None, status=None):
        """Generates a boxing class booking with coach, schedule, capacity, pricing, payment and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``boxer`` (default ``None``): Optional boxer value; the default or a generated value is used when omitted.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``gym_id``, ``gym_name``, ``city``, ``boxer_id``, ``boxer_name``, ``boxer_phone``, ``class_type``, ``class_level``, ``coach_name``, ``ring_number``, ``class_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``capacity``, ``booked_count``, ``spots_remaining``, ``waitlist_count``, ``equipment_needed``, ``gloves_rented``, ``wraps_rented``, ``equipment_fee``, ``membership_applied``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``walk_in``, ``checked_in``, ``attended``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Boxing Class Booking |
        """
        gym = gym or self.generate_boxing_gym()
        boxer = boxer or self.generate_boxer(gym)
        class_type = class_type or random.choice(gym.get("class_types", self.CLASS_TYPES))
        if class_type not in self.CLASS_TYPES:
            class_type = "Boxing Fundamentals"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([6, 7, 8, 17, 18, 19, 20, 21])
        duration = random.choice([45, 60, 75, 90])
        capacity = random.randint(8, 30)
        booked = random.randint(0, capacity)
        price = float(gym.get("drop_in_class_price", 60))
        if class_type == "Private Lesson":
            price = float(gym.get("private_lesson_price", 250))
        if boxer.get("has_membership") and class_type != "Private Lesson":
            price = 0.0
        subtotal = round(price, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"bxbk_{secrets.token_hex(5)}",
            "booking_reference": f"BXB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "boxer_id": boxer.get("boxer_id"),
            "boxer_name": boxer.get("name"),
            "boxer_phone": boxer.get("phone"),
            "class_type": class_type,
            "class_level": random.choice(self.SKILL_LEVELS),
            "coach_name": self._person(),
            "ring_number": random.randint(1, int(gym.get("rings_count", 2) or 2)),
            "class_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "capacity": capacity,
            "booked_count": booked,
            "spots_remaining": capacity - booked,
            "waitlist_count": random.randint(0, 5),
            "equipment_needed": random.sample(["Boxing gloves", "Hand wraps", "Headgear", "Mouthguard", "Skipping rope", "Shin guards"], k=random.randint(1, 3)),
            "gloves_rented": random.choice([False, False, True]),
            "wraps_rented": random.choice([False, False, True]),
            "equipment_fee": round(random.uniform(0, 40), 2),
            "membership_applied": bool(boxer.get("has_membership", False)) and class_type != "Private Lesson",
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account", "Class Pack"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "included_in_membership"]),
            "booking_channel": random.choice(["App", "Website", "Walk-in", "Phone", "WhatsApp"]),
            "walk_in": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First boxing class", "Needs glove rental", "Wants to lose weight", "Competition prep", "Kids class", "Women's class"]),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Sparring Session")
    def generate_sparring_session(self, gym=None, boxer=None, coach=None, rounds_count=None, days_from_now=None, status=None):
        """Generates a sparring session with rounds, partners, protective gear, intensity, notes and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``boxer`` (default ``None``): Optional boxer value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``rounds_count`` (default ``None``): Optional number of rounds items; randomized when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sparring_id``, ``sparring_number``, ``gym_id``, ``gym_name``, ``city``, ``boxer_id``, ``boxer_name``, ``boxer_weight_class``, ``boxer_skill_level``, ``coach_name``, ``sparring_partner_name``, ``partner_weight_class``, ``partner_skill_level``, ``session_date``, ``start_time``, ``duration_minutes``, ``rounds_count``, ``round_length_minutes``, ``rest_seconds``, ``intensity``, ``focus``, ``protective_gear``, ``headgear_required``, ``glove_size``, ``body_shots_allowed``, ``boxer_rounds_won``, ``partner_rounds_won``, ``knockdowns``, ``blood_nose``, ``injuries``, ``coach_notes``, ``video_recorded``, ``rounds_logged``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sparring Session |
        """
        gym = gym or self.generate_boxing_gym()
        boxer = boxer or self.generate_boxer(gym)
        coach = coach or {"coach_id": f"bxco_{secrets.token_hex(3)}", "name": self._person()}
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([17, 18, 19, 20])
        rounds = int(rounds_count) if rounds_count is not None else random.randint(3, 12)
        return {
            "sparring_id": f"bxsp_{secrets.token_hex(5)}",
            "sparring_number": f"SPR-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "boxer_id": boxer.get("boxer_id"),
            "boxer_name": boxer.get("name"),
            "boxer_weight_class": boxer.get("weight_class"),
            "boxer_skill_level": boxer.get("skill_level"),
            "coach_name": coach.get("name"),
            "sparring_partner_name": self._person(),
            "partner_weight_class": random.choice(self.WEIGHT_CLASSES),
            "partner_skill_level": random.choice(self.SKILL_LEVELS),
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "duration_minutes": random.choice([30, 45, 60, 75, 90]),
            "rounds_count": rounds,
            "round_length_minutes": random.choice([2, 2, 3, 3, 4]),
            "rest_seconds": random.choice([30, 45, 60]),
            "intensity": random.choice(["Light", "Medium", "Medium", "Hard", "Competition"]),
            "focus": random.sample(["Jab", "Footwork", "Defense", "Body punching", "Ring movement", "Counter punching", "Conditioning", "Sparring strategy", "Angles"], k=random.randint(1, 3)),
            "protective_gear": random.sample(["Headgear", "Mouthguard", "16oz gloves", "Cup", "Chest protector", "Shin guards"], k=random.randint(2, 5)),
            "headgear_required": random.choice([True, True, False]),
            "glove_size": random.choice(["12oz", "14oz", "16oz", "18oz"]),
            "body_shots_allowed": random.choice([False, True]),
            "boxer_rounds_won": random.randint(0, rounds),
            "partner_rounds_won": random.randint(0, rounds),
            "knockdowns": random.choice([0, 0, 0, 1]),
            "blood_nose": random.choice([False, False, False, True]),
            "injuries": random.choice([None, None, None, "Minor nosebleed", "Lip cut", "Rib bruise", "Hand soreness"]),
            "coach_notes": random.choice(["", "Good defense", "Needs head movement", "Jab working well", "Drops right hand", "Conditioning improving", "Ready for next level"]),
            "video_recorded": random.choice([False, False, True]),
            "rounds_logged": [random.choice(["boxer", "partner", "even"]) for _ in range(min(rounds, 6))],
            "currency": "SAR",
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"])),
            "notes": random.choice(["", "Competition prep", "Light technical sparring", "Body shot practice", "First sparring session", "Hard rounds", "Coach supervised"]),
        }

    @keyword("Generate Boxing Match")
    def generate_boxing_match(self, gym=None, boxer=None, opponent_name=None, status=None):
        """Generates a boxing match with weight class, rounds, result, method, scorecards and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``boxer`` (default ``None``): Optional boxer value; the default or a generated value is used when omitted.
        - ``opponent_name`` (default ``None``): Optional opponent name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``gym_id``, ``gym_name``, ``city``, ``event_name``, ``match_date``, ``boxer_id``, ``boxer_name``, ``boxer_weight_class``, ``opponent_name``, ``opponent_weight_class``, ``competition_level``, ``scheduled_rounds``, ``rounds_fought``, ``round_length_minutes``, ``result``, ``winner_name``, ``method``, ``rounds_won``, ``judges_scores``, ``knockdowns_scored``, ``knockdowns_suffered``, ``punches_thrown``, ``punches_landed``, ``accuracy_percent``, ``power_punches_landed``, ``jabs_landed``, ``referee_name``, ``judge_names``, ``promoter``, ``venue``, ``weight_in_kg``, ``purse``, ``titles_on_line``, ``anti_doping_test``, ``medical_suspension_days``, ``spectators``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boxing Match |
        """
        gym = gym or self.generate_boxing_gym()
        boxer = boxer or self.generate_boxer(gym)
        opponent_name = opponent_name or self._person()
        weight_class = boxer.get("weight_class", random.choice(self.WEIGHT_CLASSES))
        scheduled_rounds = random.choice([3, 4, 6, 8, 10, 12])
        result = random.choice(["win", "win", "loss", "loss", "draw", "no_contest"])
        method = random.choice(["Decision", "Split Decision", "KO", "TKO", "Submission", "Retirement", "Disqualification"]) if result in ("win", "loss") else "Decision"
        rounds_fought = random.randint(1, scheduled_rounds) if method in ("KO", "TKO", "Submission", "Retirement") else scheduled_rounds
        return {
            "match_id": f"bxmt_{secrets.token_hex(5)}",
            "match_code": f"BXM-{random.randint(100000, 999999)}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "event_name": random.choice(["Riyadh Fight Night", "Kingdom Boxing Series", "Knockout Challenge", "Golden Gloves", "Desert Fight Card", "Champion Night", "Club Showcase"]),
            "match_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "boxer_id": boxer.get("boxer_id"),
            "boxer_name": boxer.get("name"),
            "boxer_weight_class": weight_class,
            "opponent_name": opponent_name,
            "opponent_weight_class": weight_class,
            "competition_level": random.choice(["Club", "Amateur", "Semi-Pro", "Professional", "Exhibition"]),
            "scheduled_rounds": scheduled_rounds,
            "rounds_fought": rounds_fought,
            "round_length_minutes": 2 if random.choice([False, True]) else 3,
            "result": result,
            "winner_name": boxer.get("name") if result == "win" else opponent_name if result == "loss" else None,
            "method": method,
            "rounds_won": random.randint(0, scheduled_rounds),
            "judges_scores": random.sample(["59-55", "58-56", "60-54", "57-57", "78-74", "97-93", "117-111", "120-108"], k=3),
            "knockdowns_scored": random.randint(0, 2) if method in ("KO", "TKO", "Decision") else 0,
            "knockdowns_suffered": random.randint(0, 2) if result == "loss" or method == "KO" else 0,
            "punches_thrown": random.randint(80, 600),
            "punches_landed": random.randint(20, 300),
            "accuracy_percent": round(random.uniform(20, 60), 1),
            "power_punches_landed": random.randint(5, 120),
            "jabs_landed": random.randint(10, 180),
            "referee_name": self._person(),
            "judge_names": [self._person() for _ in range(3)],
            "promoter": random.choice([None, gym.get("name"), "Kingdom Boxing Promotions", "Riyadh Sports Council"]),
            "venue": random.choice(["Riyadh Arena", "Gym Ring", "Sports Hall", "Civic Center", "Hotel Ballroom"]),
            "weight_in_kg": round(float(boxer.get("weight_kg", 70) or 70), 1),
            "purse": round(random.uniform(0, 25000), 2) if random.choice([False, False, True]) else 0.0,
            "titles_on_line": random.sample(["Club Title", "Regional Belt", "National Title", "Youth Title", "None"], k=random.randint(1, 2)),
            "anti_doping_test": random.choice([False, True]),
            "medical_suspension_days": random.choice([0, 7, 14, 30, 60]) if result == "loss" and method in ("KO", "TKO") else random.choice([0, 0, 0, 7]),
            "spectators": random.randint(50, 2500),
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Close decision", "Great performance", "Early knockout", "Competition debut", "Title fight", "Medical suspension issued"]),
        }

    @keyword("Generate Boxing Gym Membership")
    def generate_boxing_gym_membership(self, gym=None, boxer=None, tier=None, status=None):
        """Generates a boxing gym membership with tier, price, benefits, usage, dates, payment and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``boxer`` (default ``None``): Optional boxer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``gym_id``, ``gym_name``, ``city``, ``boxer_id``, ``boxer_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``classes_included``, ``classes_used``, ``open_gym_access``, ``sparring_access``, ``competition_team_included``, ``free_glove_rental``, ``free_wrap_rental``, ``locker_included``, ``guest_passes``, ``free_assessment_session``, ``nutrition_plan_included``, ``personal_training_discount_percent``, ``pro_shop_discount_percent``, ``free_sauna_access``, ``free_physio_session``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Unlimited``, ``Fighter``, ``Competitor``, ``Family``, ``Student``, ``Kids``, ``VIP``.

        Example:
        | ${result}= | Generate Boxing Gym Membership |
        """
        gym = gym or self.generate_boxing_gym()
        boxer = boxer or self.generate_boxer(gym)
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 299, "Unlimited": 599, "Fighter": 799, "Competitor": 999, "Family": 1099, "Student": 199, "Kids": 249, "VIP": 1499}
        price = round(float(price_map.get(tier, 499)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"bxms_{secrets.token_hex(5)}",
            "membership_number": f"BXM-{random.randint(100000, 999999)}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "boxer_id": boxer.get("boxer_id"),
            "boxer_name": boxer.get("name"),
            "phone": boxer.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "classes_included": {"Basic": 4, "Unlimited": 999, "Fighter": 999, "Competitor": 999, "Family": 999, "Student": 4, "Kids": 8, "VIP": 999}.get(tier, 8),
            "classes_used": random.randint(0, 16),
            "open_gym_access": tier in ("Unlimited", "Fighter", "Competitor", "VIP"),
            "sparring_access": tier in ("Fighter", "Competitor", "Unlimited", "VIP") or random.choice([False, False, True]),
            "competition_team_included": tier in ("Competitor", "Fighter") or random.choice([False, False, True]),
            "free_glove_rental": tier in ("Fighter", "Competitor", "VIP") or random.choice([False, True]),
            "free_wrap_rental": random.choice([True, True, False]),
            "locker_included": tier in ("VIP", "Competitor", "Fighter") or random.choice([False, True]),
            "guest_passes": random.randint(0, 3),
            "free_assessment_session": random.choice([True, False]),
            "nutrition_plan_included": tier == "VIP" or random.choice([False, False, True]),
            "personal_training_discount_percent": random.choice([0, 10, 15, 20]),
            "pro_shop_discount_percent": random.choice([0, 5, 10, 15]),
            "free_sauna_access": tier == "VIP" or random.choice([False, False, True]),
            "free_physio_session": tier in ("Competitor", "VIP") or random.choice([False, False, True]),
            "family_members_count": random.randint(2, 4) if tier == "Family" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1500), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Competition team", "Unlimited member", "Fighter member", "Kids program", "VIP member", "Loves sparring", "Evening classes"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
