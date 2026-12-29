import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CodingBootcampDataGenerator:
    """
    Robot Framework library for coding-bootcamp test data: bootcamps, instructors,
    students, cohorts, course modules, projects, enrollments, certificates, demo
    days and invoices.

    All generators are dynamic, reconcile tuition and invoice totals and accept
    optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${bootcamp}= | Generate Coding Bootcamp | city=Riyadh |
    | ${cohort}= | Generate Bootcamp Cohort | track="Web Development" |
    | ${enrollment}= | Generate Bootcamp Enrollment | cohort=${cohort} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TRACKS = ["Web Development", "Data Science", "Mobile Development", "Cybersecurity", "UI/UX Design", "DevOps", "AI Engineering", "Game Development", "Cloud Computing", "QA Automation"]
    FORMATS = ["Full-time", "Part-time", "Evening", "Weekend", "Online", "Hybrid", "Self-paced"]
    LEVELS = ["Beginner", "Beginner", "Intermediate", "Advanced"]
    PROJECT_STACKS = ["JavaScript/React", "Python/Django", "Flutter", "Node.js/Express", "Java/Spring", "Python/Pandas", "Kubernetes", "Unity", "AWS", "Playwright"]
    SCHEDULES = ["Sun-Thu 09:00-17:00", "Mon/Wed/Fri 18:00-21:00", "Sat/Sun 10:00-16:00", "Tue/Thu 19:00-22:00", "Daily 08:00-12:00", "Self-paced online"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    BOOTCAMP_NAMES = ["Code Academy", "Dev Bootcamp", "Tech Rise", "Byte School", "Future Coders", "Stack Academy", "Launchpad Coding", "Digital Craft"]
    PARTNER_COMPANIES = ["Saudi Tech", "Gulf Cloud", "Desert Digital", "Nova Apps", "FinTech Labs", "Vision Software", "DataWorks"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CodingBootcampDataGenerator.FIRST_NAMES)} {random.choice(CodingBootcampDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Coding Bootcamp Tracks")
    def get_coding_bootcamp_tracks(self):
        """Returns supported coding bootcamp tracks.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Coding Bootcamp Tracks |
        """
        return list(self.TRACKS)

    @keyword("Get Coding Bootcamp Formats")
    def get_coding_bootcamp_formats(self):
        """Returns supported bootcamp delivery formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Coding Bootcamp Formats |
        """
        return list(self.FORMATS)

    @keyword("Generate Coding Bootcamp")
    def generate_coding_bootcamp(self, name=None, city=None, status=None, overrides=None):
        """Generates a coding bootcamp with tracks, cohorts, instructors, career services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``bootcamp_id``, ``bootcamp_code``, ``name``, ``founder_name``, ``academic_director``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tracks``, ``formats``, ``instructors_count``, ``classrooms_count``, ``cohorts_per_year``, ``max_cohort_size``, ``full_time_weeks``, ``part_time_weeks``, ``tuition_full_time``, ``tuition_part_time``, ``deposit_amount``, ``scholarship_available``, ``isa_available``, ``career_services``, ``job_guarantee``, ``hiring_partners``, ``online_only``, ``campus_available``, ``student_rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coding Bootcamp |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.BOOTCAMP_NAMES)} {city}"
        record = {
            "bootcamp_id": f"cbc_{secrets.token_hex(4)}",
            "bootcamp_code": f"CBC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "founder_name": self._person(),
            "academic_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"admissions_{secrets.token_hex(3)}@bootcamp.example.sa",
            "website": f"https://www.bootcamp_{secrets.token_hex(2)}.example.sa",
            "tracks": random.sample(self.TRACKS, k=random.randint(3, 7)),
            "formats": random.sample(self.FORMATS, k=random.randint(2, 5)),
            "instructors_count": random.randint(4, 40),
            "classrooms_count": random.randint(2, 12),
            "cohorts_per_year": random.randint(4, 18),
            "max_cohort_size": random.choice([15, 20, 25, 30, 40]),
            "full_time_weeks": random.choice([10, 12, 14, 16, 24]),
            "part_time_weeks": random.choice([16, 20, 24, 28, 36]),
            "tuition_full_time": round(random.uniform(8000, 22000), 2),
            "tuition_part_time": round(random.uniform(6000, 15000), 2),
            "deposit_amount": random.choice([500, 1000, 1500, 2000]),
            "scholarship_available": random.choice([True, True, False]),
            "isa_available": random.choice([False, False, True]),
            "career_services": random.choice([True, True, False]),
            "job_guarantee": random.choice([False, False, True]),
            "hiring_partners": random.sample(self.PARTNER_COMPANIES, k=random.randint(2, 5)),
            "online_only": random.choice([False, False, True]),
            "campus_available": random.choice([True, True, False]),
            "student_rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "enrolling", "full", "maintenance", "closed"]),
            "notes": random.choice(["", "Career support included", "Evening options available", "Hiring partner network", "Scholarships for women in tech"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Instructor")
    def generate_bootcamp_instructor(self, bootcamp=None, name=None, track=None, status=None, overrides=None):
        """Generates a bootcamp instructor profile with track, skills, experience and rating.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``bootcamp_id``, ``bootcamp_name``, ``name``, ``email``, ``phone``, ``track``, ``skills``, ``years_experience``, ``industry_background``, ``certifications``, ``cohorts_taught``, ``students_mentored``, ``office_hours``, ``rating``, ``full_time``, ``bootcamp``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Instructor |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        name = name or self._person()
        track = track or random.choice(bootcamp.get("tracks", self.TRACKS))
        record = {
            "instructor_id": f"cbi_{secrets.token_hex(4)}",
            "instructor_code": f"INS-{random.randint(10000, 99999)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "bootcamp_name": bootcamp.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@instructor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "track": track,
            "skills": random.sample(["JavaScript", "Python", "React", "Node.js", "SQL", "AWS", "Docker", "Kubernetes", "Flutter", "Machine Learning", "Security", "Figma"], k=random.randint(3, 6)),
            "years_experience": random.randint(2, 20),
            "industry_background": random.choice(["FinTech", "E-commerce", "Cloud", "Healthcare", "Gaming", "Consulting", "Telecom"]),
            "certifications": random.sample(["AWS Certified", "Google Cloud", "Scrum Master", "CISSP", "Meta Frontend", "TensorFlow", "Kubernetes CKA"], k=random.randint(1, 3)),
            "cohorts_taught": random.randint(1, 40),
            "students_mentored": random.randint(20, 700),
            "office_hours": random.choice(["Sun/Tue 17:00-19:00", "Mon/Thu 18:00-20:00", "Wed 16:00-18:00", "By appointment"]),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "full_time": random.choice([True, True, False]),
            "bootcamp": bootcamp,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Mentors capstone projects", "Industry guest speaker", "Bilingual", "Career coach"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Student")
    def generate_bootcamp_student(self, bootcamp=None, name=None, track=None, status=None, overrides=None):
        """Generates a bootcamp student profile with track, background, goals and progress.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``student_id``, ``student_code``, ``bootcamp_id``, ``bootcamp_name``, ``name``, ``email``, ``phone``, ``track``, ``background``, ``experience_level``, ``goal``, ``preferred_format``, ``has_laptop``, ``english_level``, ``prior_education``, ``application_date``, ``scholarship_applied``, ``portfolio_url``, ``bootcamp``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Student |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        name = name or self._person()
        track = track or random.choice(bootcamp.get("tracks", self.TRACKS))
        record = {
            "student_id": f"cbd_{secrets.token_hex(4)}",
            "student_code": f"STU-{random.randint(100000, 999999)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "bootcamp_name": bootcamp.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@student.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "track": track,
            "background": random.choice(["Fresh Graduate", "Career Switcher", "High School Graduate", "Working Professional", "Freelancer", "Bootcamp Repeater"]),
            "experience_level": random.choice(["None", "Beginner", "Some coding", "Intermediate"]),
            "goal": random.choice(["Get first tech job", "Switch career", "Promotion", "Freelance work", "Startup", "Upskill"]),
            "preferred_format": random.choice(bootcamp.get("formats", self.FORMATS)),
            "has_laptop": random.choice([True, True, True, False]),
            "english_level": random.choice(["Basic", "Intermediate", "Advanced", "Native"]),
            "prior_education": random.choice(["Bachelor's", "Diploma", "Master's", "High School", "Self-taught"]),
            "application_date": (self._now().date() - timedelta(days=random.randint(1, 180))).isoformat(),
            "scholarship_applied": random.choice([True, False]),
            "portfolio_url": f"https://portfolio.example.sa/{name.lower().replace(' ', '-')}-{random.randint(10, 99)}",
            "bootcamp": bootcamp,
            "status": status or random.choice(["applicant", "accepted", "enrolled", "active", "graduated", "withdrawn", "inactive"]),
            "notes": random.choice(["", "Needs laptop loan", "Strong motivation", "Career switcher", "Interested in scholarship"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Cohort")
    def generate_bootcamp_cohort(self, bootcamp=None, track=None, format=None, instructor=None, start_date=None, capacity=None, status=None, overrides=None):
        """Generates a cohort with track, format, schedule, instructor, capacity, dates and price.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``format`` (default ``None``): Optional screening format override.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cohort_id``, ``cohort_code``, ``bootcamp_id``, ``bootcamp_name``, ``track``, ``format``, ``level``, ``lead_instructor_id``, ``lead_instructor_name``, ``start_date``, ``end_date``, ``weeks``, ``schedule``, ``hours_per_week``, ``total_hours``, ``capacity``, ``enrolled_count``, ``seats_available``, ``tuition_fee``, ``early_bird_discount_percent``, ``campus``, ``demo_day_date``, ``bootcamp``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Cohort |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        track = track or random.choice(bootcamp.get("tracks", self.TRACKS))
        format = format or random.choice(bootcamp.get("formats", self.FORMATS))
        instructor = instructor or self.generate_bootcamp_instructor(bootcamp=bootcamp, track=track)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(1, 21))
        weeks = int(bootcamp.get("full_time_weeks", 12) or 12) if format in ("Full-time", "Hybrid") else int(bootcamp.get("part_time_weeks", 24) or 24)
        cap = int(capacity) if capacity is not None else int(bootcamp.get("max_cohort_size", 25) or 25)
        enrolled = random.randint(0, cap)
        tuition = float(bootcamp.get("tuition_full_time", 12000.0)) if format in ("Full-time", "Hybrid") else float(bootcamp.get("tuition_part_time", 9000.0))
        hours_per_week = random.choice([15, 20, 25, 30, 40])
        record = {
            "cohort_id": f"cbh_{secrets.token_hex(4)}",
            "cohort_code": f"{track[:3].upper()}-{day.strftime('%Y%m')}-{random.randint(10, 99)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "bootcamp_name": bootcamp.get("name"),
            "track": track,
            "format": format,
            "level": random.choice(self.LEVELS),
            "lead_instructor_id": instructor.get("instructor_id"),
            "lead_instructor_name": instructor.get("name"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=weeks * 7)).isoformat(),
            "weeks": weeks,
            "schedule": random.choice(self.SCHEDULES),
            "hours_per_week": hours_per_week,
            "total_hours": weeks * hours_per_week,
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "tuition_fee": tuition,
            "early_bird_discount_percent": random.choice([0, 5, 10, 15]),
            "campus": random.choice(["Main Campus", "Downtown Campus", "Online", "Hybrid"]),
            "demo_day_date": (day + timedelta(days=weeks * 7 + 3)).isoformat(),
            "bootcamp": bootcamp,
            "instructor": instructor,
            "currency": bootcamp.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Evening schedule", "Hybrid delivery", "Demo day included", "Career week included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Course Module")
    def generate_bootcamp_course_module(self, bootcamp=None, cohort=None, title=None, week=None, hours=None, status=None, overrides=None):
        """Generates a course module with week number, topics, hours and delivery mode.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``cohort`` (default ``None``): Optional cohort value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``week`` (default ``None``): Optional week value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``module_id``, ``module_code``, ``bootcamp_id``, ``cohort_id``, ``title``, ``week``, ``track``, ``hours``, ``delivery_mode``, ``topics``, ``instructor_name``, ``assignments_count``, ``project_based``, ``live_sessions``, ``materials_url``, ``bootcamp``, ``cohort``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Course Module |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        cohort = cohort or self.generate_bootcamp_cohort(bootcamp=bootcamp)
        week_number = int(week) if week is not None else random.randint(1, int(cohort.get("weeks", 12) or 12))
        module_hours = int(hours) if hours is not None else random.choice([8, 12, 16, 20, 24])
        track = cohort.get("track", "Web Development")
        default_title = {
            "Web Development": "Frontend & Backend",
            "Data Science": "Data Analysis & ML",
            "Mobile Development": "Flutter & Native",
            "Cybersecurity": "Security Operations",
            "UI/UX Design": "Design Systems",
            "DevOps": "CI/CD & Cloud",
            "AI Engineering": "LLMs & ML Ops",
            "Game Development": "Gameplay Programming",
            "Cloud Computing": "Cloud Architecture",
            "QA Automation": "Test Automation",
        }.get(track, "Core Module")
        record = {
            "module_id": f"cbm_{secrets.token_hex(4)}",
            "module_code": f"{track[:3].upper()}-M{week_number:02d}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "cohort_id": cohort.get("cohort_id"),
            "title": title or f"Week {week_number}: {default_title}",
            "week": week_number,
            "track": track,
            "hours": module_hours,
            "delivery_mode": random.choice(["Live online", "In person", "Recorded", "Workshop", "Project week"]),
            "topics": random.sample(["Git", "APIs", "Testing", "Databases", "Architecture", "Security", "Deployment", "Teamwork", "Code Review", "Performance"], k=random.randint(3, 6)),
            "instructor_name": cohort.get("lead_instructor_name"),
            "assignments_count": random.randint(1, 5),
            "project_based": random.choice([True, True, False]),
            "live_sessions": random.randint(1, 5),
            "materials_url": f"https://learn.bootcamp.example/{secrets.token_hex(3)}",
            "bootcamp": bootcamp,
            "cohort": cohort,
            "status": status or random.choice(["scheduled", "open", "in_progress", "completed", "completed", "updated"]),
            "notes": random.choice(["", "Includes lab exercises", "Final project starts", "Peer review week", "Guest speaker session"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Project")
    def generate_bootcamp_project(self, bootcamp=None, student=None, cohort=None, title=None, stack=None, status=None, overrides=None):
        """Generates a capstone/student project with stack, sprint, grade and repository metadata.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``cohort`` (default ``None``): Optional cohort value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``stack`` (default ``None``): Optional stack value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``bootcamp_id``, ``cohort_id``, ``student_id``, ``student_name``, ``title``, ``stack``, ``project_type``, ``sprint``, ``team_size``, ``description``, ``repo_url``, ``demo_url``, ``start_date``, ``due_date``, ``git_commits``, ``tests_count``, ``deployed``, ``grade``, ``score``, ``instructor_feedback``, ``bootcamp``, ``student``, ``cohort``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Project |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        cohort = cohort or self.generate_bootcamp_cohort(bootcamp=bootcamp)
        student = student or self.generate_bootcamp_student(bootcamp=bootcamp, track=cohort.get("track"))
        stack = stack or random.choice(self.PROJECT_STACKS)
        record = {
            "project_id": f"cbp_{secrets.token_hex(4)}",
            "project_code": f"PRJ-{random.randint(100000, 999999)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "cohort_id": cohort.get("cohort_id"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "title": title or f"{stack} {random.choice(['Dashboard', 'Marketplace', 'API', 'Mobile App', 'Chat App', 'Portfolio'])}",
            "stack": stack,
            "project_type": random.choice(["Capstone", "Group Project", "Mini Project", "Hackathon", "Portfolio"]),
            "sprint": random.randint(1, 4),
            "team_size": random.randint(1, 5),
            "description": random.choice(["Full-stack application with authentication", "Data pipeline and visualization", "Mobile app with offline support", "Automated test suite", "Cloud-deployed web service"]),
            "repo_url": f"https://github.com/bootcamp/{secrets.token_hex(3)}",
            "demo_url": f"https://demo.bootcamp.example/{secrets.token_hex(3)}",
            "start_date": self._date_from_days(-random.randint(1, 60)).isoformat(),
            "due_date": self._date_from_days(random.randint(1, 30)).isoformat(),
            "git_commits": random.randint(5, 180),
            "tests_count": random.randint(0, 120),
            "deployed": random.choice([True, True, False]),
            "grade": random.choice(["A", "A-", "B+", "B", "B-", "C+", "Pass", "Pending"]),
            "score": round(random.uniform(55, 100), 1),
            "instructor_feedback": random.choice(["Great architecture", "Needs more tests", "Strong UX", "Clean code", "Good documentation"]),
            "bootcamp": bootcamp,
            "student": student,
            "cohort": cohort,
            "status": status or random.choice(["proposed", "in_progress", "in_progress", "submitted", "reviewed", "completed", "needs_revision"]),
            "notes": random.choice(["", "Demo day candidate", "Team lead", "Open source repo", "Needs deployment fix"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Enrollment")
    def generate_bootcamp_enrollment(self, bootcamp=None, cohort=None, student=None, status=None, overrides=None):
        """Generates an enrollment with tuition, discount, deposit, VAT, paid amount and balance.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``cohort`` (default ``None``): Optional cohort value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_code``, ``bootcamp_id``, ``cohort_id``, ``cohort_code``, ``track``, ``format``, ``student_id``, ``student_name``, ``enrollment_date``, ``start_date``, ``end_date``, ``tuition_fee``, ``early_bird_discount_percent``, ``scholarship_discount_percent``, ``discount_percent``, ``discount_amount``, ``subtotal``, ``vat_amount``, ``total``, ``deposit``, ``amount_paid``, ``balance_due``, ``payment_plan``, ``payment_method``, ``laptop_loan``, ``career_services_included``, ``bootcamp``, ``cohort``, ``student``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Enrollment |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        cohort = cohort or self.generate_bootcamp_cohort(bootcamp=bootcamp)
        student = student or self.generate_bootcamp_student(bootcamp=bootcamp, track=cohort.get("track"))
        tuition = float(cohort.get("tuition_fee", 12000.0))
        early_pct = float(cohort.get("early_bird_discount_percent", 0) or 0)
        scholarship_pct = random.choice([0, 0, 10, 20, 25]) if student.get("scholarship_applied") else 0
        discount_pct = min(100.0, early_pct + scholarship_pct)
        discount = round(tuition * discount_pct / 100.0, 2)
        taxable = round(tuition - discount, 2)
        vat = round(taxable * 0.15, 2)
        total = round(taxable + vat, 2)
        deposit = float(bootcamp.get("deposit_amount", 1000.0))
        paid = round(min(total, deposit if (status or "") in ("enrolled", "pending") else random.choice([deposit, total * 0.5, total])))
        if (status or "") == "completed":
            paid = total
        record = {
            "enrollment_id": f"cbe_{secrets.token_hex(4)}",
            "enrollment_code": f"ENR-{random.randint(100000, 999999)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "cohort_id": cohort.get("cohort_id"),
            "cohort_code": cohort.get("cohort_code"),
            "track": cohort.get("track"),
            "format": cohort.get("format"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "enrollment_date": self._now().date().isoformat(),
            "start_date": cohort.get("start_date"),
            "end_date": cohort.get("end_date"),
            "tuition_fee": tuition,
            "early_bird_discount_percent": early_pct,
            "scholarship_discount_percent": scholarship_pct,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "subtotal": taxable,
            "vat_amount": vat,
            "total": total,
            "deposit": deposit,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "payment_plan": random.choice(["Full payment", "Two installments", "Three installments", "Monthly", "ISA"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Installments"]),
            "laptop_loan": not bool(student.get("has_laptop", True)),
            "career_services_included": bool(bootcamp.get("career_services", True)),
            "bootcamp": bootcamp,
            "cohort": cohort,
            "student": student,
            "currency": bootcamp.get("currency", "SAR"),
            "status": status or random.choice(["pending", "confirmed", "enrolled", "enrolled", "active", "withdrawn", "completed"]),
            "notes": random.choice(["", "Scholarship approved", "Payment plan active", "Early bird discount applied", "Laptop loan requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Certificate")
    def generate_bootcamp_certificate(self, bootcamp=None, student=None, cohort=None, status=None, overrides=None):
        """Generates a graduation certificate with track, grade, credential URL and verification.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``cohort`` (default ``None``): Optional cohort value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``bootcamp_id``, ``bootcamp_name``, ``cohort_id``, ``student_id``, ``student_name``, ``track``, ``format``, ``issue_date``, ``completion_date``, ``total_hours``, ``final_score``, ``grade``, ``attendance_percent``, ``capstone_project``, ``credential_url``, ``qr_code``, ``signed_by``, ``signature_title``, ``bootcamp``, ``student``, ``cohort``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Certificate |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        cohort = cohort or self.generate_bootcamp_cohort(bootcamp=bootcamp)
        student = student or self.generate_bootcamp_student(bootcamp=bootcamp, track=cohort.get("track"))
        day = self._now().date()
        final_score = round(random.uniform(65, 100), 1)
        record = {
            "certificate_id": f"cbz_{secrets.token_hex(4)}",
            "certificate_number": f"CERT-{day.year}-{random.randint(100000, 999999)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "bootcamp_name": bootcamp.get("name"),
            "cohort_id": cohort.get("cohort_id"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "track": cohort.get("track"),
            "format": cohort.get("format"),
            "issue_date": day.isoformat(),
            "completion_date": (day - timedelta(days=random.randint(0, 10))).isoformat(),
            "total_hours": cohort.get("total_hours"),
            "final_score": final_score,
            "grade": "Distinction" if final_score >= 90 else ("Merit" if final_score >= 80 else ("Pass" if final_score >= 70 else "Complete")),
            "attendance_percent": round(random.uniform(75, 100), 1),
            "capstone_project": random.choice(["Completed", "Completed with distinction", "Submitted", "Portfolio approved"]),
            "credential_url": f"https://verify.bootcamp.example/cert/{secrets.token_hex(6)}",
            "qr_code": f"CERT-{secrets.token_hex(6).upper()}",
            "signed_by": self._person(),
            "signature_title": random.choice(["Academic Director", "Career Services Lead", "Program Director"]),
            "bootcamp": bootcamp,
            "student": student,
            "cohort": cohort,
            "status": status or random.choice(["issued", "issued", "issued", "pending", "revoked", "replaced"]),
            "notes": random.choice(["", "Transcript attached", "LinkedIn credential available", "Employer verified", "Printed copy requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bootcamp Demo Day")
    def generate_bootcamp_demo_day(self, bootcamp=None, cohort=None, start_date=None, capacity=None, status=None, overrides=None):
        """Generates a demo day event with schedule, venue, presenters, partners and capacity.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``cohort`` (default ``None``): Optional cohort value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``demo_day_id``, ``event_code``, ``bootcamp_id``, ``cohort_id``, ``cohort_code``, ``title``, ``date``, ``start_time``, ``duration_hours``, ``venue``, ``capacity``, ``registered_count``, ``projects_presented``, ``presenters_count``, ``hiring_partners``, ``judges``, ``prizes``, ``job_interviews_on_site``, ``bootcamp``, ``cohort``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bootcamp Demo Day |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        cohort = cohort or self.generate_bootcamp_cohort(bootcamp=bootcamp)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(1, 30))
        cap = int(capacity) if capacity is not None else random.randint(80, 300)
        record = {
            "demo_day_id": f"cbu_{secrets.token_hex(4)}",
            "event_code": f"DEMO-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "cohort_id": cohort.get("cohort_id"),
            "cohort_code": cohort.get("cohort_code"),
            "title": f"{cohort.get('track', 'Coding')} Demo Day",
            "date": day.isoformat(),
            "start_time": random.choice(["10:00", "11:00", "14:00", "16:00", "17:00"]),
            "duration_hours": random.choice([2, 3, 4]),
            "venue": random.choice(["Main Campus", "Innovation Hub", "Hotel Ballroom", "Online", "Partner Office"]),
            "capacity": cap,
            "registered_count": random.randint(20, cap),
            "projects_presented": random.randint(8, 30),
            "presenters_count": random.randint(10, 60),
            "hiring_partners": random.sample(self.PARTNER_COMPANIES, k=random.randint(2, 5)),
            "judges": random.sample(["CTO", "Engineering Manager", "Talent Acquisition", "Product Lead", "Investor"], k=random.randint(2, 4)),
            "prizes": random.choice(["Best Project", "People's Choice", "Best UX", "Best Use of AI", "Top 3 Teams"]),
            "job_interviews_on_site": random.choice([True, True, False]),
            "bootcamp": bootcamp,
            "cohort": cohort,
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Employers attending", "Live stream available", "Networking reception", "Bring CV copies"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coding Bootcamp Invoice")
    def generate_coding_bootcamp_invoice(self, bootcamp=None, enrollment=None, certificate_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled bootcamp invoice from enrollments and optional fees.

        Arguments:
        - ``bootcamp`` (default ``None``): Optional bootcamp value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``certificate_fee`` (default ``None``): Optional certificate fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``bootcamp_id``, ``bootcamp_name``, ``enrollment_id``, ``student_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``bootcamp``, ``enrollment``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coding Bootcamp Invoice |
        """
        bootcamp = bootcamp or self.generate_coding_bootcamp()
        items = []
        if enrollment:
            items.append({"description": f"{enrollment.get('track', 'Bootcamp')} - {enrollment.get('format', '')}", "quantity": 1, "unit_price": float(enrollment.get("tuition_fee", 0.0))})
            if float(enrollment.get("scholarship_discount_percent", 0) or 0) > 0:
                items.append({"description": f"Scholarship discount ({enrollment.get('scholarship_discount_percent')}%)", "quantity": 1, "unit_price": -round(float(enrollment.get("tuition_fee", 0.0)) * float(enrollment.get("scholarship_discount_percent", 0)) / 100.0, 2)})
        if certificate_fee:
            items.append({"description": "Certificate issuance", "quantity": 1, "unit_price": float(certificate_fee)})
        if not items:
            items.append({"description": "Coding bootcamp tuition", "quantity": 1, "unit_price": float(bootcamp.get("tuition_full_time", 12000.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else 0.0
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cbf_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CBC-{random.randint(100000, 999999)}",
            "bootcamp_id": bootcamp.get("bootcamp_id"),
            "bootcamp_name": bootcamp.get("name"),
            "enrollment_id": enrollment.get("enrollment_id") if enrollment else None,
            "student_name": enrollment.get("student_name") if enrollment else None,
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": bootcamp.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Installments"]),
            "bootcamp": bootcamp,
            "enrollment": enrollment,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Scholarship applied", "Payment plan approved"]),
        }
        return self._merge_overrides(record, overrides)
