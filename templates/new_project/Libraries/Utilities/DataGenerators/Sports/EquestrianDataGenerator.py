import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EquestrianDataGenerator:
    """
    Robot Framework library for equestrian/stable test data: stables, horses,
    riders, instructors, lessons, boarding contracts, veterinary records and
    competitions.

    Examples:
    | ${stable}= | Generate Equestrian Stable | city=Riyadh |
    | ${horse}= | Generate Horse | stable=${stable} | breed=Arabian |
    | ${lesson}= | Generate Riding Lesson | horse=${horse} | rider=${rider} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    HORSE_BREEDS = ["Arabian", "Thoroughbred", "Warmblood", "Quarter Horse", "Andalusian", "Friesian", "Appaloosa", "Paint Horse", "Hanoverian", "Connemara Pony", "Morgan", "Akhal-Teke", "Local Mix"]
    DISCIPLINES = ["Dressage", "Show Jumping", "Endurance", "Western Riding", "Trail Riding", "Eventing", "Reining", "Pleasure Riding", "Vaulting", "Natural Horsemanship"]
    STABLE_TYPES = ["Private Stable", "Boarding Stable", "Riding School", "Show Stable", "Endurance Stable", "Therapeutic Riding Center", "Equestrian Club", "Breeding Farm"]
    HORSE_STATUSES = ["active", "active", "active", "in_training", "resting", "injured", "quarantine", "retired", "sold"]
    RIDER_LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitor"]
    LESSON_TYPES = ["Private Lesson", "Group Lesson", "Semi-Private Lesson", "Trail Ride Lesson", "Jumping Lesson", "Dressage Lesson", "Kids Lesson", "Assessment Lesson"]
    SERVICES = ["Boarding", "Riding Lessons", "Horse Training", "Trail Rides", "Show Preparation", "Horse Sales", "Clinic Services", "Summer Camps"]
    FEED_TYPES = ["Timothy Hay", "Alfalfa Hay", "Pellets", "Oats", "Bran Mash", "Complete Feed", "Grass Hay", "Mixed Ration"]
    COLORS = ["Bay", "Chestnut", "Grey", "Black", "Brown", "Palomino", "Buckskin", "Pinto", "White"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STABLE_NAMES = ["Al Noor Equestrian", "Desert Rose Stables", "Royal Horse Stable", "Sunset Riding Club", "Green Valley Stables", "Arabian Heritage Farm", "Oasis Equestrian", "Blue Ribbon Stables"]
    HORSE_NAMES = ["Layla", "Sultan", "Breeze", "Thunder", "Star", "Amira", "Zephyr", "Shamal", "Pearl", "Rakan", "Dusty", "Nala", "Faris", "Serenity", "Knight", "Luna"]
    HORSE_COLORS = COLORS

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(EquestrianDataGenerator.FIRST_NAMES)} {random.choice(EquestrianDataGenerator.LAST_NAMES)}"

    @keyword("Get Horse Breeds")
    def get_horse_breeds(self):
        """Returns supported horse breeds.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Horse Breeds |
        """
        return list(self.HORSE_BREEDS)

    @keyword("Get Riding Disciplines")
    def get_riding_disciplines(self):
        """Returns supported equestrian disciplines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Riding Disciplines |
        """
        return list(self.DISCIPLINES)

    @keyword("Generate Equestrian Stable")
    def generate_equestrian_stable(self, name=None, city=None, capacity_horses=None, status=None):
        """Generates a stable/equestrian facility with capacity, services, staff, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity_horses`` (default ``None``): Optional capacity horses value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stable_id``, ``stable_code``, ``name``, ``stable_type``, ``owner_name``, ``manager_name``, ``city``, ``address``, ``area_hectares``, ``capacity_horses``, ``current_horses``, ``stalls_count``, ``paddocks_count``, ``arenas``, ``services``, ``disciplines``, ``boarding_monthly_fee``, ``lesson_price``, ``trail_ride_price``, ``currency``, ``indoor_arena``, ``outdoor_arena``, ``veterinary_room``, ``farrier_visits_monthly``, ``instructors_count``, ``grooms_count``, ``vet_partner``, ``night_security``, ``cctv``, ``wifi``, ``cafe``, ``parking_spaces``, ``wheelchair_accessible``, ``open_hours``, ``rating``, ``reviews_count``, ``insurance_valid``, ``license_number``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Equestrian Stable |
        """
        city = city or random.choice(self.CITIES)
        capacity = int(capacity_horses) if capacity_horses is not None else random.choice([10, 20, 35, 50, 80, 120, 200])
        return {
            "stable_id": f"eqs_{secrets.token_hex(4)}",
            "stable_code": f"ST-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": name or random.choice(self.STABLE_NAMES),
            "stable_type": random.choice(self.STABLE_TYPES),
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Dirab Road', 'Thumamah Road', 'Al Janadriyah Road'])}, {city}",
            "area_hectares": round(random.uniform(1, 40), 1),
            "capacity_horses": capacity,
            "current_horses": random.randint(0, capacity),
            "stalls_count": capacity + random.randint(0, 20),
            "paddocks_count": random.randint(2, 25),
            "arenas": random.sample(["Dressage Arena", "Jumping Arena", "Covered Arena", "Round Pen", "Warm-up Arena", "Trail Course"], k=random.randint(2, 5)),
            "services": random.sample(self.SERVICES, k=random.randint(2, 6)),
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(2, 5)),
            "boarding_monthly_fee": round(random.uniform(700, 4500), 2),
            "lesson_price": round(random.uniform(120, 520), 2),
            "trail_ride_price": round(random.uniform(100, 450), 2),
            "currency": "SAR",
            "indoor_arena": random.choice([True, True, False]),
            "outdoor_arena": random.choice([True, True, True, False]),
            "veterinary_room": random.choice([True, False]),
            "farrier_visits_monthly": random.randint(0, 4),
            "instructors_count": random.randint(1, 15),
            "grooms_count": random.randint(2, 30),
            "vet_partner": random.choice(["Al Noor Veterinary", "EquiCare Clinic", "Kingdom Equine Vets", "Riyadh Equine Hospital", "In-house Vet"]),
            "night_security": random.choice([True, True, False]),
            "cctv": random.choice([True, True, False]),
            "wifi": random.choice([True, False]),
            "cafe": random.choice([True, False]),
            "parking_spaces": random.randint(20, 400),
            "wheelchair_accessible": random.choice([True, True, False]),
            "open_hours": random.choice(["06:00-22:00", "07:00-21:00", "05:30-23:00", "24/7"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 1500),
            "insurance_valid": random.choice([True, True, False]),
            "license_number": f"EQS-{random.randint(10000, 99999)}",
            "status": status or random.choice(["active", "active", "active", "seasonal", "maintenance", "inactive"]),
            "notes": random.choice(["", "New covered arena", "Expanding boarding capacity", "Popular weekend lessons", "Show team training here"]),
        }

    @keyword("Generate Horse")
    def generate_horse(self, stable=None, breed=None, name=None, status=None):
        """Generates a horse profile with breed, pedigree, markings, health, feed and boarding status.

        Arguments:
        - ``stable`` (default ``None``): Optional stable value; the default or a generated value is used when omitted.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``horse_id``, ``horse_code``, ``name``, ``registered_name``, ``breed``, ``color``, ``gender``, ``height_hands``, ``date_of_birth``, ``age_years``, ``birth_country``, ``sire_name``, ``dam_name``, ``microchip_number``, ``passport_number``, ``registration_number``, ``stable_id``, ``stable_name``, ``owner_name``, ``owner_phone``, ``trainer_name``, ``discipline``, ``temperament``, ``primary_use``, ``weight_kg``, ``body_condition_score``, ``vaccination_valid``, ``last_dental_date``, ``last_farrier_date``, ``worming_date``, ``known_allergies``, ``previous_surgery``, ``feed_plan``, ``feed_kg_per_day``, ``turnout_hours_per_day``, ``training_level``, ``jumping_height_cm``, ``competition_earnings``, ``insurance_value``, ``purchase_price``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Horse |
        """
        stable = stable or self.generate_equestrian_stable()
        breed = breed or random.choice(self.HORSE_BREEDS)
        if breed not in self.HORSE_BREEDS:
            breed = "Arabian"
        name = name or random.choice(self.HORSE_NAMES)
        born = date.today() - timedelta(days=random.randint(4, 18) * 365)
        return {
            "horse_id": f"hs_{secrets.token_hex(4)}",
            "horse_code": f"HR-{random.randint(10000, 99999)}",
            "name": name,
            "registered_name": f"{random.choice(['Al Noor', 'Desert Star', 'Royal', 'Wind', 'Silver', 'Golden'])} {name}",
            "breed": breed,
            "color": random.choice(self.COLORS),
            "gender": random.choice(["Mare", "Gelding", "Stallion"]),
            "height_hands": round(random.uniform(13.0, 17.5), 1),
            "date_of_birth": born.isoformat(),
            "age_years": int((date.today() - born).days / 365),
            "birth_country": random.choice(["Saudi Arabia", "UAE", "Egypt", "UK", "Germany", "Netherlands", "USA", "Poland"]),
            "sire_name": f"{random.choice(['Royal', 'Desert', 'Golden', 'Storm'])} Legacy",
            "dam_name": f"{random.choice(['Moonlight', 'Rose', 'Breeze', 'Pearl'])} Flame",
            "microchip_number": f"968{random.randint(100000000000, 999999999999)}",
            "passport_number": f"EQ-{random.choice(['SA', 'AE', 'GB', 'DE'])}-{random.randint(100000, 999999)}",
            "registration_number": f"REG-{random.randint(100000, 999999)}",
            "stable_id": stable.get("stable_id"),
            "stable_name": stable.get("name"),
            "owner_name": self._person(),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "trainer_name": self._person(),
            "discipline": random.choice(self.DISCIPLINES),
            "temperament": random.choice(["calm", "calm", "energetic", "sensitive", "spirited", "beginner_safe"]),
            "primary_use": random.choice(["Boarding", "Lessons", "Training", "Competition", "Breeding", "Trail", "Retirement"]),
            "weight_kg": random.randint(320, 680),
            "body_condition_score": random.choice([4, 5, 5, 6, 7]),
            "vaccination_valid": random.choice([True, True, False]),
            "last_dental_date": (date.today() - timedelta(days=random.randint(30, 400))).isoformat(),
            "last_farrier_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "worming_date": (date.today() - timedelta(days=random.randint(5, 120))).isoformat(),
            "known_allergies": random.sample(["None", "None", "Dust", "Certain feed", "Insect bites", "Medication"], k=1),
            "previous_surgery": random.choice([None, None, "None", "Castration", "Minor joint operation", "Dental extraction"]),
            "feed_plan": random.sample(self.FEED_TYPES, k=random.randint(2, 4)),
            "feed_kg_per_day": round(random.uniform(4, 14), 1),
            "turnout_hours_per_day": random.randint(0, 12),
            "training_level": random.choice(["Untrained", "Green", "Beginner", "Novice", "Intermediate", "Advanced", "Competition Ready"]),
            "jumping_height_cm": random.choice([0, 0, 40, 60, 80, 100, 120, 140]) if random.random() < 0.5 else 0,
            "competition_earnings": round(random.uniform(0, 500000), 2),
            "insurance_value": round(random.uniform(10000, 450000), 2),
            "purchase_price": round(random.uniform(5000, 300000), 2),
            "currency": "SAR",
            "status": status or random.choice(self.HORSE_STATUSES),
            "notes": random.choice(["", "Prefers paddock time", "Good with beginners", "Needs special farrier", "Competition season planned", "Monitor hock stiffness"]),
        }

    @keyword("Generate Equestrian Rider")
    def generate_equestrian_rider(self, name=None, age=None, discipline=None, status=None):
        """Generates a rider profile with level, goals, emergency contacts, package and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rider_id``, ``rider_number``, ``name``, ``age``, ``date_of_birth``, ``gender``, ``city``, ``phone``, ``email``, ``guardian_name``, ``guardian_phone``, ``level``, ``years_experience``, ``discipline``, ``goals``, ``riding_helmet_owned``, ``boots_owned``, ``weight_kg``, ``height_cm``, ``medical_notes``, ``emergency_contact_name``, ``emergency_contact_phone``, ``has_own_horse``, ``horse_id``, ``lessons_completed``, ``package``, ``package_remaining``, ``waiver_signed``, ``last_assessment_date``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Equestrian Rider |
        """
        name = name or self._person()
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = "Pleasure Riding"
        age = int(age) if age is not None else random.randint(6, 68)
        return {
            "rider_id": f"eqr_{secrets.token_hex(4)}",
            "rider_number": f"R-{random.randint(10000, 99999)}",
            "name": name,
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "gender": random.choice(["male", "female"]),
            "city": random.choice(self.CITIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"rider_{secrets.token_hex(3)}@example.sa",
            "guardian_name": self._person() if age < 18 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 18 else None,
            "level": random.choice(self.RIDER_LEVELS),
            "years_experience": round(max(0.0, (age - 6) * random.uniform(0.0, 0.2)), 1),
            "discipline": discipline,
            "goals": random.choice(["Learn to ride independently", "Improve canter", "Prepare for jumping", "Compete in dressage", "Trail confidence", "Horse ownership preparation", "Competition show"]),
            "riding_helmet_owned": random.choice([True, True, False]),
            "boots_owned": random.choice([True, True, False]),
            "weight_kg": round(random.uniform(25, 110), 1),
            "height_cm": random.randint(110, 195),
            "medical_notes": random.choice(["", "", "Mild asthma", "Back sensitivity", "Seasonal allergy", "None declared"]),
            "emergency_contact_name": self._person(),
            "emergency_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "has_own_horse": random.choice([False, False, True]),
            "horse_id": f"hs_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "lessons_completed": random.randint(0, 120),
            "package": random.choice(["Single Lesson", "5 Lessons", "10 Lessons", "Monthly Unlimited", "Private Package", "Assessment"]),
            "package_remaining": random.randint(0, 12),
            "waiver_signed": random.choice([True, True, False]),
            "last_assessment_date": (date.today() - timedelta(days=random.randint(0, 180))).isoformat() if random.random() < 0.7 else None,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 700))),
            "status": status or random.choice(["active", "active", "active", "new", "paused", "inactive"]),
            "notes": random.choice(["", "Confident beginner", "Wants weekend slots", "Parent usually attends", "Progressing fast", "Prefers quiet horse"]),
        }

    @keyword("Generate Riding Instructor")
    def generate_riding_instructor(self, name=None, discipline=None, stable=None, status=None):
        """Generates a riding instructor with certifications, specialties, rates, schedule and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``stable`` (default ``None``): Optional stable value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``name``, ``discipline``, ``specialties``, ``stable_id``, ``city``, ``phone``, ``email``, ``certifications``, ``experience_years``, ``teaching_levels``, ``hourly_rate``, ``group_lesson_rate``, ``currency``, ``languages``, ``max_lessons_day``, ``students_count``, ``lessons_per_month``, ``competition_experience``, ``first_aid_certified``, ``teaches_children``, ``teaches_adults``, ``trains_horses``, ``availability``, ``work_days``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Riding Instructor |
        """
        name = name or self._person()
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = "Dressage"
        stable = stable or random.choice(self.CITIES)
        return {
            "instructor_id": f"eqi_{secrets.token_hex(4)}",
            "instructor_code": f"INS-{random.randint(100, 999)}",
            "name": name,
            "discipline": discipline,
            "specialties": random.sample(self.DISCIPLINES, k=random.randint(2, 4)),
            "stable_id": stable.get("stable_id") if isinstance(stable, dict) else None,
            "city": stable.get("city") if isinstance(stable, dict) else random.choice(self.CITIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"instructor_{secrets.token_hex(3)}@example.sa",
            "certifications": random.sample(["British Horse Society", "FEI Coach Level 1", "FEI Coach Level 2", "National Riding Instructor", "CPR/First Aid", "Dressage Judge", "Jumping Coach", "Vaulting Coach"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 25),
            "teaching_levels": random.sample(["Kids", "Beginners", "Novices", "Intermediate", "Advanced", "Competitors", "Therapeutic Riding"], k=random.randint(2, 5)),
            "hourly_rate": round(random.uniform(100, 500), 2),
            "group_lesson_rate": round(random.uniform(80, 280), 2),
            "currency": "SAR",
            "languages": random.sample(["Arabic", "English", "French", "German"], k=random.randint(1, 2)),
            "max_lessons_day": random.randint(2, 8),
            "students_count": random.randint(0, 80),
            "lessons_per_month": random.randint(5, 160),
            "competition_experience": random.choice(["Local", "National", "Regional", "International", "None"]),
            "first_aid_certified": random.choice([True, True, False]),
            "teaches_children": random.choice([True, True, False]),
            "teaches_adults": random.choice([True, True, True, False]),
            "trains_horses": random.choice([True, False]),
            "availability": random.choice(["available", "available", "busy", "on_leave", "inactive"]),
            "work_days": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], k=random.randint(3, 6)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(2, 500),
            "status": status or random.choice(["active", "active", "active", "part_time", "inactive"]),
            "notes": random.choice(["", "Great with nervous riders", "Competition coach", "Available mornings", "Specializes in kids' lessons"]),
        }

    @keyword("Generate Riding Lesson")
    def generate_riding_lesson(self, rider=None, instructor=None, horse=None, days_from_now=None, status=None):
        """Generates a riding lesson booking with schedule, horse, discipline, cost and status.

        Arguments:
        - ``rider`` (default ``None``): Optional rider value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``horse`` (default ``None``): Optional horse value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_number``, ``rider_id``, ``rider_name``, ``rider_level``, ``instructor_id``, ``instructor_name``, ``horse_id``, ``horse_name``, ``horse_breed``, ``stable_id``, ``stable_name``, ``discipline``, ``lesson_type``, ``lesson_date``, ``start_time``, ``duration_minutes``, ``arena``, ``focus``, ``participants_count``, ``participant_names``, ``helmet_required``, ``helmet_provided``, ``horse_assigned``, ``grooming_included``, ``warmup_minutes``, ``weather``, ``fee``, ``currency``, ``payment_method``, ``payment_status``, ``cancellation_hours``, ``instructor_notes``, ``rider_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Riding Lesson |
        """
        rider = rider or self.generate_equestrian_rider()
        horse = horse or self.generate_horse()
        instructor = instructor or self.generate_riding_instructor(discipline=rider.get("discipline"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([7, 8, 9, 10, 11, 14, 15, 16, 17, 18])
        duration = random.choice([30, 45, 60, 75, 90])
        lesson_type = random.choice(self.LESSON_TYPES)
        participants = random.randint(2, 6) if "Group" in lesson_type else 1
        fee = round(float(instructor.get("hourly_rate", 200)) * duration / 60.0 * (0.7 if participants > 1 else 1.0), 2)
        return {
            "lesson_id": f"eqls_{secrets.token_hex(5)}",
            "lesson_number": f"LSN-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "rider_id": rider.get("rider_id"),
            "rider_name": rider.get("name"),
            "rider_level": rider.get("level"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "horse_id": horse.get("horse_id"),
            "horse_name": horse.get("name"),
            "horse_breed": horse.get("breed"),
            "stable_id": horse.get("stable_id"),
            "stable_name": horse.get("stable_name"),
            "discipline": rider.get("discipline", instructor.get("discipline")),
            "lesson_type": lesson_type,
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "arena": random.choice(["Main Arena", "Covered Arena", "Round Pen", "Jumping Arena", "Trail Course", "Warm-up Arena"]),
            "focus": random.choice(["Position and balance", "Walk-trot transitions", "Canter work", "Steering", "Jumping grid", "Groundwork", "Trail confidence", "Dressage test", "Tack and grooming"]),
            "participants_count": participants,
            "participant_names": [rider.get("name")] + [self._person() for _ in range(participants - 1)],
            "helmet_required": True,
            "helmet_provided": random.choice([True, True, False]),
            "horse_assigned": True,
            "grooming_included": random.choice([True, True, False]),
            "warmup_minutes": random.choice([5, 10, 15]),
            "weather": random.choice(["clear", "hot", "windy", "dusty", "cool"]),
            "fee": fee,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Package"]),
            "payment_status": random.choice(["paid", "paid", "package", "pending", "unpaid"]),
            "cancellation_hours": random.choice([12, 24, 48]),
            "instructor_notes": random.choice(["", "Rider gaining confidence", "Work on heel position", "Horse responsive to half-halt", "Practice rising trot", "Great progress today"]),
            "rider_rating": random.randint(3, 5) if random.random() < 0.35 else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "confirmed", "completed", "completed", "cancelled", "no_show", "rescheduled"]),
            "notes": random.choice(["", "Parent will attend", "Bring own helmet", "Gentle horse preferred", "First lesson", "Cold weather - warm-up extra"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 15))),
        }

    @keyword("Generate Horse Boarding Contract")
    def generate_horse_boarding_contract(self, stable=None, horse=None, owner_name=None, status=None):
        """Generates a horse boarding contract with stall, feed, services, fees, dates and status.

        Arguments:
        - ``stable`` (default ``None``): Optional stable value; the default or a generated value is used when omitted.
        - ``horse`` (default ``None``): Optional horse value; the default or a generated value is used when omitted.
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``stable_id``, ``stable_name``, ``horse_id``, ``horse_name``, ``horse_breed``, ``owner_name``, ``owner_phone``, ``start_date``, ``end_date``, ``billing_cycle``, ``boarding_type``, ``stall_number``, ``paddock_access``, ``turnout_hours``, ``feed_plan``, ``feed_kg_per_day``, ``supplements_owner_supplied``, ``monthly_fee``, ``extras_included``, ``extras_monthly_fee``, ``feed_included``, ``vet_fees_included``, ``farrier_included``, ``blanketing_included``, ``insurance_required``, ``insurance_provided``, ``deposit``, ``notification_days``, ``currency``, ``signed_owner``, ``signed_stable``, ``payment_method``, ``payment_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Horse Boarding Contract |
        """
        stable = stable or self.generate_equestrian_stable()
        horse = horse or self.generate_horse(stable=stable)
        owner_name = owner_name or horse.get("owner_name") or self._person()
        start = date.today() - timedelta(days=random.randint(0, 300))
        end = start + timedelta(days=random.choice([180, 365]))
        monthly = round(float(stable.get("boarding_monthly_fee", 1800)) * random.uniform(0.9, 1.25), 2)
        extras = random.sample(["Blanketing", "Extra feed", "Grooming", "Exercise sessions", "Farrier scheduling", "Vet coordination", "Night turnout", "Lesson discount"], k=random.randint(1, 4))
        return {
            "contract_id": f"eqbc_{secrets.token_hex(4)}",
            "contract_number": f"BC-{start.year}-{random.randint(1000, 9999)}",
            "stable_id": stable.get("stable_id"),
            "stable_name": stable.get("name"),
            "horse_id": horse.get("horse_id"),
            "horse_name": horse.get("name"),
            "horse_breed": horse.get("breed"),
            "owner_name": owner_name,
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "billing_cycle": random.choice(["Monthly", "Quarterly", "Annual"]),
            "boarding_type": random.choice(["Full Board", "Partial Board", "Pasture Board", "Training Board", "Rehab Board"]),
            "stall_number": f"{random.choice(['A', 'B', 'C', 'D'])}{random.randint(1, 60):02d}",
            "paddock_access": random.choice(["Individual", "Small group", "Large group", "Daily turnout"]),
            "turnout_hours": random.randint(2, 12),
            "feed_plan": random.sample(self.FEED_TYPES, k=random.randint(2, 4)),
            "feed_kg_per_day": round(random.uniform(4, 14), 1),
            "supplements_owner_supplied": random.choice([True, True, False]),
            "monthly_fee": monthly,
            "extras_included": extras,
            "extras_monthly_fee": round(random.uniform(0, 800), 2),
            "feed_included": random.choice([True, True, False]),
            "vet_fees_included": False,
            "farrier_included": False,
            "blanketing_included": random.choice([True, False]),
            "insurance_required": random.choice([True, True, False]),
            "insurance_provided": random.choice([True, True, False]),
            "deposit": round(monthly, 2),
            "notification_days": random.choice([15, 30, 60]),
            "currency": "SAR",
            "signed_owner": random.choice([True, True, False]),
            "signed_stable": random.choice([True, True, False]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Bank Transfer", "Credit Card", "Cheque"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("active" if end >= date.today() else random.choice(["expired", "ended", "cancelled"])),
            "notes": random.choice(["", "Owner supplies supplements", "Horse needs morning turnout", "Monthly renewal signed", "Vet visit scheduled"]),
        }

    @keyword("Generate Veterinary Record")
    def generate_veterinary_record(self, horse=None, exam_type=None, days_from_now=None, status=None):
        """Generates an equine veterinary record with exam type, vitals, findings, vaccines and status.

        Arguments:
        - ``horse`` (default ``None``): Optional horse value; the default or a generated value is used when omitted.
        - ``exam_type`` (default ``None``): Optional exam type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``record_id``, ``record_number``, ``horse_id``, ``horse_name``, ``horse_breed``, ``stable_name``, ``owner_name``, ``exam_type``, ``exam_date``, ``exam_time``, ``veterinarian``, ``clinic``, ``reason``, ``temperature_c``, ``heart_rate_bpm``, ``respiratory_rate_bpm``, ``gut_sounds``, ``body_condition_score``, ``weight_kg``, ``lameness_grade``, ``diagnosis``, ``findings``, ``procedures``, ``vaccinations_given``, ``dewormer``, ``medications``, ``medication_withdrawal_days``, ``rest_days_recommended``, ``xrays_taken``, ``follow_up_required``, ``follow_up_date``, ``cost``, ``currency``, ``payment_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Veterinary Record |
        """
        horse = horse or self.generate_horse()
        exam_type = exam_type or random.choice(["Vaccination", "Dental Check", "Lameness Exam", "Wellness Exam", "Colic Assessment", "Deworming", "Pre-Purchase Exam", "Wound Check", "Radiographs"])
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-90, -30, 0, 1, 2, 5, 14, 30]))
        clear = exam_type in ("Vaccination", "Deworming", "Wellness Exam")
        return {
            "record_id": f"eqvr_{secrets.token_hex(4)}",
            "record_number": f"VR-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "horse_id": horse.get("horse_id"),
            "horse_name": horse.get("name"),
            "horse_breed": horse.get("breed"),
            "stable_name": horse.get("stable_name"),
            "owner_name": horse.get("owner_name"),
            "exam_type": exam_type,
            "exam_date": day.isoformat(),
            "exam_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "16:00"]),
            "veterinarian": self._person(),
            "clinic": random.choice(["Al Noor Veterinary", "EquiCare Clinic", "Kingdom Equine Vets", "Riyadh Equine Hospital", "Mobile Equine Vet"]),
            "reason": random.choice(["Routine wellness", "Scheduled vaccination", "Lameness evaluation", "Dental maintenance", "Follow-up exam", "Pre-purchase check", "Colic episode", "Skin wound"]),
            "temperature_c": round(random.uniform(36.8, 38.8), 1),
            "heart_rate_bpm": random.randint(26, 48),
            "respiratory_rate_bpm": random.randint(8, 20),
            "gut_sounds": random.choice(["normal", "normal", "normal", "reduced", "increased"]),
            "body_condition_score": random.choice([4, 5, 5, 6, 7]),
            "weight_kg": random.randint(320, 680),
            "lameness_grade": random.choice([0, 0, 0, 1, 2, 3]) if "Lameness" in exam_type else 0,
            "diagnosis": random.choice(["Healthy", "Healthy", "Mild dental wear", "Mild lameness", "Allergic dermatitis", "Mild colic", "Subclinical infection", "Resolved wound"]),
            "findings": random.choice(["", "No significant findings", "Teeth need floating", "Heat in left foreleg", "Minor skin irritation", "Monitor appetite", "Normal cardiac auscultation"]),
            "procedures": random.sample(["Physical exam", "Vaccination", "Blood sample", "Dental float", "Deworming", "Bandage change", "Radiographs", "Ultrasound"], k=random.randint(1, 3)),
            "vaccinations_given": random.sample(["Tetanus", "Equine Influenza", "Herpesvirus", "Rabies", "West Nile"], k=random.randint(0, 2)),
            "dewormer": random.choice(["Ivermectin", "Praziquantel", "Moxidectin", "Fenbendazole", "None"]),
            "medications": random.sample(["Phenylbutazone", "Omeprazole", "Antibiotic ointment", "Antihistamine", "Electrolytes", "None"], k=random.randint(1, 2)),
            "medication_withdrawal_days": random.choice([0, 0, 3, 5, 7, 14]),
            "rest_days_recommended": random.choice([0, 0, 1, 3, 7, 14, 30]) if not clear else 0,
            "xrays_taken": random.choice([True, False]) if "Radiographs" in exam_type or random.random() < 0.2 else False,
            "follow_up_required": not clear or random.choice([False, True]),
            "follow_up_date": (day + timedelta(days=random.choice([7, 14, 30, 90, 180]))).isoformat() if not clear or random.random() < 0.4 else None,
            "cost": round(random.uniform(150, 4500), 2),
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "pending", "insured"]),
            "status": status or ("completed" if day <= date.today() else random.choice(["scheduled", "scheduled", "confirmed"])),
            "notes": random.choice(["", "Horse tolerated exam well", "Owner advised rest", "Recheck in 2 weeks", "Vaccination card updated"]),
        }

    @keyword("Generate Equestrian Competition")
    def generate_equestrian_competition(self, stable=None, discipline=None, days_from_now=None, status=None):
        """Generates an equestrian competition with classes, venue, entries, prizes, fees and status.

        Arguments:
        - ``stable`` (default ``None``): Optional stable value; the default or a generated value is used when omitted.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``competition_id``, ``competition_code``, ``name``, ``discipline``, ``level``, ``venue``, ``city``, ``competition_date``, ``start_time``, ``duration_days``, ``classes``, ``judges_count``, ``entries_count``, ``max_entries``, ``stables_available``, ``prize_money_total``, ``prize_places``, ``entry_fee``, ``currency``, ``registration_deadline``, ``late_entry_allowed``, ``veterinary_check_required``, ``vaccination_required``, ``helmet_required``, ``spectators_allowed``, ``live_stream``, ``organizer_name``, ``organizer_phone``, ``sponsor``, ``weather``, ``rain_policy``, ``results_published``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Equestrian Competition |
        """
        stable = stable or self.generate_equestrian_stable()
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = "Show Jumping"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        entry_fee = round(random.uniform(80, 650), 2)
        return {
            "competition_id": f"eqcmp_{secrets.token_hex(4)}",
            "competition_code": f"CMP-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{random.choice(['Riyadh', 'Desert', 'Crown', 'Al Noor', 'Winter', 'National'])} {discipline} {random.choice(['Show', 'Challenge', 'Cup', 'Series', 'Open'])}",
            "discipline": discipline,
            "level": random.choice(["Local", "Regional", "National", "International", "Club"]),
            "venue": stable.get("name"),
            "city": stable.get("city"),
            "competition_date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "14:00", "15:00"]),
            "duration_days": random.choice([1, 1, 2, 3]),
            "classes": random.sample(["Introductory", "Novice", "Elementary", "Medium", "Advanced", "Open", "Pony Class", "Young Horse", "Amateur", "Junior", "Senior", "Grand Prix"], k=random.randint(2, 5)),
            "judges_count": random.randint(1, 5),
            "entries_count": random.randint(5, 120),
            "max_entries": random.randint(40, 180),
            "stables_available": random.choice([True, True, False]),
            "prize_money_total": round(random.uniform(0, 150000), 2),
            "prize_places": random.randint(1, 8),
            "entry_fee": entry_fee,
            "currency": "SAR",
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "late_entry_allowed": random.choice([False, False, True]),
            "veterinary_check_required": random.choice([True, True, False]),
            "vaccination_required": random.choice([True, True, True, False]),
            "helmet_required": True,
            "spectators_allowed": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "sponsor": random.choice(["Al Noor Equestrian", "Royal Stable", "Desert Rose Stables", "Local Breeders Association", "None"]),
            "weather": random.choice(["clear", "hot", "windy", "cool", "rainy"]),
            "rain_policy": random.choice(["Proceed", "Delay", "Cancel", "Move to covered arena"]),
            "results_published": random.choice([False, False, True]) if day <= date.today() else False,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "open", "open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled", "postponed"])),
            "notes": random.choice(["", "Entries filling fast", "Course designer confirmed", "Vet checks on arrival", "Live results on board", "Sponsor village available"]),
        }
