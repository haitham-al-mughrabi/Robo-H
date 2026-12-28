import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SwimSchoolDataGenerator:
    """
    Robot Framework library for swim-school test data: schools, instructors,
    students, swim classes, lesson bookings, assessments, progress reports and
    certificates.

    Examples:
    | ${school}= | Generate Swim School | city=Riyadh |
    | ${student}= | Generate Swim Student | age=8 | level=Beginner |
    | ${booking}= | Generate Swim Lesson Booking | student=${student} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SWIM_LEVELS = ["Parent & Baby", "Level 1 - Water Confidence", "Level 2 - Floats", "Level 3 - Kick & Glide", "Level 3 - Kick & Glide", "Level 4 - Freestyle Basics", "Level 5 - Backstroke", "Level 6 - Breaststroke", "Level 7 - Butterfly", "Level 8 - Turning & Diving", "Stroke Development", "Competitive Squad", "Adult Beginner", "Adult Intermediate", "Adult Advanced"]
    LEVEL_CODES = ["L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8", "ADULT-BEG", "ADULT-INT", "SQUAD"]
    LESSON_TYPES = ["Group Lesson", "Semi-Private Lesson", "Private Lesson", "Parent & Child", "Kids Group", "Adult Group", "Adult Private", "Squad Training", "Crash Course", "Holiday Intensive"]
    CLASS_STATUSES = ["scheduled", "scheduled", "confirmed", "full", "in_progress", "completed", "completed", "cancelled"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "attended", "attended", "completed", "cancelled", "no_show", "rescheduled"]
    GENDERS = ["Male", "Female"]
    STROKES = ["Freestyle", "Backstroke", "Breaststroke", "Butterfly", "Floating", "Kicking", "Diving", "Treading Water", "Turns"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SCHOOL_NAMES = ["Al Noor Swim School", "Blue Wave Academy", "Riyadh Swim Club", "Aqua Stars", "Safe Swim Center", "Dolphin Academy", "Splash Zone", "Gulf Swimming School"]
    FACILITIES = ["Indoor Heated Pool", "Outdoor Pool", "Kids Pool", "25m Pool", "50m Pool", "Warm Teaching Pool", "Diving Pool", "Changing Rooms", "Shower Rooms", "Spectator Area", "Cafe", "Parking"]
    CERTIFYING_BODIES = ["National Swimming Federation", "Saudi Swimming Federation", "Lifesaving Association", "School Aquatics Program", "International Swim School Standard"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SwimSchoolDataGenerator.FIRST_NAMES)} {random.choice(SwimSchoolDataGenerator.LAST_NAMES)}"

    @keyword("Get Swim Lesson Levels")
    def get_swim_lesson_levels(self):
        """Returns supported swim lesson levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Swim Lesson Levels |
        """
        return list(self.SWIM_LEVELS)

    @keyword("Get Swim Lesson Types")
    def get_swim_lesson_types(self):
        """Returns supported swim lesson types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Swim Lesson Types |
        """
        return list(self.LESSON_TYPES)

    @keyword("Generate Swim School")
    def generate_swim_school(self, name=None, city=None, pools_count=None, status=None):
        """Generates a swim school with pools, programs, levels, instructors, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``pools_count`` (default ``None``): Optional number of pools items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``school_id``, ``school_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``pools_count``, ``pool_length_m``, ``pool_lanes``, ``heated``, ``water_temperature_c``, ``indoor``, ``kids_pool``, ``changing_rooms``, ``showers``, ``lockers``, ``spectator_area``, ``lifeguards_on_duty``, ``first_aid_room``, ``levels_offered``, ``lesson_types``, ``instructors_count``, ``lifeguards_count``, ``max_students_group``, ``lesson_duration_minutes``, ``group_lesson_price``, ``private_lesson_price``, ``semi_private_price``, ``registration_fee``, ``currency``, ``opening_hours``, ``gender_schedule``, ``adult_programs``, ``kids_programs``, ``parent_baby``, ``competitive_squad``, ``holiday_camps``, ``facilities``, ``certified_instructors``, ``insurance_valid``, ``license_number``, ``active_students``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swim School |
        """
        city = city or random.choice(self.CITIES)
        pools_count = int(pools_count) if pools_count is not None else random.randint(1, 5)
        name = name or f"{random.choice(self.SCHOOL_NAMES)} {city}"
        return {
            "school_id": f"sws_{secrets.token_hex(4)}",
            "school_code": f"SW-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@swimschool.example.sa",
            "opened_year": random.randint(2008, 2024),
            "pools_count": pools_count,
            "pool_length_m": random.choice([10, 15, 20, 25, 50]),
            "pool_lanes": random.randint(2, 10),
            "heated": random.choice([True, True, False]),
            "water_temperature_c": round(random.uniform(26, 32), 1),
            "indoor": random.choice([True, True, False]),
            "kids_pool": random.choice([True, True, False]),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "lockers": random.choice([True, True, False]),
            "spectator_area": random.choice([True, False]),
            "lifeguards_on_duty": True,
            "first_aid_room": random.choice([True, True, False]),
            "levels_offered": random.sample(self.SWIM_LEVELS, k=random.randint(5, 10)),
            "lesson_types": random.sample(self.LESSON_TYPES, k=random.randint(3, 7)),
            "instructors_count": random.randint(2, 25),
            "lifeguards_count": random.randint(2, 15),
            "max_students_group": random.randint(4, 10),
            "lesson_duration_minutes": random.choice([30, 40, 45, 60]),
            "group_lesson_price": round(random.uniform(80, 220), 2),
            "private_lesson_price": round(random.uniform(150, 450), 2),
            "semi_private_price": round(random.uniform(110, 300), 2),
            "registration_fee": round(random.uniform(0, 250), 2),
            "currency": "SAR",
            "opening_hours": random.choice(["06:00-22:00", "08:00-21:00", "07:00-23:00", "09:00-20:00"]),
            "gender_schedule": random.choice(["Mixed", "Separate Men/Women", "Women & Kids Morning", "Family Hours"]),
            "adult_programs": random.choice([True, True, False]),
            "kids_programs": True,
            "parent_baby": random.choice([True, False]),
            "competitive_squad": random.choice([True, False]),
            "holiday_camps": random.choice([True, False]),
            "facilities": random.sample(self.FACILITIES, k=random.randint(4, 9)),
            "certified_instructors": random.choice([True, True, False]),
            "insurance_valid": random.choice([True, True, False]),
            "license_number": f"SWL-{random.randint(10000, 99999)}",
            "active_students": random.randint(50, 2000),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 2000),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "new_term", "renovation", "closed"]),
            "notes": random.choice(["", "Heated pool", "New term registration open", "Competitive squad growing", "Women-only mornings", "Kids holiday camps"]),
        }

    @keyword("Generate Swim Instructor")
    def generate_swim_instructor(self, school=None, name=None, primary_level=None, status=None):
        """Generates a swim instructor with certifications, specialties, availability, rates and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``primary_level`` (default ``None``): Optional primary level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``name``, ``gender``, ``school_id``, ``school_name``, ``city``, ``phone``, ``email``, ``primary_level``, ``levels_taught``, ``lesson_types``, ``certifications``, ``certification_expiry``, ``experience_years``, ``languages``, ``teaches_children``, ``teaches_adults``, ``teaches_special_needs``, ``max_students_group``, ``session_rate``, ``private_rate``, ``commission_percent``, ``work_days``, ``shifts``, ``students_active``, ``lessons_taught``, ``pass_rate_percent``, ``student_rating``, ``reviews_count``, ``lifeguard_qualified``, ``first_aid_current``, ``medical_clearance``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swim Instructor |
        """
        school = school or self.generate_swim_school()
        name = name or self._person()
        primary_level = primary_level or random.choice(self.SWIM_LEVELS)
        if primary_level not in self.SWIM_LEVELS:
            primary_level = "Level 4 - Freestyle Basics"
        return {
            "instructor_id": f"swi_{secrets.token_hex(4)}",
            "instructor_code": f"SI-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(self.GENDERS),
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"instructor_{secrets.token_hex(3)}@swimschool.example.sa",
            "primary_level": primary_level,
            "levels_taught": list(dict.fromkeys([primary_level] + random.sample(self.SWIM_LEVELS, k=random.randint(2, 6)))),
            "lesson_types": random.sample(self.LESSON_TYPES, k=random.randint(2, 5)),
            "certifications": random.sample(["Lifeguard Certification", "Swim Instructor Level 1", "Swim Instructor Level 2", "Swim Instructor Level 3", "First Aid & CPR", "Water Safety Instructor", "Coaching Level 1", "Baby Swim Specialist", "Adult Swim Specialist"], k=random.randint(2, 5)),
            "certification_expiry": (date.today() + timedelta(days=random.randint(-10, 900))).isoformat(),
            "experience_years": random.randint(1, 22),
            "languages": random.sample(["Arabic", "English", "French", "Filipino"], k=random.randint(1, 2)),
            "teaches_children": primary_level not in ("Adult Beginner", "Adult Intermediate", "Adult Advanced") or random.choice([True, True, False]),
            "teaches_adults": primary_level in ("Adult Beginner", "Adult Intermediate", "Adult Advanced") or random.choice([True, True, False]),
            "teaches_special_needs": random.choice([False, False, True]),
            "max_students_group": random.randint(4, 10),
            "session_rate": round(random.uniform(70, 260), 2),
            "private_rate": round(random.uniform(150, 420), 2),
            "commission_percent": random.choice([35, 40, 45, 50]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(3, 6)),
            "shifts": random.sample(["Morning", "Afternoon", "Evening", "Weekend"], k=random.randint(1, 3)),
            "students_active": random.randint(0, 70),
            "lessons_taught": random.randint(20, 6000),
            "pass_rate_percent": round(random.uniform(70, 98), 1),
            "student_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "lifeguard_qualified": random.choice([True, True, True, False]),
            "first_aid_current": random.choice([True, True, False]),
            "medical_clearance": random.choice([True, True, False]),
            "availability": random.choice(["available", "available", "busy", "on_leave", "training", "inactive"]),
            "status": status or random.choice(["active", "active", "active", "substitute", "on_leave", "inactive"]),
            "notes": random.choice(["", "Great with nervous beginners", "Certified baby swim instructor", "Experienced squad coach", "Available weekends", "Female instructor preferred requests"]),
        }

    @keyword("Generate Swim Student")
    def generate_swim_student(self, name=None, age=None, level=None, school=None, status=None):
        """Generates a swim student with age, level, skills, medical notes, guardian and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``student_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``nationality``, ``school_id``, ``school_name``, ``city``, ``guardian_name``, ``guardian_phone``, ``phone``, ``email``, ``current_level``, ``next_level``, ``enrollment_date``, ``lessons_completed``, ``package_type``, ``sessions_remaining``, ``preferred_lesson_type``, ``preferred_days``, ``preferred_time``, ``gender_preference``, ``water_confidence``, ``swim_ability``, ``skills``, ``medical_conditions``, ``allergies``, ``swimwear_goggles_owned``, ``waiver_signed``, ``medical_form_signed``, ``photo_consent``, ``status``, ``notes``, ``created_at``, ``floating``, ``kicking``, ``freestyle``, ``backstroke``, ``breaststroke``, ``breathing``.

        Example:
        | ${result}= | Generate Swim Student |
        """
        school = school or self.generate_swim_school()
        name = name or self._person()
        age = int(age) if age is not None else random.randint(4, 65)
        if level is None:
            if age < 6:
                level = random.choice(["Parent & Baby", "Level 1 - Water Confidence", "Level 2 - Floats"])
            elif age < 18:
                level = random.choice(self.SWIM_LEVELS[:10])
            else:
                level = random.choice(["Adult Beginner", "Adult Intermediate", "Adult Advanced"])
        if level not in self.SWIM_LEVELS:
            level = "Level 1 - Water Confidence"
        level_index = self.SWIM_LEVELS.index(level)
        next_level = self.SWIM_LEVELS[min(level_index + 1, len(self.SWIM_LEVELS) - 1)]
        return {
            "student_id": f"swst_{secrets.token_hex(4)}",
            "student_number": f"SS-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(self.GENDERS),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "nationality": random.choice(["Saudi", "Saudi", "Egyptian", "Sudanese", "Jordanian", "Pakistani", "Indian"]),
            "school_id": school.get("school_id") if isinstance(school, dict) else None,
            "school_name": school.get("name") if isinstance(school, dict) else random.choice(self.SCHOOL_NAMES),
            "city": school.get("city") if isinstance(school, dict) else random.choice(self.CITIES),
            "guardian_name": self._person() if age < 18 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 18 else None,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"student_{secrets.token_hex(3)}@example.sa",
            "current_level": level,
            "next_level": next_level,
            "enrollment_date": (date.today() - timedelta(days=random.randint(5, 600))).isoformat(),
            "lessons_completed": random.randint(0, 80),
            "package_type": random.choice(["Monthly 8 Lessons", "Monthly 4 Lessons", "Term Package 12", "Private 5", "Crash Course 5 Days", "Single Lesson", "Squad Monthly"]),
            "sessions_remaining": random.randint(0, 12),
            "preferred_lesson_type": random.choice(self.LESSON_TYPES),
            "preferred_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(1, 3)),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend"]),
            "gender_preference": random.choice(["No preference", "Male instructor", "Female instructor"]),
            "water_confidence": random.choice(["afraid", "nervous", "comfortable", "confident", "very confident"]),
            "swim_ability": random.choice(["non-swimmer", "beginner", "can float", "can swim 5m", "can swim 25m", "intermediate", "advanced"]),
            "skills": {"floating": random.choice(["not started", "developing", "achieved"]), "kicking": random.choice(["not started", "developing", "achieved"]), "freestyle": random.choice(["not started", "developing", "achieved"]), "backstroke": random.choice(["not started", "developing", "achieved"]), "breaststroke": random.choice(["not started", "developing", "achieved"]), "breathing": random.choice(["not started", "developing", "achieved"])},
            "medical_conditions": random.sample(["None", "None", "None", "Asthma", "Eczema", "Ear tubes", "Epilepsy", "Allergy to chlorine"], k=1),
            "allergies": random.choice(["None", "None", "Chlorine sensitivity", "Latex", "Food"]),
            "swimwear_goggles_owned": random.choice([True, True, False]),
            "waiver_signed": random.choice([True, True, True, False]),
            "medical_form_signed": random.choice([True, True, False]),
            "photo_consent": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "trial", "on_hold", "completed_level", "graduated", "inactive"]),
            "notes": random.choice(["", "Very nervous at first", "Fast learner", "Needs goggles reminder", "Prefers small group", "Parent wants progress updates"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 300))),
        }

    @keyword("Generate Swim Class")
    def generate_swim_class(self, school=None, instructor=None, level=None, days_from_now=None, status=None):
        """Generates a swim class with schedule, instructor, level, capacity, enrolled students and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``title``, ``school_id``, ``school_name``, ``city``, ``instructor_id``, ``instructor_name``, ``level``, ``lesson_type``, ``class_date``, ``start_time``, ``duration_minutes``, ``pool``, ``lanes``, ``capacity``, ``enrolled_count``, ``available_spots``, ``waitlist_count``, ``age_min``, ``age_max``, ``gender_restriction``, ``minimum_students_to_run``, ``price_per_student``, ``currency``, ``focus_skills``, ``equipment_required``, ``equipment_provided``, ``water_temperature_c``, ``water_depth_m``, ``safety_briefing_included``, ``lifeguard_assigned``, ``parents_observation_allowed``, ``assessment_included``, ``enrolled_students``, ``rating``, ``status``, ``notes``, ``student_name``, ``age``, ``attended``.

        Example:
        | ${result}= | Generate Swim Class |
        """
        school = school or self.generate_swim_school()
        instructor = instructor or self.generate_swim_instructor(school=school)
        level = level or instructor.get("primary_level", random.choice(self.SWIM_LEVELS))
        if level not in self.SWIM_LEVELS:
            level = "Level 4 - Freestyle Basics"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([6, 7, 8, 9, 10, 11, 14, 15, 16, 17, 18, 19, 20, 21])
        capacity = int(instructor.get("max_students_group", random.randint(5, 8)))
        enrolled = random.randint(0, capacity)
        return {
            "class_id": f"swc_{secrets.token_hex(5)}",
            "class_code": f"CLS-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "title": f"{level} - {instructor.get('lesson_types', ['Group Lesson'])[0] if isinstance(instructor.get('lesson_types'), list) else 'Group Lesson'}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "level": level,
            "lesson_type": random.choice(instructor.get("lesson_types", self.LESSON_TYPES)) if isinstance(instructor.get("lesson_types"), list) else random.choice(self.LESSON_TYPES),
            "class_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30', '45'])}",
            "duration_minutes": random.choice([30, 40, 45, 60]),
            "pool": random.choice(["Main Pool", "Teaching Pool", "Kids Pool", "Lane 1-2", "Lane 3-4", "Warm Pool"]),
            "lanes": random.sample(["Lane 1", "Lane 2", "Lane 3", "Lane 4", "Lane 5"], k=random.randint(1, 2)),
            "capacity": capacity,
            "enrolled_count": enrolled,
            "available_spots": capacity - enrolled,
            "waitlist_count": random.randint(0, 5),
            "age_min": random.choice([3, 4, 5, 6, 8, 16]),
            "age_max": random.choice([5, 8, 12, 17, 65, 99]),
            "gender_restriction": random.choice(["Mixed", "Mixed", "Mixed", "Women only", "Men only"]),
            "minimum_students_to_run": random.randint(2, 4),
            "price_per_student": float(instructor.get("session_rate", random.uniform(80, 200))),
            "currency": "SAR",
            "focus_skills": random.sample(self.STROKES, k=random.randint(1, 3)),
            "equipment_required": random.sample(["Swimsuit", "Goggles", "Swim Cap", "Kickboard", "Pull Buoy", "Flippers", "Noodle"], k=random.randint(2, 5)),
            "equipment_provided": random.choice([False, False, True]),
            "water_temperature_c": round(random.uniform(26, 32), 1),
            "water_depth_m": round(random.uniform(0.8, 2.2), 1),
            "safety_briefing_included": True,
            "lifeguard_assigned": random.choice([True, True, True, False]),
            "parents_observation_allowed": random.choice([True, False]),
            "assessment_included": random.choice([False, False, True]),
            "enrolled_students": [{"student_name": self._person(), "age": random.randint(4, 18), "attended": random.choice([True, True, False])} for _ in range(min(3, max(0, enrolled)))],
            "rating": round(random.uniform(4.0, 5.0), 1) if day <= date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "full", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring goggles", "Pool heated", "Parents can watch from gallery", "Assessment at end of class", "Substitute instructor if needed"]),
        }

    @keyword("Generate Swim Lesson Booking")
    def generate_swim_lesson_booking(self, student=None, swim_class=None, days_from_now=None, status=None):
        """Generates a swim lesson booking with student, class, schedule, attendance, fee and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``swim_class`` (default ``None``): Optional swim class value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``student_id``, ``student_number``, ``student_name``, ``student_age``, ``student_level``, ``guardian_name``, ``guardian_phone``, ``school_id``, ``school_name``, ``class_id``, ``class_code``, ``instructor_id``, ``instructor_name``, ``lesson_level``, ``lesson_type``, ``booking_type``, ``lesson_date``, ``start_time``, ``duration_minutes``, ``pool``, ``lane``, ``fee``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``package_used``, ``makeup_lesson``, ``attendance``, ``checked_in_at``, ``cancellation_hours``, ``cancellation_reason``, ``goggles_needed``, ``parent_attending``, ``makeup_credit``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Swim Lesson Booking |
        """
        student = student or self.generate_swim_student()
        swim_class = swim_class or self.generate_swim_class(level=student.get("current_level"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -2, 0, 0, 1, 2, 3, 5, 7]))
        booking_type = random.choice(["Enrolled Student", "Trial Lesson", "Make-up Lesson", "Private Booking", "Holiday Intensive", "Crash Course"])
        fee = float(swim_class.get("price_per_student", 120))
        if "Private" in booking_type:
            fee = round(fee * 1.6, 2)
        vat = round(fee * 0.15, 2)
        paid = round(fee + vat if random.choice([True, True, False]) else 0.0, 2)
        return {
            "booking_id": f"swbk_{secrets.token_hex(5)}",
            "booking_reference": f"SWB-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "student_id": student.get("student_id"),
            "student_number": student.get("student_number"),
            "student_name": student.get("name"),
            "student_age": student.get("age"),
            "student_level": student.get("current_level"),
            "guardian_name": student.get("guardian_name"),
            "guardian_phone": student.get("guardian_phone") or student.get("phone"),
            "school_id": swim_class.get("school_id"),
            "school_name": swim_class.get("school_name"),
            "class_id": swim_class.get("class_id"),
            "class_code": swim_class.get("class_code"),
            "instructor_id": swim_class.get("instructor_id"),
            "instructor_name": swim_class.get("instructor_name"),
            "lesson_level": swim_class.get("level"),
            "lesson_type": swim_class.get("lesson_type"),
            "booking_type": booking_type,
            "lesson_date": swim_class.get("class_date", day.isoformat()),
            "start_time": swim_class.get("start_time", f"{random.choice([8, 9, 10, 16, 17, 18]):02d}:00"),
            "duration_minutes": swim_class.get("duration_minutes", 45),
            "pool": swim_class.get("pool", "Main Pool"),
            "lane": random.choice(["Lane 1", "Lane 2", "Lane 3", "Lane 4", "Unassigned"]),
            "fee": fee,
            "vat": vat,
            "total": round(fee + vat, 2),
            "amount_paid": paid,
            "balance_due": round(max(0.0, fee + vat - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Package Credit"]),
            "payment_status": "paid" if paid >= fee + vat else ("pending" if paid == 0 else "partial"),
            "booking_channel": random.choice(["Reception", "Website", "Mobile App", "Phone", "WhatsApp", "Walk-in"]),
            "package_used": random.choice([False, False, True]),
            "makeup_lesson": booking_type == "Make-up Lesson",
            "attendance": random.choice(["attended", "attended", "attended", "cancelled", "no_show", "upcoming"]),
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 30))) if day <= date.today() and random.choice([True, False]) else None,
            "cancellation_hours": random.choice([2, 4, 12, 24]),
            "cancellation_reason": random.choice([None, None, None, "Illness", "Family travel", "School exam", "Transport"]),
            "goggles_needed": random.choice([True, False]),
            "parent_attending": random.choice([True, True, False]) if int(student.get("age", 20)) < 16 else None,
            "makeup_credit": random.choice([False, False, True]),
            "notes": random.choice(["", "First trial lesson", "Bring towel", "Guardian requested progress note", "Prefers female instructor", "Nervous swimmer - gentle approach"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate Swim Assessment")
    def generate_swim_assessment(self, student=None, instructor=None, status=None):
        """Generates a swim assessment with skill scores, strengths, areas to improve, level recommendation and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_number``, ``student_id``, ``student_number``, ``student_name``, ``student_age``, ``school_name``, ``instructor_id``, ``instructor_name``, ``assessment_date``, ``assessment_type``, ``current_level``, ``skills``, ``skills_assessed``, ``skills_mastered``, ``skills_good``, ``skills_needing_practice``, ``completion_percent``, ``strengths``, ``areas_to_improve``, ``water_confidence_score``, ``coordination_score``, ``endurance_score``, ``overall_score``, ``ready_for_next_level``, ``recommended_level``, ``needs_reinforcement``, ``swim_test_completed``, ``parent_present``, ``photos_count``, ``instructor_notes``, ``parent_feedback``, ``status``.

        Example:
        | ${result}= | Generate Swim Assessment |
        """
        student = student or self.generate_swim_student()
        instructor = instructor or self.generate_swim_instructor()
        level = student.get("current_level", "Level 1 - Water Confidence")
        skills = {}
        for skill in random.sample(["Water entry", "Floating on front", "Floating on back", "Kicking", "Breathing", "Gliding", "Freestyle", "Backstroke", "Breaststroke", "Butterfly", "Diving", "Treading water", "Turning"], k=random.randint(6, 9)):
            skills[skill] = random.choice(["excellent", "good", "improving", "needs_practice", "not_started"])
        level_index = self.SWIM_LEVELS.index(level) if level in self.SWIM_LEVELS else 0
        ready = random.choice([True, True, False])
        recommended = self.SWIM_LEVELS[min(level_index + 1, len(self.SWIM_LEVELS) - 1)] if ready else level
        assessed = date.today() - timedelta(days=random.randint(0, 20))
        return {
            "assessment_id": f"swas_{secrets.token_hex(4)}",
            "assessment_number": f"ASMT-{assessed.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "student_id": student.get("student_id"),
            "student_number": student.get("student_number"),
            "student_name": student.get("name"),
            "student_age": student.get("age"),
            "school_name": student.get("school_name"),
            "instructor_id": instructor.get("instructor_id") if isinstance(instructor, dict) else None,
            "instructor_name": instructor.get("name") if isinstance(instructor, dict) else self._person(),
            "assessment_date": assessed.isoformat(),
            "assessment_type": random.choice(["Level Assessment", "Progress Check", "Skills Test", "Readiness Test", "Trial Assessment", "End of Term"]),
            "current_level": level,
            "skills": skills,
            "skills_assessed": len(skills),
            "skills_mastered": sum(1 for v in skills.values() if v == "excellent"),
            "skills_good": sum(1 for v in skills.values() if v == "good"),
            "skills_needing_practice": sum(1 for v in skills.values() if v in ("needs_practice", "not_started")),
            "completion_percent": random.randint(35, 100),
            "strengths": random.sample(["Confident in water", "Strong flutter kick", "Good breath control", "Comfortable floating", "Good listening", "Nice arm strokes", "Brave jumps"], k=random.randint(1, 3)),
            "areas_to_improve": random.sample(["Side breathing", "Body position", "Kick consistency", "Arm recovery", "Back float confidence", "Depth comfort", "Diving technique"], k=random.randint(1, 3)),
            "water_confidence_score": random.randint(3, 10),
            "coordination_score": random.randint(3, 10),
            "endurance_score": random.randint(3, 10),
            "overall_score": random.randint(45, 100),
            "ready_for_next_level": ready,
            "recommended_level": recommended,
            "needs_reinforcement": not ready,
            "swim_test_completed": random.choice([True, True, False]),
            "parent_present": random.choice([True, True, False]) if int(student.get("age", 20)) < 16 else None,
            "photos_count": random.randint(0, 6),
            "instructor_notes": random.choice(["", "Great progress this term", "Needs more practice on breathing", "Ready to move up", "Very confident in water", "Encourage at home with practice"]),
            "parent_feedback": random.choice([None, None, "Very satisfied", "Requesting more practice", "Child loves lessons", "Will renew package"]),
            "status": status or random.choice(["draft", "completed", "completed", "completed", "reviewed", "shared_with_parent"]),
        }

    @keyword("Generate Swim Progress Report")
    def generate_swim_progress_report(self, student=None, assessment=None, status=None):
        """Generates a swim progress report with achievements, attendance, skills, goals and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``student_id``, ``student_number``, ``student_name``, ``student_age``, ``guardian_name``, ``school_name``, ``instructor_name``, ``assessment_id``, ``period_start``, ``period_end``, ``report_date``, ``level_at_start``, ``level_at_end``, ``level_changed``, ``lessons_scheduled``, ``lessons_attended``, ``attendance_rate_percent``, ``makeup_lessons_used``, ``skills_progress``, ``skills_mastered``, ``overall_score``, ``progress_summary``, ``achievements``, ``challenges``, ``next_term_goals``, ``recommended_lessons_per_week``, ``recommended_next_level``, ``home_practice_tips``, ``instructor_comment``, ``next_assessment_date``, ``parent_signature_required``, ``parent_signed``, ``shared_with_parent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swim Progress Report |
        """
        student = student or self.generate_swim_student()
        assessment = assessment or self.generate_swim_assessment(student=student)
        period_end = date.today()
        period_start = period_end - timedelta(days=random.choice([30, 60, 90]))
        attendance_rate = round(random.uniform(65, 100), 1)
        return {
            "report_id": f"swrp_{secrets.token_hex(5)}",
            "report_number": f"RPT-{period_end.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "student_id": student.get("student_id"),
            "student_number": student.get("student_number"),
            "student_name": student.get("name"),
            "student_age": student.get("age"),
            "guardian_name": student.get("guardian_name"),
            "school_name": student.get("school_name"),
            "instructor_name": assessment.get("instructor_name"),
            "assessment_id": assessment.get("assessment_id"),
            "period_start": period_start.isoformat(),
            "period_end": period_end.isoformat(),
            "report_date": period_end.isoformat(),
            "level_at_start": student.get("current_level"),
            "level_at_end": assessment.get("recommended_level") or student.get("current_level"),
            "level_changed": assessment.get("recommended_level") != student.get("current_level"),
            "lessons_scheduled": random.randint(4, 20),
            "lessons_attended": random.randint(2, 20),
            "attendance_rate_percent": attendance_rate,
            "makeup_lessons_used": random.randint(0, 3),
            "skills_progress": assessment.get("skills", {}),
            "skills_mastered": assessment.get("skills_mastered", 0),
            "overall_score": assessment.get("overall_score", 70),
            "progress_summary": random.choice(["Showing steady progress", "Confidence improved a lot", "Excellent effort this term", "Needs more water time", "Ready for the next level", "Improved breathing and kicking"]),
            "achievements": random.sample(["First unassisted float", "First back float", "Swam 5 meters", "Swam 25 meters", "Confident jump in", "Learned side breathing", "Passed Level 3"], k=random.randint(1, 3)),
            "challenges": random.sample(["Fear of deep water", "Breathing timing", "Kick strength", "Listening during class", "Back float hesitation", "None"], k=random.randint(1, 2)),
            "next_term_goals": random.sample(["Master freestyle arm action", "Swim 10m independently", "Improve backstroke", "Start breaststroke", "Build endurance", "Confident deep-water entry"], k=random.randint(1, 3)),
            "recommended_lessons_per_week": random.choice([1, 2, 2, 3]),
            "recommended_next_level": assessment.get("recommended_level"),
            "home_practice_tips": ["Practice blowing bubbles in the bath", "Practice arm movements with mirror", "Practice back float on bed with support", "Review water safety rules at home"],
            "instructor_comment": random.choice(["", "A joy to teach!", "Keep up the great work.", "Needs consistent attendance.", "Very proud of the progress made."]),
            "next_assessment_date": (period_end + timedelta(days=random.randint(21, 60))).isoformat(),
            "parent_signature_required": random.choice([True, True, False]),
            "parent_signed": random.choice([True, True, False]),
            "shared_with_parent": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "draft", "completed", "sent", "sent", "acknowledged", "archived"]),
            "notes": random.choice(["", "Parent happy with progress", "Will continue next term", "Requested extra private lesson", "Needs more consistent attendance"]),
        }

    @keyword("Generate Swim Certificate")
    def generate_swim_certificate(self, student=None, level=None, status=None):
        """Generates a swim level completion certificate with verification, dates, signatures and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``student_id``, ``student_number``, ``student_name``, ``student_age``, ``guardian_name``, ``school_id``, ``school_name``, ``level``, ``level_code``, ``program``, ``issued_date``, ``issued_by``, ``instructor_name``, ``instructor_signature``, ``director_signature``, ``hours_completed``, ``lessons_completed``, ``attendance_requirement_met``, ``assessment_passed``, ``assessment_score``, ``skills_demonstrated``, ``certifying_body``, ``accreditation_number``, ``certificate_url``, ``qr_code``, ``verification_code``, ``printed``, ``digital_issued``, ``emailed_to_parent``, ``frame_provided``, ``badge_included``, ``expiry_date``, ``replacement_fee``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swim Certificate |
        """
        student = student or self.generate_swim_student()
        level = level or student.get("current_level", "Level 1 - Water Confidence")
        if level not in self.SWIM_LEVELS:
            level = "Level 1 - Water Confidence"
        issued = date.today() - timedelta(days=random.randint(0, 60))
        cert_number = f"CERT-{issued.year}-{random.randint(100000, 999999)}"
        return {
            "certificate_id": f"swcert_{secrets.token_hex(5)}",
            "certificate_number": cert_number,
            "student_id": student.get("student_id"),
            "student_number": student.get("student_number"),
            "student_name": student.get("name"),
            "student_age": student.get("age"),
            "guardian_name": student.get("guardian_name"),
            "school_id": student.get("school_id"),
            "school_name": student.get("school_name"),
            "level": level,
            "level_code": random.choice(self.LEVEL_CODES),
            "program": random.choice(["Kids Learn to Swim", "Adult Learn to Swim", "Junior Squad", "Holiday Intensive", "Parent & Baby", "Competitive Development"]),
            "issued_date": issued.isoformat(),
            "issued_by": self._person(),
            "instructor_name": self._person(),
            "instructor_signature": random.choice([True, True, False]),
            "director_signature": random.choice([True, True, False]),
            "hours_completed": random.randint(8, 60),
            "lessons_completed": random.randint(8, 40),
            "attendance_requirement_met": random.choice([True, True, True, False]),
            "assessment_passed": random.choice([True, True, True, False]),
            "assessment_score": random.randint(65, 100),
            "skills_demonstrated": random.sample(["Water safety", "Front float 10 sec", "Back float 10 sec", "Kick 10m", "Freestyle 25m", "Backstroke 25m", "Breaststroke 25m", "Tread water 1 min", "Jump in and recover"], k=random.randint(4, 8)),
            "certifying_body": random.choice(self.CERTIFYING_BODIES),
            "accreditation_number": f"ACR-{random.randint(10000, 99999)}",
            "certificate_url": f"https://swimschool.example.sa/certificates/{secrets.token_hex(4)}.pdf",
            "qr_code": f"SWC-{secrets.token_hex(6).upper()}",
            "verification_code": f"VER-{random.randint(10000000, 99999999)}",
            "printed": random.choice([True, True, False]),
            "digital_issued": random.choice([True, True, False]),
            "emailed_to_parent": random.choice([True, False]) if student.get("guardian_name") else None,
            "frame_provided": random.choice([False, False, True]),
            "badge_included": random.choice([True, False]),
            "expiry_date": None,
            "replacement_fee": round(random.uniform(0, 75), 2),
            "currency": "SAR",
            "status": status or random.choice(["issued", "issued", "issued", "issued", "approved", "printed", "collected", "revoked", "expired"]),
            "notes": random.choice(["", "Presented at end of term", "Parent requested printed copy", "Achieved with distinction", "Replacement requested", "Issued digitally"]),
        }
