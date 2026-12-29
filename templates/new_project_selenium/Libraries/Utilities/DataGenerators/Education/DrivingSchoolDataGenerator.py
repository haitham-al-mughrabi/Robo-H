import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DrivingSchoolDataGenerator:
    """
    Robot Framework library for driving-school test data: instructors, vehicles,
    learners, lessons, bookings, tests and licenses.

    Examples:
    | ${learner}= | Generate Learner Driver | package="10 Lessons" |
    | ${instructor}= | Generate Driving Instructor |
    | ${lesson}= | Generate Driving Lesson | learner=${learner} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    VEHICLE_CATEGORIES = ["Sedan", "SUV", "Manual Sedan", "Automatic Sedan", "Compact", "Pickup", "Bus", "Truck", "Motorcycle"]
    LICENSE_CATEGORIES = ["Private Car", "Light Truck", "Heavy Truck", "Bus", "Motorcycle", "Taxi", "Limousine"]
    PACKAGES = {"Single Lesson": (1, 80), "5 Lessons": (5, 380), "10 Lessons": (10, 720), "15 Lessons": (15, 1020), "Intensive": (20, 1300), "Test Package": (5, 950)}
    TEST_STATUSES = ["not_booked", "booked", "booked", "passed", "failed", "cancelled", "no_show", "expired"]
    LESSON_STATUSES = ["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]
    TRANSMISSIONS = ["Automatic", "Manual"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    MAKES = ["Toyota", "Hyundai", "Kia", "Nissan", "Honda", "Chevrolet", "Ford", "Mazda"]
    MODELS = ["Corolla", "Yaris", "Elantra", "Sportage", "Cerato", "Sunny", "Civic", "Malibu"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DrivingSchoolDataGenerator.FIRST_NAMES)} {random.choice(DrivingSchoolDataGenerator.LAST_NAMES)}"

    @keyword("Get Driving Lesson Packages")
    def get_driving_lesson_packages(self):
        """Returns supported lesson packages with lesson count and price.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Driving Lesson Packages |
        """
        return [{"package": name, "lessons": count, "price": price, "currency": "SAR"} for name, (count, price) in self.PACKAGES.items()]

    @keyword("Get Driving License Categories")
    def get_driving_license_categories(self):
        """Returns supported driving license categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Driving License Categories |
        """
        return list(self.LICENSE_CATEGORIES)

    @keyword("Generate Driving Instructor")
    def generate_driving_instructor(self, name=None, license_category=None, experience_years=None, transmission=None, city=None, status=None):
        """Generates a driving instructor with license, specialties, ratings, rates and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``license_category`` (default ``None``): Optional driving license category override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``transmission`` (default ``None``): Optional transmission override (``Automatic`` or ``Manual``).
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``employee_number``, ``name``, ``gender``, ``license_number``, ``license_categories``, ``transmissions``, ``experience_years``, ``teaching_years``, ``languages``, ``city``, ``branch``, ``phone``, ``email``, ``rate_per_lesson``, ``package_commission_percent``, ``rating``, ``reviews_count``, ``students_taught``, ``pass_rate_percent``, ``first_aid_certified``, ``specialties``, ``availability``, ``work_days``, ``shift``, ``hourly_rate``, ``currency``, ``joined_date``, ``status``.

        Example:
        | ${result}= | Generate Driving Instructor |
        """
        license_category = license_category or random.choice(self.LICENSE_CATEGORIES)
        if license_category not in self.LICENSE_CATEGORIES:
            license_category = "Private Car"
        years = int(experience_years) if experience_years is not None else random.randint(1, 25)
        name = name or self._person()
        return {
            "instructor_id": f"dri_{secrets.token_hex(4)}",
            "employee_number": f"DI-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "license_number": f"TR-{random.randint(100000, 999999)}",
            "license_categories": list(dict.fromkeys([license_category] + random.sample(self.LICENSE_CATEGORIES[:5], k=min(len(self.LICENSE_CATEGORIES[:5]), random.randint(0, 2))))),
            "transmissions": [transmission] if transmission else random.sample(["Automatic", "Manual"], k=random.randint(1, 2)),
            "experience_years": years,
            "teaching_years": max(0, years - random.randint(0, 3)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi"], k=random.randint(1, 2)),
            "city": city or random.choice(self.CITIES),
            "branch": random.choice(["Riyadh North", "Riyadh South", "Jeddah Central", "Dammam Corniche", "Khobar Mall", "Madinah Branch"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"instructor_{secrets.token_hex(3)}@example.sa",
            "rate_per_lesson": round(random.uniform(65, 110), 2),
            "package_commission_percent": random.choice([10, 15, 20, 25]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "students_taught": random.randint(20, 3000),
            "pass_rate_percent": round(random.uniform(65, 98), 1),
            "first_aid_certified": random.choice([True, True, False]),
            "specialties": random.sample(["Nervous learners", "Highway driving", "Parking", "Parallel parking", "Test preparation", "Defensive driving", "Manual gearbox", "New drivers"], k=random.randint(1, 3)),
            "availability": random.choice(["available", "available", "busy", "on_leave", "inactive"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Sat"], k=random.randint(3, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Split"]),
            "hourly_rate": round(random.uniform(80, 180), 2),
            "currency": "SAR",
            "joined_date": (date.today() - timedelta(days=random.randint(30, 2500))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "part_time", "inactive"]),
        }

    @keyword("Generate Training Vehicle")
    def generate_training_vehicle(self, make=None, model=None, category=None, transmission=None, year=None, status=None):
        """Generates a driving-school training vehicle with plate, dual controls, inspections and status.

        Arguments:
        - ``make`` (default ``None``): Optional vehicle make override.
        - ``model`` (default ``None``): Optional model override.
        - ``category`` (default ``None``): Optional category value used to override the generated default; a realistic value is chosen when omitted.
        - ``transmission`` (default ``None``): Optional transmission override (``Automatic`` or ``Manual``).
        - ``year`` (default ``None``): Optional vehicle model year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``vehicle_code``, ``plate_number``, ``make``, ``model``, ``year``, ``category``, ``transmission``, ``fuel_type``, ``color``, ``vin``, ``engine_size``, ``dual_controls``, ``instructor_mirror``, ``signage``, ``camera_system``, ``gps_tracking``, ``insurance_valid``, ``insurance_expiry``, ``registration_expiry``, ``inspection_expiry``, ``mileage_km``, ``last_service_date``, ``next_service_km``, ``assigned_instructor_id``, ``branch``, ``daily_rate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Training Vehicle |
        """
        make = make or random.choice(self.MAKES)
        model = model or random.choice(self.MODELS)
        category = category or random.choice(self.VEHICLE_CATEGORIES)
        transmission = transmission or random.choice(self.TRANSMISSIONS)
        year = int(year) if year is not None else random.randint(2018, 2026)
        return {
            "vehicle_id": f"dveh_{secrets.token_hex(4)}",
            "vehicle_code": f"TRV-{random.randint(100, 999)}",
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س', 'ص', 'ط', 'ع', 'م'])}{random.choice(['أ', 'ب', 'ج'])} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "make": make,
            "model": model,
            "year": year,
            "category": category,
            "transmission": transmission,
            "fuel_type": random.choice(["Petrol", "Petrol", "Hybrid", "Electric"]),
            "color": random.choice(["White", "Silver", "Blue", "Red", "Grey"]),
            "vin": f"{secrets.token_hex(8).upper()}{random.randint(100000, 999999)}",
            "engine_size": random.choice(["1.4L", "1.5L", "1.6L", "2.0L", "2.5L"]),
            "dual_controls": True,
            "instructor_mirror": random.choice([True, True, False]),
            "signage": random.choice(["School roof sign", "Magnetic door signs", "Full wrap"]),
            "camera_system": random.choice([True, True, False]),
            "gps_tracking": random.choice([True, True, False]),
            "insurance_valid": random.choice([True, True, True, False]),
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "registration_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "inspection_expiry": (date.today() + timedelta(days=random.randint(-15, 180))).isoformat(),
            "mileage_km": random.randint(5000, 420000),
            "last_service_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_service_km": random.randint(50000, 450000),
            "assigned_instructor_id": f"dri_{secrets.token_hex(3)}",
            "branch": random.choice(["Riyadh North", "Riyadh South", "Jeddah Central", "Dammam Corniche", "Khobar Mall"]),
            "daily_rate": round(random.uniform(120, 350), 2),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "in_use", "maintenance", "accident_repair", "retired"]),
            "notes": random.choice(["", "New clutch 2024", "AC service needed", "GPS tracker installed", "Reserved for test prep"]),
        }

    @keyword("Generate Learner Driver")
    def generate_learner_driver(self, name=None, age=None, license_category=None, transmission=None, package=None, city=None, status=None):
        """Generates a learner driver profile with package, lessons, progress, test readiness and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``license_category`` (default ``None``): Optional driving license category override.
        - ``transmission`` (default ``None``): Optional transmission override (``Automatic`` or ``Manual``).
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``learner_id``, ``learner_number``, ``name``, ``gender``, ``age``, ``national_id``, ``phone``, ``email``, ``city``, ``license_category``, ``transmission``, ``package``, ``lessons_total``, ``lessons_completed``, ``lessons_remaining``, ``package_price``, ``amount_paid``, ``balance_due``, ``currency``, ``enrollment_date``, ``target_test_date``, ``preferred_days``, ``preferred_time``, ``assigned_instructor_id``, ``assigned_instructor_name``, ``theory_completed``, ``theory_score``, ``simulator_hours``, ``practical_hours``, ``skills``, ``nervous_driver``, ``previous_attempts``, ``first_attempt``, ``instructor_notes``, ``status``.

        Example:
        | ${result}= | Generate Learner Driver |
        """
        gender = random.choice(["male", "female"])
        age = int(age) if age is not None else random.randint(18, 55)
        name = name or self._person()
        license_category = license_category or "Private Car"
        if license_category not in self.LICENSE_CATEGORIES:
            license_category = "Private Car"
        package = package or random.choice(list(self.PACKAGES.keys()))
        if package not in self.PACKAGES:
            package = "10 Lessons"
        lessons_total, price = self.PACKAGES[package]
        lessons_completed = random.randint(0, lessons_total)
        test_ready = lessons_completed >= max(1, lessons_total - 1)
        start = date.today() - timedelta(days=random.randint(1, 120))
        return {
            "learner_id": f"dlr_{secrets.token_hex(4)}",
            "learner_number": f"LN-{random.randint(100000, 999999)}",
            "name": name,
            "gender": gender,
            "age": age,
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"learner_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "license_category": license_category,
            "transmission": transmission or random.choice(self.TRANSMISSIONS),
            "package": package,
            "lessons_total": lessons_total,
            "lessons_completed": lessons_completed,
            "lessons_remaining": lessons_total - lessons_completed,
            "package_price": float(price),
            "amount_paid": round(float(price) * random.choice([0.0, 0.5, 1.0, 1.0]), 2),
            "balance_due": round(float(price) * random.choice([0.0, 0.0, 0.5]), 2),
            "currency": "SAR",
            "enrollment_date": start.isoformat(),
            "target_test_date": (date.today() + timedelta(days=random.randint(3, 60))).isoformat(),
            "preferred_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Sat"], k=random.randint(2, 4)),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening"]),
            "assigned_instructor_id": f"dri_{secrets.token_hex(3)}",
            "assigned_instructor_name": self._person(),
            "theory_completed": random.choice([True, True, False]),
            "theory_score": random.randint(60, 100) if random.random() < 0.7 else None,
            "simulator_hours": round(random.uniform(0, 6), 1),
            "practical_hours": round(lessons_completed * random.uniform(0.8, 1.0), 1),
            "skills": {skill: random.choice(["needs_practice", "developing", "competent", "confident"]) for skill in random.sample(["Steering", "Gear shifting", "Parking", "Parallel parking", "Roundabouts", "Highway", "Signals", "Mirror checks", "Hill start"], k=5)},
            "nervous_driver": random.choice([False, True]),
            "previous_attempts": random.randint(0, 2),
            "first_attempt": random.choice([True, True, False]),
            "instructor_notes": random.choice(["", "Needs more parking practice", "Ready for test", "Confident on highway", "Improve mirror checks"]),
            "status": status or random.choice(["active", "active", "active", "trial", "test_ready", "on_hold", "passed", "inactive"]),
        }

    @keyword("Generate Driving Lesson")
    def generate_driving_lesson(self, learner=None, instructor=None, vehicle=None, days_from_now=None, duration_minutes=None, status=None, focus=None):
        """Generates a driving lesson booking with date/time, instructor, vehicle, focus and status.

        Arguments:
        - ``learner`` (default ``None``): Optional learner driver dictionary used to link fields.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``focus`` (default ``None``): Optional lesson focus override.

        Returns:
        Dictionary with keys: ``lesson_id``, ``booking_reference``, ``learner_id``, ``learner_name``, ``learner_phone``, ``instructor_id``, ``instructor_name``, ``vehicle_id``, ``vehicle_plate``, ``transmission``, ``lesson_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``focus``, ``lesson_number``, ``pickup_location``, ``dropoff_location``, ``mock_test``, ``price``, ``currency``, ``payment_status``, ``instructor_rating_given``, ``instructor_notes``, ``parent_notified``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Driving Lesson |
        """
        learner = learner or self.generate_learner_driver()
        instructor = instructor or self.generate_driving_instructor(transmission=learner.get("transmission"), license_category=learner.get("license_category"))
        vehicle = vehicle or self.generate_training_vehicle(transmission=learner.get("transmission"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        start_time = random.choice(["07:00", "08:00", "09:00", "10:00", "11:00", "14:00", "15:00", "16:00", "17:00", "18:00", "19:00"])
        hour, minute = [int(part) for part in start_time.split(":")[:2]]
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 60, 90, 120])
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        focus = focus or random.choice(["Basics & steering", "Parking", "Parallel parking", "Roundabouts", "Highway driving", "City driving", "Reverse parking", "Test route", "Mock test", "Defensive driving"])
        return {
            "lesson_id": f"dlss_{secrets.token_hex(5)}",
            "booking_reference": f"DLS-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "learner_id": learner.get("learner_id"),
            "learner_name": learner.get("name"),
            "learner_phone": learner.get("phone"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_plate": vehicle.get("plate_number"),
            "transmission": vehicle.get("transmission", learner.get("transmission")),
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "focus": focus,
            "lesson_number": min(int(learner.get("lessons_completed", 0)) + 1, int(learner.get("lessons_total", 10))),
            "pickup_location": random.choice(["School branch", "Learner home", "School branch", "Metro station", "Mall parking", "University gate"]),
            "dropoff_location": random.choice(["Learner home", "School branch", "Learner home", "Mall parking"]),
            "mock_test": "Mock test" in focus or "Test route" in focus,
            "price": float(instructor.get("rate_per_lesson", 80)),
            "currency": "SAR",
            "payment_status": random.choice(["package", "package", "paid", "unpaid"]),
            "instructor_rating_given": random.randint(3, 5) if status in ("completed", None) and random.random() < 0.4 else None,
            "instructor_notes": random.choice(["", "Good improvement", "Needs more practice on roundabouts", "Confident in city traffic", "Watch road signs"]) if status == "completed" else None,
            "parent_notified": random.choice([True, False]) if learner.get("age", 20) < 18 else None,
            "status": status or random.choice(self.LESSON_STATUSES),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Driving Test")
    def generate_driving_test(self, learner=None, days_from_now=None, test_type=None, status=None, result_passed=None):
        """Generates a driving test booking with test type, examiner, vehicle, result and retake.

        Arguments:
        - ``learner`` (default ``None``): Optional learner driver dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``test_type`` (default ``None``): Optional driving test type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``result_passed`` (default ``None``): Optional test result flag; when omitting future tests stay unset/booked.

        Returns:
        Dictionary with keys: ``test_id``, ``test_number``, ``learner_id``, ``learner_name``, ``learner_phone``, ``license_category``, ``test_type``, ``test_date``, ``start_time``, ``location``, ``examiner_name``, ``vehicle_plate``, ``vehicle_type``, ``fee``, ``currency``, ``fee_paid``, ``attempt_number``, ``passed``, ``score``, ``errors``, ``critical_errors``, ``instructor_accompanied``, ``result_document_issued``, ``license_issued``, ``retake_eligible``, ``retake_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Test |
        """
        learner = learner or self.generate_learner_driver()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, 0, 1, 2, 3, 5, 7, 14, 30]))
        test_type = test_type or random.choice(["Practical Test", "Theory Test", "Parking Test", "Mock Test", "Final Road Test", "Retake"])
        if test_type not in ["Practical Test", "Theory Test", "Parking Test", "Mock Test", "Final Road Test", "Retake"]:
            test_type = "Practical Test"
        if result_passed is None:
            passed = random.choice([True, True, False]) if day <= date.today() else None
        else:
            passed = bool(result_passed)
        if status:
            status_value = status
        elif day > date.today():
            status_value = random.choice(["booked", "booked", "confirmed"])
        else:
            status_value = "passed" if passed else random.choice(["failed", "no_show"])
        start_hour = random.randint(8, 16)
        return {
            "test_id": f"dts_{secrets.token_hex(4)}",
            "test_number": f"DT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "learner_id": learner.get("learner_id"),
            "learner_name": learner.get("name"),
            "learner_phone": learner.get("phone"),
            "license_category": learner.get("license_category", "Private Car"),
            "test_type": test_type,
            "test_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:{random.choice(['00', '15', '30'])}",
            "location": random.choice(["Traffic Department Riyadh", "Moroor Jeddah", "Moroor Dammam", "Driving School Track", "City Test Center", "Online Theory Platform"]),
            "examiner_name": self._person(),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د'])} {random.choice(['أ', 'ب', 'ج'])}",
            "vehicle_type": random.choice(["School Vehicle", "Examiner Vehicle", "Examiner Sedan", "Student Own Vehicle"]),
            "fee": round(random.uniform(0, 300), 2),
            "currency": "SAR",
            "fee_paid": random.choice([True, True, False]),
            "attempt_number": int(learner.get("previous_attempts", 0)) + 1 if test_type == "Retake" else 1,
            "passed": passed,
            "score": random.randint(60, 100) if passed else random.randint(30, 65) if day <= date.today() else None,
            "errors": random.sample(["Mirror check missed", "Signal not used", "Rolled on hill start", "Parallel parking outside line", "Speed too slow", "Roundabout lane position", "Observation at junction", "None"], k=random.randint(1, 2)) if passed is False else random.sample(["None", "None", "Minor hesitation"], k=1),
            "critical_errors": random.randint(0, 2) if passed is False else 0,
            "instructor_accompanied": random.choice([True, True, False]),
            "result_document_issued": passed is True,
            "license_issued": passed is True and random.choice([True, False]),
            "retake_eligible": passed is False,
            "retake_date": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat() if passed is False else None,
            "status": status_value,
            "notes": random.choice(["", "Test day transport arranged", "Learner arrived early", "Retake fee required", "License collection booked"]),
        }

    @keyword("Generate Driving School Invoice")
    def generate_driving_school_invoice(self, learner=None, package=None, discount_percent=None, status=None):
        """Generates a driving-school invoice with package, extra lessons, discount, VAT and payment.

        Arguments:
        - ``learner`` (default ``None``): Optional learner driver dictionary used to link fields.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``learner_id``, ``learner_name``, ``package``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``installments``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving School Invoice |
        """
        learner = learner or self.generate_learner_driver(package=package)
        package_name = package or learner.get("package", "10 Lessons")
        if package_name not in self.PACKAGES:
            package_name = "10 Lessons"
        lessons_total, price = self.PACKAGES[package_name]
        lines = [{"description": f"{package_name} driving package", "quantity": 1, "unit_price": float(price), "line_total": float(price)}]
        extras_total = 0.0
        for desc, cost in random.sample([("Extra lesson", 85), ("Mock test", 180), ("Test day car rental", 250), ("Home pickup fee", 60), ("Theory course", 150)], k=random.randint(0, 2)):
            extras_total += cost
            lines.append({"description": desc, "quantity": 1, "unit_price": float(cost), "line_total": float(cost)})
        subtotal = round(float(price) + extras_total, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = float(learner.get("amount_paid", 0) or 0)
        today = date.today()
        return {
            "invoice_id": f"dsinv_{secrets.token_hex(5)}",
            "invoice_number": f"DSI-{today.year}-{random.randint(10000, 99999)}",
            "learner_id": learner.get("learner_id"),
            "learner_name": learner.get("name"),
            "package": package_name,
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": round(paid, 2),
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 14, 30]))).isoformat(),
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Bank Transfer", "Installments"]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending"])),
            "installments": random.choice([1, 1, 2, 3]) if random.random() < 0.5 else 1,
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Package valid 6 months", "Refund policy applies", "Includes test day car", "Paid in full"]),
        }
