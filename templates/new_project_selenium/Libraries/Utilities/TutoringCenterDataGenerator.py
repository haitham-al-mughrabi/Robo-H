import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TutoringCenterDataGenerator:
    """
    Robot Framework library for tutoring-center test data: tutoring centers,
    tutors, students, packages, sessions, progress reports, attendance records
    and invoices.

    Examples:
    | ${center}= | Generate Tutoring Center | city=Riyadh |
    | ${tutor}= | Generate Tutor | subject=Mathematics |
    | ${session}= | Generate Tutoring Session | center=${center} | tutor=${tutor} | student=${student} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SUBJECTS = ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Arabic", "Science", "Computer Science", "Programming", "Accounting", "Economics", "Business Studies", "History", "Geography", "French", "IELTS Preparation", "SAT Preparation", "Qudrat Preparation", "Tahsili Preparation", "Quran Memorization"]
    SESSION_FORMATS = ["In-Person One-on-One", "Online One-on-One", "Small Group", "Large Group", "Intensive Bootcamp", "Weekend Session", "Exam Revision", "Homework Help", "Parent Meeting", "Assessment Test"]
    GRADE_LEVELS = ["Grade 1", "Grade 2", "Grade 3", "Grade 4", "Grade 5", "Grade 6", "Grade 7", "Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12", "University", "Adult Learner"]
    TUTOR_QUALIFICATIONS = ["Bachelor's Degree", "Master's Degree", "PhD", "Teaching Diploma", "Certified Teacher", "Engineering Degree", "Medical Degree", "Native Speaker"]
    SESSION_STATUSES = ["scheduled", "scheduled", "confirmed", "confirmed", "in_progress", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    ATTENDANCE_STATUSES = ["present", "present", "present", "present", "late", "absent", "excused", "cancelled"]
    PACKAGE_TYPES = ["4 Sessions", "8 Sessions", "12 Sessions", "20 Sessions", "Monthly Unlimited", "Exam Prep Intensive", "Group Package", "Sibling Package", "Trial Package"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "STC Pay", "Tabby Installments"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CENTER_NAMES = ["Bright Minds Academy", "Excellence Tutoring Center", "Smart Learning Hub", "Future Leaders Academy", "Success Point", "Knowledge Tree Center", "Genius Lab", "EduPrime Tutoring"]
    SCHOOL_NAMES = ["Al Noor International School", "Riyadh Schools", "King's Academy", "Manarat Al Riyadh", "Saudi International School", "Dhahran British School", "Jeddah Prep School"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TutoringCenterDataGenerator.FIRST_NAMES)} {random.choice(TutoringCenterDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _student_name():
        return f"{random.choice(['Layan', 'Abdullah', 'Maha', 'Yousef', 'Jana', 'Mohammed', 'Aseel', 'Ziad', 'Rayan', 'Tala', 'Fahad', 'Leen'])} {random.choice(TutoringCenterDataGenerator.LAST_NAMES)}"

    @keyword("Get Tutoring Subjects")
    def get_tutoring_subjects(self):
        """Returns supported tutoring subjects.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tutoring Subjects |
        """
        return list(self.SUBJECTS)

    @keyword("Get Tutoring Session Formats")
    def get_tutoring_session_formats(self):
        """Returns supported tutoring session formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tutoring Session Formats |
        """
        return list(self.SESSION_FORMATS)

    @keyword("Generate Tutoring Center")
    def generate_tutoring_center(self, name=None, city=None, status=None):
        """Generates a tutoring center with classrooms, tutors, subjects, programs, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``center_id``, ``center_code``, ``name``, ``owner_name``, ``academic_director``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``area_sqm``, ``classrooms_count``, ``study_rooms_count``, ``computer_labs_count``, ``tutors_count``, ``admin_staff_count``, ``students_count``, ``subjects``, ``grade_levels``, ``session_formats``, ``programs``, ``in_person_available``, ``online_available``, ``one_on_one_available``, ``group_classes_available``, ``trial_session_available``, ``hourly_rate_one_on_one``, ``hourly_rate_group``, ``package_4_price``, ``package_8_price``, ``package_12_price``, ``registration_fee``, ``currency``, ``female_section``, ``separate_entrance``, ``library``, ``lounge_for_parents``, ``parking_spaces``, ``wheelchair_accessible``, ``online_portal``, ``parent_app``, ``attendance_tracking``, ``progress_reports``, ``cctv``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tutoring Center |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CENTER_NAMES)} {city}"
        return {
            "center_id": f"tuctr_{secrets.token_hex(4)}",
            "center_code": f"TC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "academic_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@tutoring.example.sa",
            "website": f"https://www.tutoring_{secrets.token_hex(2)}.example.sa",
            "license_number": f"MOE-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 1000))).isoformat(),
            "founded_year": random.randint(2008, 2024),
            "area_sqm": round(random.uniform(100, 900), 1),
            "classrooms_count": random.randint(2, 20),
            "study_rooms_count": random.randint(1, 10),
            "computer_labs_count": random.randint(0, 4),
            "tutors_count": random.randint(5, 80),
            "admin_staff_count": random.randint(2, 20),
            "students_count": random.randint(30, 1500),
            "subjects": random.sample(self.SUBJECTS, k=random.randint(8, 16)),
            "grade_levels": random.sample(self.GRADE_LEVELS, k=random.randint(6, 12)),
            "session_formats": random.sample(self.SESSION_FORMATS, k=random.randint(3, 7)),
            "programs": random.sample(["Qudrat Prep", "Tahsili Prep", "SAT Prep", "IELTS Prep", "School Support", "University Courses", "Homework Club", "Summer Camp", "Winter Intensive", "Arabic for Non-Natives", "Coding for Kids", "Olympiad Training"], k=random.randint(3, 7)),
            "in_person_available": random.choice([True, True, True, False]),
            "online_available": random.choice([True, True, False]),
            "one_on_one_available": random.choice([True, True, False]),
            "group_classes_available": random.choice([True, True, False]),
            "trial_session_available": random.choice([True, True, False]),
            "hourly_rate_one_on_one": round(random.uniform(80, 300), 2),
            "hourly_rate_group": round(random.uniform(40, 120), 2),
            "package_4_price": round(random.uniform(280, 1100), 2),
            "package_8_price": round(random.uniform(520, 2000), 2),
            "package_12_price": round(random.uniform(720, 2700), 2),
            "registration_fee": round(random.uniform(0, 250), 2),
            "currency": "SAR",
            "female_section": random.choice([True, True, False]),
            "separate_entrance": random.choice([True, False]),
            "library": random.choice([True, True, False]),
            "lounge_for_parents": random.choice([True, True, False]),
            "parking_spaces": random.randint(5, 120),
            "wheelchair_accessible": random.choice([True, True, False]),
            "online_portal": random.choice([True, True, False]),
            "parent_app": random.choice([True, False]),
            "attendance_tracking": random.choice([True, True, False]),
            "progress_reports": random.choice([True, True, False]),
            "cctv": random.choice([True, True, False]),
            "opening_hours": random.choice(["08:00-21:00", "09:00-22:00", "10:00-21:00", "08:00-20:00", "12:00-22:00"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Qudrat specialists", "Small group focus", "Bilingual tutors", "Excellent parent feedback", "New science labs", "High exam success rate"]),
        }

    @keyword("Generate Tutor")
    def generate_tutor(self, center=None, name=None, subject=None, status=None):
        """Generates a tutor with subjects, qualifications, rates, schedule, ratings and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tutor_id``, ``tutor_code``, ``name``, ``gender``, ``center_id``, ``center_name``, ``city``, ``phone``, ``email``, ``primary_subject``, ``subjects``, ``grade_levels``, ``qualification``, ``university``, ``graduation_year``, ``experience_years``, ``languages``, ``employment_type``, ``hourly_rate``, ``group_rate``, ``online_available``, ``in_person_available``, ``special_needs_experience``, ``quran_memorization_certified``, ``certifications``, ``rating``, ``reviews_count``, ``students_count``, ``active_students``, ``avg_score_improvement_percent``, ``sessions_this_week``, ``work_days``, ``preferred_time_slots``, ``bio``, ``photo_url``, ``background_check_passed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tutor |
        """
        center = center or self.generate_tutoring_center()
        name = name or self._person()
        subject = subject or random.choice(center.get("subjects", self.SUBJECTS))
        if subject not in self.SUBJECTS:
            subject = "Mathematics"
        return {
            "tutor_id": f"tutr_{secrets.token_hex(4)}",
            "tutor_code": f"TU-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"tutor_{secrets.token_hex(3)}@tutoring.example.sa",
            "primary_subject": subject,
            "subjects": list(dict.fromkeys([subject] + random.sample(self.SUBJECTS, k=random.randint(1, 4)))),
            "grade_levels": random.sample(self.GRADE_LEVELS, k=random.randint(3, 8)),
            "qualification": random.choice(self.TUTOR_QUALIFICATIONS),
            "university": random.choice(["King Saud University", "King Fahd University of Petroleum and Minerals", "King Abdulaziz University", "Imam University", "Princess Nourah University", "American University of Beirut", "Cairo University", "University of Manchester"]),
            "graduation_year": random.randint(1995, 2025),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "employment_type": random.choice(["Full-time", "Part-time", "Freelance", "University Student", "Contract"]),
            "hourly_rate": round(random.uniform(60, 350), 2),
            "group_rate": round(random.uniform(40, 160), 2),
            "online_available": random.choice([True, True, False]),
            "in_person_available": random.choice([True, True, False]),
            "special_needs_experience": random.choice([False, False, True]),
            "quran_memorization_certified": random.choice([False, False, True]),
            "certifications": random.sample(["Teaching License", "IB Certificate", "Cambridge CELTA", "IELTS Examiner", "Qudrat Trainer", "Tahsili Trainer", "STEM Educator", "First Aid"], k=random.randint(1, 4)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 800),
            "students_count": random.randint(5, 400),
            "active_students": random.randint(0, 40),
            "avg_score_improvement_percent": round(random.uniform(8, 40), 1),
            "sessions_this_week": random.randint(0, 30),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(3, 6)),
            "preferred_time_slots": random.sample(["Morning", "Afternoon", "Evening", "Weekend"], k=random.randint(1, 3)),
            "bio": f"Experienced {subject.lower()} tutor with a passion for helping students build confidence.",
            "photo_url": f"https://cdn.tutoring.example.sa/tutors/{secrets.token_hex(3)}.jpg",
            "background_check_passed": random.choice([True, True, True, False]),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "inactive"]),
            "notes": random.choice(["", "Top rated for Qudrat", "Great with struggling students", "Exam specialist", "Speaks English fluently", "Very patient", "Popular evening slots"]),
        }

    @keyword("Generate Tutoring Student")
    def generate_tutoring_student(self, name=None, grade_level=None, city=None, status=None):
        """Generates a tutoring student with grade, school, subjects, goals, enrollment, billing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``grade_level`` (default ``None``): Optional grade level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``student_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``grade_level``, ``school_name``, ``city``, ``district``, ``parent_name``, ``parent_relationship``, ``parent_phone``, ``parent_email``, ``student_phone``, ``subjects_needed``, ``primary_subject``, ``learning_goals``, ``current_level``, ``target_score_percent``, ``initial_assessment_score_percent``, ``latest_score_percent``, ``learning_difficulties``, ``preferred_learning_style``, ``preferred_session_format``, ``sessions_attended``, ``sessions_missed``, ``enrollment_date``, ``package_type``, ``package_hours_remaining``, ``assigned_tutor_id``, ``referral_source``, ``loyalty_discount_percent``, ``sibling_enrolled``, ``invoice_due_amount``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Tutoring Student |
        """
        name = name or self._student_name()
        grade_level = grade_level or random.choice(self.GRADE_LEVELS)
        if grade_level not in self.GRADE_LEVELS:
            grade_level = "Grade 10"
        city = city or random.choice(self.CITIES)
        age = random.randint(6, 18) if grade_level.startswith("Grade") else random.randint(18, 45)
        subjects_needed = random.sample(self.SUBJECTS, k=random.randint(1, 3))
        return {
            "student_id": f"tust_{secrets.token_hex(4)}",
            "student_number": f"STU-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "grade_level": grade_level,
            "school_name": random.choice(self.SCHOOL_NAMES) if age < 19 else random.choice(["University", "College", "Employed", "Graduate"]),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "parent_name": self._person(),
            "parent_relationship": random.choice(["Father", "Mother", "Guardian"]),
            "parent_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "parent_email": f"parent_{secrets.token_hex(3)}@example.sa",
            "student_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age >= 12 else None,
            "subjects_needed": subjects_needed,
            "primary_subject": subjects_needed[0],
            "learning_goals": random.sample(["Improve grades", "Exam preparation", "Catch up with class", "Build confidence", "Homework support", "Advanced enrichment", "IELTS score target", "University admission", "Qudrat score improvement", "Arabic fluency"], k=random.randint(1, 3)),
            "current_level": random.choice(["Below grade level", "At grade level", "Above grade level", "Needs assessment", "Beginner", "Intermediate", "Advanced"]),
            "target_score_percent": random.choice([70, 75, 80, 85, 90, 95]),
            "initial_assessment_score_percent": random.randint(35, 80),
            "latest_score_percent": random.randint(50, 98),
            "learning_difficulties": random.sample(["None", "None", "Reading comprehension", "Math foundations", "Test anxiety", "Focus and attention", "Writing skills", "Time management", "English vocabulary"], k=random.randint(1, 2)),
            "preferred_learning_style": random.choice(["Visual", "Auditory", "Kinesthetic", "Reading/Writing", "Mixed"]),
            "preferred_session_format": random.choice(self.SESSION_FORMATS),
            "sessions_attended": random.randint(0, 150),
            "sessions_missed": random.randint(0, 12),
            "enrollment_date": (date.today() - timedelta(days=random.randint(1, 700))).isoformat(),
            "package_type": random.choice(self.PACKAGE_TYPES),
            "package_hours_remaining": random.randint(0, 30),
            "assigned_tutor_id": f"tutr_{secrets.token_hex(3)}" if random.choice([True, True, False]) else None,
            "referral_source": random.choice(["Friend", "Parent referral", "Social media", "School", "Walk-in", "Website", "Google"]),
            "loyalty_discount_percent": random.choice([0, 0, 0, 5, 10]),
            "sibling_enrolled": random.choice([False, False, True]),
            "invoice_due_amount": round(random.uniform(0, 2500), 2),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "trial", "paused", "graduated", "inactive"]),
            "notes": random.choice(["", "Very motivated", "Needs homework discipline", "Parent wants weekly updates", "Exam in 6 weeks", "Prefers online sessions", "Good progress in mathematics"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 700))),
        }

    @keyword("Generate Tutoring Package")
    def generate_tutoring_package(self, center=None, package_type=None, subject=None, status=None):
        """Generates a tutoring package with sessions, hours, pricing, validity, inclusions and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``package_type`` (default ``None``): Optional package type override; a realistic value is chosen when omitted.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``name``, ``center_id``, ``center_name``, ``city``, ``package_type``, ``subject``, ``session_format``, ``sessions_included``, ``unlimited_sessions``, ``session_length_minutes``, ``total_hours``, ``price``, ``discount``, ``total_price``, ``effective_per_session``, ``currency``, ``validity_days``, ``free_assessment_included``, ``progress_reports_included``, ``study_materials_included``, ``online_sessions_allowed``, ``makeup_sessions_allowed``, ``makeup_limit``, ``cancellation_notice_hours``, ``sibling_discount_percent``, ``installments_available``, ``installment_count``, ``transferable``, ``refundable``, ``package_terms``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tutoring Package |
        """
        center = center or self.generate_tutoring_center()
        package_type = package_type or random.choice(self.PACKAGE_TYPES)
        if package_type not in self.PACKAGE_TYPES:
            package_type = "8 Sessions"
        subject = subject or random.choice(center.get("subjects", self.SUBJECTS))
        sessions = {"4 Sessions": 4, "8 Sessions": 8, "12 Sessions": 12, "20 Sessions": 20, "Monthly Unlimited": 99, "Exam Prep Intensive": 10, "Group Package": 8, "Sibling Package": 8, "Trial Package": 1}.get(package_type, 8)
        session_minutes = random.choice([45, 60, 60, 90, 120])
        per_session = round(random.uniform(70, 280), 2)
        price = round(per_session * sessions, 2) if sessions < 99 else round(random.uniform(1200, 3500), 2)
        discount = round(price * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        total = round(price - discount, 2)
        return {
            "package_id": f"tupk_{secrets.token_hex(4)}",
            "package_code": f"PKG-{random.randint(1000, 9999)}",
            "name": f"{package_type} - {subject}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "package_type": package_type,
            "subject": subject,
            "session_format": random.choice(center.get("session_formats", self.SESSION_FORMATS)),
            "sessions_included": sessions if sessions < 99 else None,
            "unlimited_sessions": sessions >= 99,
            "session_length_minutes": session_minutes,
            "total_hours": round((sessions * session_minutes / 60.0), 1) if sessions < 99 else None,
            "price": price,
            "discount": discount,
            "total_price": total,
            "effective_per_session": round(total / max(1, sessions), 2) if sessions < 99 else None,
            "currency": "SAR",
            "validity_days": random.choice([30, 60, 90, 120, 180]),
            "free_assessment_included": random.choice([True, True, False]),
            "progress_reports_included": random.choice([True, True, False]),
            "study_materials_included": random.choice([True, True, False]),
            "online_sessions_allowed": random.choice([True, True, False]),
            "makeup_sessions_allowed": random.choice([True, True, False]),
            "makeup_limit": random.randint(0, 3),
            "cancellation_notice_hours": random.choice([12, 24, 48]),
            "sibling_discount_percent": random.choice([0, 5, 10]),
            "installments_available": random.choice([True, True, False]),
            "installment_count": random.choice([2, 3, 4]) if random.choice([False, True]) else None,
            "transferable": random.choice([False, False, True]),
            "refundable": random.choice([False, True]),
            "package_terms": "Sessions must be used within the validity period. Cancellations require advance notice.",
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "hidden", "retired"]),
            "notes": random.choice(["", "Most popular package", "Best value", "Ideal for exam prep", "Trial offer for new students", "Includes free assessment"]),
        }

    @keyword("Generate Tutoring Session")
    def generate_tutoring_session(self, center=None, tutor=None, student=None, subject=None, days_from_now=None, status=None):
        """Generates a tutoring session with schedule, format, attendance, topics, homework, pricing and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``tutor`` (default ``None``): Optional tutor value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``center_id``, ``center_name``, ``city``, ``tutor_id``, ``tutor_name``, ``student_id``, ``student_name``, ``parent_phone``, ``subject``, ``session_format``, ``online``, ``location``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``topic``, ``curriculum_reference``, ``learning_objectives``, ``homework_assigned``, ``homework_due_date``, ``materials_used``, ``attendance``, ``late_minutes``, ``cancelled_by``, ``cancellation_hours_before``, ``makeup_required``, ``makeup_scheduled``, ``tutor_rating_for_session``, ``student_engagement``, ``tutor_notes``, ``rate``, ``duration_hours``, ``session_charge``, ``discount``, ``vat``, ``total``, ``currency``, ``billing_type``, ``payment_status``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Tutoring Session |
        """
        center = center or self.generate_tutoring_center()
        tutor = tutor or self.generate_tutor(center)
        student = student or self.generate_tutoring_student(city=center.get("city"))
        subject = subject or tutor.get("primary_subject", random.choice(self.SUBJECTS))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -3, -1, 0, 0, 1, 2, 3, 5]))
        hour = random.randint(8, 21)
        duration = random.choice([45, 60, 60, 90, 120])
        start_dt = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        rate = round(float(tutor.get("hourly_rate", 120)) * random.uniform(0.95, 1.1), 2)
        charge = round(rate * (duration / 60.0), 2)
        vat = round(charge * 0.15, 2)
        total = round(charge + vat, 2)
        fmt = random.choice(center.get("session_formats", self.SESSION_FORMATS))
        return {
            "session_id": f"tuse_{secrets.token_hex(5)}",
            "session_code": f"TUS-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "tutor_id": tutor.get("tutor_id"),
            "tutor_name": tutor.get("name"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "parent_phone": student.get("parent_phone"),
            "subject": subject,
            "session_format": fmt,
            "online": "Online" in fmt,
            "location": "Online - Zoom" if "Online" in fmt else random.choice(["Room 1", "Room 2", "Room 3", "Study Room A", "Study Room B", "Computer Lab 1"]),
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start_dt.minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "topic": random.choice(["Fractions and decimals", "Quadratic equations", "Algebraic expressions", "Geometry proofs", "Physics mechanics", "Chemical equations", "Essay writing", "Reading comprehension", "English grammar", "IELTS speaking practice", "Qudrat quantitative reasoning", "Programming basics", "Accounting entries", "Arabic grammar"]),
            "curriculum_reference": f"{subject} - {random.choice(['Chapter 1', 'Chapter 2', 'Chapter 3', 'Unit 4', 'Unit 5', 'Review']) }",
            "learning_objectives": random.sample(["Understand core concept", "Practice problem solving", "Improve speed and accuracy", "Review mistakes", "Prepare for quiz", "Build exam confidence"], k=random.randint(2, 4)),
            "homework_assigned": random.choice(["Practice worksheet 5", "Read chapter 3", "Solve 20 problems", "Write short essay", "Complete online quiz", "Prepare 5 questions", "None"]),
            "homework_due_date": (day + timedelta(days=random.randint(1, 7))).isoformat() if random.choice([True, False]) else None,
            "materials_used": random.sample(["Whiteboard", "Worksheet", "Textbook", "Tablet", "Online quiz", "Past exam papers", "Calculator", "Video tutorial", "Flashcards"], k=random.randint(2, 5)),
            "attendance": random.choice(["present", "present", "present", "present", "late", "absent"]) if day <= date.today() else None,
            "late_minutes": random.randint(1, 15) if day <= date.today() and random.choice([False, True]) else 0,
            "cancelled_by": random.choice([None, None, None, "student", "tutor", "center"]) if status == "cancelled" else None,
            "cancellation_hours_before": random.choice([0, 2, 6, 12, 24, 48]) if status == "cancelled" else None,
            "makeup_required": status in ("cancelled", "no_show"),
            "makeup_scheduled": random.choice([False, True]) if status in ("cancelled", "no_show") else False,
            "tutor_rating_for_session": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "student_engagement": random.choice([None, None, "excellent", "good", "average", "distracted"]) if day <= date.today() else None,
            "tutor_notes": random.choice(["", "Student understood concept quickly", "Needs more practice", "Homework not completed", "Good progress", "Review previous lesson", "Focused and attentive"]) if day <= date.today() else "",
            "rate": rate,
            "duration_hours": round(duration / 60.0, 2),
            "session_charge": charge,
            "discount": round(charge * random.choice([0.0, 0.0, 0.05]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "billing_type": random.choice(["Package", "Pay-per-session", "Monthly Invoice", "Trial Free"]),
            "payment_status": random.choice(["included_in_package", "paid", "paid", "pending", "unpaid"]),
            "status": status or random.choice(self.SESSION_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Tutoring Progress Report")
    def generate_tutoring_progress_report(self, student=None, tutor=None, center=None, subject=None, report_date=None):
        """Generates a tutoring progress report with scores, skills, strengths, focus areas, comments and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``tutor`` (default ``None``): Optional tutor value; the default or a generated value is used when omitted.
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``student_id``, ``student_name``, ``grade_level``, ``center_id``, ``center_name``, ``tutor_id``, ``tutor_name``, ``subject``, ``report_date``, ``period_start``, ``period_end``, ``sessions_scheduled``, ``sessions_attended``, ``attendance_rate_percent``, ``initial_score_percent``, ``current_score_percent``, ``target_score_percent``, ``score_change_percent``, ``target_achieved``, ``homework_completion_percent``, ``quiz_average_percent``, ``skills``, ``strengths``, ``focus_areas``, ``teacher_comments``, ``parent_comments``, ``recommended_next_steps``, ``next_review_date``, ``tutor_signature``, ``parent_acknowledged``, ``parent_acknowledged_at``, ``shared_with_parent``, ``status``, ``understanding_concepts``, ``problem_solving``, ``accuracy``, ``confidence``, ``study_habits``.

        Example:
        | ${result}= | Generate Tutoring Progress Report |
        """
        student = student or self.generate_tutoring_student()
        center = center or self.generate_tutoring_center(city=student.get("city"))
        tutor = tutor or self.generate_tutor(center)
        subject = subject or student.get("primary_subject", random.choice(self.SUBJECTS))
        report_day = date.fromisoformat(str(report_date)[:10]) if report_date else date.today() - timedelta(days=random.randint(0, 20))
        sessions_in_period = random.randint(4, 20)
        attendance = random.randint(max(1, sessions_in_period - 4), sessions_in_period)
        initial = int(student.get("initial_assessment_score_percent", random.randint(40, 70)))
        current = min(100, initial + random.randint(4, 30))
        target = max(current, int(student.get("target_score_percent", 85)))
        return {
            "report_id": f"tupr_{secrets.token_hex(4)}",
            "report_number": f"PR-{random.randint(100000, 999999)}",
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "grade_level": student.get("grade_level"),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "tutor_id": tutor.get("tutor_id"),
            "tutor_name": tutor.get("name"),
            "subject": subject,
            "report_date": report_day.isoformat(),
            "period_start": (report_day - timedelta(days=random.choice([14, 30, 60]))).isoformat(),
            "period_end": report_day.isoformat(),
            "sessions_scheduled": sessions_in_period,
            "sessions_attended": attendance,
            "attendance_rate_percent": round(attendance * 100.0 / sessions_in_period, 1),
            "initial_score_percent": initial,
            "current_score_percent": current,
            "target_score_percent": target,
            "score_change_percent": current - initial,
            "target_achieved": current >= target,
            "homework_completion_percent": random.randint(55, 100),
            "quiz_average_percent": random.randint(50, 98),
            "skills": {
                "understanding_concepts": random.choice(["developing", "satisfactory", "good", "excellent"]),
                "problem_solving": random.choice(["developing", "satisfactory", "good", "excellent"]),
                "accuracy": random.choice(["needs_improvement", "developing", "good", "excellent"]),
                "confidence": random.choice(["developing", "good", "good", "excellent"]),
                "study_habits": random.choice(["needs_improvement", "developing", "good", "excellent"]),
            },
            "strengths": random.sample(["Quick learner", "Strong algebra foundation", "Good participation", "Neat work", "Asks good questions", "Consistent homework", "Strong vocabulary", "Logical thinking"], k=random.randint(2, 4)),
            "focus_areas": random.sample(["Word problems", "Time management", "Exam technique", "Showing working", "Reading carefully", "Memorizing formulas", "English writing", "Handwriting", "Attendance"], k=random.randint(1, 3)),
            "teacher_comments": random.choice(["The student shows steady improvement and growing confidence.", "Good progress this term; continued practice is recommended.", "The student participates actively and completes homework on time.", "More focus is needed on exam technique and time management.", "Excellent attitude and effort during sessions."]),
            "parent_comments": random.choice(["", "Very happy with progress", "Requests more homework practice", "Thank you for the support", "Would like extra sessions before exams"]),
            "recommended_next_steps": random.sample(["Continue current plan", "Increase to 2 sessions per week", "Practice past exam papers", "Focus on weak topics", "Book exam prep intensive", "Review homework daily"], k=random.randint(1, 3)),
            "next_review_date": (report_day + timedelta(days=random.choice([14, 30, 45]))).isoformat(),
            "tutor_signature": True,
            "parent_acknowledged": random.choice([True, True, False]),
            "parent_acknowledged_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))) if random.choice([False, True]) else None,
            "shared_with_parent": random.choice([True, True, False]),
            "status": random.choice(["draft", "published", "published", "published", "acknowledged", "archived"]),
        }

    @keyword("Generate Tutoring Attendance Record")
    def generate_tutoring_attendance_record(self, session=None, student=None, tutor=None):
        """Generates an attendance record for a tutoring session with check-in/out, status and notes.

        Arguments:
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``tutor`` (default ``None``): Optional tutor value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``attendance_id``, ``attendance_number``, ``session_id``, ``session_code``, ``student_id``, ``student_name``, ``tutor_id``, ``tutor_name``, ``center_name``, ``subject``, ``session_date``, ``session_start_time``, ``session_format``, ``status``, ``present``, ``late``, ``late_minutes``, ``excused``, ``absence_reason``, ``parent_notified``, ``check_in_time``, ``check_out_time``, ``minutes_attended``, ``makeup_required``, ``makeup_scheduled_date``, ``parent_signature``, ``tutor_signature``, ``recorded_by``, ``recorded_at``, ``sms_sent_to_parent``, ``notes``.

        Example:
        | ${result}= | Generate Tutoring Attendance Record |
        """
        session = session or self.generate_tutoring_session()
        student = student or {"student_id": session.get("student_id"), "name": session.get("student_name")}
        tutor = tutor or {"tutor_id": session.get("tutor_id"), "name": session.get("tutor_name")}
        status = session.get("attendance") or random.choice(self.ATTENDANCE_STATUSES)
        if status is None:
            status = "present"
        day = session.get("session_date", date.today().isoformat())
        start = session.get("start_time", "10:00")
        start_dt = datetime.fromisoformat(f"{day}T{start}:00")
        return {
            "attendance_id": f"tuat_{secrets.token_hex(4)}",
            "attendance_number": f"ATT-{random.randint(100000, 999999)}",
            "session_id": session.get("session_id"),
            "session_code": session.get("session_code"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "tutor_id": tutor.get("tutor_id"),
            "tutor_name": tutor.get("name"),
            "center_name": session.get("center_name"),
            "subject": session.get("subject"),
            "session_date": day,
            "session_start_time": start,
            "session_format": session.get("session_format"),
            "status": status,
            "present": status in ("present", "late"),
            "late": status == "late",
            "late_minutes": random.randint(1, 20) if status == "late" else 0,
            "excused": status == "excused",
            "absence_reason": random.choice([None, None, None, "Illness", "School exam", "Family emergency", "Travel", "No-show without notice"]) if status in ("absent", "excused") else None,
            "parent_notified": random.choice([True, True, False]) if status in ("absent", "late", "excused") else None,
            "check_in_time": (start_dt + timedelta(minutes=random.randint(0, 10))).strftime("%H:%M") if status in ("present", "late") else None,
            "check_out_time": (start_dt + timedelta(minutes=int(session.get("duration_minutes", 60) or 60))).strftime("%H:%M") if status in ("present", "late") else None,
            "minutes_attended": int(session.get("duration_minutes", 60) or 60) - (random.randint(1, 20) if status == "late" else 0) if status in ("present", "late") else 0,
            "makeup_required": status in ("absent", "excused", "cancelled"),
            "makeup_scheduled_date": (date.fromisoformat(str(day)[:10]) + timedelta(days=random.randint(2, 14))).isoformat() if status in ("absent", "excused") and random.choice([False, True]) else None,
            "parent_signature": random.choice([True, True, False]) if status in ("present", "late") else False,
            "tutor_signature": True,
            "recorded_by": self._person(),
            "recorded_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "sms_sent_to_parent": random.choice([True, True, False]),
            "notes": random.choice(["", "Arrived on time", "Parent informed about late arrival", "Student joined online", "Left early for appointment", "Makeup requested"]),
        }

    @keyword("Generate Tutoring Invoice")
    def generate_tutoring_invoice(self, center=None, student=None, sessions_count=None, discount_percent=None, status=None):
        """Generates a tutoring invoice with session lines, package discounts, VAT, payment and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``sessions_count`` (default ``None``): Optional number of sessions items; randomized when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``center_id``, ``center_name``, ``city``, ``student_id``, ``student_name``, ``grade_level``, ``parent_name``, ``parent_phone``, ``billing_email``, ``lines``, ``sessions_count``, ``billing_period_start``, ``billing_period_end``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``invoice_date``, ``due_date``, ``payment_method``, ``payment_status``, ``installment_plan``, ``installment_number``, ``package_applied``, ``package_name``, ``loyalty_discount``, ``tax_invoice``, ``vat_number``, ``finance_contact``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tutoring Invoice |
        """
        center = center or self.generate_tutoring_center()
        student = student or self.generate_tutoring_student(city=center.get("city"))
        lines = []
        count = int(sessions_count) if sessions_count is not None else random.randint(1, 8)
        for _ in range(count):
            session = self.generate_tutoring_session(center=center, student=student)
            lines.append({"description": f"{session.get('subject')} session ({session.get('duration_minutes')} min) - {session.get('session_date')}", "date": session.get("session_date"), "quantity": 1, "unit_price": float(session.get("session_charge", 0)), "line_total": float(session.get("session_charge", 0))})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"tuinv_{secrets.token_hex(5)}",
            "invoice_number": f"TUI-{today.year}-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "grade_level": student.get("grade_level"),
            "parent_name": student.get("parent_name"),
            "parent_phone": student.get("parent_phone"),
            "billing_email": f"billing_{secrets.token_hex(3)}@example.sa",
            "lines": lines,
            "sessions_count": len(lines),
            "billing_period_start": (today - timedelta(days=random.randint(14, 45))).isoformat(),
            "billing_period_end": today.isoformat(),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SIBLING10", "EARLY5", "EXAM15"]),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "installment_plan": random.choice([None, None, "2 months", "3 months", "4 months"]),
            "installment_number": random.choice([None, 1, 2, 3]),
            "package_applied": random.choice([False, False, True]),
            "package_name": student.get("package_type") if random.choice([False, True]) else None,
            "loyalty_discount": student.get("loyalty_discount_percent", 0),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "finance_contact": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for choosing our center", "Payment due within 7 days", "Installment plan active", "Sibling discount applied", "Please include invoice number in transfer"]),
        }
