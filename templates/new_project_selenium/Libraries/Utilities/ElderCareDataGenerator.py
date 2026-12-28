import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ElderCareDataGenerator:
    """
    Robot Framework library for elder-care test data: care facilities, caregivers,
    residents, care plans, visits, medication administration records, activities
    and invoices.

    Examples:
    | ${facility}= | Generate Elder Care Facility | city=Riyadh |
    | ${resident}= | Generate Elder Care Resident | facility=${facility} | care_level=Assisted Living |
    | ${plan}= | Generate Elder Care Plan | resident=${resident} | caregiver=${caregiver} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CARE_SERVICES = ["Assisted Living", "Memory Care", "Skilled Nursing", "Respite Care", "Independent Living", "Home Care", "Day Care", "Palliative Care", "Rehabilitation", "Dementia Care", "Post-Surgery Recovery", "Medication Management", "Physiotherapy", "Occupational Therapy", "Speech Therapy", "Meal Assistance", "Mobility Assistance", "Bathing & Grooming", "Transportation", "Housekeeping"]
    ROOM_TYPES = ["Private Room", "Semi-Private Room", "Shared Room", "Studio Apartment", "One-Bedroom Apartment", "Memory Care Room", "Respite Room", "Deluxe Suite"]
    CARE_LEVELS = ["Independent", "Minimal Assistance", "Moderate Assistance", "High Assistance", "Memory Care", "Skilled Nursing", "Palliative"]
    MOBILITY_LEVELS = ["Independent", "Cane", "Walker", "Wheelchair", "Bed-bound", "Assisted Transfer"]
    COGNITIVE_STATUSES = ["Alert and Oriented", "Mild Forgetfulness", "Moderate Confusion", "Advanced Memory Loss", "Non-verbal"]
    BLOOD_TYPES = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    RELATIONSHIPS = ["Son", "Daughter", "Spouse", "Grandson", "Granddaughter", "Nephew", "Niece", "Legal Guardian", "Friend"]
    MEDICATIONS = ["Amlodipine", "Metformin", "Atorvastatin", "Lisinopril", "Levothyroxine", "Metoprolol", "Losartan", "Omeprazole", "Aspirin", "Paracetamol", "Insulin", "Donepezil", "Memantine", "Vitamin D", "Calcium", "Warfarin"]
    MEDICATION_FREQUENCIES = ["Once daily", "Twice daily", "Three times daily", "Every 4 hours", "At bedtime", "Every other day", "Weekly"]
    ROUTES = ["Oral", "Topical", "Sublingual", "Injection", "Inhaled", "Eye drops"]
    VISIT_TYPES = ["Routine Check", "Family Visit", "Physiotherapy Session", "Doctor Round", "Nurse Assessment", "Social Work Visit", "Chaplain Visit", "Occupational Therapy", "Dietitian Consultation", "Emergency Visit"]
    ACTIVITIES = ["Morning Stretching", "Arts & Crafts", "Bingo", "Memory Games", "Music Therapy", "Gardening", "Cooking Class", "Walking Club", "Book Club", "Movie Afternoon", "Religious Gathering", "Pet Therapy", "Dance Session", "Board Games", "Reminiscence Group", "Chair Yoga", "Painting", "Baking"]
    INVOICE_STATUSES = ["draft", "issued", "sent", "partial", "paid", "paid", "paid", "insurance_pending", "overdue", "void"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    ELDER_FIRST_NAMES = ["Abdullah", "Fatimah", "Ibrahim", "Maryam", "Salih", "Aisha", "Hassan", "Zainab", "Yousef", "Khadija", "Mansour", "Noura", "Saad", "Hind", "Ali", "Sara"]
    FACILITY_NAMES = ["Al Wafa Elder Care", "Golden Years Home", "Serenity Care Residence", "Al Noor Senior Living", "Grace Care Center", "Family Care Home", "Peaceful Pines", "Dar Al Salam Care"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ElderCareDataGenerator.FIRST_NAMES)} {random.choice(ElderCareDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _elder_name():
        return f"{random.choice(ElderCareDataGenerator.ELDER_FIRST_NAMES)} {random.choice(ElderCareDataGenerator.LAST_NAMES)}"

    @keyword("Get Elder Care Services")
    def get_elder_care_services(self):
        """Returns supported elder care services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Elder Care Services |
        """
        return list(self.CARE_SERVICES)

    @keyword("Get Elder Care Room Types")
    def get_elder_care_room_types(self):
        """Returns supported elder care accommodation room types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Elder Care Room Types |
        """
        return list(self.ROOM_TYPES)

    @keyword("Generate Elder Care Facility")
    def generate_elder_care_facility(self, name=None, city=None, status=None):
        """Generates an elder care facility with capacity, staff, services, safety, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``facility_id``, ``facility_code``, ``name``, ``owner_name``, ``administrator``, ``director_of_nursing``, ``city``, ``district``, ``address``, ``phone``, ``emergency_line``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``building_area_sqm``, ``bed_capacity``, ``occupied_beds``, ``private_rooms``, ``semi_private_rooms``, ``studio_apartments``, ``memory_care_beds``, ``skilled_nursing_beds``, ``respite_beds``, ``staff_count``, ``caregivers_count``, ``nurses_count``, ``physiotherapists_count``, ``doctors_on_call``, ``services``, ``care_levels_supported``, ``room_types``, ``accepts_dementia``, ``accepts_mobility_impaired``, ``accepts_palliative``, ``accepts_respite``, ``pets_allowed``, ``family_visits_24_7``, ``religious_services``, ``physical_therapy_room``, ``memory_garden``, ``pharmacy_on_site``, ``lab_services``, ``emergency_call_system``, ``wheelchair_accessible``, ``cctv_common_areas``, ``fire_sprinkler_system``, ``private_room_monthly``, ``semi_private_monthly``, ``shared_room_monthly``, ``respite_daily_rate``, ``care_level_addon_monthly``, ``currency``, ``insurance_accepted``, ``government_contracted``, ``family_portal``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elder Care Facility |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FACILITY_NAMES)} {city}"
        capacity = random.randint(20, 300)
        return {
            "facility_id": f"ecfac_{secrets.token_hex(4)}",
            "facility_code": f"EC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "administrator": self._person(),
            "director_of_nursing": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_line": f"920{random.randint(100000, 999999)}",
            "email": f"care_{secrets.token_hex(3)}@eldercare.example.sa",
            "website": f"https://www.eldercare_{secrets.token_hex(2)}.example.sa",
            "license_number": f"MOH-EC-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 1100))).isoformat(),
            "founded_year": random.randint(2005, 2023),
            "building_area_sqm": round(random.uniform(800, 12000), 1),
            "bed_capacity": capacity,
            "occupied_beds": random.randint(0, capacity),
            "private_rooms": random.randint(5, capacity // 2),
            "semi_private_rooms": random.randint(5, capacity // 3),
            "studio_apartments": random.randint(0, capacity // 5),
            "memory_care_beds": random.randint(0, 40),
            "skilled_nursing_beds": random.randint(0, 50),
            "respite_beds": random.randint(0, 20),
            "staff_count": random.randint(15, 250),
            "caregivers_count": random.randint(8, 120),
            "nurses_count": random.randint(4, 60),
            "physiotherapists_count": random.randint(1, 12),
            "doctors_on_call": random.choice([True, True, False]),
            "services": random.sample(self.CARE_SERVICES, k=random.randint(8, 15)),
            "care_levels_supported": random.sample(self.CARE_LEVELS, k=random.randint(4, 7)),
            "room_types": random.sample(self.ROOM_TYPES, k=random.randint(4, 7)),
            "accepts_dementia": random.choice([True, True, False]),
            "accepts_mobility_impaired": random.choice([True, True, True, False]),
            "accepts_palliative": random.choice([True, False]),
            "accepts_respite": random.choice([True, True, False]),
            "pets_allowed": random.choice([False, False, True]),
            "family_visits_24_7": random.choice([True, True, False]),
            "religious_services": random.choice([True, True, False]),
            "physical_therapy_room": random.choice([True, True, False]),
            "memory_garden": random.choice([True, True, False]),
            "pharmacy_on_site": random.choice([True, False]),
            "lab_services": random.choice([False, False, True]),
            "emergency_call_system": True,
            "wheelchair_accessible": True,
            "cctv_common_areas": random.choice([True, True, False]),
            "fire_sprinkler_system": True,
            "private_room_monthly": round(random.uniform(6000, 18000), 2),
            "semi_private_monthly": round(random.uniform(4000, 11000), 2),
            "shared_room_monthly": round(random.uniform(2500, 7000), 2),
            "respite_daily_rate": round(random.uniform(250, 900), 2),
            "care_level_addon_monthly": round(random.uniform(500, 3500), 2),
            "currency": "SAR",
            "insurance_accepted": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Insurance", "Salama", "Walaa", "Self-pay"], k=random.randint(2, 5)),
            "government_contracted": random.choice([True, False]),
            "family_portal": random.choice([True, True, False]),
            "rating": round(random.uniform(3.9, 5.0), 1),
            "reviews_count": random.randint(10, 1500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "full", "renovation", "closed"]),
            "notes": random.choice(["", "Highly rated memory care", "Family visits anytime", "Multilingual staff", "New rehabilitation wing", "Physician on call", "Garden views"]),
        }

    @keyword("Generate Caregiver")
    def generate_caregiver(self, facility=None, name=None, role=None, status=None):
        """Generates an elder care caregiver with role, certifications, shift, training, ratings and status.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``caregiver_id``, ``caregiver_code``, ``name``, ``gender``, ``age``, ``facility_id``, ``facility_name``, ``city``, ``phone``, ``email``, ``role``, ``specialization``, ``employment_type``, ``experience_years``, ``languages``, ``certifications``, ``background_check_passed``, ``health_check_valid``, ``tuberculosis_test_valid``, ``shift``, ``work_days``, ``assigned_residents_count``, ``max_residents_load``, ``hourly_rate``, ``overtime_hours_this_month``, ``training_hours_this_year``, ``years_at_facility``, ``incidents_reported``, ``commendations``, ``patient_rating``, ``reviews_count``, ``can_lift_assistance``, ``medication_certified``, ``dementia_certified``, ``employment_start_date``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Caregiver |
        """
        facility = facility or self.generate_elder_care_facility()
        name = name or self._person()
        role = role or random.choice(["Certified Nursing Assistant", "Registered Nurse", "Licensed Practical Nurse", "Caregiver", "Home Health Aide", "Physiotherapist", "Occupational Therapist", "Activity Coordinator", "Social Worker", "Dietitian"])
        return {
            "caregiver_id": f"ecgv_{secrets.token_hex(4)}",
            "caregiver_code": f"CG-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": random.randint(21, 62),
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"staff_{secrets.token_hex(3)}@eldercare.example.sa",
            "role": role,
            "specialization": random.choice(["Dementia Care", "Memory Care", "Palliative Care", "Rehabilitation", "Geriatric Nursing", "Mobility Support", "Diabetes Care", "Wound Care", "Fall Prevention"]),
            "employment_type": random.choice(["Full-time", "Part-time", "Contract", "PRN", "Live-in"]),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "Filipino", "Urdu", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "certifications": random.sample(["Licensed Nurse", "BLS", "ACLS", "First Aid & CPR", "Dementia Care Certificate", "Patient Handling", "Infection Control", "Medication Administration", "Fall Prevention", "Food Safety"], k=random.randint(2, 5)),
            "background_check_passed": random.choice([True, True, True, False]),
            "health_check_valid": random.choice([True, True, False]),
            "tuberculosis_test_valid": random.choice([True, True, False]),
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating", "Split", "On-call"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "assigned_residents_count": random.randint(0, 25),
            "max_residents_load": random.choice([8, 10, 12, 15, 20]),
            "hourly_rate": round(random.uniform(35, 180), 2),
            "overtime_hours_this_month": random.randint(0, 40),
            "training_hours_this_year": random.randint(0, 80),
            "years_at_facility": round(random.uniform(0.2, 15), 1),
            "incidents_reported": random.randint(0, 3),
            "commendations": random.randint(0, 8),
            "patient_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 300),
            "can_lift_assistance": random.choice([True, True, False]),
            "medication_certified": role in ("Registered Nurse", "Licensed Practical Nurse") or random.choice([False, True]),
            "dementia_certified": random.choice([False, False, True]),
            "employment_start_date": (date.today() - timedelta(days=random.randint(10, 5000))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Patient and kind", "Excellent dementia care", "Strong clinical skills", "Team leader", "Fluent English", "Handles challenging behaviors well"]),
        }

    @keyword("Generate Elder Care Resident")
    def generate_elder_care_resident(self, facility=None, caregiver=None, name=None, care_level=None, status=None):
        """Generates an elder care resident with personal details, medical profile, room, contacts, billing and status.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``caregiver`` (default ``None``): Optional caregiver value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``care_level`` (default ``None``): Optional care level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``resident_id``, ``resident_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``nationality``, ``national_id``, ``blood_type``, ``religion``, ``marital_status``, ``facility_id``, ``facility_name``, ``city``, ``admission_date``, ``care_level``, ``primary_caregiver_id``, ``primary_caregiver_name``, ``health_insurance``, ``insurance_policy_number``, ``primary_doctor``, ``primary_diagnoses``, ``allergies``, ``mobility``, ``uses_walker``, ``uses_wheelchair``, ``cognitive_status``, ``fall_risk``, ``bed_rails_required``, ``assistance_with_adl``, ``diet``, ``fluid_restriction_liters``, ``smoking_status``, ``room_type``, ``room_number``, ``bed_number``, ``floor``, ``emergency_contact_name``, ``emergency_contact_relationship``, ``emergency_contact_phone``, ``power_of_attorney_name``, ``dNR_order``, ``monthly_fee``, ``care_addon_fee``, ``payment_method``, ``payment_status``, ``currency``, ``admission_notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Elder Care Resident |
        """
        facility = facility or self.generate_elder_care_facility()
        caregiver = caregiver or self.generate_caregiver(facility)
        name = name or self._elder_name()
        care_level = care_level or random.choice(self.CARE_LEVELS)
        if care_level not in self.CARE_LEVELS:
            care_level = "Assisted Living"
        age = random.randint(65, 98)
        room_type = random.choice(self.ROOM_TYPES)
        monthly = {"Private Room": facility.get("private_room_monthly", 9000), "Semi-Private Room": facility.get("semi_private_monthly", 7000), "Shared Room": facility.get("shared_room_monthly", 4500)}.get(room_type, round(random.uniform(5000, 14000), 2))
        return {
            "resident_id": f"ecrs_{secrets.token_hex(4)}",
            "resident_number": f"RES-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Yemeni", "Syrian", "Jordanian", "Sudanese"]),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "blood_type": random.choice(self.BLOOD_TYPES),
            "religion": random.choice(["Muslim", "Muslim", "Muslim", "Christian", "None"]),
            "marital_status": random.choice(["Married", "Widowed", "Widowed", "Divorced", "Single"]),
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "admission_date": (date.today() - timedelta(days=random.randint(5, 1800))).isoformat(),
            "care_level": care_level,
            "primary_caregiver_id": caregiver.get("caregiver_id"),
            "primary_caregiver_name": caregiver.get("name"),
            "health_insurance": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Insurance", "Salama", "Self-pay", "Government"]),
            "insurance_policy_number": f"POL-{random.randint(100000, 999999)}",
            "primary_doctor": f"Dr. {self._person()}",
            "primary_diagnoses": random.sample(["Hypertension", "Type 2 Diabetes", "Arthritis", "Heart Disease", "Osteoporosis", "Dementia", "Parkinson's Disease", "COPD", "Kidney Disease", "High Cholesterol", "Vision Loss", "Hearing Loss"], k=random.randint(1, 4)),
            "allergies": random.sample(["None", "None", "Penicillin", "Sulfa drugs", "Peanuts", "Dust", "Latex", "Aspirin", "Shellfish"], k=random.randint(1, 2)),
            "mobility": random.choice(self.MOBILITY_LEVELS),
            "uses_walker": random.choice([False, True]),
            "uses_wheelchair": random.choice([False, False, True]),
            "cognitive_status": random.choice(self.COGNITIVE_STATUSES),
            "fall_risk": random.choice(["low", "low", "medium", "medium", "high"]),
            "bed_rails_required": random.choice([False, False, True]),
            "assistance_with_adl": random.sample(["Bathing", "Dressing", "Toileting", "Feeding", "Mobility", "Grooming", "Medication"], k=random.randint(1, 5)),
            "diet": random.choice(["Regular", "Diabetic", "Low Sodium", "Soft", "Pureed", "Renal", "Vegetarian", "Low Fat"]),
            "fluid_restriction_liters": random.choice([None, None, 1.0, 1.2, 1.5]),
            "smoking_status": random.choice(["Never", "Former", "Current"]),
            "room_type": room_type,
            "room_number": f"{random.randint(1, 6)}{random.choice(['A', 'B', 'C'])}-{random.randint(1, 40):02d}",
            "bed_number": random.choice(["A", "B"]),
            "floor": random.choice([1, 2, 3, 4]),
            "emergency_contact_name": self._person(),
            "emergency_contact_relationship": random.choice(self.RELATIONSHIPS),
            "emergency_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "power_of_attorney_name": self._person() if random.choice([False, True]) else None,
            "dNR_order": random.choice([False, False, False, True]),
            "monthly_fee": round(float(monthly), 2),
            "care_addon_fee": round(float(facility.get("care_level_addon_monthly", 1500) or 1500) * random.uniform(0.3, 1.2), 2) if care_level != "Independent" else 0.0,
            "payment_method": random.choice(["Bank Transfer", "Credit Card", "Insurance", "Family Account", "Government Contract"]),
            "payment_status": random.choice(["current", "current", "current", "pending", "past_due"]),
            "currency": "SAR",
            "admission_notes": random.choice(["", "Family involved in care decisions", "Prefers morning activities", "Needs memory support", "Recent hospital recovery", "Independent but likes company"]),
            "status": status or random.choice(["active", "active", "active", "active", "under_assessment", "hospitalized", "respite", "discharged", "deceased"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 700))),
        }

    @keyword("Generate Elder Care Plan")
    def generate_elder_care_plan(self, resident=None, caregiver=None, facility=None, review_days=None):
        """Generates a person-centered elder care plan with goals, interventions, schedule, review dates and status.

        Arguments:
        - ``resident`` (default ``None``): Optional resident value; the default or a generated value is used when omitted.
        - ``caregiver`` (default ``None``): Optional caregiver value; the default or a generated value is used when omitted.
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``review_days`` (default ``None``): Optional day offset/value for review days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``resident_id``, ``resident_name``, ``facility_id``, ``facility_name``, ``city``, ``constructed_by_caregiver_id``, ``constructed_by_caregiver_name``, ``created_date``, ``care_level``, ``care_goals``, ``interventions``, ``personal_care_needs``, ``mobility_plan``, ``nutrition_plan``, ``falls_prevention_plan``, ``medication_management``, ``therapy_sessions_per_week``, ``activity_preferences``, ``social_engagement_plan``, ``communication_needs``, ``family_involvement_level``, ``family_decisions``, ``advance_directives``, ``emergency_protocol``, ``next_review_date``, ``last_reviewed_date``, ``resident_goals_met_count``, ``family_acknowledged``, ``family_signature_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elder Care Plan |
        """
        resident = resident or self.generate_elder_care_resident()
        facility = facility or {"facility_id": resident.get("facility_id"), "name": resident.get("facility_name"), "city": resident.get("city")}
        caregiver = caregiver or self.generate_caregiver(facility)
        review_day = date.today() + timedelta(days=int(review_days) if review_days is not None else random.choice([7, 14, 30, 60, 90]))
        return {
            "plan_id": f"ecpl_{secrets.token_hex(4)}",
            "plan_number": f"CARE-{random.randint(100000, 999999)}",
            "resident_id": resident.get("resident_id"),
            "resident_name": resident.get("name"),
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "constructed_by_caregiver_id": caregiver.get("caregiver_id"),
            "constructed_by_caregiver_name": caregiver.get("name"),
            "created_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "care_level": resident.get("care_level", random.choice(self.CARE_LEVELS)),
            "care_goals": random.sample(["Maintain mobility", "Prevent falls", "Improve hydration", "Maintain medication adherence", "Social engagement", "Improve sleep quality", "Nutritional support", "Memory stimulation", "Pain management", "Skin integrity", "Bathing independence", "Safe transfers"], k=random.randint(2, 5)),
            "interventions": random.sample(["Assist with morning care", "Medication reminders", "Range-of-motion exercises", "Fall precautions", "Hydration schedule", "Cognitive games", "Physiotherapy 3x/week", "Dietitian meal plan", "Skin checks", "Behavior monitoring", "Repositioning every 2 hours", "Speech therapy"], k=random.randint(3, 6)),
            "personal_care_needs": random.sample(["Bathing", "Dressing", "Grooming", "Oral care", "Incontinence care", "Toileting", "Feeding"], k=random.randint(1, 4)),
            "mobility_plan": random.choice(["Walk independently", "Walker with standby", "Wheelchair push", "Two-person transfer", "Bed rest with repositioning"]),
            "nutrition_plan": random.choice(["Regular diet", "Diabetic diet", "Low-sodium diet", "Soft diet", "High-protein supplement", "Fluid monitoring"]),
            "falls_prevention_plan": random.choice(["Bed rails", "Bed/chair alarm", "Non-skid socks", "Call bell within reach", "Anti-slip mat", "Supervised walking"]),
            "medication_management": random.choice(["Self-administer with monitor", "Nurse administered", "Blister pack", "Reminder calls", "Family managed"]),
            "therapy_sessions_per_week": random.randint(0, 5),
            "activity_preferences": random.sample(self.ACTIVITIES, k=random.randint(2, 5)),
            "social_engagement_plan": random.choice(["Group activities", "One-on-one visits", "Family calls", "Pet visits", "Religious services", "Letter writing"]),
            "communication_needs": random.choice(["Normal", "Speak slowly", "Hearing aid", "Arabic only", "English only", "Visual aids"]),
            "family_involvement_level": random.choice(["High", "High", "Medium", "Low"]),
            "family_decisions": random.sample(["Diet choices", "Activity participation", "Room changes", "Medical appointments", "Financial"], k=random.randint(1, 3)),
            "advance_directives": random.choice(["On file", "In progress", "None", "DNR documented", "Power of attorney documented"]),
            "emergency_protocol": "Call emergency contact and on-call physician; follow facility emergency procedure.",
            "next_review_date": review_day.isoformat(),
            "last_reviewed_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "resident_goals_met_count": random.randint(0, 5),
            "family_acknowledged": random.choice([True, True, False]),
            "family_signature_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat() if random.choice([False, True]) else None,
            "status": random.choice(["active", "active", "active", "under_review", "updated", "closed"]),
            "notes": random.choice(["", "Family very involved", "Review after physiotherapy", "Needs medication reassessment", "Good progress", "Update emergency contact"]),
        }

    @keyword("Generate Elder Care Visit")
    def generate_elder_care_visit(self, resident=None, caregiver=None, visit_type=None, days_from_now=None, status=None):
        """Generates an elder care visit with schedule, vitals, observations, interventions, family contact and status.

        Arguments:
        - ``resident`` (default ``None``): Optional resident value; the default or a generated value is used when omitted.
        - ``caregiver`` (default ``None``): Optional caregiver value; the default or a generated value is used when omitted.
        - ``visit_type`` (default ``None``): Optional visit type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_number``, ``resident_id``, ``resident_name``, ``facility_name``, ``city``, ``caregiver_id``, ``caregiver_name``, ``caregiver_role``, ``visit_type``, ``visit_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``visit_reason``, ``blood_pressure_systolic``, ``blood_pressure_diastolic``, ``heart_rate_bpm``, ``respiratory_rate``, ``temperature_c``, ``oxygen_saturation_percent``, ``blood_sugar_mg_dl``, ``pain_level``, ``mood``, ``appetite``, ``hydration``, ``mobility_status``, ``skin_check``, ``fall_risk_observed``, ``observations``, ``care_provided``, ``medication_changes``, ``family_contacted``, ``family_contact_person``, ``family_contact_relationship``, ``family_contact_notes``, ``next_visit_date``, ``caregiver_signature``, ``family_signature``, ``follow_up_required``, ``follow_up_reason``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elder Care Visit |
        """
        resident = resident or self.generate_elder_care_resident()
        caregiver = caregiver or self.generate_caregiver()
        visit_type = visit_type or random.choice(self.VISIT_TYPES)
        if visit_type not in self.VISIT_TYPES:
            visit_type = "Routine Check"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -1, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(7, 20)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        duration = random.choice([15, 30, 45, 60])
        return {
            "visit_id": f"ecvs_{secrets.token_hex(5)}",
            "visit_number": f"VIS-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "resident_id": resident.get("resident_id"),
            "resident_name": resident.get("name"),
            "facility_name": resident.get("facility_name"),
            "city": resident.get("city"),
            "caregiver_id": caregiver.get("caregiver_id"),
            "caregiver_name": caregiver.get("name"),
            "caregiver_role": caregiver.get("role"),
            "visit_type": visit_type,
            "visit_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "visit_reason": random.choice(["Routine daily check", "Medication review", "Blood pressure monitoring", "Follow-up after physiotherapy", "Family request", "Fall assessment", "Wound check", "Blood sugar monitoring", "Mobility review", "Behavioral review"]),
            "blood_pressure_systolic": random.randint(105, 155),
            "blood_pressure_diastolic": random.randint(65, 95),
            "heart_rate_bpm": random.randint(58, 100),
            "respiratory_rate": random.randint(14, 22),
            "temperature_c": round(random.uniform(36.3, 37.6), 1),
            "oxygen_saturation_percent": random.randint(92, 100),
            "blood_sugar_mg_dl": random.randint(90, 210),
            "pain_level": random.randint(0, 6),
            "mood": random.choice(["calm", "happy", "tired", "anxious", "sad", "agitated"]),
            "appetite": random.choice(["good", "fair", "poor", "excellent"]),
            "hydration": random.choice(["good", "fair", "poor"]),
            "mobility_status": resident.get("mobility", "Independent"),
            "skin_check": random.choice(["intact", "intact", "dry", "redness", "bruise", "wound dressing checked"]),
            "fall_risk_observed": random.choice(["low", "low", "medium", "high"]),
            "observations": random.choice(["Resident alert and comfortable.", "Mild swelling in left ankle.", "Resident reported poor sleep.", "Appetite improved.", "Skin looks healthy.", "Resident was confused this morning.", "Medication taken without issue."]),
            "care_provided": random.sample(["Bathing assistance", "Medication administered", "Blood pressure check", "Mobility exercise", "Meal assistance", "Hydration support", "Incontinence care", "Wound dressing", "Pain assessment", "Companionship"], k=random.randint(1, 4)),
            "medication_changes": random.choice([None, None, None, "Increased Metformin to 1000mg", "Started Vitamin D 1000 IU", "Discontinued Aspirin", "Added laxative as needed"]),
            "family_contacted": random.choice([True, True, False]),
            "family_contact_person": self._person() if random.choice([False, True]) else None,
            "family_contact_relationship": random.choice(self.RELATIONSHIPS) if random.choice([False, True]) else None,
            "family_contact_notes": random.choice([None, None, "Daughter informed about blood pressure", "Family requested doctor review", "Family will visit tomorrow", "Son approved medication change"]) if random.choice([False, True]) else None,
            "next_visit_date": (day + timedelta(days=random.choice([1, 2, 7, 14, 30]))).isoformat(),
            "caregiver_signature": True,
            "family_signature": random.choice([False, False, True]),
            "follow_up_required": random.choice([False, False, True]),
            "follow_up_reason": random.choice([None, None, None, "Doctor review", "Physiotherapy assessment", "Medication review", "Family meeting"]),
            "status": status or (random.choice(["completed", "completed", "completed"]) if day <= date.today() else random.choice(["scheduled", "confirmed", "scheduled"])),
            "notes": random.choice(["", "Resident in good spirits", "Monitor blood pressure", "Family visit scheduled", "Assisted with walking", "Small appetite today"]),
        }

    @keyword("Generate Medication Administration Record")
    def generate_medication_administration_record(self, resident=None, caregiver=None, medication_name=None, status=None):
        """Generates a medication administration record with dose, route, schedule, administration outcome and status.

        Arguments:
        - ``resident`` (default ``None``): Optional resident value; the default or a generated value is used when omitted.
        - ``caregiver`` (default ``None``): Optional caregiver value; the default or a generated value is used when omitted.
        - ``medication_name`` (default ``None``): Optional medication name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``mar_id``, ``record_number``, ``resident_id``, ``resident_name``, ``facility_name``, ``city``, ``medication_name``, ``medication_type``, ``dose``, ``route``, ``frequency``, ``prescribed_by``, ``prescription_number``, ``prescription_start_date``, ``prescription_end_date``, ``scheduled_datetime``, ``administered_datetime``, ``administered_by_caregiver_id``, ``administered_by_caregiver_name``, ``administered_by_role``, ``outcome``, ``administered``, ``late_minutes``, ``reason_not_administered``, ``witness_required``, ``witness_name``, ``patient_blood_pressure_before``, ``patient_blood_sugar_before``, ``adverse_reaction``, ``side_effects_observed``, ``prn``, ``prn_indication``, ``controlled_substance``, ``count_before``, ``count_after``, ``family_notified``, ``pharmacy_name``, ``barcode_scanned``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Medication Administration Record |
        """
        resident = resident or self.generate_elder_care_resident()
        caregiver = caregiver or self.generate_caregiver()
        medication_name = medication_name or random.choice(self.MEDICATIONS)
        if medication_name not in self.MEDICATIONS:
            medication_name = "Amlodipine"
        dose = random.choice(["2.5 mg", "5 mg", "10 mg", "20 mg", "25 mg", "40 mg", "50 mg", "100 mg", "250 mg", "500 mg", "1000 mg", "1 puff", "5 ml", "10 units", "1 tablet", "2 tablets"])
        frequency = random.choice(self.MEDICATION_FREQUENCIES)
        route = random.choice(self.ROUTES)
        scheduled = self._now() - timedelta(hours=random.randint(1, 24))
        administered = scheduled + timedelta(minutes=random.randint(0, 50))
        outcome = random.choice(["administered", "administered", "administered", "administered", "refused", "missed", "held"])
        return {
            "mar_id": f"ecmr_{secrets.token_hex(5)}",
            "record_number": f"MAR-{scheduled.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "resident_id": resident.get("resident_id"),
            "resident_name": resident.get("name"),
            "facility_name": resident.get("facility_name"),
            "city": resident.get("city"),
            "medication_name": medication_name,
            "medication_type": random.choice(["Tablet", "Capsule", "Liquid", "Injection", "Inhaler", "Patch", "Cream", "Eye Drops"]),
            "dose": dose,
            "route": route,
            "frequency": frequency,
            "prescribed_by": f"Dr. {self._person()}",
            "prescription_number": f"RX-{random.randint(100000, 999999)}",
            "prescription_start_date": (scheduled.date() - timedelta(days=random.randint(1, 180))).isoformat(),
            "prescription_end_date": (scheduled.date() + timedelta(days=random.randint(1, 180))).isoformat() if random.choice([False, True]) else None,
            "scheduled_datetime": self._iso(scheduled),
            "administered_datetime": self._iso(administered) if outcome == "administered" else None,
            "administered_by_caregiver_id": caregiver.get("caregiver_id"),
            "administered_by_caregiver_name": caregiver.get("name"),
            "administered_by_role": caregiver.get("role", random.choice(["Registered Nurse", "Caregiver", "Licensed Practical Nurse"])),
            "outcome": outcome,
            "administered": outcome == "administered",
            "late_minutes": random.randint(1, 45) if outcome == "administered" and random.choice([False, False, True]) else 0,
            "reason_not_administered": random.choice([None, None, "Resident refused", "NPO order", "Medication not available", "Resident sleeping", "Vomiting", "Doctor hold order"]) if outcome != "administered" else None,
            "witness_required": route == "Injection" or random.choice([False, False, True]),
            "witness_name": self._person() if random.choice([False, True]) else None,
            "patient_blood_pressure_before": f"{random.randint(105, 155)}/{random.randint(65, 95)}" if random.choice([False, True]) else None,
            "patient_blood_sugar_before": random.randint(80, 200) if random.choice([False, True]) else None,
            "adverse_reaction": random.choice([None, None, None, "Mild nausea", "Dizziness", "Rash", "Low blood pressure", "Sleepiness"]),
            "side_effects_observed": random.choice([None, None, None, "Mild drowsiness", "Dry mouth", "Upset stomach"]),
            "prn": random.choice([False, False, False, True]),
            "prn_indication": random.choice([None, None, "Pain", "Constipation", "Anxiety", "Nausea", "Sleep"]) if random.choice([False, True]) else None,
            "controlled_substance": random.choice([False, False, False, True]),
            "count_before": random.randint(20, 60) if random.choice([False, True]) else None,
            "count_after": random.randint(19, 59) if random.choice([False, True]) else None,
            "family_notified": random.choice([False, False, True]) if outcome != "administered" else None,
            "pharmacy_name": random.choice(["Al Nahdi Pharmacy", "Al Dawaa Pharmacy", "Hospital Pharmacy", "Facility Pharmacy"]),
            "barcode_scanned": random.choice([True, True, False]),
            "status": status or random.choice(["scheduled", "administered", "administered", "administered", "refused", "missed", "held", "completed"]),
            "notes": random.choice(["", "Taken with food", "Resident tolerated well", "Refused tablets, offered with applesauce", "Family informed", "Monitor blood pressure next dose"]),
        }

    @keyword("Generate Elder Care Activity")
    def generate_elder_care_activity(self, facility=None, resident=None, caregiver=None, activity_name=None, days_from_now=None, status=None):
        """Generates an elder care activity session with schedule, participation, resident engagement and status.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``resident`` (default ``None``): Optional resident value; the default or a generated value is used when omitted.
        - ``caregiver`` (default ``None``): Optional caregiver value; the default or a generated value is used when omitted.
        - ``activity_name`` (default ``None``): Optional activity name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``activity_session_id``, ``activity_code``, ``activity_name``, ``facility_id``, ``facility_name``, ``city``, ``resident_id``, ``resident_name``, ``facilitator_caregiver_id``, ``facilitator_caregiver_name``, ``activity_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``location``, ``activity_category``, ``activity_level``, ``materials_needed``, ``materials_provided``, ``participants_expected``, ``participants_attended``, ``attendance_rate_percent``, ``resident_attended``, ``resident_engagement``, ``resident_mood_before``, ``resident_mood_after``, ``resident_social_interaction``, ``volunteers_count``, ``family_members_present``, ``refreshments_served``, ``photos_permission``, ``photos_taken``, ``feedback``, ``safety_incident``, ``safety_incident_notes``, ``next_activity_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elder Care Activity |
        """
        facility = facility or self.generate_elder_care_facility()
        resident = resident or self.generate_elder_care_resident(facility=facility)
        caregiver = caregiver or self.generate_caregiver(facility)
        activity_name = activity_name or random.choice(self.ACTIVITIES)
        if activity_name not in self.ACTIVITIES:
            activity_name = "Bingo"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -1, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(9, 17)
        duration = random.choice([30, 45, 60, 75, 90])
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        participants = random.randint(3, 30)
        attended = random.randint(1, participants)
        return {
            "activity_session_id": f"ecac_{secrets.token_hex(5)}",
            "activity_code": f"ACT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "activity_name": activity_name,
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "resident_id": resident.get("resident_id"),
            "resident_name": resident.get("name"),
            "facilitator_caregiver_id": caregiver.get("caregiver_id"),
            "facilitator_caregiver_name": caregiver.get("name"),
            "activity_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "location": random.choice(["Main Hall", "Activity Room", "Garden", "Courtyard", "Dining Room", "Memory Care Lounge", "Chapel", "Gym"]),
            "activity_category": random.choice(["Physical", "Cognitive", "Creative", "Social", "Religious", "Therapeutic", "Music", "Outdoor", "Culinary", "Educational"]),
            "activity_level": random.choice(["Low", "Moderate", "High"]),
            "materials_needed": random.sample(["Bingo cards", "Paint and brushes", "Puzzle pieces", "Music player", "Cards", "Board games", "Craft paper", "Flour and bowls", "Plant pots", "Books", "Chairs", "Snacks"], k=random.randint(2, 5)),
            "materials_provided": True,
            "participants_expected": participants,
            "participants_attended": attended,
            "attendance_rate_percent": round(attended * 100.0 / max(1, participants), 1),
            "resident_attended": random.choice([True, True, False]) if day <= date.today() else None,
            "resident_engagement": random.choice([None, None, "high", "medium", "low", "very engaged", "refused"]) if day <= date.today() else None,
            "resident_mood_before": random.choice([None, "happy", "calm", "tired", "anxious", "sad"]) if day <= date.today() else None,
            "resident_mood_after": random.choice([None, "happy", "calm", "tired", "relaxed", "engaged"]) if day <= date.today() else None,
            "resident_social_interaction": random.choice([None, "high", "medium", "low"]) if day <= date.today() else None,
            "volunteers_count": random.randint(0, 4),
            "family_members_present": random.randint(0, 5),
            "refreshments_served": random.choice([True, True, False]),
            "photos_permission": random.choice([True, True, False]),
            "photos_taken": random.randint(0, 6) if day <= date.today() else 0,
            "feedback": random.choice(["", "Residents enjoyed music", "Great participation", "Memory group especially engaged", "Weather moved indoors", "Resident appeared tired"]) if day <= date.today() else "",
            "safety_incident": random.choice([False, False, False, True]),
            "safety_incident_notes": random.choice([None, None, None, "Resident needed wheelchair assistance", "Minor spill", "Resident left early"]) if random.choice([False, True]) else None,
            "next_activity_date": (day + timedelta(days=random.choice([1, 2, 3, 7]))).isoformat(),
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Resident enjoyed the music", "Low energy today", "Needs one-on-one invitation", "Loves art activities", "Good social engagement"]),
        }

    @keyword("Generate Elder Care Invoice")
    def generate_elder_care_invoice(self, facility=None, resident=None, month_offset=None, discount_percent=None, status=None):
        """Generates an elder care monthly invoice with room, care, services, extras, VAT, insurance and status.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``resident`` (default ``None``): Optional resident value; the default or a generated value is used when omitted.
        - ``month_offset`` (default ``None``): Optional month offset value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``facility_id``, ``facility_name``, ``city``, ``resident_id``, ``resident_name``, ``room_type``, ``room_number``, ``care_level``, ``family_contact``, ``family_phone``, ``billing_address``, ``billing_period_start``, ``billing_period_end``, ``invoice_date``, ``due_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``insurance_company``, ``insurance_policy_number``, ``insurance_covered_amount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``government_subsidy``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``billing_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elder Care Invoice |
        """
        facility = facility or self.generate_elder_care_facility()
        resident = resident or self.generate_elder_care_resident(facility=facility)
        issue = date.today() + timedelta(days=random.choice([-30, 0, 0, 1]))
        if month_offset is not None:
            issue = date.today() + timedelta(days=int(month_offset) * 30)
        lines = [
            {"description": f"{resident.get('room_type', 'Room')} accommodation - {issue.strftime('%B %Y')}", "quantity": 1, "unit_price": float(resident.get("monthly_fee", 7000)), "line_total": round(float(resident.get("monthly_fee", 7000)), 2)},
            {"description": "Care level assistance", "quantity": 1, "unit_price": float(resident.get("care_addon_fee", 0) or 0), "line_total": round(float(resident.get("care_addon_fee", 0) or 0), 2)},
        ]
        for desc, cost in random.sample([("Physiotherapy sessions", 450), ("Medication management", 250), ("Special diet meals", 180), ("Laundry service", 120), ("Transportation to doctor", 200), ("Psychologist visit", 400), ("Specialty nursing supplies", 300), ("Haircut & grooming", 80), ("Room upgrade", 1000)], k=random.randint(1, 4)):
            lines.append({"description": desc, "quantity": 1, "unit_price": float(cost), "line_total": float(cost)})
        subtotal = round(sum(l["line_total"] for l in lines if l["line_total"] > 0), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        insurance_covered = round((subtotal - discount) * random.choice([0.0, 0.0, 0.3, 0.5, 0.7]), 2) if resident.get("payment_method") == "Insurance" or random.choice([False, False, True]) else 0.0
        net = round(subtotal - discount - insurance_covered, 2)
        vat = round(net * 0.15, 2) if random.choice([True, False]) else 0.0
        total = round(net + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        return {
            "invoice_id": f"ecinv_{secrets.token_hex(5)}",
            "invoice_number": f"ECI-{issue.year}-{random.randint(100000, 999999)}",
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "resident_id": resident.get("resident_id"),
            "resident_name": resident.get("name"),
            "room_type": resident.get("room_type"),
            "room_number": resident.get("room_number"),
            "care_level": resident.get("care_level"),
            "family_contact": resident.get("emergency_contact_name"),
            "family_phone": resident.get("emergency_contact_phone"),
            "billing_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {facility.get('city')}",
            "billing_period_start": (issue.replace(day=1)).isoformat(),
            "billing_period_end": ((issue.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)).isoformat(),
            "invoice_date": issue.isoformat(),
            "due_date": (issue + timedelta(days=random.choice([7, 15, 30]))).isoformat(),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "insurance_company": resident.get("health_insurance") if insurance_covered > 0 else None,
            "insurance_policy_number": resident.get("insurance_policy_number") if insurance_covered > 0 else None,
            "insurance_covered_amount": insurance_covered,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": resident.get("payment_method", random.choice(["Bank Transfer", "Credit Card", "Insurance", "Family Account", "Government Contract"])),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "insurance_pending", "overdue"]),
            "government_subsidy": round(random.uniform(0, 3000), 2) if facility.get("government_contracted") and random.choice([False, True]) else 0.0,
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "billing_notes": random.choice(["", "Insurance pre-authorization attached", "Monthly invoice", "Family pays remainder", "Payment plan available", "Includes care assessment"]),
            "status": status or random.choice(self.INVOICE_STATUSES),
            "notes": random.choice(["", "Thank you for your trust", "Please pay within 15 days", "Family requested statement", "Insurance claim submitted", "Care fee updated for next month"]),
        }
