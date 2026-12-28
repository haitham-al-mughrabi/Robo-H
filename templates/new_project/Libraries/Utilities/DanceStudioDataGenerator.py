import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DanceStudioDataGenerator:
    """
    Robot Framework library for dance-studio test data: dance styles, instructors,
    dancers, classes, enrollments, recitals, competitions and costumes.

    Examples:
    | ${class}= | Generate Dance Class | style="Salsa" |
    | ${dancer}= | Generate Dancer Profile | age=10 |
    | ${recital}= | Generate Dance Recital |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STYLES = ["Ballet", "Contemporary", "Hip-Hop", "Jazz", "Tap", "Salsa", "Bachata", "Belly Dance", "Ballroom", "Latin", "Street Dance", "K-Pop", "Breaking", "Flamenco", "Folk Dance", "Zumba"]
    LEVELS = ["Tiny Tots", "Kids Beginner", "Kids Intermediate", "Teen Beginner", "Teen Intermediate", "Adult Beginner", "Intermediate", "Advanced", "Competition Team", "Open Level", "Private"]
    DANCE_ROOMS = ["Studio A", "Studio B", "Main Hall", "Mirror Room", "Black Box", "Outdoor Stage", "Online"]
    RECITAL_THEMES = ["Around the World", "Once Upon a Time", "Colors of Dance", "Winter Wonderland", "Cinema Nights", "Rhythms of Arabia", "Elements", "Dream Big", "Festival of Dance"]
    STATUSES = ["scheduled", "scheduled", "open", "confirmed", "full", "in_progress", "completed", "completed", "cancelled"]
    COSTUME_SIZES = ["XS", "S", "M", "L", "XL", "XXL", "Kids 4", "Kids 6", "Kids 8", "Kids 10", "Kids 12", "Custom"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Mariam"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    DANCER_NAMES = ["Lina", "Omar", "Sara", "Ziad", "Hana", "Yousef", "Jana", "Ali", "Maya", "Adam", "Noor", "Faris"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DanceStudioDataGenerator.FIRST_NAMES)} {random.choice(DanceStudioDataGenerator.LAST_NAMES)}"

    @keyword("Get Dance Styles")
    def get_dance_styles(self):
        """Returns supported dance styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dance Styles |
        """
        return list(self.STYLES)

    @keyword("Get Dance Levels")
    def get_dance_levels(self):
        """Returns supported class levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dance Levels |
        """
        return list(self.LEVELS)

    @keyword("Generate Dance Instructor")
    def generate_dance_instructor(self, name=None, style=None, experience_years=None, city=None, status=None):
        """Generates a dance instructor with styles, certifications, rates and availability.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``employee_number``, ``name``, ``primary_style``, ``styles``, ``experience_years``, ``teaching_years``, ``certifications``, ``specialties``, ``city``, ``phone``, ``email``, ``hourly_rate``, ``private_rate``, ``currency``, ``availability``, ``languages``, ``rating``, ``students_count``, ``performance_background``, ``status``.

        Example:
        | ${result}= | Generate Dance Instructor |
        """
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        years = int(experience_years) if experience_years is not None else random.randint(1, 25)
        name = name or self._person()
        return {
            "instructor_id": f"din_{secrets.token_hex(4)}",
            "employee_number": f"DI-{random.randint(1000, 9999)}",
            "name": name,
            "primary_style": style,
            "styles": list(dict.fromkeys([style] + random.sample(self.STYLES, k=random.randint(1, 3)))),
            "experience_years": years,
            "teaching_years": max(0, years - random.randint(0, 4)),
            "certifications": random.sample(["Dance Teacher Diploma", "Royal Academy of Dance", "ISTD", "First Aid/CPR", "Kids Dance Specialist", "Safeguarding", "Choreography Certificate"], k=random.randint(1, 4)),
            "specialties": random.sample(["Kids", "Teens", "Adults", "Competition Prep", "Choreography", "Stretch & Conditioning", "Stage Performance", "Exam Prep"], k=random.randint(1, 3)),
            "city": city or random.choice(self.CITIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"dance_{secrets.token_hex(3)}@example.sa",
            "hourly_rate": round(random.uniform(120, 650), 2),
            "private_rate": round(random.uniform(250, 1200), 2),
            "currency": "SAR",
            "availability": random.choice(["available", "available", "busy", "on_tour", "on_leave"]),
            "languages": random.sample(["Arabic", "English", "French", "Spanish"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "students_count": random.randint(10, 500),
            "performance_background": random.choice(["Stage Performer", "Competition Dancer", "Musical Theatre", "Commercial Dance", "Ballet Company", "Freelance"]),
            "status": status or random.choice(["active", "active", "active", "part_time", "guest", "inactive"]),
        }

    @keyword("Generate Dancer Profile")
    def generate_dancer_profile(self, name=None, age=None, style=None, level=None, city=None, status=None):
        """Generates a dancer/student profile with age group, style, level, guardian and goals.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dancer_id``, ``student_number``, ``name``, ``age``, ``age_group``, ``gender``, ``primary_style``, ``styles``, ``level``, ``join_date``, ``months_training``, ``classes_per_week``, ``shoe_size``, ``guardian_name``, ``guardian_phone``, ``phone``, ``email``, ``city``, ``exam_taken``, ``competition_team``, ``recital_participation``, ``goals``, ``medical_notes``, ``photo_consent``, ``status``.

        Example:
        | ${result}= | Generate Dancer Profile |
        """
        age = int(age) if age is not None else random.choice([4, 5, 6, 8, 10, 12, 14, 16, 18, 22, 28, 35, 45, 55])
        name = name or f"{random.choice(self.DANCER_NAMES)} {random.choice(self.LAST_NAMES)}"
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        level = level or ("Tiny Tots" if age < 5 else ("Kids Beginner" if age < 10 else ("Teen Beginner" if age < 16 else "Adult Beginner")))
        if level not in self.LEVELS:
            level = "Open Level"
        joined = date.today() - timedelta(days=random.randint(7, 1500))
        return {
            "dancer_id": f"dnc_{secrets.token_hex(4)}",
            "student_number": f"DS-{random.randint(100000, 999999)}",
            "name": name,
            "age": age,
            "age_group": "Tiny Tots" if age < 5 else ("Kids" if age < 10 else ("Teen" if age < 18 else "Adult")),
            "gender": random.choice(["male", "female", "female"]),
            "primary_style": style,
            "styles": list(dict.fromkeys([style] + random.sample(self.STYLES, k=random.randint(0, 2)))),
            "level": level,
            "join_date": joined.isoformat(),
            "months_training": round((date.today() - joined).days / 30.0, 1),
            "classes_per_week": random.choice([1, 2, 2, 3, 3, 4]),
            "shoe_size": random.choice(["Kids 10", "Kids 12", "Kids 1", "EU 35", "EU 36", "EU 37", "EU 38", "EU 39", "EU 40", "EU 41", "EU 42", "EU 43"]),
            "guardian_name": self._person() if age < 18 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 18 else None,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"dancer_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "exam_taken": random.choice(["None", "Grade 1", "Grade 2", "Grade 3", "Grade 4", "Grade 5"]),
            "competition_team": level == "Competition Team" or random.choice([False, False, False, True]),
            "recital_participation": random.choice([True, True, False]),
            "goals": random.sample(["Fun", "Fitness", "Flexibility", "Stage confidence", "Competition", "Exam", "Social", "Posture"], k=random.randint(1, 2)),
            "medical_notes": random.choice(["None", "None", "Mild asthma", "Previous ankle sprain", "Knee sensitivity"]),
            "photo_consent": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "trial", "paused", "inactive", "graduated"]),
        }

    @keyword("Generate Dance Class")
    def generate_dance_class(self, name=None, style=None, level=None, instructor=None, days_from_now=None, duration_minutes=None, status=None):
        """Generates a dance class with style, level, instructor, schedule, capacity and fee.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``name``, ``style``, ``level``, ``instructor_id``, ``instructor_name``, ``day_of_week``, ``class_date``, ``start_time``, ``duration_minutes``, ``studio_room``, ``capacity``, ``enrolled``, ``spots_available``, ``waitlist``, ``age_group``, ``price_per_month``, ``drop_in_price``, ``currency``, ``dress_code``, ``shoes_required``, ``recital_participation``, ``term``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Class |
        """
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        level = level or random.choice(self.LEVELS)
        if level not in self.LEVELS:
            level = "Open Level"
        instructor = instructor or self.generate_dance_instructor(style=style)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        start_hour = random.choice([10, 11, 16, 17, 18, 19, 20])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 60, 75, 90])
        cap = random.choice([8, 10, 12, 15, 18, 20, 25])
        enrolled = random.randint(0, cap)
        return {
            "class_id": f"dcl_{secrets.token_hex(4)}",
            "class_code": f"DC-{random.randint(1000, 9999)}",
            "name": name or f"{level} {style}",
            "style": style,
            "level": level,
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "day_of_week": day.strftime("%A"),
            "class_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "studio_room": random.choice(self.DANCE_ROOMS),
            "capacity": cap,
            "enrolled": enrolled,
            "spots_available": cap - enrolled,
            "waitlist": random.randint(0, 5),
            "age_group": "3-5" if "Tiny" in level else ("6-9" if "Kids" in level else ("10-17" if "Teen" in level else ("Adults" if "Adult" in level else "All Ages"))),
            "price_per_month": round(random.uniform(150, 650), 2),
            "drop_in_price": round(random.uniform(35, 120), 2),
            "currency": "SAR",
            "dress_code": random.choice(["Leotard & tights", "Comfortable clothes", "Knee pads", "Jazz shoes", "Barefoot", "Character shoes", "Hip-hop sneakers"]),
            "shoes_required": random.choice(["Ballet flats", "Jazz shoes", "Tap shoes", "Hip-hop sneakers", "Barefoot", "Character shoes"]),
            "recital_participation": random.choice([True, False]),
            "term": random.choice(["Term 1", "Term 2", "Term 3", "Summer Camp", "Workshop"]),
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Hair must be tied back", "No jewelry", "Bring water bottle", "Parent viewing day at end of month"]),
        }

    @keyword("Generate Dance Enrollment")
    def generate_dance_enrollment(self, dancer=None, dance_class=None, start_days_ago=None, status=None):
        """Generates a dance enrollment with plan, start/end dates, fees, discount and attendance.

        Arguments:
        - ``dancer`` (default ``None``): Optional dancer value; the default or a generated value is used when omitted.
        - ``dance_class`` (default ``None``): Optional dance class value; the default or a generated value is used when omitted.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_number``, ``dancer_id``, ``dancer_name``, ``age``, ``class_id``, ``class_name``, ``style``, ``instructor_name``, ``plan``, ``duration_months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``discount_amount``, ``amount_paid``, ``currency``, ``payment_status``, ``start_date``, ``end_date``, ``days_until_expiry``, ``classes_attended``, ``attendance_percent``, ``recital_fee_included``, ``costume_fee_paid``, ``auto_renew``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Enrollment |
        """
        dancer = dancer or self.generate_dancer_profile()
        dance_class = dance_class or self.generate_dance_class(style=dancer.get("primary_style"), level=dancer.get("level"))
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 120))
        months = random.choice([1, 1, 3, 6, 12])
        end = start + timedelta(days=months * 30)
        monthly = float(dance_class.get("price_per_month", 300))
        discount_pct = random.choice([0, 0, 5, 10, 15])
        discount = round(monthly * months * discount_pct / 100.0, 2)
        total = round(monthly * months - discount, 2)
        days_left = (end - date.today()).days
        return {
            "enrollment_id": f"denr_{secrets.token_hex(4)}",
            "enrollment_number": f"EN-{date.today().year}-{random.randint(10000, 99999)}",
            "dancer_id": dancer.get("dancer_id"),
            "dancer_name": dancer.get("name"),
            "age": dancer.get("age"),
            "class_id": dance_class.get("class_id"),
            "class_name": dance_class.get("name"),
            "style": dance_class.get("style"),
            "instructor_name": dance_class.get("instructor_name"),
            "plan": f"{months}-Month Enrollment" if months > 1 else "Monthly",
            "duration_months": months,
            "monthly_fee": monthly,
            "total_fee": total,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "amount_paid": round(total if random.choice([True, True, False]) else total * 0.5, 2),
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "partial", "pending", "overdue"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": days_left,
            "classes_attended": random.randint(0, 50),
            "attendance_percent": round(random.uniform(65, 100), 1),
            "recital_fee_included": random.choice([True, False]),
            "costume_fee_paid": random.choice([True, False]),
            "auto_renew": random.choice([True, True, False]),
            "status": status or ("active" if days_left >= 0 else random.choice(["expired", "completed", "cancelled", "paused"])),
            "notes": random.choice(["", "Sibling discount applied", "Trial class converted", "Parent requested Wednesday class", "Competition team member"]),
        }

    @keyword("Generate Dance Recital")
    def generate_dance_recital(self, name=None, theme=None, venue=None, days_ahead=None, status=None):
        """Generates a dance recital with venue, dates, theme, classes, tickets and rehearsals.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``theme`` (default ``None``): Optional theme value; the default or a generated value is used when omitted.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``recital_id``, ``recital_code``, ``name``, ``theme``, ``venue``, ``city``, ``recital_date``, ``show_time``, ``doors_open_time``, ``duration_minutes``, ``show_count``, ``classes_participating``, ``dancers_participating``, ``choreographers``, ``capacity``, ``tickets_sold``, ``tickets_available``, ``ticket_price_adult``, ``ticket_price_child``, ``currency``, ``dress_rehearsal_date``, ``dress_rehearsal_time``, ``costumes_count``, ``live_stream``, ``photographer``, ``program_printed``, ``award_ceremony``, ``budget``, ``sponsors``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Recital |
        """
        theme = theme or random.choice(self.RECITAL_THEMES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([7, 14, 30, 45, 60, 90]))
        venue = venue or random.choice(["King Fahd Cultural Center", "Riyadh Theater", "Jeddah Cultural Hall", "Dammam Arts Center", "School Auditorium", "Hotel Ballroom"])
        capacity = random.choice([200, 350, 500, 800, 1200])
        sold = int(capacity * random.uniform(0.35, 1.0))
        return {
            "recital_id": f"drc_{secrets.token_hex(4)}",
            "recital_code": f"REC-{day.year}-{random.randint(100, 999)}",
            "name": name or f"{theme} {day.year} Dance Recital",
            "theme": theme,
            "venue": venue,
            "city": random.choice(self.CITIES),
            "recital_date": day.isoformat(),
            "show_time": random.choice(["16:00", "17:00", "18:00", "19:00", "19:30"]),
            "doors_open_time": random.choice(["15:30", "16:30", "17:30", "18:30"]),
            "duration_minutes": random.randint(60, 150),
            "show_count": random.choice([1, 1, 2]),
            "classes_participating": random.randint(3, 25),
            "dancers_participating": random.randint(20, 250),
            "choreographers": [self._person() for _ in range(random.randint(1, 4))],
            "capacity": capacity,
            "tickets_sold": sold,
            "tickets_available": capacity - sold,
            "ticket_price_adult": round(random.uniform(40, 150), 2),
            "ticket_price_child": round(random.uniform(20, 90), 2),
            "currency": "SAR",
            "dress_rehearsal_date": (day - timedelta(days=random.choice([1, 2, 3]))).isoformat(),
            "dress_rehearsal_time": random.choice(["15:00", "16:00", "17:00", "18:00"]),
            "costumes_count": random.randint(10, 120),
            "live_stream": random.choice([True, False]),
            "photographer": random.choice([True, True, False]),
            "program_printed": random.choice([True, False]),
            "award_ceremony": random.choice([True, False]),
            "budget": round(random.uniform(10000, 180000), 2),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Motors", "Dance Wear Co.", "Local Cafe", "None"], k=random.randint(0, 2)),
            "status": status or random.choice(["planning", "planning", "rehearsals", "tickets_on_sale", "tickets_on_sale", "sold_out", "completed", "cancelled"]),
            "notes": random.choice(["", "All dancers must arrive 2 hours early", "Parents backstage passes", "DVD available for pre-order"]),
        }

    @keyword("Generate Dance Competition")
    def generate_dance_competition(self, name=None, style=None, days_ahead=None, city=None, status=None):
        """Generates a dance competition with categories, age groups, entry fees and schedule.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``competition_id``, ``competition_code``, ``name``, ``style``, ``venue``, ``city``, ``date_start``, ``date_end``, ``registration_deadline``, ``categories``, ``age_groups``, ``levels``, ``participants_registered``, ``participants_capacity``, ``clubs_represented``, ``entry_fee_solo``, ``entry_fee_group``, ``spectator_ticket``, ``prize_pool``, ``currency``, ``adjudicators``, ``awards``, ``music_submission_deadline``, ``backstage_rules``, ``live_stream``, ``organizer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Competition |
        """
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([-14, 7, 14, 30, 60, 90]))
        city = city or random.choice(self.CITIES)
        participants = random.randint(20, 600)
        return {
            "competition_id": f"dcmp_{secrets.token_hex(4)}",
            "competition_code": f"COMP-{day.year}-{random.randint(100, 999)}",
            "name": name or f"{city} {random.choice(['Open', 'National', 'Youth', 'Schools', 'Club', 'Championship'])} {style} Competition {day.year}",
            "style": style,
            "venue": random.choice(["Riyadh Theater", "Jeddah Cultural Hall", "Dammam Arts Center", "University Auditorium", "Convention Center"]),
            "city": city,
            "date_start": day.isoformat(),
            "date_end": (day + timedelta(days=random.choice([0, 1, 2]))).isoformat(),
            "registration_deadline": (day - timedelta(days=random.choice([7, 14, 21, 30]))).isoformat(),
            "categories": random.sample(["Solo", "Duet", "Trio", "Small Group", "Large Group", "Formation", "Improv"], k=random.randint(2, 5)),
            "age_groups": random.sample(["Mini 4-6", "Kids 7-9", "Junior 10-12", "Teen 13-17", "Senior 18+", "Open"], k=random.randint(2, 5)),
            "levels": random.sample(["Novice", "Intermediate", "Advanced", "Elite", "Professional"], k=random.randint(2, 4)),
            "participants_registered": participants,
            "participants_capacity": int(participants * random.uniform(1.05, 1.4)),
            "clubs_represented": random.randint(2, 30),
            "entry_fee_solo": round(random.uniform(80, 300), 2),
            "entry_fee_group": round(random.uniform(150, 650), 2),
            "spectator_ticket": round(random.uniform(0, 80), 2),
            "prize_pool": round(random.uniform(5000, 120000), 2),
            "currency": "SAR",
            "adjudicators": [self._person() for _ in range(random.randint(2, 5))],
            "awards": random.sample(["Gold/Silver/Bronze", "High Score Trophy", "Best Choreography", "Best Costume", "Judges' Choice", "Scholarship", "Cash Prize"], k=random.randint(2, 5)),
            "music_submission_deadline": (day - timedelta(days=random.choice([3, 5, 7]))).isoformat(),
            "backstage_rules": random.choice(["Numbered bibs required", "No parents backstage", "Warm-up area limited", "Arrive 90 minutes before call"]),
            "live_stream": random.choice([True, False]),
            "organizer": random.choice(["Saudi Dance Federation", "Local Dance Studio", "School Sports Authority", "Events Company", "International Dance Council"]),
            "status": status or random.choice(["announced", "registration_open", "registration_open", "closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Music must be clean version", "Solo timings max 2:30", "Results published same day"]),
        }

    @keyword("Generate Costume Order")
    def generate_costume_order(self, recital=None, dance_class=None, quantity=None, size_breakdown=None, status=None):
        """Generates a costume order with sizes, quantity, supplier, cost and delivery.

        Arguments:
        - ``recital`` (default ``None``): Optional recital value; the default or a generated value is used when omitted.
        - ``dance_class`` (default ``None``): Optional dance class value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``size_breakdown`` (default ``None``): Optional size breakdown value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``costume_order_id``, ``order_number``, ``recital_id``, ``recital_name``, ``class_id``, ``class_name``, ``style``, ``costume_name``, ``supplier``, ``quantity``, ``size_breakdown``, ``unit_cost``, ``subtotal``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``custom_made``, ``accessories_included``, ``order_date``, ``expected_delivery_date``, ``delivery_status``, ``fittings_required``, ``alterations_needed``, ``parent_payment_collected``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Costume Order |
        """
        recital = recital or self.generate_dance_recital()
        dance_class = dance_class or self.generate_dance_class()
        total_qty = int(quantity) if quantity is not None else random.randint(5, 60)
        sizes = {}
        remaining = total_qty
        size_keys = random.sample(self.COSTUME_SIZES, k=min(random.randint(2, 4), len(self.COSTUME_SIZES)))
        for index, size in enumerate(size_keys):
            if index == len(size_keys) - 1:
                sizes[size] = max(0, remaining)
            else:
                count = random.randint(1, max(1, remaining))
                sizes[size] = count
                remaining = max(0, remaining - count)
        unit_cost = round(random.uniform(80, 650), 2)
        subtotal = round(unit_cost * total_qty, 2)
        shipping = round(random.uniform(0, 300), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        order_day = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "costume_order_id": f"dcst_{secrets.token_hex(4)}",
            "order_number": f"CO-{order_day.year}-{random.randint(10000, 99999)}",
            "recital_id": recital.get("recital_id"),
            "recital_name": recital.get("name"),
            "class_id": dance_class.get("class_id"),
            "class_name": dance_class.get("name"),
            "style": dance_class.get("style"),
            "costume_name": f"{dance_class.get('style')} {random.choice(['Sparkle', 'Classic', 'Fringe', 'Tutu', 'Street', 'Folk', 'Neon'])} Costume",
            "supplier": random.choice(["Dance Wear KSA", "Stage Costumes", "Gulf Dance Supplies", "Imported - UK", "Imported - USA", "Local Tailor", "Custom Made"]),
            "quantity": total_qty,
            "size_breakdown": size_breakdown or sizes,
            "unit_cost": unit_cost,
            "subtotal": subtotal,
            "shipping_fee": shipping,
            "vat": vat,
            "total": round(subtotal + shipping + vat, 2),
            "currency": "SAR",
            "custom_made": random.choice([True, False]),
            "accessories_included": random.sample(["Headpiece", "Bow", "Gloves", "Leg warmers", "Scarf", "None"], k=random.randint(1, 3)),
            "order_date": order_day.isoformat(),
            "expected_delivery_date": (order_day + timedelta(days=random.choice([7, 14, 21, 30, 45]))).isoformat(),
            "delivery_status": random.choice(["ordered", "confirmed", "in_production", "shipped", "delivered", "delayed", "cancelled"]),
            "fittings_required": random.choice([True, False]),
            "alterations_needed": random.randint(0, 10),
            "parent_payment_collected": round(total_qty * random.uniform(50, 200), 2),
            "status": status or random.choice(["draft", "approved", "ordered", "in_production", "delivered", "distributed", "cancelled"]),
            "notes": random.choice(["", "Add name labels", "Confirm sizes by next week", "Rush production needed", "Keep spare tights"]),
        }

    @keyword("Generate Dance Exam")
    def generate_dance_exam(self, dancer=None, style=None, grade=None, exam_date_days_from_now=None, examiner_name=None, status=None):
        """Generates a dance examination with style, grade, examiner, scores and result.

        Arguments:
        - ``dancer`` (default ``None``): Optional dancer value; the default or a generated value is used when omitted.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``grade`` (default ``None``): Optional grade value; the default or a generated value is used when omitted.
        - ``exam_date_days_from_now`` (default ``None``): Optional day offset/value for exam date days from now; derived from today when omitted.
        - ``examiner_name`` (default ``None``): Optional examiner name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``exam_id``, ``exam_number``, ``dancer_id``, ``dancer_name``, ``age``, ``style``, ``grade``, ``exam_date``, ``exam_time``, ``examiner_name``, ``examining_board``, ``scores``, ``overall_score``, ``passed``, ``distinction``, ``merit``, ``result_grade``, ``exam_fee``, ``currency``, ``fee_paid``, ``certificate_issued``, ``certificate_number``, ``retake_required``, ``retake_date``, ``examiner_notes``, ``status``.

        Example:
        | ${result}= | Generate Dance Exam |
        """
        dancer = dancer or self.generate_dancer_profile(age=random.randint(7, 16))
        style = style or dancer.get("primary_style", random.choice(self.STYLES))
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        grade = grade or random.choice(["Grade 1", "Grade 2", "Grade 3", "Grade 4", "Grade 5", "Primary", "Vocational"])
        day = date.today() + timedelta(days=int(exam_date_days_from_now) if exam_date_days_from_now is not None else random.choice([7, 14, 30, 60]))
        scores = {key: random.randint(60, 100) for key in ["Technique", "Musicality", "Expression", "Coordination", "Posture"]}
        overall = round(sum(scores.values()) / len(scores), 1)
        passed = overall >= 70
        return {
            "exam_id": f"dexa_{secrets.token_hex(4)}",
            "exam_number": f"DEX-{day.year}-{random.randint(1000, 9999)}",
            "dancer_id": dancer.get("dancer_id"),
            "dancer_name": dancer.get("name"),
            "age": dancer.get("age"),
            "style": style,
            "grade": grade,
            "exam_date": day.isoformat(),
            "exam_time": random.choice(["09:00", "10:00", "11:00", "13:00", "14:00"]),
            "examiner_name": examiner_name or self._person(),
            "examining_board": random.choice(["Royal Academy of Dance", "ISTD", "Local Dance Board", "Studio Assessment", "National Dance Council"]),
            "scores": scores,
            "overall_score": overall,
            "passed": passed,
            "distinction": overall >= 90,
            "merit": 80 <= overall < 90,
            "result_grade": "Distinction" if overall >= 90 else ("Merit" if overall >= 80 else ("Pass" if overall >= 70 else "Needs Improvement")),
            "exam_fee": round(random.uniform(150, 700), 2),
            "currency": "SAR",
            "fee_paid": random.choice([True, True, False]),
            "certificate_issued": passed,
            "certificate_number": f"CERT-{random.randint(100000, 999999)}" if passed else None,
            "retake_required": not passed,
            "retake_date": (day + timedelta(days=random.choice([60, 90]))).isoformat() if not passed else None,
            "examiner_notes": random.choice(["", "Strong musicality", "Needs more core control", "Good stage presence", "Practice turnout", "Excellent expression"]),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "passed", "failed", "cancelled"]),
        }
