import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FlightSchoolDataGenerator:
    """
    Robot Framework library for flight-school test data: flight schools, flight
    instructors, students, aircraft, lesson bookings, flight log entries, exams
    and invoices.

    Examples:
    | ${school}= | Generate Flight School | city=Riyadh |
    | ${instructor}= | Generate Flight Instructor | school=${school} |
    | ${booking}= | Generate Flight Lesson Booking | school=${school} | instructor=${instructor} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LESSON_TYPES = ["Discovery Flight", "Intro Flight", "Private Pilot Lesson", "Commercial Pilot Lesson", "Instrument Rating Lesson", "Night Flight Lesson", "Cross-Country Flight", "Solo Practice", "Checkride Preparation", "Simulator Session", "Ground School", "Emergency Procedures", "Mountain Flying", "Multi-Engine Training"]
    AIRCRAFT_TYPES = ["Cessna 152", "Cessna 172", "Cessna 182", "Piper Warrior", "Piper Archer", "Diamond DA40", "Diamond DA42", "Cirrus SR20", "Beechcraft Bonanza", "Robinson R44 Helicopter", "Flight Simulator FNPT II"]
    LICENSE_CLASSES = ["Student Pilot", "Private Pilot", "Commercial Pilot", "Airline Transport Pilot", "Instrument Rated", "Multi-Engine Rated", "Flight Instructor", "Recreational Pilot"]
    WEATHER_CONDITIONS = ["VFR Clear", "VFR Scattered", "Marginal VFR", "IFR", "Windy", "Crosswind", "Hot & High", "Hazy", "Night VFR"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SCHOOL_NAMES = ["Sky Wings Academy", "Riyadh Flight Training", "Desert Aviation School", "Gulf Pilot Academy", "Cloud Nine Aviation", "Horizon Flight School", "Kingdom Aviation Academy", "Blue Sky Training"]
    AIRLINES = ["Saudia", "Flynas", "Flyadeal", "Emirates", "Qatar Airways", "Etihad", "Gulf Air", "Royal Jordanian"]
    EXAM_TYPES = ["Pre-Solo Written", "Private Pilot Written", "Private Pilot Oral", "Private Pilot Checkride", "Instrument Written", "Instrument Checkride", "Commercial Written", "Commercial Checkride", "Flight Review", "Medical Exam"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FlightSchoolDataGenerator.FIRST_NAMES)} {random.choice(FlightSchoolDataGenerator.LAST_NAMES)}"

    @keyword("Get Flight School Lesson Types")
    def get_flight_school_lesson_types(self):
        """Returns supported flight school lesson types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Flight School Lesson Types |
        """
        return list(self.LESSON_TYPES)

    @keyword("Get Flight School Aircraft Types")
    def get_flight_school_aircraft_types(self):
        """Returns supported training aircraft types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Flight School Aircraft Types |
        """
        return list(self.AIRCRAFT_TYPES)

    @keyword("Generate Flight School")
    def generate_flight_school(self, name=None, city=None, status=None):
        """Generates a flight school with fleet, instructors, courses, approvals, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``school_id``, ``school_code``, ``name``, ``owner_name``, ``chief_flight_instructor``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``airport_code``, ``airport_name``, ``founded_year``, ``license_number``, ``license_expiry``, ``approval_types``, ``fleet_count``, ``aircraft_types``, ``simulators_count``, ``instructors_count``, ``students_count``, ``hangar_count``, ``runway_access``, ``ground_school_rooms``, ``briefing_rooms``, ``flight_planning_room``, ``weather_station``, ``maintenance_partner``, ``discovery_flight_price``, ``private_pilot_program_price``, ``commercial_pilot_program_price``, ``instruction_hourly_rate``, ``aircraft_hourly_rate``, ``simulator_hourly_rate``, ``currency``, ``exam_fee``, ``medical_fee``, ``english_proficiency_required``, ``online_booking``, ``financing_available``, ``job_placement_support``, ``airline_partnerships``, ``hostel``, ``cafe``, ``parking_spaces``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Flight School |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SCHOOL_NAMES)} {city}"
        aircraft = random.randint(2, 18)
        return {
            "school_id": f"flsc_{secrets.token_hex(4)}",
            "school_code": f"FS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "chief_flight_instructor": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Airport Road', 'Olaya Street', 'Prince Sultan Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"admissions_{secrets.token_hex(3)}@flightschool.example.sa",
            "website": f"https://www.flightschool_{secrets.token_hex(2)}.example.sa",
            "airport_code": random.choice(["RUH", "JED", "DMM", "TUU", "ELQ", "ABT", "GIZ", "RAE"]),
            "airport_name": random.choice(["King Khalid International Airport", "King Abdulaziz International Airport", "King Fahd International Airport", "Tabuk Regional Airport", "Prince Nayef Bin Abdulaziz Airport"]),
            "founded_year": random.randint(2005, 2023),
            "license_number": f"GACA-FS-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 1200))).isoformat(),
            "approval_types": random.sample(["Private Pilot", "Commercial Pilot", "Instrument Rating", "Multi-Engine", "Night Rating", "Flight Instructor", "UAV Training", "Type Rating"], k=random.randint(3, 6)),
            "fleet_count": aircraft,
            "aircraft_types": random.sample(self.AIRCRAFT_TYPES, k=random.randint(2, 5)),
            "simulators_count": random.randint(1, 6),
            "instructors_count": random.randint(4, 45),
            "students_count": random.randint(20, 500),
            "hangar_count": random.randint(1, 4),
            "runway_access": True,
            "ground_school_rooms": random.randint(1, 8),
            "briefing_rooms": random.randint(1, 6),
            "flight_planning_room": random.choice([True, True, False]),
            "weather_station": random.choice([True, True, False]),
            "maintenance_partner": random.choice([None, None, "Gulf Aviation Maintenance", "SkyTech MRO", "National Aviation Services"]),
            "discovery_flight_price": round(random.uniform(350, 900), 2),
            "private_pilot_program_price": round(random.uniform(35000, 75000), 2),
            "commercial_pilot_program_price": round(random.uniform(90000, 180000), 2),
            "instruction_hourly_rate": round(random.uniform(400, 800), 2),
            "aircraft_hourly_rate": round(random.uniform(700, 1500), 2),
            "simulator_hourly_rate": round(random.uniform(200, 500), 2),
            "currency": "SAR",
            "exam_fee": round(random.uniform(100, 400), 2),
            "medical_fee": round(random.uniform(300, 900), 2),
            "english_proficiency_required": True,
            "online_booking": random.choice([True, True, False]),
            "financing_available": random.choice([False, False, True]),
            "job_placement_support": random.choice([True, True, False]),
            "airline_partnerships": random.sample(self.AIRLINES, k=random.randint(0, 3)),
            "hostel": random.choice([False, False, True]),
            "cafe": random.choice([False, True]),
            "parking_spaces": random.randint(10, 100),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "opening_hours": random.choice(["06:00-22:00", "07:00-20:00", "06:00-20:00", "07:00-22:00", "08:00-20:00"]),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "seasonal", "inactive"]),
            "notes": random.choice(["", "Modern fleet", "Experienced instructors", "Strong airline partnerships", "Fast program completion", "Day and night training", "English instruction available"]),
        }

    @keyword("Generate Flight Instructor")
    def generate_flight_instructor(self, school=None, name=None, status=None):
        """Generates a flight instructor with ratings, hours, specialties, schedule, ratings and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``name``, ``gender``, ``age``, ``school_id``, ``school_name``, ``city``, ``phone``, ``email``, ``employee_id``, ``certificates``, ``license_type``, ``license_number``, ``license_expiry``, ``ratings``, ``medical_class``, ``medical_expiry``, ``total_flight_hours``, ``instruction_hours``, ``hours_last_90_days``, ``languages``, ``specialties``, ``preferred_aircraft``, ``students_assigned``, ``students_completed``, ``checkride_pass_rate_percent``, ``student_rating``, ``reviews_count``, ``employment_type``, ``hourly_rate``, ``worked_weekends``, ``night_qualified``, ``ifr_qualified``, ``upcoming_leave_days``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Flight Instructor |
        """
        school = school or self.generate_flight_school()
        name = name or self._person()
        return {
            "instructor_id": f"flin_{secrets.token_hex(4)}",
            "instructor_code": f"FI-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(23, 55),
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"instructor_{secrets.token_hex(3)}@flightschool.example.sa",
            "employee_id": f"EMP-{random.randint(100000, 999999)}",
            "certificates": random.sample(["CFI", "CFII", "MEI", "Ground Instructor", "Night Instructor", "Instrument Instructor", "Multi-Engine Instructor"], k=random.randint(2, 5)),
            "license_type": random.choice(["Flight Instructor", "Senior Flight Instructor", "Chief Flight Instructor"]),
            "license_number": f"GACA-CFI-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 900))).isoformat(),
            "ratings": random.sample(["Single-Engine Land", "Multi-Engine Land", "Instrument Airplane", "Night", "Complex", "High Performance", "Tailwheel"], k=random.randint(2, 5)),
            "medical_class": random.choice(["Class 1", "Class 1", "Class 2"]),
            "medical_expiry": (date.today() + timedelta(days=random.randint(30, 400))).isoformat(),
            "total_flight_hours": random.randint(350, 12000),
            "instruction_hours": random.randint(100, 8000),
            "hours_last_90_days": random.randint(10, 250),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "specialties": random.sample(["Private Pilot", "Commercial Pilot", "Instrument Training", "Night Flying", "Cross-Country", "Mountain Flying", "Simulator Training", "Checkride Preparation", "Multi-Engine"], k=random.randint(2, 5)),
            "preferred_aircraft": random.choice(school.get("aircraft_types", self.AIRCRAFT_TYPES)),
            "students_assigned": random.randint(1, 15),
            "students_completed": random.randint(5, 250),
            "checkride_pass_rate_percent": round(random.uniform(78, 98), 1),
            "student_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 400),
            "employment_type": random.choice(["Full-time", "Full-time", "Part-time", "Contract"]),
            "hourly_rate": round(random.uniform(350, 750), 2),
            "worked_weekends": random.choice([True, True, False]),
            "night_qualified": random.choice([True, True, False]),
            "ifr_qualified": random.choice([True, True, False]),
            "upcoming_leave_days": random.randint(0, 14),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "flying", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Excellent with nervous students", "Very structured teaching", "Checkride expert", "Patient instructor", "Great IFR trainer", "Top pass rate"]),
        }

    @keyword("Generate Flight Student")
    def generate_flight_student(self, school=None, name=None, city=None, status=None):
        """Generates a flight student with program, license, hours, medical, progress, payments and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``student_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``nationality``, ``national_id``, ``phone``, ``email``, ``city``, ``district``, ``emergency_contact``, ``emergency_phone``, ``school_id``, ``school_name``, ``program``, ``license_class``, ``start_date``, ``expected_graduation``, ``assigned_instructor``, ``ground_school_completed``, ``ground_school_hours``, ``english_proficiency``, ``medical_certificate``, ``medical_expiry``, ``student_pilot_certificate``, ``student_pilot_number``, ``total_flight_hours``, ``solo_hours``, ``dual_hours``, ``night_hours``, ``simulator_hours``, ``cross_country_hours``, ``solo_flights_count``, ``solo_completed``, ``written_exam_passed``, ``checkride_passed``, ``lessons_completed``, ``lessons_remaining``, ``next_lesson_focus``, ``attendance_percent``, ``total_program_cost``, ``amount_paid``, ``balance_due``, ``payment_plan``, ``currency``, ``scholarship``, ``visa_required``, ``housing_required``, ``career_goal``, ``crm_completed``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Flight Student |
        """
        school = school or self.generate_flight_school()
        name = name or self._person()
        city = city or school.get("city", random.choice(self.CITIES))
        age = random.randint(17, 45)
        return {
            "student_id": f"flst_{secrets.token_hex(4)}",
            "student_number": f"FST-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Jordanian", "Syrian", "Sudanese", "Yemeni"]),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"student_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "program": random.choice(["Private Pilot License", "Commercial Pilot License", "Instrument Rating", "Multi-Engine Rating", "Flight Instructor Course", "Discovery Flight", "Recreational Pilot", "Airline Cadet Program", "UAV License"]),
            "license_class": random.choice(self.LICENSE_CLASSES),
            "start_date": (date.today() - timedelta(days=random.randint(10, 700))).isoformat(),
            "expected_graduation": (date.today() + timedelta(days=random.randint(30, 500))).isoformat(),
            "assigned_instructor": self._person(),
            "ground_school_completed": random.choice([True, True, False]),
            "ground_school_hours": random.randint(0, 120),
            "english_proficiency": random.choice(["passed", "passed", "pending", "needs_training"]),
            "medical_certificate": random.choice(["Class 1", "Class 1", "Class 2", "Pending", "Not Started"]),
            "medical_expiry": (date.today() + timedelta(days=random.randint(30, 500))).isoformat() if random.choice([False, True]) else None,
            "student_pilot_certificate": random.choice([True, True, False]),
            "student_pilot_number": f"SP-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "total_flight_hours": round(random.uniform(0, 250), 1),
            "solo_hours": round(random.uniform(0, 80), 1),
            "dual_hours": round(random.uniform(0, 180), 1),
            "night_hours": round(random.uniform(0, 50), 1),
            "simulator_hours": round(random.uniform(0, 60), 1),
            "cross_country_hours": round(random.uniform(0, 80), 1),
            "solo_flights_count": random.randint(0, 30),
            "solo_completed": random.choice([True, False]),
            "written_exam_passed": random.choice([True, False]),
            "checkride_passed": random.choice([True, False]) if random.choice([False, True]) else None,
            "lessons_completed": random.randint(0, 120),
            "lessons_remaining": random.randint(0, 80),
            "next_lesson_focus": random.choice(["Steep turns", "Slow flight", "Stalls", "Traffic pattern", "Takeoffs and landings", "Cross-country planning", "Instrument approaches", "Emergency procedures", "Night flying"]),
            "attendance_percent": round(random.uniform(65, 100), 1),
            "total_program_cost": round(random.uniform(35000, 180000), 2),
            "amount_paid": round(random.uniform(0, 150000), 2),
            "balance_due": round(random.uniform(0, 60000), 2),
            "payment_plan": random.choice(["Pay as you go", "Installments", "Full program paid", "Financing", "Employer sponsored"]),
            "currency": "SAR",
            "scholarship": random.choice([False, False, False, True]),
            "visa_required": random.choice([False, False, True]),
            "housing_required": random.choice([False, False, True]),
            "career_goal": random.choice(["Airline pilot", "Private flying", "Corporate pilot", "Cargo pilot", "Flight instructor", "Charter pilot", "Recreational flying"]),
            "crm_completed": random.choice([True, False]),
            "status": status or random.choice(["active", "active", "active", "active", "solo_stage", "checkride_stage", "graduated", "paused", "withdrawn"]),
            "notes": random.choice(["", "Strong student", "Needs more landings practice", "Aiming for airline cadet", "Solo approved", "Checkride scheduled", "Paying installments"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Flight Lesson Booking")
    def generate_flight_lesson_booking(self, school=None, student=None, instructor=None, aircraft=None, lesson_type=None, days_from_now=None, status=None):
        """Generates a flight lesson booking with schedule, aircraft, instructor, weather, pricing and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``aircraft`` (default ``None``): Optional aircraft value; the default or a generated value is used when omitted.
        - ``lesson_type`` (default ``None``): Optional lesson type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``school_id``, ``school_name``, ``city``, ``student_id``, ``student_name``, ``student_phone``, ``instructor_id``, ``instructor_name``, ``aircraft_id``, ``aircraft_registration``, ``aircraft_type``, ``lesson_type``, ``lesson_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``briefing_minutes``, ``dual_lesson``, ``solo_lesson``, ``lesson_objectives``, ``lesson_topics``, ``flight_plan_filed``, ``weather_briefing_completed``, ``weather_forecast``, ``weather_actual``, ``go_no_go``, ``aircraft_available``, ``instructor_available``, ``fuel_stops``, ``planned_route``, ``planned_flight_hours``, ``actual_flight_hours``, ``aircraft_fee``, ``instructor_fee``, ``ground_fee``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``cancellation_reason``, ``checked_in``, ``completed``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Flight Lesson Booking |
        """
        school = school or self.generate_flight_school()
        student = student or self.generate_flight_student(school)
        instructor = instructor or self.generate_flight_instructor(school)
        aircraft = aircraft or self.generate_flight_school_aircraft(school)
        lesson_type = lesson_type or random.choice(self.LESSON_TYPES)
        if lesson_type not in self.LESSON_TYPES:
            lesson_type = "Private Pilot Lesson"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(6, 20)
        duration = random.choice([60, 90, 120, 150, 180])
        dual = lesson_type != "Solo Practice"
        aircraft_rate = float(aircraft.get("hourly_rate", school.get("aircraft_hourly_rate", 900)))
        instructor_rate = float(instructor.get("hourly_rate", school.get("instruction_hourly_rate", 500)))
        aircraft_fee = round(aircraft_rate * (duration / 60.0), 2)
        instructor_fee = round(instructor_rate * (duration / 60.0), 2) if dual else 0.0
        ground_fee = round(random.uniform(0, 150), 2)
        subtotal = round(aircraft_fee + instructor_fee + ground_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        return {
            "booking_id": f"flbk_{secrets.token_hex(5)}",
            "booking_reference": f"FLB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "student_phone": student.get("phone"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "aircraft_id": aircraft.get("aircraft_id"),
            "aircraft_registration": aircraft.get("registration"),
            "aircraft_type": aircraft.get("aircraft_type"),
            "lesson_type": lesson_type,
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration + 30)),
            "duration_minutes": duration,
            "briefing_minutes": 30,
            "dual_lesson": dual,
            "solo_lesson": not dual,
            "lesson_objectives": random.sample(["Steep turns", "Slow flight", "Power-off stalls", "Power-on stalls", "Traffic pattern", "Touch and go", "Crosswind landings", "Navigation", "Emergency procedures", "Instrument scan", "Holding patterns", "Approach briefing"], k=random.randint(2, 4)),
            "lesson_topics": random.sample(["Pre-flight inspection", "Taxi", "Takeoff", "Climb", "Cruise", "Descent", "Landing", "Radio communications", "Airspace rules", "Weather briefing", "Weight and balance"], k=random.randint(2, 5)),
            "flight_plan_filed": random.choice([True, True, False]),
            "weather_briefing_completed": random.choice([True, True, False]),
            "weather_forecast": random.choice(self.WEATHER_CONDITIONS),
            "weather_actual": random.choice(self.WEATHER_CONDITIONS) if day <= date.today() else None,
            "go_no_go": random.choice(["go", "go", "go", "no_go", "pending"]) if day <= date.today() else "pending",
            "aircraft_available": random.choice([True, True, True, False]),
            "instructor_available": random.choice([True, True, True, False]),
            "fuel_stops": random.choice([0, 0, 0, 1]),
            "planned_route": random.choice(["Local traffic pattern", "Local practice area", "Cross-country RUH - DMM", "Cross-country RUH - JED", "Navigation training area"]),
            "planned_flight_hours": round(duration / 60.0, 2),
            "actual_flight_hours": round((duration / 60.0) * random.uniform(0.8, 1.0), 2) if day <= date.today() else None,
            "aircraft_fee": aircraft_fee,
            "instructor_fee": instructor_fee,
            "ground_fee": ground_fee,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Mada", "Credit Card", "Cash", "Student Account", "Installment"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid", "account_charge"]),
            "booking_channel": random.choice(["Phone", "Website", "App", "Walk-in", "Instructor"]),
            "cancellation_reason": random.choice([None, None, "Weather", "Aircraft maintenance", "Student unavailable", "Instructor unavailable"]) if random.choice([False, False, True]) else None,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "completed": random.choice([True, True, False]) if day <= date.today() else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "confirmed", "in_progress", "completed", "completed", "cancelled", "weather_cancelled", "no_show"]),
            "notes": random.choice(["", "Student requested extra landings", "Crosswind practice", "Checkride prep", "Bring logbook", "Night flying", "Short briefing"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Flight School Aircraft")
    def generate_flight_school_aircraft(self, school=None, aircraft_type=None, status=None):
        """Generates a training aircraft with registration, avionics, airworthiness, hours, rate and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``aircraft_type`` (default ``None``): Optional aircraft type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``aircraft_id``, ``registration``, ``aircraft_code``, ``aircraft_type``, ``make``, ``model``, ``year``, ``school_id``, ``school_name``, ``city``, ``category``, ``seats``, ``engine_count``, ``engine_type``, ``avionics``, ``ifr_equipped``, ``night_equipped``, ``autopilot``, ``airworthiness_expiry``, ``annual_inspection_due``, ``transponder_check_due``, ``total_hours``, ``hours_since_overhaul``, ``hours_until_next_inspection``, ``fuel_type``, ``fuel_capacity_liters``, ``current_fuel_percent``, ``maintenance_status``, ``last_maintenance_date``, ``next_maintenance_date``, ``open_squawks``, ``insurance_policy``, ``insurance_expiry``, ``hourly_rate``, ``currency``, ``assigned_instructor``, ``current_student``, ``parking_spot``, ``available_now``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Flight School Aircraft |
        """
        school = school or self.generate_flight_school()
        aircraft_type = aircraft_type or random.choice(school.get("aircraft_types", self.AIRCRAFT_TYPES))
        if aircraft_type not in self.AIRCRAFT_TYPES:
            aircraft_type = "Cessna 172"
        tail = f"HZ-{random.randint(100, 999)}{random.choice(['A', 'B', 'C', 'D', 'F', 'G'])}"
        return {
            "aircraft_id": f"flac_{secrets.token_hex(4)}",
            "registration": tail,
            "aircraft_code": f"AC-{random.randint(100, 999)}",
            "aircraft_type": aircraft_type,
            "make": aircraft_type.split()[0],
            "model": " ".join(aircraft_type.split()[1:]),
            "year": random.randint(2005, 2025),
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "category": "Simulator" if "Simulator" in aircraft_type else ("Helicopter" if "Helicopter" in aircraft_type else "Airplane"),
            "seats": random.choice([2, 2, 4, 6]),
            "engine_count": random.choice([1, 1, 1, 2]),
            "engine_type": random.choice(["Piston", "Turboprop", "Jet", "Electric", "Simulator"]),
            "avionics": random.sample(["Garmin G1000", "Garmin GNS 430", "Garmin G5", "Avidyne", "Glass Cockpit", "ADS-B Out", "Autopilot", "WAAS GPS"], k=random.randint(3, 6)),
            "ifr_equipped": random.choice([True, True, False]),
            "night_equipped": random.choice([True, True, False]),
            "autopilot": random.choice([True, False]),
            "airworthiness_expiry": (date.today() + timedelta(days=random.randint(20, 365))).isoformat(),
            "annual_inspection_due": (date.today() + timedelta(days=random.randint(10, 300))).isoformat(),
            "transponder_check_due": (date.today() + timedelta(days=random.randint(10, 300))).isoformat(),
            "total_hours": round(random.uniform(500, 18000), 1),
            "hours_since_overhaul": round(random.uniform(50, 1800), 1),
            "hours_until_next_inspection": round(random.uniform(5, 100), 1),
            "fuel_type": random.choice(["Avgas 100LL", "Jet A1", "Mogas", "Electric", "N/A"]),
            "fuel_capacity_liters": random.randint(0, 600),
            "current_fuel_percent": random.randint(15, 100),
            "maintenance_status": random.choice(["airworthy", "airworthy", "airworthy", "inspection_due", "maintenance", "grounded"]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 60))).isoformat(),
            "open_squawks": random.sample(["None", "None", "None", "Landing light intermittent", "Left fuel gauge slow", "GPS button sticky", "Cabin door seal leak"], k=random.randint(1, 2)),
            "insurance_policy": f"AV-{random.randint(100000, 999999)}",
            "insurance_expiry": (date.today() + timedelta(days=random.randint(30, 500))).isoformat(),
            "hourly_rate": round(random.uniform(600, 1800), 2),
            "currency": "SAR",
            "assigned_instructor": self._person() if random.choice([False, True]) else None,
            "current_student": self._person() if random.choice([False, True]) else None,
            "parking_spot": random.choice(["Hangar 1", "Hangar 2", "Apron A", "Apron B", "Tie-down 12", "Simulator Room"]),
            "available_now": random.choice([True, False]),
            "status": status or random.choice(["available", "available", "available", "booked", "in_flight", "maintenance", "inspection_due", "grounded", "retired"]),
            "notes": random.choice(["", "New avionics", "Great training aircraft", "Student favorite", "Needs annual soon", "Simulator unit", "Fuel efficient"]),
        }

    @keyword("Generate Flight Log Entry")
    def generate_flight_log_entry(self, student=None, instructor=None, aircraft=None, booking=None):
        """Generates a flight logbook entry with route, times, landings, maneuvers, conditions and remarks.

        Arguments:
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``aircraft`` (default ``None``): Optional aircraft value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.

        Returns:
        Dictionary with keys: ``log_id``, ``log_number``, ``booking_id``, ``booking_reference``, ``student_id``, ``student_name``, ``instructor_id``, ``instructor_name``, ``school_name``, ``aircraft_id``, ``aircraft_registration``, ``aircraft_type``, ``flight_date``, ``date``, ``departure_time``, ``arrival_time``, ``departure_airport``, ``arrival_airport``, ``route``, ``total_time_hours``, ``dual_received_hours``, ``solo_hours``, ``pic_hours``, ``night_hours``, ``instrument_hours``, ``simulator_hours``, ``cross_country_hours``, ``landings_day``, ``landings_night``, ``approaches``, ``holds``, ``maneuvers``, ``weather_conditions``, ``wind_knots``, ``visibility_km``, ``temperature_c``, ``fuel_used_liters``, ``oil_added_liters``, ``flight_remarks``, ``instructor_signature``, ``student_signature``, ``endorsement``, ``fault_reported``, ``currency``, ``verified``, ``notes``.

        Example:
        | ${result}= | Generate Flight Log Entry |
        """
        booking = booking or self.generate_flight_lesson_booking()
        student = student or {"student_id": booking.get("student_id"), "name": booking.get("student_name")}
        instructor = instructor or {"instructor_id": booking.get("instructor_id"), "name": booking.get("instructor_name")}
        aircraft = aircraft or {"aircraft_id": booking.get("aircraft_id"), "registration": booking.get("aircraft_registration"), "aircraft_type": booking.get("aircraft_type")}
        flight_date = booking.get("lesson_date", date.today().isoformat())
        start_dt = self._now() - timedelta(days=random.randint(0, 30))
        total_time = round(float(booking.get("actual_flight_hours", booking.get("planned_flight_hours", 1.5)) or 1.5), 2)
        dual = bool(booking.get("dual_lesson", True))
        return {
            "log_id": f"fllg_{secrets.token_hex(5)}",
            "log_number": f"LOG-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "school_name": booking.get("school_name"),
            "aircraft_id": aircraft.get("aircraft_id"),
            "aircraft_registration": aircraft.get("registration") or booking.get("aircraft_registration"),
            "aircraft_type": aircraft.get("aircraft_type") or booking.get("aircraft_type"),
            "flight_date": flight_date,
            "date": flight_date,
            "departure_time": booking.get("start_time", "08:00"),
            "arrival_time": random.choice(["09:30", "10:00", "11:15", "12:30", "14:45", "16:20"]),
            "departure_airport": random.choice(["OERK", "OEJN", "OEDF", "OETB", "OEAO", "OEKK"]),
            "arrival_airport": random.choice(["OERK", "OEJN", "OEDF", "OETB", "OEAO", "OEKK"]),
            "route": booking.get("planned_route", "Local practice area"),
            "total_time_hours": total_time,
            "dual_received_hours": total_time if dual else 0.0,
            "solo_hours": 0.0 if dual else total_time,
            "pic_hours": total_time,
            "night_hours": round(random.uniform(0, 1.5), 1) if random.choice([False, False, True]) else 0.0,
            "instrument_hours": round(random.uniform(0, 1.0), 1) if random.choice([False, False, True]) else 0.0,
            "simulator_hours": round(random.uniform(0, 1.0), 1) if "Simulator" in str(aircraft.get("aircraft_type", "")) else 0.0,
            "cross_country_hours": round(random.uniform(0, 2.5), 1) if "Cross" in str(booking.get("planned_route", "")) else 0.0,
            "landings_day": random.randint(1, 12),
            "landings_night": random.randint(0, 3) if random.choice([False, True]) else 0,
            "approaches": random.randint(0, 6),
            "holds": random.randint(0, 3) if random.choice([False, True]) else 0,
            "maneuvers": random.sample(["Steep turns", "Slow flight", "Power-off stall", "Power-on stall", "S-turns", "Turns around a point", "Emergency descent", "Go-around", "Short field landing", "Soft field landing"], k=random.randint(2, 5)),
            "weather_conditions": random.choice(self.WEATHER_CONDITIONS),
            "wind_knots": random.randint(3, 25),
            "visibility_km": random.choice([5, 8, 10, 15, 20]),
            "temperature_c": round(random.uniform(15, 42), 1),
            "fuel_used_liters": round(random.uniform(20, 160), 1),
            "oil_added_liters": round(random.uniform(0, 1.5), 2),
            "flight_remarks": random.choice(["", "Good progress on steep turns", "Landings improving", "Strong crosswind practice", "First solo completed", "Instrument scan improving", "Need work on radio calls"]),
            "instructor_signature": random.choice([True, True, True, False]),
            "student_signature": True,
            "endorsement": random.choice([None, None, None, "Solo endorsement", "Solo cross-country endorsement", "Flight review completed", "Checkride endorsement", "Night endorsement"]),
            "fault_reported": random.choice([None, None, None, "Landing light flicker", "GPS slow boot", "Cabin vent rattle"]),
            "currency": "SAR",
            "verified": random.choice([True, True, True, False]),
            "notes": random.choice(["", "Logged by instructor", "Student logged after debrief", "Checkride prep flight", "Solo flight", "Cross-country entry"]),
        }

    @keyword("Generate Flight School Exam")
    def generate_flight_school_exam(self, school=None, student=None, exam_type=None, days_from_now=None, status=None):
        """Generates a flight school exam/checkride record with schedule, examiner, score, result and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``exam_type`` (default ``None``): Optional exam type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``exam_id``, ``exam_number``, ``school_id``, ``school_name``, ``city``, ``student_id``, ``student_name``, ``program``, ``instructor_name``, ``exam_type``, ``written_exam``, ``practical_exam``, ``exam_date``, ``start_time``, ``duration_minutes``, ``location``, ``examiner_name``, ``examiner_organization``, ``examiner_number``, ``questions_count``, ``correct_answers``, ``score_percent``, ``passing_score_percent``, ``passed``, ``attempt_number``, ``failed_areas``, ``oral_questions``, ``practical_maneuvers``, ``recheck_required``, ``recheck_date``, ``certificate_issued``, ``certificate_number``, ``score_report_url``, ``fee``, ``currency``, ``payment_status``, ``instructor_recommendation_signed``, ``student_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Flight School Exam |
        """
        school = school or self.generate_flight_school()
        student = student or self.generate_flight_student(school)
        exam_type = exam_type or random.choice(self.EXAM_TYPES)
        if exam_type not in self.EXAM_TYPES:
            exam_type = "Private Pilot Written"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-20, -5, 0, 0, 1, 2, 5, 7, 14]))
        written = "Written" in exam_type
        max_score = 100 if written else 100
        passed = random.choice([True, True, True, False])
        score = random.randint(70, 100) if passed else random.randint(45, 69)
        fee = round(float(school.get("exam_fee", 150)) * random.uniform(0.9, 1.2), 2) if written else round(random.uniform(800, 2500), 2)
        return {
            "exam_id": f"flex_{secrets.token_hex(5)}",
            "exam_number": f"EX-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "program": student.get("program"),
            "instructor_name": student.get("assigned_instructor"),
            "exam_type": exam_type,
            "written_exam": written,
            "practical_exam": not written,
            "exam_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "14:00"]),
            "duration_minutes": random.choice([45, 60, 90, 120, 150, 180]),
            "location": random.choice(["Testing Center", "Ground School Room", "Briefing Room 1", "Aircraft", "Simulator Room"]),
            "examiner_name": self._person(),
            "examiner_organization": random.choice(["GACA", "Designated Pilot Examiner", "School Chief Instructor", "Testing Center"]),
            "examiner_number": f"DPE-{random.randint(1000, 9999)}" if not written else None,
            "questions_count": random.randint(40, 60) if written else None,
            "correct_answers": random.randint(30, 60) if written else None,
            "score_percent": score,
            "passing_score_percent": 70,
            "passed": passed,
            "attempt_number": random.randint(1, 3),
            "failed_areas": random.sample(["Airspace", "Weather", "Navigation", "Performance", "Regulations", "Aerodynamics", "Weight & Balance", "Flight Planning", "Systems", "Emergencies"], k=random.randint(0, 3)) if not passed else [],
            "oral_questions": random.randint(5, 20) if not written else None,
            "practical_maneuvers": random.sample(["Slow flight", "Stalls", "Steep turns", "Emergency descent", "Landings", "Go-around", "Cross-country plan", "Night operations", "Instrument approach", "Holding"], k=random.randint(3, 6)) if not written else [],
            "recheck_required": not passed,
            "recheck_date": (day + timedelta(days=random.randint(7, 30))).isoformat() if not passed else None,
            "certificate_issued": passed and exam_type in ("Private Pilot Checkride", "Commercial Checkride", "Instrument Checkride"),
            "certificate_number": f"PPL-{random.randint(100000, 999999)}" if passed and random.choice([False, True]) else None,
            "score_report_url": f"https://docs.flightschool.example.sa/exams/{secrets.token_hex(4)}.pdf",
            "fee": fee,
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "instructor_recommendation_signed": random.choice([True, True, False]),
            "student_notes": random.choice(["", "Need more weather study", "Confident in maneuvers", "Exam went well", "Recheck scheduled", "Passed first try"]),
            "status": status or (("passed" if passed else random.choice(["failed", "passed", "passed"])) if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "completed", "cancelled"])),
            "notes": random.choice(["", "Written exam", "Checkride", "Oral exam", "Recheck", "GACA examiner", "Great result"]),
        }

    @keyword("Generate Flight School Invoice")
    def generate_flight_school_invoice(self, school=None, student=None, booking=None, discount_percent=None, status=None):
        """Generates a flight school invoice with aircraft/instructor/ground fees, exams, discount, VAT and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``school_id``, ``school_name``, ``city``, ``student_id``, ``student_name``, ``student_phone``, ``program``, ``booking_id``, ``booking_reference``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``account_credit``, ``scholarship_applied``, ``employer_sponsored``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Flight School Invoice |
        """
        school = school or self.generate_flight_school()
        student = student or self.generate_flight_student(school)
        booking = booking or self.generate_flight_lesson_booking(school=school, student=student)
        lines = [
            {"description": f"{booking.get('lesson_type')} - {booking.get('aircraft_type')} {booking.get('duration_minutes')} min ({booking.get('lesson_date')})", "quantity": 1, "unit_price": float(booking.get("aircraft_fee", 0)), "line_total": round(float(booking.get("aircraft_fee", 0)), 2)},
        ]
        instructor_fee = float(booking.get("instructor_fee", 0) or 0)
        if instructor_fee > 0:
            lines.append({"description": f"Flight instructor - {booking.get('instructor_name')}", "quantity": 1, "unit_price": instructor_fee, "line_total": round(instructor_fee, 2)})
        ground_fee = float(booking.get("ground_fee", 0) or 0)
        if ground_fee > 0:
            lines.append({"description": "Pre/post flight briefing and ground instruction", "quantity": 1, "unit_price": ground_fee, "line_total": round(ground_fee, 2)})
        if random.choice([False, False, True]):
            exam_fee = float(school.get("exam_fee", 150))
            lines.append({"description": "Written exam fee", "quantity": 1, "unit_price": exam_fee, "line_total": exam_fee})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"flinv_{secrets.token_hex(5)}",
            "invoice_number": f"FSI-{today.year}-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "student_phone": student.get("phone"),
            "program": student.get("program"),
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "service_date": booking.get("lesson_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "CADET10", "FAMILY5"]),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Mada", "Credit Card", "Cash", "Student Account", "Installment"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "account_credit": round(random.uniform(0, 1000), 2) if random.choice([False, False, True]) else 0.0,
            "scholarship_applied": bool(student.get("scholarship", False)),
            "employer_sponsored": random.choice([False, False, False, True]),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for training with us", "Payment due before next lesson", "Student account charge", "Installment plan active", "Checkride fee included"]),
        }
