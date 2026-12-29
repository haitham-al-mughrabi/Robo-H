import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MartialArtsDataGenerator:
    """
    Robot Framework library for martial-arts dojo test data: dojos, instructors,
    students, belt promotions, classes, memberships, tournaments and injury
    reports.

    Examples:
    | ${dojo}= | Generate Martial Arts Dojo | discipline="Karate" |
    | ${student}= | Generate Martial Arts Student | discipline="Karate" |
    | ${promotion}= | Generate Belt Promotion | student=${student} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DISCIPLINES = ["Karate", "Taekwondo", "Judo", "Brazilian Jiu-Jitsu", "Muay Thai", "Boxing", "Kung Fu", "Krav Maga", "Aikido", "Wrestling", "MMA", "Capoeira", "Kickboxing"]
    BELTS = {
        "Karate": ["White", "Yellow", "Orange", "Green", "Blue", "Purple", "Brown", "Black"],
        "Taekwondo": ["White", "Yellow", "Green", "Blue", "Red", "Black"],
        "Judo": ["White", "Yellow", "Orange", "Green", "Blue", "Brown", "Black"],
        "Brazilian Jiu-Jitsu": ["White", "Blue", "Purple", "Brown", "Black"],
        "Muay Thai": ["Beginner", "Intermediate", "Advanced", "Fighter"],
        "Boxing": ["Beginner", "Intermediate", "Advanced", "Competitor"],
        "Kung Fu": ["White", "Yellow", "Green", "Blue", "Brown", "Black"],
        "Krav Maga": ["Practitioner", "Advanced Practitioner", "Graduate", "Instructor"],
        "Aikido": ["White", "Yellow", "Orange", "Green", "Blue", "Brown", "Black"],
        "Wrestling": ["Novice", "Intermediate", "Advanced", "Elite"],
        "MMA": ["White", "Blue", "Purple", "Brown", "Black", "Pro"],
        "Capoeira": ["Beginner", "Cordao Verde", "Cordao Amarelo", "Cordao Azul", "Mestrando", "Mestre"],
        "Kickboxing": ["Beginner", "Intermediate", "Advanced", "Fighter"],
    }
    CLASS_TYPES = ["Kids Class", "Teen Class", "Adult Beginner", "All Levels", "Advanced", "Competition Team", "Self-Defense", "Private Lesson", "Sparring", "Fitness Kickboxing", "Women Only"]
    MEMBERSHIP_PLANS = {"Drop-In": (0, 0, 1), "Monthly Unlimited": (350, 0, 30), "Monthly 2x/Week": (250, 0, 8), "Quarterly": (900, 3, 90), "Annual": (3200, 12, 365), "Family": (550, 0, 30), "Kids Monthly": (220, 0, 30), "Competition Team": (650, 0, 30)}
    STUDENT_STATUSES = ["active", "active", "active", "trial", "frozen", "suspended", "inactive", "graduated"]
    INJURIES = ["Ankle sprain", "Rib contusion", "Finger sprain", "Knee strain", "Muscle pull", "Nosebleed", "Wrist sprain", "Shin bruise", "Cut", "Concussion"]
    BODY_PARTS = ["Head", "Face", "Neck", "Shoulder", "Arm", "Elbow", "Wrist", "Fingers", "Chest", "Ribs", "Back", "Knee", "Ankle", "Foot"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MartialArtsDataGenerator.FIRST_NAMES)} {random.choice(MartialArtsDataGenerator.LAST_NAMES)}"

    @keyword("Get Martial Arts Disciplines")
    def get_martial_arts_disciplines(self):
        """Returns supported martial arts disciplines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Martial Arts Disciplines |
        """
        return list(self.DISCIPLINES)

    @keyword("Get Belts For Discipline")
    def get_belts_for_discipline(self, discipline):
        """Returns belt/rank sequence for a discipline.

        Arguments:
        - ``discipline`` (required): Discipline value.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Belts For Discipline | ${DISCIPLINE} |
        """
        key = next((d for d in self.DISCIPLINES if str(discipline).lower() in d.lower()), None)
        if not key:
            self._fail(f"Unsupported discipline '{discipline}'")
        return list(self.BELTS.get(key, []))

    @keyword("Generate Martial Arts Dojo")
    def generate_martial_arts_dojo(self, name=None, discipline=None, city=None, status=None):
        """Generates a martial arts dojo with facilities, capacity, classes and instructors.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dojo_id``, ``dojo_code``, ``name``, ``discipline``, ``head_instructor``, ``head_instructor_rank``, ``city``, ``district``, ``address``, ``area_sqm``, ``mat_area_sqm``, ``capacity``, ``changing_rooms``, ``showers``, ``lockers``, ``parking_spaces``, ``equipment``, ``affiliations``, ``class_types``, ``monthly_fee_from``, ``currency``, ``rating``, ``reviews_count``, ``founded_year``, ``students_count``, ``instructors_count``, ``phone``, ``email``, ``status``.

        Example:
        | ${result}= | Generate Martial Arts Dojo |
        """
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            raise ValueError(f"Unsupported discipline '{discipline}'")
        city = city or random.choice(self.CITIES)
        area = round(random.uniform(120, 900), 1)
        return {
            "dojo_id": f"dojo_{secrets.token_hex(4)}",
            "dojo_code": f"DJ-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{city} {random.choice(['Warrior', 'Dragon', 'Tiger', 'Falcon', 'Samurai', 'Champions', 'Noura', 'Desert'])} {discipline} Academy",
            "discipline": discipline,
            "head_instructor": self._person(),
            "head_instructor_rank": f"{random.choice(self.BELTS.get(discipline, ['Black']))} Belt {random.randint(1, 5)} Dan",
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, Building {random.randint(1000, 9999)}",
            "area_sqm": area,
            "mat_area_sqm": round(area * random.uniform(0.5, 0.85), 1),
            "capacity": int(area / random.uniform(2.5, 5.0)),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, False]),
            "lockers": random.choice([True, False]),
            "parking_spaces": random.randint(5, 80),
            "equipment": random.sample(["Heavy bags", "Mats", "Punching mitts", "Pads", "Rings", "Weights", "Training dummies", "Sparring gear", "First aid kit"], k=random.randint(3, 6)),
            "affiliations": random.sample(["Saudi Martial Arts Federation", "World Karate Federation", "IBJJF", "WAKO", "Local League", "International Association"], k=random.randint(1, 3)),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(2, 5)),
            "monthly_fee_from": round(random.uniform(150, 500), 2),
            "currency": "SAR",
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "founded_year": random.randint(2005, 2024),
            "students_count": random.randint(10, 600),
            "instructors_count": random.randint(1, 12),
            "phone": f"+9661{random.randint(10000000, 99999999)}",
            "email": f"dojo_{secrets.token_hex(3)}@example.sa",
            "status": status or random.choice(["active", "active", "active", "expanding", "temporary_closed", "inactive"]),
        }

    @keyword("Generate Martial Arts Instructor")
    def generate_instructor(self, name=None, discipline=None, dan_rank=None, experience_years=None, status=None):
        """Generates an instructor profile with rank, certifications, specialties and rates.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``dan_rank`` (default ``None``): Optional dan rank value; the default or a generated value is used when omitted.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``employee_number``, ``name``, ``discipline``, ``rank``, ``dan_rank``, ``rank_display``, ``experience_years``, ``teaching_years``, ``specialties``, ``certifications``, ``city``, ``phone``, ``email``, ``rating``, ``students_count``, ``hourly_rate``, ``private_lesson_rate``, ``currency``, ``availability``, ``competition_background``, ``languages``, ``status``.

        Example:
        | ${result}= | Generate Martial Arts Instructor |
        """
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = random.choice(self.DISCIPLINES)
        belts = self.BELTS.get(discipline, ["Black"])
        top_rank = belts[-1]
        dan = int(dan_rank) if dan_rank is not None else random.randint(1, 6)
        years = int(experience_years) if experience_years is not None else random.randint(2, 35)
        name = name or self._person()
        return {
            "instructor_id": f"ins_{secrets.token_hex(4)}",
            "employee_number": f"INSTR-{random.randint(1000, 9999)}",
            "name": name,
            "discipline": discipline,
            "rank": top_rank,
            "dan_rank": dan,
            "rank_display": f"{top_rank} Belt {dan} Dan",
            "experience_years": years,
            "teaching_years": max(0, years - random.randint(0, 5)),
            "specialties": random.sample([d for d in self.DISCIPLINES if d != discipline], k=min(len([d for d in self.DISCIPLINES if d != discipline]), random.randint(0, 2))) + [random.choice(["Kids Coaching", "Competition Prep", "Self-Defense", "Conditioning", "Kata", "Sparring", "Grappling"])],
            "certifications": random.sample(["First Aid", "CPR", "Coaching License", "Referee Certification", "Strength & Conditioning", "Safeguarding Children", "National Team Coach"], k=random.randint(2, 5)),
            "city": random.choice(self.CITIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"coach_{secrets.token_hex(3)}@example.sa",
            "rating": round(random.uniform(3.8, 5.0), 1),
            "students_count": random.randint(0, 150),
            "hourly_rate": round(random.uniform(120, 800), 2),
            "private_lesson_rate": round(random.uniform(200, 1200), 2),
            "currency": "SAR",
            "availability": random.choice(["available", "available", "busy", "on_leave", "competition_travel"]),
            "competition_background": random.choice(["National Champion", "Regional Medalist", "Professional", "Amateur", "Recreational"]),
            "languages": random.sample(["Arabic", "English", "French", "Portuguese", "Japanese"], k=random.randint(1, 3)),
            "status": status or random.choice(["active", "active", "active", "part_time", "inactive"]),
        }

    @keyword("Generate Martial Arts Student")
    def generate_student(self, name=None, discipline=None, age=None, belt=None, status=None):
        """Generates a student profile with discipline, rank, stripes, guardian and medical info.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``age`` (default ``None``): Optional age in years.
        - ``belt`` (default ``None``): Optional belt value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``membership_number``, ``name``, ``age``, ``age_group``, ``gender``, ``discipline``, ``belt_rank``, ``stripes``, ``dan_rank``, ``belt_index``, ``next_belt``, ``join_date``, ``months_training``, ``classes_per_week``, ``attendance_percent``, ``guardian_name``, ``guardian_phone``, ``phone``, ``email``, ``emergency_contact``, ``medical_notes``, ``injury_history``, ``competition_interest``, ``goal``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Martial Arts Student |
        """
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = random.choice(self.DISCIPLINES)
        belts = self.BELTS.get(discipline, ["White", "Black"])
        belt = belt or random.choice(belts[:-1] if len(belts) > 1 else belts)
        if belt not in belts:
            belt = belts[0]
        age = int(age) if age is not None else random.choice([5, 7, 9, 11, 13, 15, 18, 22, 28, 35, 45, 55])
        name = name or self._person()
        joined = date.today() - timedelta(days=random.randint(10, 1500))
        belt_index = belts.index(belt)
        return {
            "student_id": f"std_{secrets.token_hex(4)}",
            "membership_number": f"MA-{random.randint(100000, 999999)}",
            "name": name,
            "age": age,
            "age_group": "Kid" if age < 13 else ("Teen" if age < 18 else "Adult"),
            "gender": random.choice(["male", "female"]),
            "discipline": discipline,
            "belt_rank": belt,
            "stripes": random.randint(0, 4) if belt != belts[-1] else 0,
            "dan_rank": random.randint(1, 3) if belt == belts[-1] else None,
            "belt_index": belt_index,
            "next_belt": belts[belt_index + 1] if belt_index + 1 < len(belts) else None,
            "join_date": joined.isoformat(),
            "months_training": round((date.today() - joined).days / 30.0, 1),
            "classes_per_week": random.choice([1, 2, 2, 3, 3, 4, 5]),
            "attendance_percent": round(random.uniform(55, 100), 1),
            "guardian_name": self._person() if age < 18 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 18 else None,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"student_{secrets.token_hex(3)}@example.sa",
            "emergency_contact": f"{self._person()} - +9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "medical_notes": random.choice(["None", "None", "Asthma - inhaler available", "Previous knee injury", "Allergic to ibuprofen", "Wears glasses", "No sparring"]),
            "injury_history": random.sample(["None", "None", "Sprained ankle 2024", "Broken toe 2023", "Back strain"], k=1),
            "competition_interest": random.choice([True, False]),
            "goal": random.choice(["Belt promotion", "Fitness", "Self-defense", "Competition", "Confidence", "Discipline", "Weight loss"]),
            "status": status or random.choice(self.STUDENT_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=(date.today() - joined).days)),
        }

    @keyword("Generate Belt Promotion")
    def generate_belt_promotion(self, student=None, discipline=None, new_belt=None, examiner_name=None, status=None):
        """Generates a belt promotion exam with from/to rank, score, examiner and certificate.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``new_belt`` (default ``None``): Optional new belt value; the default or a generated value is used when omitted.
        - ``examiner_name`` (default ``None``): Optional examiner name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``promotion_id``, ``certificate_number``, ``student_id``, ``student_name``, ``age``, ``discipline``, ``from_belt``, ``to_belt``, ``stripes_awarded``, ``exam_date``, ``examiner_name``, ``examiner_rank``, ``exam_type``, ``categories``, ``overall_score``, ``passed``, ``fees``, ``currency``, ``certificate_issued``, ``belt_issued``, ``next_test_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Belt Promotion |
        """
        student = student or self.generate_student(discipline=discipline)
        discipline = discipline or student.get("discipline", random.choice(self.DISCIPLINES))
        belts = self.BELTS.get(discipline, ["White", "Black"])
        current = student.get("belt_rank", belts[0])
        if current not in belts:
            current = belts[0]
        current_index = belts.index(current)
        if new_belt is None:
            new_belt = belts[current_index + 1] if current_index + 1 < len(belts) else current
        if new_belt not in belts:
            new_belt = belts[min(current_index + 1, len(belts) - 1)]
        test_day = date.today() + timedelta(days=random.choice([-30, 0, 7, 14, 30]))
        passed = random.choice([True, True, True, False]) if new_belt != current else True
        categories = {
            "technique": random.randint(60, 100) if passed else random.randint(35, 70),
            "kata_forms": random.randint(60, 100) if passed else random.randint(35, 70),
            "sparring": random.randint(60, 100) if passed else random.randint(35, 70),
            "discipline": random.randint(70, 100),
            "fitness": random.randint(55, 100),
        }
        return {
            "promotion_id": f"prom_{secrets.token_hex(4)}",
            "certificate_number": f"BELT-{random.randint(100000, 999999)}",
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "age": student.get("age"),
            "discipline": discipline,
            "from_belt": current,
            "to_belt": new_belt,
            "stripes_awarded": random.randint(0, 4) if new_belt == current else 0,
            "exam_date": test_day.isoformat(),
            "examiner_name": examiner_name or self._person(),
            "examiner_rank": random.choice(["Black Belt 4 Dan", "Black Belt 5 Dan", "Master", "Head Instructor", "Technical Director"]),
            "exam_type": random.choice(["Regular Testing", "Special Promotion", "Competition Promotion", "Kids Testing", "Dan Examination"]),
            "categories": categories,
            "overall_score": round(sum(categories.values()) / len(categories), 1),
            "passed": passed,
            "fees": round(random.uniform(50, 350), 2),
            "currency": "SAR",
            "certificate_issued": passed,
            "belt_issued": passed,
            "next_test_date": (test_day + timedelta(days=random.choice([90, 120, 180]))).isoformat(),
            "status": status or ("certified" if passed else random.choice(["failed", "retest_required", "scheduled", "cancelled"])),
            "notes": random.choice(["", "Strong improvement", "Needs more sparring practice", "Excellent attitude", "Parents attended"]),
        }

    @keyword("Generate Martial Arts Class")
    def generate_martial_arts_class(self, name=None, discipline=None, level=None, instructor=None, days=None):
        """Generates a class schedule with discipline, level, instructor, capacity and fee.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``name``, ``discipline``, ``class_type``, ``level``, ``instructor_id``, ``instructor_name``, ``days``, ``day_of_week``, ``start_time``, ``duration_minutes``, ``end_time``, ``age_group``, ``capacity``, ``enrolled``, ``waitlist``, ``spots_available``, ``studio``, ``price_monthly``, ``drop_in_fee``, ``currency``, ``equipment_required``, ``level_progression``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martial Arts Class |
        """
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = random.choice(self.DISCIPLINES)
        level = level or random.choice(["Beginner", "Beginner", "Intermediate", "Advanced", "All Levels", "Kids", "Competition"])
        instructor = instructor or self.generate_instructor(discipline=discipline)
        cap = random.choice([8, 10, 12, 15, 20, 25, 30])
        enrolled = random.randint(0, cap)
        days_list = days or random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Saturday"], k=random.randint(1, 3))
        start_hour = random.choice([16, 17, 18, 19, 20])
        duration = random.choice([45, 60, 75, 90])
        return {
            "class_id": f"cls_{secrets.token_hex(4)}",
            "class_code": f"MCL-{random.randint(1000, 9999)}",
            "name": name or f"{level} {discipline}",
            "discipline": discipline,
            "class_type": random.choice(self.CLASS_TYPES),
            "level": level,
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "days": days_list,
            "day_of_week": days_list[0] if len(days_list) == 1 else ", ".join(days_list),
            "start_time": f"{start_hour:02d}:{random.choice(['00', '30'])}",
            "duration_minutes": duration,
            "end_time": f"{(start_hour + duration // 60) % 24:02d}:{(duration % 60):02d}",
            "age_group": random.choice(["4-6", "7-12", "13-17", "Adults", "All Ages", "Women"]),
            "capacity": cap,
            "enrolled": enrolled,
            "waitlist": random.randint(0, 5),
            "spots_available": cap - enrolled,
            "studio": random.choice(["Main Mat", "Studio 1", "Studio 2", "Ring Area", "Outdoor Area"]),
            "price_monthly": round(random.uniform(180, 650), 2),
            "drop_in_fee": round(random.uniform(35, 120), 2),
            "currency": "SAR",
            "equipment_required": random.sample(["Gi", "Gloves", "Shin guards", "Mouthguard", "Rash guard", "Headgear", "Water bottle", "None"], k=random.randint(1, 3)),
            "level_progression": random.choice([True, True, False]),
            "status": random.choice(["active", "active", "active", "full", "pending", "cancelled", "completed"]),
            "notes": random.choice(["", "Bring water", "Barefoot on mats", "Sparring gear required", "Kids must arrive 10 min early"]),
        }

    @keyword("Generate Martial Arts Membership")
    def generate_martial_arts_membership(self, student=None, plan=None, start_days_ago=None, status=None):
        """Generates a membership with plan, dates, price, classes included and payment.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``student_id``, ``student_name``, ``discipline``, ``plan``, ``price``, ``billing_period``, ``classes_included``, ``contract_months``, ``start_date``, ``end_date``, ``days_until_expiry``, ``auto_renew``, ``discount_percent``, ``family_members``, ``payment_method``, ``payment_status``, ``freeze_allowed``, ``cancel_fee``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martial Arts Membership |
        """
        student = student or self.generate_student()
        plan = plan or random.choice(list(self.MEMBERSHIP_PLANS.keys()))
        if plan not in self.MEMBERSHIP_PLANS:
            plan = "Monthly Unlimited"
        price, months, days = self.MEMBERSHIP_PLANS[plan]
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 200))
        end = start + timedelta(days=days if days > 0 else 30)
        days_left = (end - date.today()).days
        return {
            "membership_id": f"mam_{secrets.token_hex(4)}",
            "membership_number": f"MM-{random.randint(100000, 999999)}",
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "discipline": student.get("discipline"),
            "plan": plan,
            "price": float(price),
            "billing_period": "Monthly" if months <= 1 else ("Quarterly" if months <= 3 else "Annual"),
            "classes_included": "Unlimited" if "Unlimited" in plan or plan in ("Quarterly", "Annual", "Family", "Competition Team") else 8,
            "contract_months": max(1, months),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": days_left,
            "auto_renew": random.choice([True, True, False]),
            "discount_percent": random.choice([0, 0, 5, 10, 15]),
            "family_members": random.randint(2, 5) if plan == "Family" else 1,
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending", "overdue"]),
            "freeze_allowed": True,
            "cancel_fee": round(float(price) * 0.25, 2),
            "currency": "SAR",
            "status": status or ("active" if days_left >= 0 else random.choice(["expired", "cancelled", "frozen"])),
            "notes": random.choice(["", "Student discount applied", "Sibling discount", "Auto-renew disabled by request", "Paused for travel"]),
        }

    @keyword("Generate Martial Arts Tournament")
    def generate_martial_arts_tournament(self, name=None, discipline=None, days_ahead=None, city=None, status=None):
        """Generates a martial arts tournament with categories, participants, fees and schedule.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``discipline``, ``venue``, ``city``, ``date_start``, ``date_end``, ``registration_deadline``, ``categories``, ``age_groups``, ``weight_classes``, ``participants_registered``, ``participants_capacity``, ``clubs_represented``, ``entry_fee``, ``spectator_fee``, ``prize_pool``, ``currency``, ``referees_count``, ``volunteers_count``, ``mat_count``, ``livestream``, ``organizer``, ``sanctioned``, ``status``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Martial Arts Tournament |
        """
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = random.choice(self.DISCIPLINES)
        city = city or random.choice(self.CITIES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([-14, 7, 14, 30, 60, 90]))
        participants = random.randint(20, 600)
        fee = round(random.uniform(50, 250), 2)
        return {
            "tournament_id": f"mtrn_{secrets.token_hex(4)}",
            "tournament_code": f"MT-{day.year}-{random.randint(100, 999)}",
            "name": name or f"{city} {random.choice(['Open', 'Championship', 'Cup', 'League', 'National'])} {discipline} {day.year}",
            "discipline": discipline,
            "venue": random.choice(["Riyadh Sports Hall", "King Fahd Stadium Hall", "Jeddah Sports Center", "Dammam Arena", "University Gymnasium"]),
            "city": city,
            "date_start": day.isoformat(),
            "date_end": (day + timedelta(days=random.choice([0, 1, 2]))).isoformat(),
            "registration_deadline": (day - timedelta(days=random.choice([3, 7, 14, 21]))).isoformat(),
            "categories": random.sample(["Kids Kata", "Adult Kata", "Youth Sparring", "Adult Sparring", "Team Kata", "Grappling", "Light Contact", "Full Contact", "Forms", "Weapons", "Board Breaking"], k=random.randint(3, 6)),
            "age_groups": random.sample(["U10", "U14", "U18", "Senior", "Masters", "Open"], k=random.randint(2, 5)),
            "weight_classes": random.sample(["-55kg", "-60kg", "-66kg", "-73kg", "-81kg", "-90kg", "+90kg"], k=random.randint(2, 5)),
            "participants_registered": participants,
            "participants_capacity": int(participants * random.uniform(1.05, 1.5)),
            "clubs_represented": random.randint(2, 30),
            "entry_fee": fee,
            "spectator_fee": round(random.uniform(0, 60), 2),
            "prize_pool": round(random.uniform(5000, 150000), 2),
            "currency": "SAR",
            "referees_count": random.randint(4, 30),
            "volunteers_count": random.randint(5, 60),
            "mat_count": random.randint(2, 12),
            "livestream": random.choice([True, False]),
            "organizer": random.choice(["Saudi Martial Arts Federation", "Regional Sports Authority", "Local Dojo", "International Federation", "Sports Club"]),
            "sanctioned": random.choice([True, True, False]),
            "status": status or random.choice(["announced", "registration_open", "registration_open", "closed", "in_progress", "completed", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
            "notes": random.choice(["", "Weigh-in one day before", "Bring official ID", "Team entries require coach", "Awards ceremony after finals"]),
        }

    @keyword("Generate Training Injury Report")
    def generate_training_injury_report(self, student=None, instructor=None, injury_type=None, severity=None, status=None):
        """Generates a training injury report with body part, treatment, return date and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``injury_type`` (default ``None``): Optional injury type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``injury_id``, ``report_number``, ``student_id``, ``student_name``, ``age``, ``discipline``, ``belt_rank``, ``instructor_name``, ``class_type``, ``injury_type``, ``body_part``, ``severity``, ``occurred_at``, ``location``, ``activity``, ``description``, ``first_aid_given``, ``first_aid_details``, ``physician_consulted``, ``hospital_visit``, ``guardian_notified``, ``insurance_claim``, ``activity_restricted_days``, ``expected_return_date``, ``return_to_training_approved``, ``prevention_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Training Injury Report |
        """
        student = student or self.generate_student()
        injury_type = injury_type or random.choice(self.INJURIES)
        if injury_type not in self.INJURIES:
            injury_type = random.choice(self.INJURIES)
        severity = severity or random.choice(["minor", "minor", "minor", "moderate", "major"])
        occurred = self._now() - timedelta(days=random.randint(0, 30), hours=random.randint(1, 6))
        return_date = occurred.date() + timedelta(days=random.choice([0, 3, 7, 14, 30, 60]))
        return {
            "injury_id": f"inj_{secrets.token_hex(4)}",
            "report_number": f"INJ-{occurred.year}-{random.randint(10000, 99999)}",
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "age": student.get("age"),
            "discipline": student.get("discipline"),
            "belt_rank": student.get("belt_rank"),
            "instructor_name": (instructor or {}).get("name") if isinstance(instructor, dict) else (instructor or self._person()),
            "class_type": random.choice(self.CLASS_TYPES),
            "injury_type": injury_type,
            "body_part": random.choice(self.BODY_PARTS),
            "severity": severity,
            "occurred_at": self._iso(occurred),
            "location": random.choice(["Main Mat", "Ring", "Studio 1", "Outdoor Area", "Sparring Area"]),
            "activity": random.choice(["Sparring", "Kata practice", "Drills", "Conditioning", "Grappling", "Weapons training", "Warm-up"]),
            "description": f"Student experienced {injury_type.lower()} during {random.choice(['sparring', 'drills', 'conditioning'])}.",
            "first_aid_given": random.choice([True, True, False]),
            "first_aid_details": random.choice(["Ice applied", "RICE protocol", "Bandaged", "Cleaned and dressed", "Rest and elevation", "None"]),
            "physician_consulted": severity in ("moderate", "major") and random.choice([True, False]) or random.choice([False, False]),
            "hospital_visit": severity == "major" and random.choice([True, False]),
            "guardian_notified": student.get("age", 20) < 18 and random.choice([True, True, False]) or random.choice([False, False]),
            "insurance_claim": severity in ("moderate", "major") and random.choice([True, False]),
            "activity_restricted_days": random.randint(0, 30),
            "expected_return_date": return_date.isoformat(),
            "return_to_training_approved": severity == "minor" or random.choice([True, False]),
            "prevention_notes": random.choice(["", "Review falling technique", "Use protective gear", "Reduce sparring intensity", "Warm up longer", "Strengthen ankle"]),
            "status": status or random.choice(["open", "under_treatment", "monitoring", "returned_to_training", "closed"]),
            "notes": random.choice(["", "Parents informed", "Safety mats inspected", "Incident reviewed in team meeting"]),
        }
