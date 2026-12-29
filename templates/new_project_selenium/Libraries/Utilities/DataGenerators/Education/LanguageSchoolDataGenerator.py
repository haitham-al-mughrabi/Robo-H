import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LanguageSchoolDataGenerator:
    """
    Robot Framework library for language-school test data: schools, teachers,
    students, courses, class sessions, enrollments, placement tests,
    certificates and invoices.

    All generators are dynamic, derive related values from parent records and
    accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${school}= | Generate Language School | city=Riyadh |
    | ${course}= | Generate Language Course | language=English | level=B1 |
    | ${enrollment}= | Generate Language Student Enrollment | course=${course} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LANGUAGES = ["English", "Arabic", "French", "Spanish", "German", "Chinese", "Japanese", "Korean", "Turkish", "Italian"]
    LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
    COURSE_TYPES = ["General", "Business", "Conversation", "Exam Prep", "Kids", "Intensive", "Online", "Private", "Academic"]
    SCHEDULES = ["Sun/Tue 17:00", "Mon/Wed 18:00", "Sat 10:00", "Tue/Thu 16:30", "Weekends 11:00", "Daily Intensive 09:00", "Evening 20:00"]
    TEACHER_CERTIFICATIONS = ["CELTA", "TESOL", "DELTA", "TEFL", "PGCE", "Language Degree", "Master's Degree"]
    STUDENT_GOALS = ["Travel", "Work", "University", "Immigration", "Conversation", "Kids Education", "Exam", "Business"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SCHOOL_NAMES = ["Horizon Language School", "Speak Up Academy", "Lingua Center", "Global English", "Al Noor Languages", "Bright Future Academy", "Fluent House", "Riyadh Language Institute"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(LanguageSchoolDataGenerator.FIRST_NAMES)} {random.choice(LanguageSchoolDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 30)))

    @keyword("Get Language School Languages")
    def get_language_school_languages(self):
        """Returns supported languages offered by the school.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Language School Languages |
        """
        return list(self.LANGUAGES)

    @keyword("Get Language School Course Types")
    def get_language_school_course_types(self):
        """Returns supported language course types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Language School Course Types |
        """
        return list(self.COURSE_TYPES)

    @keyword("Get Language School Levels")
    def get_language_school_levels(self):
        """Returns supported language proficiency levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Language School Levels |
        """
        return list(self.LEVELS)

    @keyword("Generate Language School")
    def generate_language_school(self, name=None, city=None, status=None, overrides=None):
        """Generates a language school with languages, courses, teachers, classrooms and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``school_id``, ``school_code``, ``name``, ``director_name``, ``academic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``languages``, ``course_types``, ``levels_offered``, ``teachers_count``, ``classrooms_count``, ``online_classes``, ``kids_programs``, ``library``, ``computer_lab``, ``cafe``, ``placement_test_fee``, ``general_course_price``, ``business_course_price``, ``private_lesson_rate``, ``class_duration_minutes``, ``max_class_size``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language School |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SCHOOL_NAMES)} {city}"
        record = {
            "school_id": f"lgs_{secrets.token_hex(4)}",
            "school_code": f"LGS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "director_name": self._person(),
            "academic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@languageschool.example.sa",
            "website": f"https://www.language_{secrets.token_hex(2)}.example.sa",
            "languages": random.sample(self.LANGUAGES, k=random.randint(3, 7)),
            "course_types": random.sample(self.COURSE_TYPES, k=random.randint(4, 8)),
            "levels_offered": list(self.LEVELS),
            "teachers_count": random.randint(5, 60),
            "classrooms_count": random.randint(6, 40),
            "online_classes": random.choice([True, True, False]),
            "kids_programs": random.choice([True, True, False]),
            "library": random.choice([True, False]),
            "computer_lab": random.choice([True, False]),
            "cafe": random.choice([True, False]),
            "placement_test_fee": round(random.uniform(0, 100), 2),
            "general_course_price": round(random.uniform(800, 2200), 2),
            "business_course_price": round(random.uniform(2000, 4500), 2),
            "private_lesson_rate": round(random.uniform(120, 320), 2),
            "class_duration_minutes": random.choice([45, 60, 90, 120]),
            "max_class_size": random.choice([8, 10, 12, 15, 20]),
            "opening_hours": random.choice(["08:00-21:00", "09:00-22:00", "07:30-20:30", "10:00-23:00"]),
            "staff_count": random.randint(8, 70),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Exam preparation center", "Corporate training available", "Weekend classes", "Native-speaking teachers"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Teacher")
    def generate_language_teacher(self, school=None, name=None, language=None, status=None, overrides=None):
        """Generates a language teacher profile with languages, certifications and schedule.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``language`` (default ``None``): Optional movie language override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``teacher_id``, ``teacher_code``, ``school_id``, ``school_name``, ``name``, ``email``, ``phone``, ``native_language``, ``languages_spoken``, ``certifications``, ``specialties``, ``experience_years``, ``nationality``, ``hourly_rate``, ``availability``, ``classes_taught``, ``rating``, ``school``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Teacher |
        """
        school = school or self.generate_language_school()
        name = name or self._person()
        record = {
            "teacher_id": f"lgt_{secrets.token_hex(4)}",
            "teacher_code": f"TCH-{random.randint(10000, 99999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@teacher.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "native_language": language or random.choice(self.LANGUAGES),
            "languages_spoken": random.sample(self.LANGUAGES, k=random.randint(2, 4)),
            "certifications": random.sample(self.TEACHER_CERTIFICATIONS, k=random.randint(1, 4)),
            "specialties": random.sample(["Speaking", "Writing", "Listening", "Grammar", "Business English", "Exam Prep", "Kids", "Pronunciation"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "nationality": random.choice(["Saudi", "British", "American", "Egyptian", "Jordanian", "French", "Canadian", "Australian"]),
            "hourly_rate": round(random.uniform(80, 320), 2),
            "availability": random.sample(["Weekday mornings", "Weekday evenings", "Weekends", "Online only", "Flexible"], k=random.randint(1, 3)),
            "classes_taught": random.randint(10, 1500),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "school": school,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Exam prep specialist", "Kids programs", "Corporate trainer", "Online certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Student")
    def generate_language_student(self, school=None, name=None, language=None, level=None, status=None, overrides=None):
        """Generates a language student profile with language, level, goal and enrollment history.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``language`` (default ``None``): Optional movie language override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``student_id``, ``student_code``, ``school_id``, ``school_name``, ``name``, ``email``, ``phone``, ``language``, ``current_level``, ``target_level``, ``goal``, ``age_group``, ``preferred_schedule``, ``learning_mode``, ``courses_completed``, ``attendance_percent``, ``placement_test_score``, ``joined_date``, ``guardian_name``, ``school``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Student |
        """
        school = school or self.generate_language_school()
        name = name or self._person()
        language = language or random.choice(self.LANGUAGES)
        level = level if level in self.LEVELS else random.choice(self.LEVELS)
        record = {
            "student_id": f"lgd_{secrets.token_hex(4)}",
            "student_code": f"STD-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@student.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "language": language,
            "current_level": level,
            "target_level": random.choice([x for x in self.LEVELS if self.LEVELS.index(x) >= self.LEVELS.index(level)] or ["C2"]),
            "goal": random.choice(self.STUDENT_GOALS),
            "age_group": random.choice(["Child", "Teen", "Adult", "Professional", "Senior"]),
            "preferred_schedule": random.choice(self.SCHEDULES),
            "learning_mode": random.choice(["In person", "Online", "Hybrid"]),
            "courses_completed": random.randint(0, 12),
            "attendance_percent": round(random.uniform(65, 100), 1),
            "placement_test_score": random.randint(0, 100),
            "joined_date": (self._now().date() - timedelta(days=random.randint(1, 1000))).isoformat(),
            "guardian_name": self._person() if random.choice([False, True]) else None,
            "school": school,
            "status": status or random.choice(["active", "active", "active", "enrolled", "on_hold", "completed", "inactive"]),
            "notes": random.choice(["", "Prefers evening classes", "Corporate sponsored", "Exam candidate", "Needs speaking practice"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Course")
    def generate_language_course(self, school=None, language=None, course_type=None, level=None, sessions=None, capacity=None, fee=None, status=None, overrides=None):
        """Generates a language course with schedule, sessions, capacity and pricing.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``language`` (default ``None``): Optional movie language override.
        - ``course_type`` (default ``None``): Optional course type override; a realistic value is chosen when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``sessions`` (default ``None``): Optional sessions value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``fee`` (default ``None``): Optional fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``school_id``, ``school_name``, ``title``, ``language``, ``course_type``, ``level``, ``sessions``, ``session_duration_minutes``, ``total_hours``, ``schedule``, ``start_date``, ``end_date``, ``capacity``, ``enrolled_count``, ``seats_available``, ``fee``, ``materials_fee``, ``total_price``, ``learning_mode``, ``min_age``, ``certificate_on_completion``, ``school``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Course |
        """
        school = school or self.generate_language_school()
        language = language or random.choice(school.get("languages", self.LANGUAGES))
        course_type = course_type or random.choice(self.COURSE_TYPES)
        level = level if level in self.LEVELS else random.choice(self.LEVELS)
        session_count = int(sessions) if sessions is not None else random.choice([8, 10, 12, 16, 20, 24])
        cap = int(capacity) if capacity is not None else int(school.get("max_class_size", 12) or 12)
        course_fee = round(float(fee) if fee is not None else random.uniform(700, 3800), 2)
        materials = round(random.uniform(80, 350), 2)
        enrolled = random.randint(0, cap)
        duration = int(school.get("class_duration_minutes", 60) or 60)
        record = {
            "course_id": f"lgc_{secrets.token_hex(4)}",
            "course_code": f"{language[:2].upper()}-{level}-{course_type[:3].upper()}-{random.randint(100, 999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "title": f"{language} {course_type} {level}",
            "language": language,
            "course_type": course_type,
            "level": level,
            "sessions": session_count,
            "session_duration_minutes": duration,
            "total_hours": round(session_count * duration / 60.0, 1),
            "schedule": random.choice(self.SCHEDULES),
            "start_date": self._date_from_days(random.randint(1, 14)).isoformat(),
            "end_date": (self._date_from_days(random.randint(15, 60))).isoformat(),
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "fee": course_fee,
            "materials_fee": materials,
            "total_price": round(course_fee + materials, 2),
            "learning_mode": random.choice(["In person", "Online", "Hybrid"]),
            "min_age": random.choice([6, 12, 16, 18]),
            "certificate_on_completion": random.choice([True, True, False]),
            "school": school,
            "currency": school.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Native-speaking teacher", "Includes materials", "Exam prep track", "Online option available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Class Session")
    def generate_language_class_session(self, school=None, course=None, teacher=None, start_date=None, start_time=None, duration_minutes=None, status=None, overrides=None):
        """Generates a class session with schedule, teacher, room, capacity and attendance.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``teacher`` (default ``None``): Optional teacher value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``course_id``, ``course_title``, ``school_id``, ``teacher_id``, ``teacher_name``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``learning_mode``, ``capacity``, ``enrolled_count``, ``attended_count``, ``absent_count``, ``teacher_present``, ``lesson_topic``, ``materials_used``, ``school``, ``course``, ``teacher``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Class Session |
        """
        school = school or self.generate_language_school()
        course = course or self.generate_language_course(school=school)
        teacher = teacher or self.generate_language_teacher(school=school, language=course.get("language"))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(0, 7))
        start_time = start_time or random.choice(["09:00", "10:00", "13:00", "16:00", "17:00", "18:00", "20:00"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        duration = int(duration_minutes) if duration_minutes is not None else int(course.get("session_duration_minutes", 60) or 60)
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        cap = int(course.get("capacity", 12) or 12)
        enrolled = int(course.get("enrolled_count", cap // 2) or 0)
        attended = random.randint(max(0, enrolled - 3), enrolled) if enrolled else 0
        record = {
            "session_id": f"lgs_{secrets.token_hex(4)}",
            "session_number": random.randint(1, max(1, int(course.get("sessions", 1) or 1))),
            "course_id": course.get("course_id"),
            "course_title": course.get("title"),
            "school_id": school.get("school_id"),
            "teacher_id": teacher.get("teacher_id"),
            "teacher_name": teacher.get("name"),
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 101", "Room 102", "Room 201", "Room 202", "Lab 1", "Online Zoom A", "Online Zoom B"]),
            "learning_mode": course.get("learning_mode", "In person"),
            "capacity": cap,
            "enrolled_count": enrolled,
            "attended_count": attended,
            "absent_count": max(0, enrolled - attended),
            "teacher_present": random.choice([True, True, True, False]),
            "lesson_topic": random.choice(["Speaking practice", "Listening exercise", "Grammar review", "Reading comprehension", "Writing workshop", "Vocabulary game", "Mock exam", "Pronunciation drill"]),
            "materials_used": random.sample(["Textbook", "Workbook", "Presentation", "Audio clips", "Video", "Handout", "Online quiz"], k=random.randint(2, 4)),
            "school": school,
            "course": course,
            "teacher": teacher,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "Substitute teacher arranged", "Exam review session", "Extra homework assigned", "Student presentation day"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Student Enrollment")
    def generate_language_student_enrollment(self, school=None, course=None, student=None, status=None, overrides=None):
        """Generates a course enrollment with discount, materials, VAT, total and payment status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_code``, ``school_id``, ``course_id``, ``course_title``, ``language``, ``level``, ``student_id``, ``student_name``, ``enrollment_date``, ``start_date``, ``end_date``, ``fee``, ``materials_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``amount_paid``, ``balance_due``, ``payment_plan``, ``payment_method``, ``placement_test_required``, ``books_included``, ``school``, ``course``, ``student``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Student Enrollment |
        """
        school = school or self.generate_language_school()
        course = course or self.generate_language_course(school=school)
        student = student or self.generate_language_student(school=school, language=course.get("language"))
        fee = float(course.get("fee", 0.0))
        materials = float(course.get("materials_fee", 0.0) or 0.0)
        discount_pct = random.choice([0, 0, 5, 10, 15])
        if student.get("goal") in ("Kids Education",) and random.choice([True, False]):
            discount_pct = 10
        subtotal = round(fee + materials, 2)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if (status or "") in ("completed", "paid") else random.choice([0.0, total * 0.5, total]), 2)
        if paid > total:
            paid = total
        start = self._now().date()
        record = {
            "enrollment_id": f"lge_{secrets.token_hex(4)}",
            "enrollment_code": f"ENR-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "course_id": course.get("course_id"),
            "course_title": course.get("title"),
            "language": course.get("language"),
            "level": course.get("level"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "enrollment_date": start.isoformat(),
            "start_date": course.get("start_date"),
            "end_date": course.get("end_date"),
            "fee": fee,
            "materials_fee": materials,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "payment_plan": random.choice(["Full payment", "Two installments", "Three installments", "Monthly"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "placement_test_required": random.choice([True, False]),
            "books_included": random.choice([True, True, False]),
            "school": school,
            "course": course,
            "student": student,
            "currency": school.get("currency", "SAR"),
            "status": status or random.choice(["confirmed", "confirmed", "confirmed", "pending", "waitlisted", "cancelled", "completed"]),
            "notes": random.choice(["", "Discount applied", "Payment plan approved", "Waiting for books", "Corporate sponsored"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Placement Test")
    def generate_language_placement_test(self, school=None, student=None, language=None, score=None, status=None, overrides=None):
        """Generates a placement test result with score, assigned level, duration and recommendations.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``language`` (default ``None``): Optional movie language override.
        - ``score`` (default ``None``): Optional score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``school_id``, ``school_name``, ``student_id``, ``student_name``, ``language``, ``test_date``, ``score``, ``total_questions``, ``correct_answers``, ``incorrect_answers``, ``assigned_level``, ``recommended_course_type``, ``duration_minutes``, ``test_mode``, ``writing_score``, ``speaking_score``, ``listening_score``, ``reading_score``, ``reviewed_by``, ``school``, ``student``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Placement Test |
        """
        school = school or self.generate_language_school()
        student = student or self.generate_language_student(school=school)
        language = language or student.get("language", random.choice(self.LANGUAGES))
        total_questions = random.randint(30, 100)
        test_score = float(score) if score is not None else round(random.uniform(0, 100), 1)
        correct = round(total_questions * test_score / 100.0)
        if test_score < 20:
            assigned = "A1"
        elif test_score < 35:
            assigned = "A2"
        elif test_score < 50:
            assigned = "B1"
        elif test_score < 65:
            assigned = "B2"
        elif test_score < 80:
            assigned = "C1"
        else:
            assigned = "C2"
        day = self._date_from_days(None)
        record = {
            "test_id": f"lgp_{secrets.token_hex(4)}",
            "test_code": f"PT-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "language": language,
            "test_date": day.isoformat(),
            "score": test_score,
            "total_questions": total_questions,
            "correct_answers": correct,
            "incorrect_answers": total_questions - correct,
            "assigned_level": assigned,
            "recommended_course_type": random.choice(self.COURSE_TYPES),
            "duration_minutes": random.choice([20, 30, 45, 60, 90]),
            "test_mode": random.choice(["Online", "In person", "Written", "Oral interview"]),
            "writing_score": round(random.uniform(0, 100), 1),
            "speaking_score": round(random.uniform(0, 100), 1),
            "listening_score": round(random.uniform(0, 100), 1),
            "reading_score": round(random.uniform(0, 100), 1),
            "reviewed_by": self._person(),
            "school": school,
            "student": student,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "reviewed", "cancelled"]),
            "notes": random.choice(["", "Needs speaking practice", "Strong grammar", "Recommended intensive course", "Retest after one term"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language Certificate")
    def generate_language_certificate(self, school=None, student=None, course=None, status=None, overrides=None):
        """Generates a course completion certificate with grade, issue date and verification.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``school_id``, ``school_name``, ``student_id``, ``student_name``, ``course_id``, ``course_title``, ``language``, ``level``, ``course_type``, ``issue_date``, ``completion_date``, ``final_score``, ``grade``, ``attendance_percent``, ``total_hours``, ``sessions_attended``, ``accreditation``, ``qr_verification``, ``signatory_name``, ``signatory_title``, ``digital_pdf``, ``printed_copy``, ``school``, ``student``, ``course``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language Certificate |
        """
        school = school or self.generate_language_school()
        student = student or self.generate_language_student(school=school)
        course = course or self.generate_language_course(school=school, language=student.get("language"), level=student.get("current_level"))
        day = self._now().date()
        grade = random.choice(["A+", "A", "A-", "B+", "B", "B-", "C+", "C"])
        final_score = round(random.uniform(60, 100), 1)
        record = {
            "certificate_id": f"lgz_{secrets.token_hex(4)}",
            "certificate_number": f"CERT-{day.year}-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "course_id": course.get("course_id"),
            "course_title": course.get("title"),
            "language": course.get("language"),
            "level": course.get("level"),
            "course_type": course.get("course_type"),
            "issue_date": day.isoformat(),
            "completion_date": (day - timedelta(days=random.randint(0, 14))).isoformat(),
            "final_score": final_score,
            "grade": grade,
            "attendance_percent": round(random.uniform(70, 100), 1),
            "total_hours": course.get("total_hours"),
            "sessions_attended": int(course.get("sessions", 1) or 1),
            "accreditation": random.choice(["School accredited", "Ministry recognized", "Internationally recognized", "School issued"]),
            "qr_verification": f"https://verify.example.sa/cert/{secrets.token_hex(6)}",
            "signatory_name": self._person(),
            "signatory_title": random.choice(["Academic Director", "School Principal", "Program Manager"]),
            "digital_pdf": True,
            "printed_copy": random.choice([True, False]),
            "school": school,
            "student": student,
            "course": course,
            "status": status or random.choice(["issued", "issued", "issued", "pending", "revoked", "replaced"]),
            "notes": random.choice(["", "Passed with distinction", "Certificate emailed", "Printed copy ready", "Verification link active"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Language School Invoice")
    def generate_language_school_invoice(self, school=None, enrollment=None, placement_test=None, certificate_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled language-school invoice from enrollments and optional fees.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``placement_test`` (default ``None``): Optional placement test value; the default or a generated value is used when omitted.
        - ``certificate_fee`` (default ``None``): Optional certificate fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``school_id``, ``school_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``school``, ``enrollment``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Language School Invoice |
        """
        school = school or self.generate_language_school()
        items = []
        if enrollment:
            items.append({"description": f"Course enrollment: {enrollment.get('course_title', '')}", "quantity": 1, "unit_price": float(enrollment.get("subtotal", 0.0))})
        if placement_test:
            items.append({"description": f"Placement test: {placement_test.get('language', '')}", "quantity": 1, "unit_price": float(school.get("placement_test_fee", 50.0))})
        if certificate_fee:
            items.append({"description": "Certificate issuance", "quantity": 1, "unit_price": float(certificate_fee)})
        if not items:
            items.append({"description": f"{random.choice(self.LANGUAGES)} general course", "quantity": 1, "unit_price": float(school.get("general_course_price", 1200.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"lgi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-LGS-{random.randint(100000, 999999)}",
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
            "enrollment": enrollment,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes materials", "VAT 15%", "Installment plan available"]),
        }
        return self._merge_overrides(record, overrides)
