import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ChiropracticClinicDataGenerator:
    """
    Robot Framework library for chiropractic-clinic test data: clinics,
    chiropractors, patients, assessments, adjustments, treatment plans,
    appointments, imaging reports, exercise programs and invoices.

    Generators are dynamic, derive visit totals and review dates from treatment
    plans and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Chiropractic Clinic | city=Riyadh |
    | ${assessment}= | Generate Chiropractic Assessment | pain_score=8 |
    | ${adjustment}= | Generate Chiropractic Adjustment | technique=Spinal Adjustment |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Back Pain", "Neck Pain", "Sciatica", "Headache", "Posture Issues", "Sports Injury", "Scoliosis", "Herniated Disc", "Whiplash", "Joint Pain", "Shoulder Pain", "TMJ Disorder"]
    TECHNIQUES = ["Spinal Adjustment", "Mobilization", "Soft Tissue Therapy", "Dry Needling", "Traction", "Rehabilitation Exercises", "Postural Correction", "Ultrasound", "Electrical Stimulation", "Flexion-Distraction"]
    EXERCISE_CATEGORIES = ["Core Stability", "Stretching", "Strengthening", "Posture", "Mobility", "Balance"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Spine Care Clinic", "Align Health", "Chiropractic Plus", "Back to Life", "Al Noor Chiropractic", "Motion Spine Center", "Wellness Spine", "Pain Relief Clinic"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ChiropracticClinicDataGenerator.FIRST_NAMES)} {random.choice(ChiropracticClinicDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Chiropractic Conditions")
    def get_chiropractic_conditions(self):
        """Returns supported chiropractic conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chiropractic Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Chiropractic Techniques")
    def get_chiropractic_techniques(self):
        """Returns supported chiropractic techniques.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chiropractic Techniques |
        """
        return list(self.TECHNIQUES)

    @keyword("Generate Chiropractic Clinic")
    def generate_chiropractic_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a chiropractic clinic with rooms, chiropractors, services, equipment, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``chiropractors_count``, ``treatment_rooms``, ``conditions_treated``, ``techniques``, ``x_ray_on_site``, ``rehab_gym``, ``dry_needling``, ``traction_tables``, ``spinal_decompression``, ``massage_therapy``, ``sports_chiropractic``, ``pediatric_chiropractic``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``adjustment_fee``, ``follow_up_fee``, ``package_price_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"chc_{secrets.token_hex(4)}",
            "clinic_code": f"CHC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@chiropractic.example.sa",
            "website": f"https://www.chiro_{secrets.token_hex(2)}.example.sa",
            "chiropractors_count": random.randint(1, 12),
            "treatment_rooms": random.randint(2, 14),
            "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(6, 10)),
            "techniques": random.sample(self.TECHNIQUES, k=random.randint(5, 9)),
            "x_ray_on_site": random.choice([True, True, False]),
            "rehab_gym": random.choice([True, True, False]),
            "dry_needling": random.choice([True, False]),
            "traction_tables": random.randint(0, 6),
            "spinal_decompression": random.choice([True, False]),
            "massage_therapy": random.choice([True, True, False]),
            "sports_chiropractic": random.choice([True, True, False]),
            "pediatric_chiropractic": random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "consultation_fee": round(random.uniform(200, 550), 2),
            "adjustment_fee": round(random.uniform(150, 400), 2),
            "follow_up_fee": round(random.uniform(100, 280), 2),
            "package_price_from": round(random.uniform(800, 2500), 2),
            "opening_hours": random.choice(["08:00-21:00", "09:00-22:00", "08:30-18:00", "Sunday-Thursday 09:00-20:00"]),
            "staff_count": random.randint(5, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Sports chiropractic", "Spinal decompression", "Rehab gym on site", "Evening appointments"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractor")
    def generate_chiropractor(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a chiropractor profile with specialty, techniques, certifications, experience and rating.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``chiropractor_id``, ``chiropractor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``techniques``, ``years_experience``, ``languages``, ``patients_treated``, ``adjustments_performed``, ``consultation_fee``, ``rating``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractor |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        name = name or self._person()
        record = {
            "chiropractor_id": f"chd_{secrets.token_hex(4)}",
            "chiropractor_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@chiropractor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["General Chiropractic", "Sports Chiropractic", "Spinal Decompression", "Pediatric Chiropractic", "Rehabilitation", "Postural Correction", "TMJ", "Neuropathy"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Doctor of Chiropractic", "Sports Chiropractic", "Dry Needling", "Gonstead Technique", "Activator Method", "First Aid", "Rehab Specialist"], k=random.randint(1, 4)),
            "techniques": random.sample(clinic.get("techniques", self.TECHNIQUES), k=min(len(clinic.get("techniques", self.TECHNIQUES)), random.randint(3, 6))),
            "years_experience": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(50, 4000),
            "adjustments_performed": random.randint(100, 18000),
            "consultation_fee": float(clinic.get("consultation_fee", 350.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Sports specialist", "Bilingual", "Dry needling certified", "Rehab focused"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Patient")
    def generate_chiropractic_patient(self, clinic=None, name=None, age_group=None, status=None, overrides=None):
        """Generates a chiropractic patient profile with condition, medical history, activity and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``age_group`` (default ``None``): Optional age group value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age_group``, ``gender``, ``primary_condition``, ``conditions``, ``pain_duration_weeks``, ``previous_treatment``, ``occupation``, ``activity_level``, ``medical_history``, ``surgery_history``, ``pregnant``, ``referral_source``, ``insurance_provider``, ``preferred_language``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Patient |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        name = name or self._person()
        record = {
            "patient_id": f"chp_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age_group": age_group or random.choice(["Child", "Teen", "Adult", "Senior"]),
            "gender": random.choice(["Male", "Female"]),
            "primary_condition": random.choice(self.CONDITIONS),
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)),
            "pain_duration_weeks": random.randint(1, 104),
            "previous_treatment": random.choice(["None", "Physiotherapy", "Medication", "Massage", "Surgery", "Chiropractic"]),
            "occupation": random.choice(["Office", "Teacher", "Healthcare", "Driver", "Athlete", "Engineer", "Retired", "Retail"]),
            "activity_level": random.choice(["Sedentary", "Light", "Moderate", "Active", "Athlete"]),
            "medical_history": random.sample(["None", "Hypertension", "Diabetes", "Asthma", "Osteoporosis", "Previous injury", "Migraine"], k=random.randint(1, 2)),
            "surgery_history": random.choice([False, False, False, True]),
            "pregnant": random.choice([False, False, False, True]),
            "referral_source": random.choice(["Self", "GP", "Physiotherapist", "Orthopedic", "Sports doctor", "Insurance", "Friend"]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "preferred_language": random.choice(["Arabic", "English", "Bilingual"]),
            "clinic": clinic,
            "status": status or random.choice(["new", "active", "active", "scheduled", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "First visit", "Chronic back pain", "Sports injury", "Follow-up required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Assessment")
    def generate_chiropractic_assessment(self, clinic=None, patient=None, chiropractor=None, condition=None, assessment_date=None, pain_score=None, status=None, overrides=None):
        """Generates a chiropractic assessment with diagnosis, pain score, posture, range of motion and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``chiropractor`` (default ``None``): Optional existing chiropractor record to link or reuse.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``pain_score`` (default ``None``): Optional pain score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``chiropractor_id``, ``chiropractor_name``, ``date``, ``condition``, ``diagnosis``, ``pain_score``, ``severity``, ``affected_region``, ``posture_findings``, ``range_of_motion``, ``neurological_tests``, ``muscle_spasm``, ``orthopedic_tests``, ``imaging_required``, ``recommended_plan``, ``fee``, ``clinic``, ``patient``, ``chiropractor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Assessment |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        patient = patient or self.generate_chiropractic_patient(clinic=clinic)
        chiropractor = chiropractor or self.generate_chiropractor(clinic=clinic)
        condition = condition or patient.get("primary_condition") or random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0)
        pain = int(pain_score) if pain_score is not None else random.randint(0, 10)
        severity = "Low" if pain <= 3 else ("Moderate" if pain <= 6 else "High")
        fee = float(chiropractor.get("consultation_fee", clinic.get("consultation_fee", 350.0)))
        record = {
            "assessment_id": f"cha_{secrets.token_hex(4)}",
            "assessment_code": f"ASM-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chiropractor_id": chiropractor.get("chiropractor_id"),
            "chiropractor_name": chiropractor.get("name"),
            "date": day.isoformat(),
            "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Possible " + str(condition), "Acute " + str(condition)]),
            "pain_score": pain,
            "severity": severity,
            "affected_region": random.choice(["Lower Back", "Neck", "Upper Back", "Shoulder", "Hip", "Knee", "Ankle", "TMJ"]),
            "posture_findings": random.choice(["Forward head", "Rounded shoulders", "Pelvic tilt", "Lateral shift", "Normal posture"]),
            "range_of_motion": random.choice(["Normal", "Restricted flexion", "Restricted rotation", "Reduced extension", "Painful movement"]),
            "neurological_tests": random.choice(["Normal", "Positive straight leg raise", "Reduced reflexes", "Numbness reported"]),
            "muscle_spasm": random.choice([True, False]),
            "orthopedic_tests": random.choice(["Normal", "Positive provocation test", "Reduced stability"]),
            "imaging_required": random.choice([False, False, True]),
            "recommended_plan": random.choice(["3 visits/week for 4 weeks", "2 visits/week for 6 weeks", "1 visit/week for 8 weeks", "Rehab only", "Referral"]),
            "fee": fee,
            "clinic": clinic,
            "patient": patient,
            "chiropractor": chiropractor,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Patient educated", "X-ray ordered", "Follow-up booked", "Home exercises given"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Adjustment")
    def generate_chiropractic_adjustment(self, clinic=None, patient=None, chiropractor=None, technique=None, treatment_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a chiropractic adjustment with technique, areas treated, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``chiropractor`` (default ``None``): Optional existing chiropractor record to link or reuse.
        - ``technique`` (default ``None``): Optional technique value; the default or a generated value is used when omitted.
        - ``treatment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``adjustment_id``, ``adjustment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``chiropractor_id``, ``chiropractor_name``, ``technique``, ``date``, ``start_time``, ``duration_minutes``, ``room``, ``areas_treated``, ``subluxation_levels``, ``technique_notes``, ``pain_before``, ``pain_after``, ``cost``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``chiropractor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Adjustment |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        patient = patient or self.generate_chiropractic_patient(clinic=clinic)
        chiropractor = chiropractor or self.generate_chiropractor(clinic=clinic)
        technique = technique or random.choice(clinic.get("techniques", self.TECHNIQUES))
        day = date.fromisoformat(str(treatment_date)) if treatment_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([15, 20, 30, 45, 60])
        base = float(clinic.get("adjustment_fee", 250.0))
        cost = round(base * {"Spinal Adjustment": 1.2, "Mobilization": 1.0, "Soft Tissue Therapy": 1.1, "Dry Needling": 1.5, "Traction": 1.3, "Rehabilitation Exercises": 1.0, "Postural Correction": 1.1, "Ultrasound": 0.9, "Electrical Stimulation": 0.8, "Flexion-Distraction": 1.4}.get(technique, 1.0), 2)
        vat = round(cost * 0.15, 2)
        record = {
            "adjustment_id": f"chadj_{secrets.token_hex(4)}",
            "adjustment_code": f"ADJ-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chiropractor_id": chiropractor.get("chiropractor_id"),
            "chiropractor_name": chiropractor.get("name"),
            "technique": technique,
            "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"]),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Adjustment Room", "Rehab Room"]),
            "areas_treated": random.sample(["Cervical", "Thoracic", "Lumbar", "Sacroiliac", "Shoulder", "Hip", "Knee", "Ankle"], k=random.randint(1, 3)),
            "subluxation_levels": random.sample(["C1", "C3", "C5", "T2", "T6", "T10", "L1", "L3", "L5", "S1"], k=random.randint(1, 3)),
            "technique_notes": random.choice(["Good cavitation", "Gentle mobilization", "Muscle release completed", "Tolerance good", "Adjusted supine"]),
            "pain_before": random.randint(3, 10),
            "pain_after": random.randint(0, 6),
            "cost": cost,
            "vat_amount": vat,
            "total": round(cost + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "chiropractor": chiropractor,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Immediate relief", "Patient responded well", "Reassess next visit", "Home care advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Treatment Plan")
    def generate_chiropractic_treatment_plan(self, clinic=None, patient=None, chiropractor=None, assessment=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a treatment plan with visits, goals, techniques, review date, fees, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``chiropractor`` (default ``None``): Optional existing chiropractor record to link or reuse.
        - ``assessment`` (default ``None``): Optional existing assessment record to link or reuse.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``chiropractor_id``, ``chiropractor_name``, ``assessment_id``, ``condition``, ``start_date``, ``end_date``, ``weeks``, ``visits_per_week``, ``visits_included``, ``visits_used``, ``goals``, ``techniques_planned``, ``home_exercises``, ``review_weeks``, ``next_review_date``, ``visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``chiropractor``, ``assessment``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Treatment Plan |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        patient = patient or self.generate_chiropractic_patient(clinic=clinic)
        chiropractor = chiropractor or self.generate_chiropractor(clinic=clinic)
        assessment = assessment or self.generate_chiropractic_assessment(clinic=clinic, patient=patient, chiropractor=chiropractor)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12])
        visits_per_week = random.choice([1, 2, 3])
        visits = duration * visits_per_week
        visit_fee = float(clinic.get("adjustment_fee", 250.0))
        subtotal = round(visit_fee * visits, 2)
        discount_pct = 10 if visits >= 16 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"chpl_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chiropractor_id": chiropractor.get("chiropractor_id"),
            "chiropractor_name": chiropractor.get("name"),
            "assessment_id": assessment.get("assessment_id"),
            "condition": assessment.get("condition"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "visits_per_week": visits_per_week,
            "visits_included": visits,
            "visits_used": random.randint(0, visits),
            "goals": random.sample(["Reduce pain", "Restore mobility", "Improve posture", "Strengthen core", "Return to sport", "Prevent recurrence"], k=random.randint(2, 4)),
            "techniques_planned": random.sample(clinic.get("techniques", self.TECHNIQUES), k=min(len(clinic.get("techniques", self.TECHNIQUES)), random.randint(2, 4))),
            "home_exercises": random.sample(["Core bridges", "Cat-cow stretch", "Chin tucks", "Wall angels", "Glute stretches", "Pelvic tilts"], k=random.randint(1, 3)),
            "review_weeks": random.choice([2, 3, 4]),
            "next_review_date": (day + timedelta(weeks=random.choice([2, 3, 4]))).isoformat(),
            "visit_fee": visit_fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "chiropractor": chiropractor,
            "assessment": assessment,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Progress review booked", "Rehab included", "Patient committed", "Insurance pre-approved"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Appointment")
    def generate_chiropractic_appointment(self, clinic=None, patient=None, chiropractor=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates a chiropractic appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``chiropractor`` (default ``None``): Optional existing chiropractor record to link or reuse.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``chiropractor_id``, ``chiropractor_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_amount``, ``total``, ``insurance_copay``, ``new_patient``, ``clinic``, ``patient``, ``chiropractor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Appointment |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        patient = patient or self.generate_chiropractic_patient(clinic=clinic)
        chiropractor = chiropractor or self.generate_chiropractor(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Assessment", "Adjustment", "Follow-up", "Rehab Session", "Imaging Review", "Dry Needling", "Massage Therapy"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([15, 20, 30, 45, 60])
        fee = float(clinic.get("follow_up_fee", 160.0)) if appointment_type == "Follow-up" else float(chiropractor.get("consultation_fee", 350.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"chap_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chiropractor_id": chiropractor.get("chiropractor_id"),
            "chiropractor_name": chiropractor.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Adjustment Room", "Rehab Room"]),
            "fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "new_patient": random.choice([True, False]),
            "clinic": clinic,
            "patient": patient,
            "chiropractor": chiropractor,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring exercises sheet", "Follow-up after adjustment", "Insurance card", "X-ray results review"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Imaging Report")
    def generate_chiropractic_imaging_report(self, clinic=None, patient=None, chiropractor=None, imaging_type=None, imaging_date=None, status=None, overrides=None):
        """Generates an imaging report with modality, findings, alignment, impression and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``chiropractor`` (default ``None``): Optional existing chiropractor record to link or reuse.
        - ``imaging_type`` (default ``None``): Optional imaging type override; a realistic value is chosen when omitted.
        - ``imaging_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``chiropractor_id``, ``chiropractor_name``, ``imaging_type``, ``date``, ``body_region``, ``facility``, ``alignment``, ``degenerative_changes``, ``disc_findings``, ``fracture``, ``inflammation``, ``findings``, ``impression``, ``recommended_follow_up``, ``radiologist_name``, ``report_signed``, ``clinic``, ``patient``, ``chiropractor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Imaging Report |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        patient = patient or self.generate_chiropractic_patient(clinic=clinic)
        chiropractor = chiropractor or self.generate_chiropractor(clinic=clinic)
        imaging_type = imaging_type or random.choice(["X-Ray", "MRI", "CT Scan", "Ultrasound", "DXA Scan"])
        day = date.fromisoformat(str(imaging_date)) if imaging_date else self._date_from_days(0)
        record = {
            "report_id": f"chimg_{secrets.token_hex(4)}",
            "report_code": f"IMG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chiropractor_id": chiropractor.get("chiropractor_id"),
            "chiropractor_name": chiropractor.get("name"),
            "imaging_type": imaging_type,
            "date": day.isoformat(),
            "body_region": random.choice(["Lumbar Spine", "Cervical Spine", "Thoracic Spine", "Pelvis", "Shoulder", "Knee"]),
            "facility": random.choice(["Clinic X-Ray", "Radiology Center", "Hospital Imaging", "External Lab"]),
            "alignment": random.choice(["Normal", "Mild loss of lordosis", "Scoliosis", "Antalgic tilt", "Straightened spine"]),
            "degenerative_changes": random.choice(["None", "Mild", "Moderate", "Severe"]),
            "disc_findings": random.choice(["None", "Mild bulge", "Herniated disc", "Disc desiccation", "Not visible"]),
            "fracture": random.choice([False, False, False, True]),
            "inflammation": random.choice([False, False, True]),
            "findings": random.choice(["Mild degenerative changes", "No acute fracture", "Disc bulge at L4-L5", "Loss of cervical lordosis", "Normal alignment"]),
            "impression": random.choice(["Consistent with mechanical back pain", "Disc degeneration", "No acute abnormality", "Scoliosis noted", "Correlate clinically"]),
            "recommended_follow_up": random.choice(["Review in clinic", "MRI suggested", "Continue chiropractic care", "Orthopedic referral", "Reassess in 6 weeks"]),
            "radiologist_name": self._person(),
            "report_signed": random.choice([True, True, False]),
            "clinic": clinic,
            "patient": patient,
            "chiropractor": chiropractor,
            "status": status or random.choice(["ordered", "scheduled", "completed", "completed", "reviewed", "archived"]),
            "notes": random.choice(["", "Images attached", "Reviewed with patient", "No acute findings", "Follow-up advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Exercise Program")
    def generate_chiropractic_exercise_program(self, clinic=None, patient=None, chiropractor=None, program_name=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a rehab exercise program with exercises, frequency, duration, review date and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``chiropractor`` (default ``None``): Optional existing chiropractor record to link or reuse.
        - ``program_name`` (default ``None``): Optional program name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``program_id``, ``program_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``chiropractor_id``, ``chiropractor_name``, ``program_name``, ``category``, ``start_date``, ``weeks``, ``end_date``, ``frequency_per_week``, ``session_minutes``, ``exercises``, ``equipment``, ``progression_plan``, ``video_links_provided``, ``review_weeks``, ``next_review_date``, ``clinic``, ``patient``, ``chiropractor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Exercise Program |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        patient = patient or self.generate_chiropractic_patient(clinic=clinic)
        chiropractor = chiropractor or self.generate_chiropractor(clinic=clinic)
        program_name = program_name or random.choice(["Core Stabilization", "Posture Correction", "Lower Back Rehab", "Neck Mobility", "Sports Return", "Sciatica Relief"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([2, 4, 6, 8, 12])
        frequency = random.randint(2, 7)
        record = {
            "program_id": f"chex_{secrets.token_hex(4)}",
            "program_code": f"EX-{random.randint(1000, 9999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chiropractor_id": chiropractor.get("chiropractor_id"),
            "chiropractor_name": chiropractor.get("name"),
            "program_name": program_name,
            "category": random.choice(self.EXERCISE_CATEGORIES),
            "start_date": day.isoformat(),
            "weeks": duration,
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "frequency_per_week": frequency,
            "session_minutes": random.choice([10, 15, 20, 30]),
            "exercises": random.sample(["Cat-cow", "Bridge", "Chin tucks", "Bird-dog", "Plank", "Wall angels", "Clamshell", "Glute stretch", "Child's pose", "Dead bug"], k=random.randint(3, 6)),
            "equipment": random.sample(["Mat", "Resistance band", "Foam roller", "Light weights", "None"], k=random.randint(1, 3)),
            "progression_plan": random.choice(["Increase reps weekly", "Add resistance week 3", "Add balance challenge", "Maintain until review"]),
            "video_links_provided": random.choice([True, True, False]),
            "review_weeks": random.choice([2, 3, 4]),
            "next_review_date": (day + timedelta(weeks=random.choice([2, 3, 4]))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "chiropractor": chiropractor,
            "status": status or random.choice(["assigned", "active", "active", "completed", "completed", "discontinued"]),
            "notes": random.choice(["", "Patient performing well", "Form checked in clinic", "Video links sent", "Progress at next visit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chiropractic Clinic Invoice")
    def generate_chiropractic_clinic_invoice(self, clinic=None, assessment=None, adjustment=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled chiropractic invoice from assessments, adjustments, treatment plans and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional existing clinic record to link or reuse.
        - ``assessment`` (default ``None``): Optional existing assessment record to link or reuse.
        - ``adjustment`` (default ``None``): Optional adjustment value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chiropractic Clinic Invoice |
        """
        clinic = clinic or self.generate_chiropractic_clinic()
        items = []
        if assessment:
            items.append({"description": f"Chiropractic assessment: {assessment.get('condition', '')}", "quantity": 1, "unit_price": float(assessment.get("fee", 0.0))})
        if adjustment:
            items.append({"description": f"{adjustment.get('technique', 'Adjustment')}", "quantity": 1, "unit_price": float(adjustment.get("cost", 0.0))})
        if treatment_plan:
            items.append({"description": f"Treatment plan ({treatment_plan.get('weeks', 1)} weeks)", "quantity": 1, "unit_price": float(treatment_plan.get("subtotal", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if not items:
            items.append({"description": "Chiropractic consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"chi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CHC-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": clinic.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "insurance_covered_percent": random.choice([0, 20, 40, 60, 80]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Insurance", "Cash"]),
            "clinic": clinic,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Insurance claim ready", "Treatment plan included", "Adjustment completed"]),
        }
        return self._merge_overrides(record, overrides)
