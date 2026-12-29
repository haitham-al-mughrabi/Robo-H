import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PhysiotherapyDataGenerator:
    """
    Robot Framework library for physiotherapy/rehabilitation test data: clinics,
    physiotherapists, patients, assessments, treatment plans, therapy sessions,
    home exercise programs and invoices.

    Examples:
    | ${clinic}= | Generate Physiotherapy Clinic | city=Riyadh |
    | ${patient}= | Generate Physiotherapy Patient | condition=Knee pain |
    | ${plan}= | Generate Physiotherapy Treatment Plan | patient=${patient} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPECIALTIES = ["Orthopedic", "Sports Rehabilitation", "Neurological", "Pediatric", "Geriatric", "Post-Surgical", "Spine & Back", "Manual Therapy", "Pelvic Health", "Cardiopulmonary", "Vestibular", "Women's Health"]
    SESSION_TYPES = ["Initial Evaluation", "Follow-up Treatment", "Manual Therapy", "Exercise Therapy", "Dry Needling", "Electrotherapy", "Ultrasound Therapy", "TENS", "Hydrotherapy", "Home Visit", "Telehealth", "Strength & Conditioning"]
    CONDITIONS = ["Knee pain", "Lower back pain", "Neck pain", "Shoulder impingement", "ACL rehabilitation", "Ankle sprain", "Hip replacement rehab", "Knee replacement rehab", "Sciatica", "Tennis elbow", "Plantar fasciitis", "Frozen shoulder", "Post-fracture stiffness", "Sports injury", "Postural pain", "Vertigo"]
    TREATMENT_GOALS = ["Reduce pain to 2/10", "Improve range of motion", "Restore full strength", "Return to sport", "Independent home exercise", "Improve balance and gait", "Post-surgery recovery", "Return to work", "Improve mobility"]
    EXERCISES = ["Straight leg raise", "Glute bridge", "Clamshell", "Calf raises", "Wall slides", "Quad sets", "Hamstring curl", "Shoulder external rotation", "Scapular retraction", "Bird dog", "Dead bug", "Pelvic tilt", "Single-leg balance", "Step-ups", "Resistance band row", "Stretching routine"]
    DISCHARGE_REASONS = ["Goals achieved", "Patient relocating", "Plateau reached", "Referred to specialist", "Insurance limit", "Patient non-compliant", "Returned to sport"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Insurance Direct Billing"]
    APPOINTMENT_STATUSES = ["scheduled", "scheduled", "confirmed", "confirmed", "arrived", "in_session", "completed", "completed", "completed", "no_show", "cancelled", "rescheduled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Al Noor Physio", "Riyadh Rehab Center", "Motion Physiotherapy", "Active Care Clinic", "Gulf Physio & Rehab", "Back to Life Center", "Sport Rehab Clinic", "Wellness Physio"]
    INSURERS = ["Bupa Arabia", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya", "Walaa", "Self-pay", "Corporate Plan"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PhysiotherapyDataGenerator.FIRST_NAMES)} {random.choice(PhysiotherapyDataGenerator.LAST_NAMES)}"

    @keyword("Get Physiotherapy Specialties")
    def get_physiotherapy_specialties(self):
        """Returns supported physiotherapy specialties.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Physiotherapy Specialties |
        """
        return list(self.SPECIALTIES)

    @keyword("Get Physiotherapy Session Types")
    def get_physiotherapy_session_types(self):
        """Returns supported physiotherapy session types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Physiotherapy Session Types |
        """
        return list(self.SESSION_TYPES)

    @keyword("Generate Physiotherapy Clinic")
    def generate_physiotherapy_clinic(self, name=None, city=None, status=None):
        """Generates a physiotherapy clinic with specialties, therapists, equipment, hours and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``owner_name``, ``manager_name``, ``opening_year``, ``specialties``, ``therapists_count``, ``treatment_rooms``, ``gym_beds``, ``private_rooms``, ``services``, ``equipment``, ``opening_hours``, ``working_days``, ``accepts_insurance``, ``accepted_insurers``, ``home_visits_available``, ``telehealth_available``, ``female_therapist_available``, ``parking_spaces``, ``accessible``, ``initial_assessment_fee``, ``follow_up_fee``, ``home_visit_fee``, ``currency``, ``rating``, ``reviews_count``, ``active_patients``, ``license_number``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Physiotherapy Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        return {
            "clinic_id": f"phyc_{secrets.token_hex(4)}",
            "clinic_code": f"PHY-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"clinic_{secrets.token_hex(3)}@physio.example.sa",
            "owner_name": self._person(),
            "manager_name": self._person(),
            "opening_year": random.randint(2008, 2024),
            "specialties": random.sample(self.SPECIALTIES, k=random.randint(3, 7)),
            "therapists_count": random.randint(2, 25),
            "treatment_rooms": random.randint(2, 20),
            "gym_beds": random.randint(1, 15),
            "private_rooms": random.randint(1, 10),
            "services": random.sample(["Initial Assessment", "Manual Therapy", "Exercise Therapy", "Dry Needling", "Electrotherapy", "Shockwave", "Ultrasound", "Sports Rehab", "Home Visits", "Telehealth", "Post-op Rehab", "Pediatric Therapy"], k=random.randint(4, 8)),
            "equipment": random.sample(["Treadmill", "Stationary Bike", "Ultrasound Machine", "TENS Unit", "Shockwave Device", "Parallel Bars", "Resistance Bands", "Weights Set", "Pilates Reformer", "Traction Table", "Balance Board", "Ice/Heat Packs"], k=random.randint(5, 9)),
            "opening_hours": random.choice(["08:00-20:00", "08:00-22:00", "09:00-21:00", "07:00-23:00", "24/7"]),
            "working_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(5, 7)),
            "accepts_insurance": random.choice([True, True, False]),
            "accepted_insurers": random.sample(self.INSURERS, k=random.randint(2, 5)),
            "home_visits_available": random.choice([True, False]),
            "telehealth_available": random.choice([True, True, False]),
            "female_therapist_available": random.choice([True, True, False]),
            "parking_spaces": random.randint(5, 100),
            "accessible": random.choice([True, True, False]),
            "initial_assessment_fee": round(random.uniform(150, 500), 2),
            "follow_up_fee": round(random.uniform(100, 350), 2),
            "home_visit_fee": round(random.uniform(200, 600), 2),
            "currency": "SAR",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 1200),
            "active_patients": random.randint(20, 2500),
            "license_number": f"MOH-{random.randint(10000, 99999)}",
            "status": status or random.choice(["active", "active", "active", "expanding", "renovation", "closed"]),
            "notes": random.choice(["", "New rehab gym", "Sports partnerships", "Home visits available", "Expanding therapy team", "Wheelchair accessible"]),
        }

    @keyword("Generate Physiotherapist")
    def generate_physiotherapist(self, clinic=None, name=None, specialty=None, status=None):
        """Generates a physiotherapist with specialty, license, certifications, schedule, rates and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``therapist_id``, ``therapist_code``, ``name``, ``gender``, ``specialty``, ``sub_specialties``, ``clinic_id``, ``clinic_name``, ``city``, ``phone``, ``email``, ``license_number``, ``license_expiry``, ``degree``, ``certifications``, ``experience_years``, ``languages``, ``session_rate``, ``initial_assessment_rate``, ``commission_percent``, ``max_patients_day``, ``session_duration_minutes``, ``treats_children``, ``treats_seniors``, ``home_visits``, ``telehealth``, ``work_days``, ``shift``, ``patients_active``, ``sessions_completed``, ``patient_rating``, ``reviews_count``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Physiotherapist |
        """
        clinic = clinic or self.generate_physiotherapy_clinic()
        name = name or self._person()
        specialty = specialty or random.choice(self.SPECIALTIES)
        if specialty not in self.SPECIALTIES:
            specialty = "Orthopedic"
        return {
            "therapist_id": f"phyt_{secrets.token_hex(4)}",
            "therapist_code": f"PT-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "specialty": specialty,
            "sub_specialties": random.sample([s for s in self.SPECIALTIES if s != specialty], k=min(len([s for s in self.SPECIALTIES if s != specialty]), random.randint(0, 2))),
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "city": clinic.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"therapist_{secrets.token_hex(3)}@physio.example.sa",
            "license_number": f"PTL-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-10, 900))).isoformat(),
            "degree": random.choice(["BSc Physiotherapy", "MSc Sports Physiotherapy", "MSc Manual Therapy", "DPT", "BSc Physical Therapy"]),
            "certifications": random.sample(["Dry Needling Certified", "Manual Therapy Level 2", "Sports Rehab Certification", "McKenzie Method", "Mulligan Concept", "Vestibular Rehab", "Pelvic Health Level 1", "First Aid & CPR"], k=random.randint(2, 5)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "session_rate": round(random.uniform(120, 450), 2),
            "initial_assessment_rate": round(random.uniform(200, 600), 2),
            "commission_percent": random.choice([35, 40, 45, 50, 55]),
            "max_patients_day": random.randint(6, 18),
            "session_duration_minutes": random.choice([30, 40, 45, 60, 75, 90]),
            "treats_children": specialty == "Pediatric" or random.choice([True, False]),
            "treats_seniors": specialty == "Geriatric" or random.choice([True, False]),
            "home_visits": random.choice([True, False]),
            "telehealth": random.choice([True, True, False]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Split", "Full Day"]),
            "patients_active": random.randint(0, 80),
            "sessions_completed": random.randint(20, 6000),
            "patient_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "availability": random.choice(["available", "available", "busy", "on_leave", "training", "inactive"]),
            "status": status or random.choice(["active", "active", "active", "part_time", "on_leave", "inactive"]),
            "notes": random.choice(["", "Sports rehab specialist", "Great with post-op patients", "Available evenings", "Does dry needling", "Accepts home visits"]),
        }

    @keyword("Generate Physiotherapy Patient")
    def generate_physiotherapy_patient(self, name=None, condition=None, city=None, status=None):
        """Generates a physiotherapy patient with condition, history, pain, insurance, referral and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``national_id``, ``phone``, ``email``, ``city``, ``emergency_contact``, ``emergency_phone``, ``primary_condition``, ``body_region``, ``affected_side``, ``onset_date``, ``injury_cause``, ``pain_level``, ``pain_frequency``, ``mobility_status``, ``medical_history``, ``medications``, ``allergies``, ``smoker``, ``occupation``, ``activity_level``, ``referral_source``, ``referring_doctor``, ``insurance_provider``, ``insurance_policy_number``, ``insurance_approval_sessions``, ``sessions_approved_remaining``, ``treatment_goals``, ``assigned_therapist``, ``assigned_clinic``, ``consent_signed``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Physiotherapy Patient |
        """
        name = name or self._person()
        condition = condition or random.choice(self.CONDITIONS)
        if condition not in self.CONDITIONS:
            condition = "Lower back pain"
        city = city or random.choice(self.CITIES)
        age = random.randint(8, 85)
        return {
            "patient_id": f"phyp_{secrets.token_hex(4)}",
            "patient_number": f"PP-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"patient_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "primary_condition": condition,
            "body_region": "knee" if "Knee" in condition or "ACL" in condition else "back" if "back" in condition or "Sciatica" in condition else "shoulder" if "shoulder" in condition else "ankle" if "ankle" in condition else "neck" if "neck" in condition else "multiple",
            "affected_side": random.choice(["Left", "Right", "Both", "N/A"]),
            "onset_date": (date.today() - timedelta(days=random.randint(3, 400))).isoformat(),
            "injury_cause": random.choice(["Sports injury", "Fall", "Car accident", "Overuse", "Post-surgery", "Work injury", "Unknown", "Age-related"]),
            "pain_level": random.randint(2, 9),
            "pain_frequency": random.choice(["constant", "intermittent", "morning only", "with activity", "at night"]),
            "mobility_status": random.choice(["independent", "uses cane", "uses walker", "post-op limited", "wheelchair"]),
            "medical_history": random.sample(["Hypertension", "Diabetes", "Previous surgery", "Asthma", "None", "None", "None"], k=random.randint(1, 2)),
            "medications": random.sample(["Pain relievers", "Anti-inflammatory", "Muscle relaxant", "None"], k=1),
            "allergies": random.choice(["None", "None", "Latex", "NSAIDs", "Adhesive tape"]),
            "smoker": random.choice([False, False, False, True]),
            "occupation": random.choice(["Office worker", "Teacher", "Engineer", "Student", "Retired", "Athlete", "Driver", "Homemaker", "Laborer"]),
            "activity_level": random.choice(["sedentary", "light", "moderate", "active", "athlete"]),
            "referral_source": random.choice(["Physician referral", "Orthopedic surgeon", "Self-referral", "Hospital discharge", "Insurance network", "Friend/Family"]),
            "referring_doctor": f"Dr. {self._person()}",
            "insurance_provider": random.choice(self.INSURERS),
            "insurance_policy_number": f"POL-{random.randint(1000000, 9999999)}",
            "insurance_approval_sessions": random.choice([0, 5, 8, 10, 12, 20]),
            "sessions_approved_remaining": random.randint(0, 15),
            "treatment_goals": random.sample(self.TREATMENT_GOALS, k=random.randint(1, 3)),
            "assigned_therapist": self._person(),
            "assigned_clinic": random.choice(self.CLINIC_NAMES),
            "consent_signed": random.choice([True, True, True, False]),
            "status": status or random.choice(["active", "active", "active", "new", "on_hold", "discharged", "inactive"]),
            "notes": random.choice(["", "Post-op week 4", "Works long hours at desk", "Motivated patient", "Needs home exercises", "Prefers female therapist"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 300))),
        }

    @keyword("Generate Physiotherapy Assessment")
    def generate_physiotherapy_assessment(self, patient=None, therapist=None, status=None):
        """Generates a physiotherapy initial assessment with pain, range of motion, strength, diagnosis and plan.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_number``, ``patient_id``, ``patient_name``, ``patient_age``, ``therapist_id``, ``therapist_name``, ``clinic_name``, ``assessment_date``, ``assessment_type``, ``chief_complaint``, ``history_of_present_illness``, ``pain_level_at_rest``, ``pain_level_with_activity``, ``pain_scale``, ``pain_location``, ``pain_radiation``, ``swelling``, ``range_of_motion``, ``rom_flexion_deg``, ``rom_extension_deg``, ``muscle_strength_grade``, ``grip_strength_kg``, ``balance_test``, ``gait``, ``posture``, ``special_tests``, ``functional_limitations``, ``clinical_impression``, ``diagnosis``, ``recommended_sessions``, ``recommended_frequency``, ``recommended_duration_weeks``, ``treatment_approach``, ``imaging_reviewed``, ``red_flags``, ``prognosis``, ``patient_goals``, ``reassessment_due_weeks``, ``signed_by_patient``, ``therapist_notes``, ``status``.

        Example:
        | ${result}= | Generate Physiotherapy Assessment |
        """
        patient = patient or self.generate_physiotherapy_patient()
        therapist = therapist or self.generate_physiotherapist()
        day = date.today() - timedelta(days=random.randint(0, 30))
        condition = patient.get("primary_condition", "Lower back pain")
        return {
            "assessment_id": f"phya_{secrets.token_hex(5)}",
            "assessment_number": f"ASM-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "patient_age": patient.get("age"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "clinic_name": therapist.get("clinic_name"),
            "assessment_date": day.isoformat(),
            "assessment_type": random.choice(["Initial Evaluation", "Re-evaluation", "Post-Op Evaluation", "Discharge Assessment"]),
            "chief_complaint": condition,
            "history_of_present_illness": f"Patient reports {condition.lower()} affecting daily activity for {random.randint(2, 150)} days.",
            "pain_level_at_rest": random.randint(1, 6),
            "pain_level_with_activity": random.randint(4, 9),
            "pain_scale": "0-10 NRS",
            "pain_location": random.choice(["Left knee", "Right knee", "Lower back", "Neck", "Right shoulder", "Left shoulder", "Ankle", "Hip"]),
            "pain_radiation": random.choice([False, False, True]),
            "swelling": random.choice(["none", "mild", "moderate"]),
            "range_of_motion": random.choice(["full", "mildly limited", "moderately limited", "severely limited"]),
            "rom_flexion_deg": random.randint(40, 140),
            "rom_extension_deg": random.randint(0, 30),
            "muscle_strength_grade": random.choice(["4/5", "4-/5", "3+/5", "3/5", "5/5"]),
            "grip_strength_kg": random.randint(12, 55),
            "balance_test": random.choice(["normal", "mild deficit", "moderate deficit"]),
            "gait": random.choice(["normal", "antalgic", "limping", "assisted"]),
            "posture": random.choice(["normal", "forward head", "knee valgus", "scoliosis", "rounded shoulders"]),
            "special_tests": random.sample(["Lachman test", "McMurray test", "Straight leg raise", "Neer test", "Hawkins test", "Ankle drawer test", "Phalen test"], k=random.randint(1, 3)),
            "functional_limitations": random.sample(["Climbing stairs", "Prolonged walking", "Squatting", "Lifting objects", "Sitting long periods", "Reaching overhead", "Sleeping comfortably"], k=random.randint(1, 3)),
            "clinical_impression": f"{condition} - {random.choice(['mild', 'moderate', 'severe'])} presentation",
            "diagnosis": random.choice([condition, f"{condition} with muscle weakness", f"Post-injury {condition.lower()}", f"Chronic {condition.lower()}"]) if random.random() < 0.8 else f"Mechanical {condition.lower()}",
            "recommended_sessions": random.choice([4, 6, 8, 10, 12, 16, 24]),
            "recommended_frequency": random.choice(["1x per week", "2x per week", "2-3x per week", "3x per week"]),
            "recommended_duration_weeks": random.randint(2, 12),
            "treatment_approach": random.sample(["Manual therapy", "Exercise therapy", "Electrotherapy", "Dry needling", "Traction", "Home program", "Education"], k=random.randint(2, 4)),
            "imaging_reviewed": random.sample(["X-ray", "MRI", "Ultrasound", "CT scan", "None"], k=1),
            "red_flags": random.choice([False, False, False, True]),
            "prognosis": random.choice(["excellent", "good", "good", "fair", "guarded"]),
            "patient_goals": patient.get("treatment_goals", []),
            "reassessment_due_weeks": random.randint(2, 6),
            "signed_by_patient": random.choice([True, True, False]),
            "therapist_notes": random.choice(["", "Patient understands plan", "Good rehab potential", "Needs close monitoring", "Motivated to return to sport", "Education provided"]),
            "status": status or random.choice(["draft", "completed", "completed", "completed", "reviewed"]),
        }

    @keyword("Generate Physiotherapy Treatment Plan")
    def generate_treatment_plan(self, assessment=None, patient=None, status=None):
        """Generates a physiotherapy treatment plan with goals, frequency, exercises, milestones and status.

        Arguments:
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``patient_id``, ``patient_name``, ``patient_condition``, ``therapist_id``, ``therapist_name``, ``clinic_name``, ``assessment_id``, ``diagnosis``, ``start_date``, ``estimated_end_date``, ``planned_sessions``, ``sessions_completed``, ``sessions_remaining``, ``frequency_per_week``, ``duration_weeks``, ``short_term_goals``, ``long_term_goals``, ``interventions``, ``exercises``, ``frequency_of_home_exercises``, ``expected_outcome``, ``precautions``, ``progress_percent``, ``phase``, ``last_review_date``, ``next_review_date``, ``milestones``, ``reviewed_by_therapist``, ``patient_agreed``, ``status``, ``notes``, ``created_at``, ``name``, ``sets``, ``reps``, ``per_day``.

        Example:
        | ${result}= | Generate Physiotherapy Treatment Plan |
        """
        assessment = assessment or self.generate_physiotherapy_assessment()
        patient = patient or self.generate_physiotherapy_patient(condition=assessment.get("diagnosis", "Lower back pain"))
        sessions = int(assessment.get("recommended_sessions", random.randint(6, 12)))
        start = date.today() - timedelta(days=random.randint(0, 20))
        weeks = int(assessment.get("recommended_duration_weeks", random.randint(4, 10)))
        return {
            "plan_id": f"physp_{secrets.token_hex(5)}",
            "plan_number": f"TP-{start.year}-{random.randint(10000, 99999)}",
            "patient_id": patient.get("patient_id") or f"phyp_{secrets.token_hex(3)}",
            "patient_name": patient.get("name") or assessment.get("patient_name"),
            "patient_condition": patient.get("primary_condition", assessment.get("diagnosis")),
            "therapist_id": f"phyt_{secrets.token_hex(3)}",
            "therapist_name": assessment.get("therapist_name"),
            "clinic_name": assessment.get("clinic_name"),
            "assessment_id": assessment.get("assessment_id"),
            "diagnosis": assessment.get("diagnosis", "Lower back pain"),
            "start_date": start.isoformat(),
            "estimated_end_date": (start + timedelta(weeks=weeks)).isoformat(),
            "planned_sessions": sessions,
            "sessions_completed": random.randint(0, sessions),
            "sessions_remaining": max(0, sessions - random.randint(0, sessions)),
            "frequency_per_week": random.choice([1, 2, 2, 3]),
            "duration_weeks": weeks,
            "short_term_goals": random.sample(self.TREATMENT_GOALS, k=random.randint(2, 3)),
            "long_term_goals": random.sample(["Return to daily activities", "Sport participation", "Full strength", "Pain-free movement", "Independence with home program"], k=random.randint(1, 2)),
            "interventions": random.sample(["Manual therapy", "Joint mobilization", "Soft tissue release", "Therapeutic exercise", "Electrotherapy", "Dry needling", "Taping", "Patient education", "Gait training"], k=random.randint(3, 5)),
            "exercises": [{"name": name, "sets": random.randint(1, 4), "reps": random.choice([8, 10, 12, 15, "30 sec"]), "per_day": random.choice([1, 2, 3])} for name in random.sample(self.EXERCISES, k=random.randint(3, 6))],
            "frequency_of_home_exercises": random.choice(["daily", "twice daily", "3x per week"]),
            "expected_outcome": random.choice(["Full recovery", "Significant improvement", "Return to sport at 80% capacity", "Pain reduction and functional improvement", "Maintenance and mobility"]),
            "precautions": random.sample(["Avoid heavy lifting", "Stop if sharp pain", "Use ice after exercise", "Wear knee brace during activity", "Avoid prolonged sitting"], k=random.randint(1, 2)),
            "progress_percent": random.randint(0, 100),
            "phase": random.choice(["Phase 1 - Pain relief", "Phase 2 - Mobility", "Phase 3 - Strength", "Phase 4 - Function", "Maintenance", "Discharge"]),
            "last_review_date": (start + timedelta(days=random.randint(0, 20))).isoformat(),
            "next_review_date": (date.today() + timedelta(days=random.randint(3, 21))).isoformat(),
            "milestones": random.sample(["Walk without pain", "Stairs without support", "Full knee extension", "Return to jogging", "Lift 10kg comfortably", "Complete 30 min walk"], k=random.randint(2, 4)),
            "reviewed_by_therapist": random.choice([True, True, False]),
            "patient_agreed": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "draft", "on_hold", "completed", "completed", "discharged", "cancelled"]),
            "notes": random.choice(["", "Patient progressing well", "Needs extra strengthening", "Modified due to pain", "Plan updated after review", "On track for discharge"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate Therapy Session")
    def generate_therapy_session(self, plan=None, patient=None, therapist=None, days_from_now=None, status=None):
        """Generates a physiotherapy session with date/time, modalities, exercises, progress, cost and status.

        Arguments:
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``plan_id``, ``plan_number``, ``patient_id``, ``patient_name``, ``condition``, ``therapist_id``, ``therapist_name``, ``clinic_name``, ``session_type``, ``session_number_in_plan``, ``session_date``, ``start_time``, ``duration_minutes``, ``room``, ``modalities``, ``manual_therapy_minutes``, ``exercise_minutes``, ``exercises_performed``, ``body_areas_treated``, ``pain_before``, ``pain_after``, ``improvement_rating``, ``rom_improved``, ``strength_change``, ``progress_percent``, ``patient_tolerance``, ``home_exercise_reminder``, ``treatment_fee``, ``additional_fee``, ``total``, ``currency``, ``payment_method``, ``insurance_provider``, ``insurance_claim_number``, ``payment_status``, ``next_session_recommended``, ``next_session_date``, ``no_show``, ``cancellation_reason``, ``therapist_notes``, ``patient_feedback``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Therapy Session |
        """
        plan = plan or self.generate_treatment_plan()
        patient = patient or self.generate_physiotherapy_patient(condition=plan.get("diagnosis", "Knee pain"))
        therapist = therapist or self.generate_physiotherapist()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -1, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20])
        duration = int(therapist.get("session_duration_minutes", 45))
        fee = round(float(therapist.get("session_rate", 200)), 2)
        session_type = random.choice(self.SESSION_TYPES)
        return {
            "session_id": f"phys_{secrets.token_hex(5)}",
            "session_number": f"PHYS-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "plan_id": plan.get("plan_id"),
            "plan_number": plan.get("plan_number"),
            "patient_id": patient.get("patient_id") or plan.get("patient_id"),
            "patient_name": patient.get("name") or plan.get("patient_name"),
            "condition": plan.get("diagnosis") or patient.get("primary_condition"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "clinic_name": therapist.get("clinic_name"),
            "session_type": session_type,
            "session_number_in_plan": random.randint(1, max(1, int(plan.get("planned_sessions", 10)))),
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "room": random.choice(["Treatment Room 1", "Treatment Room 2", "Treatment Room 3", "Rehab Gym", "Private Suite", "Hydrotherapy Pool"]),
            "modalities": random.sample(["Manual therapy", "Ultrasound", "TENS", "Heat pack", "Ice pack", "Shockwave", "Dry needling", "Traction", "Electrotherapy"], k=random.randint(1, 4)),
            "manual_therapy_minutes": random.choice([0, 5, 10, 15, 20, 25]),
            "exercise_minutes": random.choice([5, 10, 15, 20, 30]),
            "exercises_performed": random.sample(self.EXERCISES, k=random.randint(2, 5)),
            "body_areas_treated": random.sample(["Knee", "Lower back", "Neck", "Shoulder", "Ankle", "Hip", "Elbow"], k=random.randint(1, 2)),
            "pain_before": random.randint(2, 8),
            "pain_after": random.randint(1, 5),
            "improvement_rating": random.choice(["significant", "moderate", "slight", "none", "worse"]),
            "rom_improved": random.choice([True, True, False]),
            "strength_change": random.choice(["improved", "same", "improving", "not_assessed"]),
            "progress_percent": random.randint(0, 100),
            "patient_tolerance": random.choice(["excellent", "excellent", "good", "good", "fair", "poor"]),
            "home_exercise_reminder": random.choice([True, True, False]),
            "treatment_fee": fee,
            "additional_fee": 0.0,
            "total": fee,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "insurance_provider": patient.get("insurance_provider", random.choice(self.INSURERS)),
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if random.random() < 0.6 else None,
            "payment_status": random.choice(["paid", "paid", "pending", "insurance_submitted", "unpaid"]),
            "next_session_recommended": random.choice([True, True, True, False]),
            "next_session_date": (day + timedelta(days=random.choice([2, 3, 4, 7]))).isoformat() if random.random() < 0.8 else None,
            "no_show": random.choice([False, False, False, False, True]) if status is None else False,
            "cancellation_reason": random.choice([None, None, None, "Patient sick", "Work conflict", "Travel", "Feeling better"]),
            "therapist_notes": random.choice(["", "Good response to manual therapy", "Pain reduced by 2 points", "Continue current plan", "Progress to strengthening", "Patient completed exercises well", "Needs more home practice"]),
            "patient_feedback": random.choice(["", "Feeling much better", "Some soreness after session", "Very professional", "Exercises are helpful", "Timely session"]),
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate Home Exercise Program")
    def generate_home_exercise_program(self, plan=None, patient=None, status=None):
        """Generates a home exercise program with exercises, prescriptions, equipment and status.

        Arguments:
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``program_id``, ``program_number``, ``plan_id``, ``patient_id``, ``patient_name``, ``condition``, ``therapist_name``, ``start_date``, ``duration_weeks``, ``frequency``, ``exercises``, ``warming_up``, ``equipment_needed``, ``pain_monitoring``, ``goals``, ``video_links``, ``printable_pdf``, ``access_code``, ``completion_logged_sessions``, ``compliance_percent``, ``reminder_sms_enabled``, ``review_date``, ``therapist_notes``, ``status``, ``name``, ``sets``, ``reps``, ``hold_seconds``, ``notes``.

        Example:
        | ${result}= | Generate Home Exercise Program |
        """
        plan = plan or self.generate_treatment_plan()
        patient = patient or self.generate_physiotherapy_patient(condition=plan.get("diagnosis", "Knee pain"))
        start = date.today() - timedelta(days=random.randint(0, 14))
        return {
            "program_id": f"phep_{secrets.token_hex(4)}",
            "program_number": f"HEP-{start.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "plan_id": plan.get("plan_id"),
            "patient_id": patient.get("patient_id") or plan.get("patient_id"),
            "patient_name": patient.get("name") or plan.get("patient_name"),
            "condition": plan.get("diagnosis") or patient.get("primary_condition"),
            "therapist_name": plan.get("therapist_name"),
            "start_date": start.isoformat(),
            "duration_weeks": random.randint(2, 12),
            "frequency": random.choice(["Daily", "Twice daily", "3x per week", "5x per week", "Alternate days"]),
            "exercises": [{"name": name, "sets": random.randint(1, 4), "reps": random.choice([8, 10, 12, 15, "30 sec"]), "hold_seconds": random.choice([0, 5, 10, 20]), "notes": random.choice(["", "Slow controlled movement", "Stop if sharp pain", "Use light resistance"])} for name in random.sample(self.EXERCISES, k=random.randint(3, 6))],
            "warming_up": random.sample(["5 min walking", "Stationary bike 5 min", "Arm circles", "Gentle stretching", "Heat pack 10 min"], k=random.randint(1, 2)),
            "equipment_needed": random.sample(["Resistance band", "Small ball", "Foam roller", "Ice pack", "Chair", "Mat", "Dumbbell 1kg", "Step"], k=random.randint(1, 4)),
            "pain_monitoring": random.choice(["Use 0-10 pain scale", "Stop if pain > 4/10", "Record daily pain", "Keep symptom diary"]),
            "goals": random.sample(["Reduce pain", "Improve mobility", "Build strength", "Return to activity", "Improve balance"], k=random.randint(1, 3)),
            "video_links": [f"https://videos.physio.example.sa/{secrets.token_hex(3)}" for _ in range(random.randint(1, 3))],
            "printable_pdf": f"https://clinic.physio.example.sa/hep/{secrets.token_hex(4)}.pdf",
            "access_code": f"HEP-{secrets.token_hex(3).upper()}",
            "completion_logged_sessions": random.randint(0, 30),
            "compliance_percent": random.randint(20, 100),
            "reminder_sms_enabled": random.choice([True, True, False]),
            "review_date": (start + timedelta(weeks=random.choice([2, 4, 6]))).isoformat(),
            "therapist_notes": random.choice(["", "Progress exercise carefully", "Use band resistance next week", "Monitor swelling", "Keep exercises pain-free"]),
            "status": status or random.choice(["active", "active", "active", "sent", "completed", "completed", "revised", "cancelled"]),
        }

    @keyword("Generate Physiotherapy Invoice")
    def generate_physiotherapy_invoice(self, patient=None, plan=None, discount_percent=None, status=None):
        """Generates a physiotherapy invoice with sessions, extras, discount, insurance, VAT and payment.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``patient_id``, ``patient_number``, ``patient_name``, ``patient_phone``, ``insurance_provider``, ``insurance_policy_number``, ``clinic_name``, ``plan_id``, ``diagnosis``, ``sessions_charged``, ``session_unit_price``, ``session_total``, ``assessment_fee``, ``extras``, ``extras_total``, ``subtotal``, ``discount_percent``, ``discount``, ``insurance_covered``, ``vat``, ``total``, ``patient_due``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``insurance_claim_number``, ``insurance_submitted``, ``treating_therapist``, ``session_dates``, ``tax_invoice``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Physiotherapy Invoice |
        """
        patient = patient or self.generate_physiotherapy_patient()
        plan = plan or self.generate_treatment_plan(patient=patient)
        sessions_charged = random.randint(1, max(1, int(plan.get("planned_sessions", 8))))
        session_price = round(random.uniform(120, 380), 2)
        session_total = round(sessions_charged * session_price, 2)
        assessment_fee = round(random.uniform(150, 450), 2) if random.choice([True, False]) else 0.0
        extras = []
        extras_total = 0.0
        for desc, cost in random.sample([("Dry needling add-on", 120), ("Shockwave therapy", 220), ("Home visit fee", 250), ("Exercise equipment kit", 300), ("Taping supplies", 60), ("Medical report", 150)], k=random.randint(0, 2)):
            extras.append({"description": desc, "amount": float(cost)})
            extras_total += cost
        subtotal = round(session_total + assessment_fee + extras_total, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        insurance_covered = round((subtotal - discount) * random.uniform(0.3, 0.9), 2) if random.choice([True, False]) else 0.0
        vat = round((subtotal - discount) * 0.15, 2) if random.choice([False, True]) else 0.0
        total = round(subtotal - discount + vat, 2)
        patient_due = round(max(0.0, total - insurance_covered), 2)
        paid = round(patient_due if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"phyinv_{secrets.token_hex(5)}",
            "invoice_number": f"PHI-{today.year}-{random.randint(10000, 99999)}",
            "patient_id": patient.get("patient_id"),
            "patient_number": patient.get("patient_number"),
            "patient_name": patient.get("name"),
            "patient_phone": patient.get("phone"),
            "insurance_provider": patient.get("insurance_provider"),
            "insurance_policy_number": patient.get("insurance_policy_number"),
            "clinic_name": plan.get("clinic_name", random.choice(self.CLINIC_NAMES)),
            "plan_id": plan.get("plan_id"),
            "diagnosis": plan.get("diagnosis") or patient.get("primary_condition"),
            "sessions_charged": sessions_charged,
            "session_unit_price": session_price,
            "session_total": session_total,
            "assessment_fee": assessment_fee,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "insurance_covered": insurance_covered,
            "vat": vat,
            "total": total,
            "patient_due": patient_due,
            "amount_paid": paid,
            "balance_due": round(patient_due - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": "paid" if paid >= patient_due else ("partial" if paid > 0 else random.choice(["unpaid", "pending", "insurance_pending"])),
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if insurance_covered > 0 else None,
            "insurance_submitted": random.choice([True, True, False]) if insurance_covered > 0 else False,
            "treating_therapist": plan.get("therapist_name"),
            "session_dates": [(today - timedelta(days=random.randint(1, 30))).isoformat() for _ in range(min(3, sessions_charged))],
            "tax_invoice": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Insurance claim submitted", "Package pricing applied", "Thank you for choosing us", "Follow-up session due", "Balance payable at reception"]),
        }
