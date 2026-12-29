import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ChildcareDataGenerator:
    """
    Robot Framework library for childcare/daycare test data: centers, children,
    enrollments, attendance, daily reports, staff and pickup authorizations.

    Examples:
    | ${center}= | Generate Childcare Center |
    | ${child}= | Generate Child Profile | age_months=30 |
    | ${report}= | Generate Daily Child Report | child=${child} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CENTER_TYPES = ["Nursery", "Preschool", "Daycare", "Montessori", "After-School Care", "Kindergarten", "Special Needs Center"]
    AGE_GROUPS = ["Infant (0-12m)", "Toddler (1-2y)", "Preschool (3-4y)", "Pre-K (4-5y)", "School Age (5-10y)"]
    GENDERS = ["male", "female"]
    ALLERGIES = ["Peanuts", "Tree Nuts", "Milk", "Eggs", "Wheat", "Soy", "Fish", "Shellfish", "Sesame", "Strawberries", "None"]
    DIETARY = ["Regular", "Vegetarian", "Vegan", "Halal", "Gluten-Free", "Dairy-Free", "Nut-Free", "Egg-Free"]
    MEALS = ["Breakfast", "Morning Snack", "Lunch", "Afternoon Snack", "Dinner"]
    ACTIVITIES = ["Circle Time", "Art & Crafts", "Outdoor Play", "Story Time", "Music & Movement", "Blocks & Puzzles", "Sensory Play", "Nap Time", "Learning Centers", "Water Play"]
    MOODS = ["happy", "happy", "happy", "calm", "tired", "energetic", "fussy", "upset"]
    INCIDENT_TYPES = ["Minor Scratch", "Bite", "Fall", "Fever", "Allergic Reaction", "Behavioral Note", "Head Bump", "Other"]
    STAFF_ROLES = ["Lead Teacher", "Assistant Teacher", "Caregiver", "Center Director", "Nurse", "Cook", "Floater", "Special Education Specialist"]
    ATTENDANCE_STATUSES = ["present", "present", "present", "present", "absent", "late", "picked_up_early", "holiday"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Yousef", "Mariam", "Faisal", "Huda", "Ziad", "Reem", "Ali", "Hana"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Shammari", "Al-Malki"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _age_group(age_months):
        months = int(age_months)
        if months < 12:
            return "Infant (0-12m)"
        if months < 36:
            return "Toddler (1-2y)"
        if months < 48:
            return "Preschool (3-4y)"
        if months < 60:
            return "Pre-K (4-5y)"
        return "School Age (5-10y)"

    @staticmethod
    def _birth_date(age_months):
        days = int(age_months) * 30 + random.randint(0, 25)
        return date.today() - timedelta(days=days)

    @keyword("Get Childcare Center Types")
    def get_childcare_center_types(self):
        """Returns supported childcare center types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Childcare Center Types |
        """
        return list(self.CENTER_TYPES)

    @keyword("Get Childcare Age Groups")
    def get_childcare_age_groups(self):
        """Returns supported age groups.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Childcare Age Groups |
        """
        return list(self.AGE_GROUPS)

    @keyword("Generate Childcare Center")
    def generate_childcare_center(self, name=None, center_type=None, city=None, capacity=None, license_status=None):
        """Generates a childcare center with license, capacity, rooms, staff and hours.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``center_type`` (default ``None``): Optional recycling center type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``license_status`` (default ``None``): Optional license status override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``center_id``, ``center_name``, ``center_type``, ``license_number``, ``license_status``, ``license_expiry_date``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``director_name``, ``capacity``, ``enrolled_children``, ``available_spots``, ``age_groups``, ``classrooms``, ``staff_count``, ``opening_time``, ``closing_time``, ``extended_hours``, ``meals_included``, ``transport_available``, ``curriculum``, ``languages``, ``monthly_fee``, ``registration_fee``, ``currency``, ``rating``, ``created_at``.

        Example:
        | ${result}= | Generate Childcare Center |
        """
        center_type = center_type or random.choice(self.CENTER_TYPES)
        if center_type not in self.CENTER_TYPES:
            raise ValueError(f"Unsupported center_type '{center_type}'")
        city = city or random.choice(self.CITIES)
        cap = int(capacity) if capacity is not None else random.choice([20, 35, 50, 75, 100, 150, 200])
        enrolled = random.randint(0, cap)
        license_expiry = date.today() + timedelta(days=random.choice([-30, 30, 180, 365, 730]))
        return {
            "center_id": f"ctr_{secrets.token_hex(4)}",
            "center_name": name or f"{random.choice(['Little Stars', 'Sunshine', 'Bright Minds', 'Happy Kids', 'Green Garden', 'Future Leaders'])} {center_type}",
            "center_type": center_type,
            "license_number": f"CH-{random.randint(100000, 999999)}",
            "license_status": license_status or ("valid" if license_expiry >= date.today() else random.choice(["expired", "pending_renewal"])),
            "license_expiry_date": license_expiry.isoformat(),
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Shati"]),
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, Building {random.randint(1000, 9999)}",
            "phone": f"+9661{random.randint(10000000, 99999999)}",
            "email": f"info_{secrets.token_hex(3)}@example.sa",
            "director_name": f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}",
            "capacity": cap,
            "enrolled_children": enrolled,
            "available_spots": cap - enrolled,
            "age_groups": random.sample(self.AGE_GROUPS, k=random.randint(2, 4)),
            "classrooms": random.randint(3, 12),
            "staff_count": max(4, cap // random.randint(4, 8)),
            "opening_time": random.choice(["06:30", "07:00", "07:30"]),
            "closing_time": random.choice(["15:30", "16:00", "17:00", "18:00"]),
            "extended_hours": random.choice([True, False]),
            "meals_included": random.choice([True, True, False]),
            "transport_available": random.choice([True, False]),
            "curriculum": random.choice(["National Curriculum", "Montessori", "Reggio Emilia", "Play-Based", "Bilingual Arabic/English", "STEM Focused"]),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "monthly_fee": round(random.uniform(1200, 6500), 2),
            "registration_fee": round(random.uniform(100, 1000), 2),
            "currency": "SAR",
            "rating": round(random.uniform(3.5, 5.0), 1),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(30, 2000))),
        }

    @keyword("Generate Child Profile")
    def generate_child_profile(self, age_months=None, gender=None, center_id=None, national_id=None):
        """Generates a child profile with age group, allergies, guardian and enrollment data.

        Arguments:
        - ``age_months`` (default ``None``): Optional duration/value for age months; generated when omitted.
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``center_id`` (default ``None``): Optional center identifier; generated when omitted.
        - ``national_id`` (default ``None``): Optional national identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``child_id``, ``full_name``, ``first_name``, ``last_name``, ``gender``, ``birth_date``, ``age_months``, ``age_years``, ``age_group``, ``center_id``, ``national_id``, ``nationality``, ``language_at_home``, ``allergies``, ``has_allergies``, ``medical_conditions``, ``medications``, ``dietary_restrictions``, ``potty_trained``, ``nap_required``, ``guardian``, ``emergency_contact``, ``status``, ``enrolled_at``, ``photo_consent``, ``created_at``, ``name``, ``relation``, ``phone``, ``email``.

        Example:
        | ${result}= | Generate Child Profile |
        """
        months = int(age_months) if age_months is not None else random.randint(6, 96)
        gender = gender or random.choice(self.GENDERS)
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        birth = self._birth_date(months)
        guardian_first = random.choice(self.FIRST_NAMES)
        guardian_relation = random.choice(["Father", "Mother", "Legal Guardian"])
        allergies = random.sample([a for a in self.ALLERGIES if a != "None"], k=min(len([a for a in self.ALLERGIES if a != "None"]), random.randint(0, 2)))
        id_body = f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}"
        return {
            "child_id": f"chd_{secrets.token_hex(4)}",
            "full_name": f"{first} {last}",
            "first_name": first,
            "last_name": last,
            "gender": gender,
            "birth_date": birth.isoformat(),
            "age_months": months,
            "age_years": round(months / 12.0, 1),
            "age_group": self._age_group(months),
            "center_id": center_id or f"ctr_{secrets.token_hex(3)}",
            "national_id": national_id or id_body,
            "nationality": random.choice(["Saudi", "Saudi", "Egyptian", "Jordanian", "Sudanese", "Syrian", "Yemeni"]),
            "language_at_home": random.choice(["Arabic", "English", "Arabic & English", "Urdu"]),
            "allergies": allergies,
            "has_allergies": len(allergies) > 0,
            "medical_conditions": random.sample(["Asthma", "Eczema", "EpiPen Required", "Seizure Disorder", "None"], k=1),
            "medications": random.choice(["", "", "Inhaler as needed", "Antihistamine on file", "EpiPen kept at center"]),
            "dietary_restrictions": random.sample(self.DIETARY, k=random.randint(1, 2)),
            "potty_trained": months >= 36 and random.choice([True, True, False]),
            "nap_required": months < 60,
            "guardian": {
                "name": f"{guardian_first} {last}",
                "relation": guardian_relation,
                "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
                "email": f"parent_{secrets.token_hex(3)}@example.sa",
                "national_id": id_body,
            },
            "emergency_contact": f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)} - +9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "status": random.choice(["enrolled", "enrolled", "enrolled", "waitlisted", "withdrawn", "graduated"]),
            "enrolled_at": (date.today() - timedelta(days=random.randint(1, 500))).isoformat(),
            "photo_consent": random.choice([True, True, False]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Childcare Enrollment")
    def generate_childcare_enrollment(self, child=None, center=None, plan=None, status=None):
        """Generates an enrollment record with schedule, tuition, discounts and contract dates.

        Arguments:
        - ``child`` (default ``None``): Optional child value; the default or a generated value is used when omitted.
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_number``, ``child_id``, ``child_name``, ``age_group``, ``center_id``, ``center_name``, ``plan``, ``schedule_days``, ``daily_hours``, ``start_date``, ``end_date``, ``monthly_fee``, ``discount_type``, ``discount_percent``, ``discount_amount``, ``net_monthly_fee``, ``registration_fee``, ``deposit``, ``currency``, ``billing_day``, ``transport_included``, ``meals_included``, ``status``, ``contract_signed``, ``documents_complete``, ``created_at``.

        Example:
        | ${result}= | Generate Childcare Enrollment |
        """
        child = child or self.generate_child_profile()
        center = center or self.generate_childcare_center()
        plan = plan or random.choice(["Full Time", "Part Time Morning", "Part Time Afternoon", "3 Days/Week", "2 Days/Week", "Drop-In"])
        monthly_map = {"Full Time": 1.0, "Part Time Morning": 0.65, "Part Time Afternoon": 0.6, "3 Days/Week": 0.7, "2 Days/Week": 0.5, "Drop-In": 0.35}
        monthly = round(float(center.get("monthly_fee", 2500)) * monthly_map.get(plan, 1.0), 2)
        discount_type = random.choice(["None", "Sibling", "Early Bird", "Annual Payment", "Corporate", "Scholarship"])
        discount_percent = {"None": 0, "Sibling": 10, "Early Bird": 5, "Annual Payment": 8, "Corporate": 15, "Scholarship": 25}.get(discount_type, 0)
        discount = round(monthly * discount_percent / 100.0, 2)
        net = round(monthly - discount, 2)
        start = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "enrollment_id": f"enr_{secrets.token_hex(4)}",
            "enrollment_number": f"ENR-{date.today().year}-{random.randint(10000, 99999)}",
            "child_id": child.get("child_id"),
            "child_name": child.get("full_name"),
            "age_group": child.get("age_group"),
            "center_id": center.get("center_id"),
            "center_name": center.get("center_name"),
            "plan": plan,
            "schedule_days": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri"], k=5 if plan == "Full Time" else random.randint(2, 4)),
            "daily_hours": f"{center.get('opening_time', '07:00')} - {random.choice(['12:00', '15:30', '17:00'])}",
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "monthly_fee": monthly,
            "discount_type": discount_type,
            "discount_percent": discount_percent,
            "discount_amount": discount,
            "net_monthly_fee": net,
            "registration_fee": float(center.get("registration_fee", 500)),
            "deposit": round(net * 0.25, 2),
            "currency": "SAR",
            "billing_day": random.choice([1, 5, 10, 15, 25]),
            "transport_included": center.get("transport_available", False) and random.choice([True, False]),
            "meals_included": center.get("meals_included", False),
            "status": status or random.choice(["active", "active", "active", "pending_payment", "waitlisted", "completed", "cancelled"]),
            "contract_signed": random.choice([True, True, True, False]),
            "documents_complete": random.choice([True, True, False]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
        }

    @keyword("Generate Child Attendance Record")
    def generate_child_attendance_record(self, child=None, center=None, attendance_date=None, status=None):
        """Generates a daily attendance record with drop-off/pickup times and signer.

        Arguments:
        - ``child`` (default ``None``): Optional child value; the default or a generated value is used when omitted.
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``attendance_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``attendance_id``, ``child_id``, ``child_name``, ``center_id``, ``attendance_date``, ``status``, ``present``, ``check_in_time``, ``check_out_time``, ``hours_attended``, ``late_minutes``, ``absence_reason``, ``dropped_off_by``, ``picked_up_by``, ``pickup_authorized``, ``temperature_on_arrival_c``, ``meals_served``, ``nap_minutes``, ``notes``, ``recorded_at``.

        Example:
        | ${result}= | Generate Child Attendance Record |
        """
        child = child or self.generate_child_profile()
        center = center or self.generate_childcare_center()
        day = date.fromisoformat(str(attendance_date)[:10]) if attendance_date else date.today()
        status = status or random.choice(self.ATTENDANCE_STATUSES)
        present = status in ("present", "late", "picked_up_early")
        drop = f"{random.randint(6, 9):02d}:{random.randint(0, 59):02d}"
        pickup = f"{random.randint(12, 18):02d}:{random.randint(0, 59):02d}"
        return {
            "attendance_id": f"att_{secrets.token_hex(4)}",
            "child_id": child.get("child_id"),
            "child_name": child.get("full_name"),
            "center_id": center.get("center_id") or child.get("center_id"),
            "attendance_date": day.isoformat(),
            "status": status,
            "present": present,
            "check_in_time": drop if present else None,
            "check_out_time": pickup if present else None,
            "hours_attended": round(max(0.0, int(pickup.split(":")[0]) - int(drop.split(":")[0]) + random.uniform(-0.5, 0.5)), 2) if present else 0.0,
            "late_minutes": random.randint(1, 45) if status == "late" else 0,
            "absence_reason": None if present else random.choice(["Sick", "Family Travel", "Holiday", "Appointment", "No Show", "Weather"]),
            "dropped_off_by": random.choice(["Father", "Mother", "Grandparent", "Driver", "Bus"]),
            "picked_up_by": random.choice(["Father", "Mother", "Grandparent", "Authorized Driver", "Bus"]) if present else None,
            "pickup_authorized": random.choice([True, True, True, False]) if present else None,
            "temperature_on_arrival_c": round(random.uniform(36.2, 37.9), 1) if present else None,
            "meals_served": random.sample(self.MEALS, k=random.randint(1, 4)) if present else [],
            "nap_minutes": random.choice([0, 30, 45, 60, 90, 120]) if present else 0,
            "notes": random.choice(["", "Happy and active", "Slept well", "Ate well", "Minor cough reported", "Grandmother picked up early"]),
            "recorded_at": self._iso(self._now() - timedelta(days=random.randint(0, 1))),
        }

    @keyword("Generate Daily Child Report")
    def generate_daily_child_report(self, child=None, attendance=None, teacher_name=None, report_date=None):
        """Generates a daily childcare report with meals, naps, mood, activities and notes.

        Arguments:
        - ``child`` (default ``None``): Optional child value; the default or a generated value is used when omitted.
        - ``attendance`` (default ``None``): Optional attendance value; the default or a generated value is used when omitted.
        - ``teacher_name`` (default ``None``): Optional teacher name override; a realistic value is chosen when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``child_id``, ``child_name``, ``center_id``, ``report_date``, ``teacher_name``, ``attendance_status``, ``arrival_time``, ``departure_time``, ``mood``, ``overall_day``, ``meals``, ``meal_count``, ``nap_start``, ``nap_minutes``, ``diaper_changes``, ``potty_trips``, ``activities``, ``learning_notes``, ``photos_taken``, ``incidents``, ``bathroom_notes``, ``items_needed``, ``teacher_message``, ``parent_acknowledged``, ``sent_at``.

        Example:
        | ${result}= | Generate Daily Child Report |
        """
        child = child or self.generate_child_profile()
        attendance = attendance or self.generate_child_attendance_record(child=child)
        day = report_date or attendance.get("attendance_date") or date.today().isoformat()
        meals = []
        for meal in random.sample(self.MEALS, k=random.randint(2, 4)):
            meals.append({
                "meal": meal,
                "items": random.choice(["Rice & chicken, fruit", "Pasta, salad, yogurt", "Sandwich, soup, banana", "Oats, milk, berries", "Grilled fish, vegetables"]),
                "consumed": random.choice(["all", "all", "most", "half", "little", "none"]),
                "notes": random.choice(["", "Loved the fruit", "Refused vegetables", "Asked for seconds"]),
            })
        return {
            "report_id": f"drep_{secrets.token_hex(4)}",
            "child_id": child.get("child_id"),
            "child_name": child.get("full_name"),
            "center_id": child.get("center_id"),
            "report_date": str(day)[:10],
            "teacher_name": teacher_name or f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}",
            "attendance_status": attendance.get("status", "present"),
            "arrival_time": attendance.get("check_in_time"),
            "departure_time": attendance.get("check_out_time"),
            "mood": random.choice(self.MOODS),
            "overall_day": random.choice(["Great day", "Great day", "Good day", "Good day", "Okay day", "Difficult day"]),
            "meals": meals,
            "meal_count": len(meals),
            "nap_start": f"{random.randint(11, 13):02d}:{random.choice(['00', '15', '30'])}",
            "nap_minutes": random.choice([0, 30, 45, 60, 90, 120]),
            "diaper_changes": random.randint(0, 5) if child.get("age_months", 30) < 36 else 0,
            "potty_trips": random.randint(0, 5) if child.get("age_months", 30) >= 36 else 0,
            "activities": random.sample(self.ACTIVITIES, k=random.randint(3, 6)),
            "learning_notes": random.choice(["Recognized new letters", "Shared toys with friends", "Practiced counting 1-10", "Improved fine motor skills", "Sang songs during circle time", "Participated in group play"]),
            "photos_taken": random.randint(0, 5),
            "incidents": [],
            "bathroom_notes": random.choice(["Normal", "Needed extra assistance", "No issues", "Told teacher when needed"]),
            "items_needed": random.sample(["Extra clothes", "Diapers", "Wipes", "Water bottle", "Naptime blanket", "None"], k=random.randint(1, 2)),
            "teacher_message": random.choice(["Thank you for a wonderful day!", "Please bring extra clothes tomorrow.", "Great progress this week.", "Child was a bit tired today.", "See you tomorrow!"]),
            "parent_acknowledged": random.choice([True, True, False]),
            "sent_at": self._iso(self._now() - timedelta(hours=random.randint(1, 12))),
        }

    @keyword("Generate Childcare Staff Member")
    def generate_childcare_staff(self, center=None, role=None, name=None):
        """Generates a childcare staff member with credentials, shift and training.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``name`` (default ``None``): Optional display name override.

        Returns:
        Dictionary with keys: ``staff_id``, ``employee_number``, ``full_name``, ``role``, ``center_id``, ``center_name``, ``age_group_assigned``, ``phone``, ``email``, ``nationality``, ``years_experience``, ``education``, ``certifications``, ``first_aid_expiry``, ``background_check_valid``, ``shift_start``, ``shift_end``, ``hourly_rate``, ``monthly_salary``, ``currency``, ``hire_date``, ``status``, ``rating``.

        Example:
        | ${result}= | Generate Childcare Staff Member |
        """
        center = center or self.generate_childcare_center()
        role = role or random.choice(self.STAFF_ROLES)
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        years_exp = random.randint(0, 20)
        return {
            "staff_id": f"stf_{secrets.token_hex(4)}",
            "employee_number": f"EMP-{random.randint(10000, 99999)}",
            "full_name": name or f"{first} {last}",
            "role": role,
            "center_id": center.get("center_id"),
            "center_name": center.get("center_name"),
            "age_group_assigned": random.choice(self.AGE_GROUPS),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"staff_{secrets.token_hex(3)}@example.sa",
            "nationality": random.choice(["Saudi", "Saudi", "Egyptian", "Jordanian", "Sudanese", "Filipino", "Indian"]),
            "years_experience": years_exp,
            "education": random.choice(["High School Diploma", "Diploma in Early Childhood", "Bachelor in Education", "Bachelor in Psychology", "Master in Education"]),
            "certifications": random.sample(["CPR", "First Aid", "Child Protection", "Food Safety", "Early Childhood Education", "Special Needs Training", "Fire Safety"], k=random.randint(2, 5)),
            "first_aid_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "background_check_valid": random.choice([True, True, True, False]),
            "shift_start": random.choice(["06:30", "07:00", "07:30", "12:00"]),
            "shift_end": random.choice(["15:00", "15:30", "16:00", "18:00"]),
            "hourly_rate": round(random.uniform(20, 75), 2),
            "monthly_salary": round(random.uniform(3500, 15000), 2),
            "currency": "SAR",
            "hire_date": (date.today() - timedelta(days=random.randint(30, 2000))).isoformat(),
            "status": random.choice(["active", "active", "active", "on_leave", "terminated"]),
            "rating": round(random.uniform(3.5, 5.0), 1),
        }

    @keyword("Generate Pickup Authorization")
    def generate_pickup_authorization(self, child=None, center=None, authorized_person=None, active=None):
        """Generates an authorized pickup person record with ID, relation and validity.

        Arguments:
        - ``child`` (default ``None``): Optional child value; the default or a generated value is used when omitted.
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``authorized_person`` (default ``None``): Optional authorized person value; the default or a generated value is used when omitted.
        - ``active`` (default ``None``): Boolean active flag.

        Returns:
        Dictionary with keys: ``authorization_id``, ``child_id``, ``child_name``, ``center_id``, ``authorized_name``, ``relation``, ``phone``, ``id_type``, ``id_number``, ``photo_on_file``, ``days_allowed``, ``time_window``, ``valid_from``, ``valid_until``, ``active``, ``emergency_override``, ``guardian_approved``, ``approved_by``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Pickup Authorization |
        """
        child = child or self.generate_child_profile()
        center = center or self.generate_childcare_center()
        relation = random.choice(["Grandparent", "Aunt", "Uncle", "Family Friend", "Authorized Driver", "Sibling", "Nanny"])
        name = authorized_person or f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}"
        valid_until = date.today() + timedelta(days=random.choice([-10, 30, 180, 365, 730]))
        return {
            "authorization_id": f"pk_{secrets.token_hex(4)}",
            "child_id": child.get("child_id"),
            "child_name": child.get("full_name"),
            "center_id": center.get("center_id") or child.get("center_id"),
            "authorized_name": name,
            "relation": relation,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "id_type": random.choice(["National ID", "Iqama", "Passport", "Driving License"]),
            "id_number": f"{random.randint(1000000000, 9999999999)}",
            "photo_on_file": random.choice([True, True, False]),
            "days_allowed": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri"], k=random.randint(1, 5)),
            "time_window": random.choice(["Any time", "Morning only", "Afternoon only", "15:00-18:00"]),
            "valid_from": (date.today() - timedelta(days=random.randint(1, 180))).isoformat(),
            "valid_until": valid_until.isoformat(),
            "active": bool(active) if active is not None else valid_until >= date.today() and random.choice([True, True]),
            "emergency_override": random.choice([True, False]),
            "guardian_approved": random.choice([True, True, True, False]),
            "approved_by": f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 200))),
            "notes": random.choice(["", "Verify ID at pickup", "Only in emergencies", "Parent requested no calls", "Pickup after 2 PM only"]),
        }

    @keyword("Generate Child Incident Report")
    def generate_child_incident_report(self, child=None, center=None, incident_type=None, severity=None):
        """Generates a childcare incident report with first aid, notification and follow-up.

        Arguments:
        - ``child`` (default ``None``): Optional child value; the default or a generated value is used when omitted.
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``child_id``, ``child_name``, ``center_id``, ``center_name``, ``incident_type``, ``severity``, ``description``, ``location``, ``witnesses``, ``occurred_at``, ``first_aid_given``, ``first_aid_details``, ``medical_attention``, ``parent_notified``, ``notification_time``, ``parent_response``, ``corrective_action``, ``staff_involved``, ``status``, ``follow_up_required``, ``follow_up_date``, ``insurance_claim``, ``created_at``.

        Example:
        | ${result}= | Generate Child Incident Report |
        """
        child = child or self.generate_child_profile()
        center = center or self.generate_childcare_center()
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        severity = severity or random.choice(["minor", "minor", "minor", "moderate", "major"])
        occurred = self._now() - timedelta(days=random.randint(0, 15), hours=random.randint(1, 8))
        first_aid = incident_type not in ("Behavioral Note", "Other") and random.choice([True, True, False])
        return {
            "incident_id": f"inc_{secrets.token_hex(4)}",
            "incident_number": f"INC-{random.randint(100000, 999999)}",
            "child_id": child.get("child_id"),
            "child_name": child.get("full_name"),
            "center_id": center.get("center_id"),
            "center_name": center.get("center_name"),
            "incident_type": incident_type,
            "severity": severity,
            "description": f"During {random.choice(self.ACTIVITIES).lower()}, the child experienced {incident_type.lower()}.",
            "location": random.choice(["Classroom", "Playground", "Nap Room", "Dining Area", "Bathroom", "Hallway", "Bus"]),
            "witnesses": random.sample(["Lead Teacher", "Assistant Teacher", "Floater", "Other Child", "Nurse"], k=random.randint(1, 3)),
            "occurred_at": self._iso(occurred),
            "first_aid_given": first_aid,
            "first_aid_details": random.choice(["Ice pack applied", "Wound cleaned and bandaged", "Rest and water", "Temperature monitored", "None required"]) if first_aid else "None required",
            "medical_attention": severity == "major" and random.choice([True, False]) or severity == "moderate" and random.choice([True, False]),
            "parent_notified": random.choice([True, True, True, False]),
            "notification_time": self._iso(occurred + timedelta(minutes=random.randint(5, 90))),
            "parent_response": random.choice(["Acknowledged", "Requested call", "Will pick up early", "No response", None]),
            "corrective_action": random.choice(["Increased supervision", "Equipment removed", "Area inspected", "Staff reminder issued", "No further action"]),
            "staff_involved": f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}",
            "status": random.choice(["open", "report_filed", "parent_contacted", "closed", "closed"]),
            "follow_up_required": severity in ("moderate", "major"),
            "follow_up_date": (occurred.date() + timedelta(days=random.randint(1, 7))).isoformat() if severity in ("moderate", "major") else None,
            "insurance_claim": severity == "major",
            "created_at": self._iso(occurred + timedelta(minutes=random.randint(10, 60))),
        }
