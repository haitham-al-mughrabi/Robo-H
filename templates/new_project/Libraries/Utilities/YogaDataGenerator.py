import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class YogaDataGenerator:
    """
    Robot Framework library for yoga-studio/wellness test data: yoga styles,
    instructors, poses, classes, students, memberships, retreats and workshops.

    Examples:
    | ${class}= | Generate Yoga Class | style="Vinyasa" |
    | ${student}= | Generate Yoga Student |
    | ${retreat}= | Generate Yoga Retreat | destination="AlUla" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STYLES = ["Hatha", "Vinyasa", "Ashtanga", "Iyengar", "Yin", "Restorative", "Power Yoga", "Bikram", "Kundalini", "Aerial", "Prenatal", "Kids Yoga", "Chair Yoga", "Yin Yang", "Yoga Nidra"]
    LEVELS = ["Beginner", "All Levels", "Intermediate", "Advanced", "Gentle", "Chair/Adaptive", "Prenatal", "Kids"]
    POSE_NAMES = [
        ("Mountain Pose", "Tadasana"), ("Downward Dog", "Adho Mukha Svanasana"), ("Warrior I", "Virabhadrasana I"),
        ("Warrior II", "Virabhadrasana II"), ("Tree Pose", "Vrksasana"), ("Child's Pose", "Balasana"),
        ("Cobra Pose", "Bhujangasana"), ("Triangle Pose", "Trikonasana"), ("Bridge Pose", "Setu Bandhasana"),
        ("Seated Forward Bend", "Paschimottanasana"), ("Pigeon Pose", "Eka Pada Rajakapotasana"), ("Corpse Pose", "Savasana"),
        ("Cat-Cow", "Chakravakasana"), ("Plank Pose", "Phalakasana"), ("Chair Pose", "Utkatasana"),
    ]
    POSE_CATEGORIES = ["Standing", "Seated", "Backbend", "Forward Fold", "Twist", "Inversion", "Resting", "Balance", "Core", "Arm Balance"]
    CLASS_STATUSES = ["scheduled", "scheduled", "open", "confirmed", "full", "in_progress", "completed", "completed", "cancelled"]
    MEMBERSHIP_PLANS = {"Drop-In": (60, 0, 1), "5-Class Pass": (275, 3, 5), "10-Class Pass": (500, 4, 10), "Monthly Unlimited": (450, 0, 999), "Monthly 2x/Week": (320, 0, 8), "Quarterly Unlimited": (1200, 3, 999), "Annual Unlimited": (4200, 12, 999), "Founding Member": (3600, 12, 999)}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Abha"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Mariam"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    RETREAT_DESTINATIONS = ["AlUla Desert", "Asir Mountains", "Red Sea Coast", "Jeddah Corniche", "Om Yoga Retreat", "Ubud Bali", "Rishikesh India", "Dahab Egypt", "Santorini Greece", "Maldives"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(YogaDataGenerator.FIRST_NAMES)} {random.choice(YogaDataGenerator.LAST_NAMES)}"

    @keyword("Get Yoga Styles")
    def get_yoga_styles(self):
        """Returns supported yoga styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Yoga Styles |
        """
        return list(self.STYLES)

    @keyword("Get Yoga Levels")
    def get_yoga_levels(self):
        """Returns supported class levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Yoga Levels |
        """
        return list(self.LEVELS)

    @keyword("Generate Yoga Pose")
    def generate_yoga_pose(self, name=None, sanskrit_name=None, category=None, difficulty=None):
        """Generates a yoga pose with Sanskrit name, category, difficulty, benefits and cues.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``sanskrit_name`` (default ``None``): Optional sanskrit name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pose_id``, ``name``, ``sanskrit_name``, ``category``, ``difficulty``, ``duration_seconds``, ``instructions``, ``breath_guide``, ``benefits``, ``contraindications``, ``modifications``, ``props``, ``warmup_required``, ``safe_for_prenatal``, ``photo_url``, ``tags``.

        Example:
        | ${result}= | Generate Yoga Pose |
        """
        if name:
            found = next((p for p in self.POSE_NAMES if name.lower() in p[0].lower()), None)
            pose_name, sanskrit = found or (name, sanskrit_name or name)
        elif difficulty:
            pose_name, sanskrit = random.choice(self.POSE_NAMES)
        else:
            pose_name, sanskrit = random.choice(self.POSE_NAMES)
        category = category or random.choice(self.POSE_CATEGORIES)
        difficulty = difficulty or random.choice(["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced"])
        return {
            "pose_id": f"pose_{secrets.token_hex(4)}",
            "name": pose_name,
            "sanskrit_name": sanskrit,
            "category": category,
            "difficulty": difficulty,
            "duration_seconds": random.choice([15, 20, 30, 45, 60, 90, 120, 180]),
            "instructions": random.choice(["Step feet hip-width apart and ground through all four corners of the feet.", "Inhale to lengthen the spine and reach through the fingertips.", "Exhale and soften the shoulders away from the ears.", "Keep the core engaged and breathe steadily."]),
            "breath_guide": random.choice(["Inhale to prepare, exhale to enter", "Steady nasal breathing", "Long exhales to deepen", "Ujjayi breath"]),
            "benefits": random.sample(["Improves flexibility", "Strengthens core", "Opens hips", "Relieves stress", "Improves balance", "Lengthens spine", "Strengthens legs", "Calms nervous system", "Improves posture"], k=random.randint(2, 4)),
            "contraindications": random.sample(["Recent knee injury", "High blood pressure", "Glaucoma", "Pregnancy", "Wrist injury", "Vertigo", "None"], k=random.randint(1, 2)),
            "modifications": random.sample(["Use blocks", "Use strap", "Practice against wall", "Keep knees bent", "Chair variation", "Rest in child's pose"], k=random.randint(1, 3)),
            "props": random.sample(["Block", "Strap", "Bolster", "Blanket", "Chair", "Wall", "None"], k=random.randint(1, 2)),
            "warmup_required": category in ("Backbend", "Inversion", "Arm Balance") or random.choice([False, True]),
            "safe_for_prenatal": category not in ("Backbend", "Inversion", "Core") and random.choice([True, False]),
            "photo_url": f"https://cdn.yoga.example.com/poses/{secrets.token_hex(3)}.jpg",
            "tags": random.sample(["morning", "evening", "stress relief", "flexibility", "strength", "balance", "restorative", "desk break"], k=random.randint(1, 3)),
        }

    @keyword("Generate Yoga Instructor")
    def generate_yoga_instructor(self, name=None, style=None, experience_years=None, city=None, status=None):
        """Generates a yoga instructor with style, certifications, specialties and schedule.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``employee_number``, ``name``, ``primary_style``, ``styles``, ``experience_years``, ``teaching_years``, ``certifications``, ``specialties``, ``city``, ``phone``, ``email``, ``hourly_rate``, ``private_session_rate``, ``currency``, ``availability``, ``languages``, ``instagram_followers``, ``rating``, ``students_count``, ``bio``, ``status``.

        Example:
        | ${result}= | Generate Yoga Instructor |
        """
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        years = int(experience_years) if experience_years is not None else random.randint(1, 25)
        name = name or self._person()
        return {
            "instructor_id": f"ygi_{secrets.token_hex(4)}",
            "employee_number": f"YI-{random.randint(1000, 9999)}",
            "name": name,
            "primary_style": style,
            "styles": list(dict.fromkeys([style] + random.sample(self.STYLES, k=random.randint(1, 3)))),
            "experience_years": years,
            "teaching_years": max(0, years - random.randint(0, 5)),
            "certifications": random.sample(["RYT 200", "RYT 500", "E-RYT 200", "E-RYT 500", "YACEP", "Prenatal Certified", "Kids Yoga Certified", "Aerial Certified", "Restorative Certified", "First Aid/CPR"], k=random.randint(2, 5)),
            "specialties": random.sample(["Beginner series", "Backpain relief", "Athletes", "Prenatal", "Kids", "Meditation", "Breathwork", "Advanced asana", "Stress management"], k=random.randint(1, 3)),
            "city": city or random.choice(self.CITIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"yoga_{secrets.token_hex(3)}@example.sa",
            "hourly_rate": round(random.uniform(100, 600), 2),
            "private_session_rate": round(random.uniform(250, 1200), 2),
            "currency": "SAR",
            "availability": random.choice(["available", "available", "busy", "on_retreat", "on_leave"]),
            "languages": random.sample(["Arabic", "English", "French", "Hindi", "Sanskrit"], k=random.randint(1, 3)),
            "instagram_followers": random.randint(100, 150000),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "students_count": random.randint(10, 800),
            "bio": f"{name} is a {style} teacher with {years} years of experience in mindful movement and breathwork.",
            "status": status or random.choice(["active", "active", "active", "part_time", "substitute", "inactive"]),
        }

    @keyword("Generate Yoga Class")
    def generate_yoga_class(self, name=None, style=None, level=None, instructor=None, days_from_now=None, duration_minutes=None, status=None):
        """Generates a yoga class with style, level, schedule, instructor, capacity and price.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``name``, ``style``, ``level``, ``instructor_id``, ``instructor_name``, ``day_of_week``, ``class_date``, ``start_time``, ``duration_minutes``, ``studio_room``, ``capacity``, ``enrolled``, ``spots_available``, ``waitlist``, ``price_drop_in``, ``currency``, ``temperature``, ``props_provided``, ``theme``, ``music_style``, ``beginner_friendly``, ``carried``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Yoga Class |
        """
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        level = level or random.choice(self.LEVELS)
        if level not in self.LEVELS:
            level = "All Levels"
        instructor = instructor or self.generate_yoga_instructor(style=style)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        start_hour = random.choice([6, 7, 8, 9, 10, 12, 16, 17, 18, 19, 20])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 60, 75, 90])
        cap = random.choice([8, 10, 12, 15, 18, 20, 25, 30])
        enrolled = random.randint(0, cap)
        return {
            "class_id": f"ycl_{secrets.token_hex(4)}",
            "class_code": f"YC-{random.randint(1000, 9999)}",
            "name": name or f"{level} {style} Flow",
            "style": style,
            "level": level,
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "day_of_week": day.strftime("%A"),
            "class_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "studio_room": random.choice(["Main Studio", "Studio A", "Studio B", "Rooftop", "Garden", "Online Zoom"]),
            "capacity": cap,
            "enrolled": enrolled,
            "spots_available": cap - enrolled,
            "waitlist": random.randint(0, 5),
            "price_drop_in": round(random.uniform(40, 120), 2),
            "currency": "SAR",
            "temperature": random.choice(["Normal", "Warm", "Heated 35C", "Cool"]),
            "props_provided": random.sample(["Mats", "Blocks", "Straps", "Bolsters", "Blankets", "None"], k=random.randint(1, 3)),
            "theme": random.choice(["Stress Relief", "Morning Energy", "Core Strength", "Hip Openers", "Backbends", "Restorative Reset", "Full Body Flow", "Breath & Balance"]),
            "music_style": random.choice(["Ambient", "Nature sounds", "Instrumental", "Soft piano", "No music"]),
            "beginner_friendly": level in ("Beginner", "All Levels", "Gentle", "Chair/Adaptive", "Prenatal"),
            "carried": random.choice([True, False]),
            "status": status or random.choice(self.CLASS_STATUSES),
            "notes": random.choice(["", "Bring water bottle", "Arrive 10 min early", "Class heats up quickly", "Props limited"]),
        }

    @keyword("Generate Yoga Student")
    def generate_yoga_student(self, name=None, experience=None, goal=None, city=None, status=None):
        """Generates a yoga student profile with experience, goals, preferences and medical notes.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``experience`` (default ``None``): Optional experience value; the default or a generated value is used when omitted.
        - ``goal`` (default ``None``): Optional goal value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``student_number``, ``name``, ``gender``, ``age``, ``phone``, ``email``, ``city``, ``experience_level``, ``years_practice``, ``preferred_styles``, ``goals``, ``preferred_times``, ``preferred_instructor``, ``medical_notes``, ``injuries``, ``pregnant``, ``attendance_percent``, ``classes_attended``, ``favorite_pose``, ``loyalty_tier``, ``loyalty_points``, ``total_spent``, ``currency``, ``referral_source``, ``status``.

        Example:
        | ${result}= | Generate Yoga Student |
        """
        name = name or self._person()
        experience = experience or random.choice(["new", "beginner", "beginner", "intermediate", "advanced"])
        return {
            "student_id": f"ystu_{secrets.token_hex(4)}",
            "student_number": f"YS-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "female", "female"]),
            "age": random.randint(16, 75),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"student_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "experience_level": experience,
            "years_practice": round(random.uniform(0, 15), 1) if experience != "new" else 0.0,
            "preferred_styles": random.sample(self.STYLES, k=random.randint(1, 3)),
            "goals": random.sample(["Flexibility", "Stress relief", "Strength", "Weight loss", "Back pain", "Better sleep", "Balance", "Mindfulness", "Athletic recovery"], k=random.randint(1, 3)),
            "preferred_times": random.sample(["Early morning", "Morning", "Lunchtime", "Evening", "Weekend"], k=random.randint(1, 2)),
            "preferred_instructor": self._person(),
            "medical_notes": random.choice(["None", "None", "Lower back pain", "Knee injury", "Hypertension", "Pregnancy", "Anxiety", "Shoulder stiffness"]),
            "injuries": random.sample(["None", "None", "Knee", "Lower back", "Wrist", "Shoulder"], k=1),
            "pregnant": random.choice(["female"]) == "female" and random.choice([False, False, False, True]) if random.random() < 0.1 else False,
            "attendance_percent": round(random.uniform(50, 100), 1),
            "classes_attended": random.randint(0, 300),
            "favorite_pose": random.choice(self.POSE_NAMES)[0],
            "loyalty_tier": random.choice(["New", "Bronze", "Silver", "Gold", "Platinum"]),
            "loyalty_points": random.randint(0, 2000),
            "total_spent": round(random.uniform(0, 25000), 2),
            "currency": "SAR",
            "referral_source": random.choice(["Friend", "Instagram", "Google", "Walk-in", "Wellness event", "Corporate program", "Returning"]),
            "status": status or random.choice(["active", "active", "active", "trial", "frozen", "inactive", "paused"]),
        }

    @keyword("Generate Yoga Membership")
    def generate_yoga_membership(self, student=None, plan=None, start_days_ago=None, status=None):
        """Generates a yoga membership with plan, validity, classes included, price and status.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``student_id``, ``student_name``, ``plan``, ``price``, ``currency``, ``classes_included``, ``unlimited``, ``duration_months``, ``start_date``, ``end_date``, ``days_until_expiry``, ``classes_remaining``, ``auto_renew``, ``freeze_allowed``, ``guest_passes``, ``discount_percent``, ``payment_method``, ``payment_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Yoga Membership |
        """
        student = student or self.generate_yoga_student()
        plan = plan or random.choice(list(self.MEMBERSHIP_PLANS.keys()))
        if plan not in self.MEMBERSHIP_PLANS:
            plan = "Drop-In"
        price, months, classes = self.MEMBERSHIP_PLANS[plan]
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 180))
        if months > 0:
            end = start + timedelta(days=months * 30)
        elif classes <= 1:
            end = start + timedelta(days=7)
        else:
            end = start + timedelta(days=random.choice([60, 90, 180]))
        days_left = (end - date.today()).days
        return {
            "membership_id": f"ymem_{secrets.token_hex(4)}",
            "membership_number": f"YM-{random.randint(100000, 999999)}",
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "plan": plan,
            "price": float(price),
            "currency": "SAR",
            "classes_included": classes if classes < 999 else "Unlimited",
            "unlimited": classes >= 999,
            "duration_months": months,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": days_left,
            "classes_remaining": None if classes >= 999 else max(0, classes - random.randint(0, classes)) if classes > 1 else 1,
            "auto_renew": random.choice([True, True, False]),
            "freeze_allowed": random.choice([True, False]),
            "guest_passes": random.choice([0, 0, 1, 2, 4]),
            "discount_percent": random.choice([0, 0, 10, 15, 20]),
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial", "overdue"]),
            "status": status or ("active" if days_left >= 0 else random.choice(["expired", "cancelled", "frozen"])),
            "notes": random.choice(["", "Student discount applied", "Wellness corporate plan", "Paused for travel", "Includes 1 private session"]),
        }

    @keyword("Generate Yoga Retreat")
    def generate_yoga_retreat(self, name=None, destination=None, instructor=None, days_ahead=None, nights=None, price=None, status=None):
        """Generates a yoga retreat with destination, dates, itinerary, inclusions and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``destination`` (default ``None``): Optional destination value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``retreat_id``, ``retreat_code``, ``name``, ``destination``, ``venue``, ``style``, ``theme``, ``lead_instructor``, ``instructors``, ``start_date``, ``end_date``, ``nights``, ``capacity``, ``booked``, ``spots_available``, ``price_per_person``, ``single_room_supplement``, ``deposit_required``, ``currency``, ``includes``, ``excludes``, ``room_type``, ``meals``, ``daily_schedule``, ``language``, ``rating``, ``reviews_count``, ``early_bird_deadline``, ``status``, ``notes``, ``time``, ``activity``.

        Example:
        | ${result}= | Generate Yoga Retreat |
        """
        destination = destination or random.choice(self.RETREAT_DESTINATIONS)
        instructor = instructor or self.generate_yoga_instructor()
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([14, 30, 60, 90, 120, 180]))
        nights = int(nights) if nights is not None else random.choice([3, 4, 5, 7, 10, 14])
        price_value = round(float(price), 2) if price is not None else round(random.uniform(2500, 18000) * (nights / 5.0), 2)
        capacity = random.choice([10, 12, 16, 20, 24, 30])
        booked = random.randint(0, capacity)
        return {
            "retreat_id": f"yret_{secrets.token_hex(4)}",
            "retreat_code": f"YR-{random.randint(1000, 9999)}",
            "name": name or f"{destination} {random.choice(['Reset', 'Bliss', 'Serenity', 'Desert Flow', 'Ocean Calm', 'Inner Journey'])} Retreat",
            "destination": destination,
            "venue": random.choice(["Desert Camp", "Eco Lodge", "Beach Resort", "Mountain Retreat", "Boutique Hotel", "Yoga Ashram"]),
            "style": random.choice(self.STYLES),
            "theme": random.choice(["Stress Detox", "Yoga & Meditation", "Women's Retreat", "Digital Detox", "Yoga & Hiking", "Yoga & Nutrition", "Silent Retreat", "Couples Retreat"]),
            "lead_instructor": instructor.get("name"),
            "instructors": [instructor.get("name")] + [self._person() for _ in range(random.randint(0, 2))],
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=nights)).isoformat(),
            "nights": nights,
            "capacity": capacity,
            "booked": booked,
            "spots_available": capacity - booked,
            "price_per_person": price_value,
            "single_room_supplement": round(price_value * random.uniform(0.2, 0.5), 2),
            "deposit_required": round(price_value * 0.25, 2),
            "currency": "SAR",
            "includes": random.sample(["Accommodation", "All meals", "Daily yoga classes", "Meditation sessions", "Airport transfer", "Excursions", "Wellness kit", "Spa treatment", "Workshop"], k=random.randint(3, 7)),
            "excludes": random.sample(["International flights", "Domestic flights", "Travel insurance", "Visa fees", "Personal expenses", "Alcohol"], k=random.randint(1, 4)),
            "room_type": random.choice(["Shared twin", "Private room", "Tent", "Suite", "Dorm"]),
            "meals": random.choice(["Vegetarian", "Vegan", "Healthy buffet", "Local cuisine", "Flexible"]),
            "daily_schedule": [{"time": "06:30", "activity": "Sunrise pranayama"}, {"time": "07:30", "activity": "Vinyasa flow"}, {"time": "09:00", "activity": "Breakfast"}, {"time": "11:00", "activity": "Workshop / excursion"}, {"time": "17:30", "activity": "Yin / restorative"}, {"time": "19:00", "activity": "Dinner & meditation"}],
            "language": random.choice(["Arabic", "English", "Arabic & English", "French"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 200),
            "early_bird_deadline": (day - timedelta(days=random.choice([30, 45, 60]))).isoformat(),
            "status": status or random.choice(["announced", "booking_open", "booking_open", "few_spots", "sold_out", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Early bird 10% discount", "Suitable for beginners", "Airport transfer included from Jeddah", "Silent mornings until 09:00"]),
        }

    @keyword("Generate Yoga Workshop")
    def generate_yoga_workshop(self, title=None, topic=None, instructor=None, days_from_now=None, duration_hours=None, price=None, status=None):
        """Generates a yoga workshop with topic, date, duration, capacity and pricing.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``topic`` (default ``None``): Optional topic value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``title``, ``topic``, ``level``, ``instructor_name``, ``workshop_date``, ``start_time``, ``duration_hours``, ``venue``, ``capacity``, ``booked``, ``spots_available``, ``price``, ``member_price``, ``currency``, ``includes_materials``, ``certificate``, ``props_provided``, ``outline``, ``recording_available``, ``early_bird_price``, ``registration_deadline``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Yoga Workshop |
        """
        topic = topic or random.choice(["Arm Balances", "Handstands", "Backbends", "Hip Openers", "Pranayama", "Meditation", "Yoga Philosophy", "Anatomy for Yoga", "Restorative Yoga", "Yoga for Stress", "Yin Yoga", "Aerial Yoga"])
        instructor = instructor or self.generate_yoga_instructor()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([3, 7, 14, 30, 45, 60]))
        hours = float(duration_hours) if duration_hours is not None else random.choice([2, 3, 4, 6, 8])
        workshop_price = round(float(price), 2) if price is not None else round(random.uniform(150, 900), 2)
        capacity = random.choice([8, 10, 12, 15, 20, 30])
        booked = random.randint(0, capacity)
        return {
            "workshop_id": f"yws_{secrets.token_hex(4)}",
            "workshop_code": f"YW-{random.randint(1000, 9999)}",
            "title": title or f"{topic} Workshop",
            "topic": topic,
            "level": random.choice(self.LEVELS),
            "instructor_name": instructor.get("name"),
            "workshop_date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "13:00", "14:00", "16:00"]),
            "duration_hours": hours,
            "venue": random.choice(["Main Studio", "Studio A", "Rooftop", "Garden", "Online Zoom", "Partner Hotel"]),
            "capacity": capacity,
            "booked": booked,
            "spots_available": capacity - booked,
            "price": workshop_price,
            "member_price": round(workshop_price * 0.8, 2),
            "currency": "SAR",
            "includes_materials": random.choice([True, False]),
            "certificate": random.choice([True, False]),
            "props_provided": random.sample(["Blocks", "Straps", "Bolsters", "Wheels", "Aerial hammocks", "Mats", "None"], k=random.randint(1, 3)),
            "outline": random.sample(["Warm-up and sun salutations", "Technical breakdown", "Partner drills", "Workshop practice", "Q&A and philosophy", "Cool-down and savasana"], k=random.randint(3, 5)),
            "recording_available": random.choice([True, False]),
            "early_bird_price": round(workshop_price * 0.85, 2),
            "registration_deadline": (day - timedelta(days=random.choice([1, 2, 3, 7]))).isoformat(),
            "status": status or random.choice(["announced", "open", "open", "full", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring hand towel", "Open to all levels", "CPD certificate for teachers", "Recording sent to attendees"]),
        }
