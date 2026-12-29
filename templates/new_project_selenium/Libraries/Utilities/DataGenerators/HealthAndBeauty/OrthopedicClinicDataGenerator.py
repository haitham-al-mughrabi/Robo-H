import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class OrthopedicClinicDataGenerator:
    """
    Robot Framework library for orthopedic-clinic test data: clinics, surgeons,
    patients, consultations, imaging studies, procedures, treatment plans,
    appointments, prescriptions and invoices.

    Generators are dynamic, derive pain severity, imaging findings, procedure and
    plan totals, prescription expiry and invoice totals from linked records and
    accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Orthopedic Clinic | city=Riyadh |
    | ${patient}= | Generate Orthopedic Patient | condition=Knee Pain |
    | ${procedure}= | Generate Orthopedic Procedure | procedure_name=Arthroscopy |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Knee Pain", "Back Pain", "Shoulder Injury", "Hip Replacement", "Fracture", "Sports Injury", "Arthritis", "Scoliosis", "Ligament Tear", "Tendonitis", "Carpal Tunnel", "Herniated Disc", "Meniscus Tear", "Frozen Shoulder"]
    PROCEDURES = ["X-Ray", "MRI", "Physiotherapy", "Injection", "Arthroscopy", "Knee Replacement", "Hip Replacement", "Fracture Fixation", "Ligament Repair", "Casting", "Splinting", "Joint Aspiration", "Spine Injection", "Shoulder Repair"]
    MEDICATIONS = ["Ibuprofen 400mg", "Paracetamol 500mg", "Naproxen 250mg", "Celecoxib 200mg", "Diclofenac gel", "Muscle relaxant", "Calcium + Vitamin D", "Tramadol 50mg"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Bone & Joint Clinic", "Ortho Care Center", "Al Noor Orthopedics", "Sports Ortho", "Spine & Joint Clinic", "Ortho Plus", "Move Well Clinic", "Align Orthopedics"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(OrthopedicClinicDataGenerator.FIRST_NAMES)} {random.choice(OrthopedicClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Orthopedic Conditions")
    def get_orthopedic_conditions(self):
        """Returns supported orthopedic conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Orthopedic Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Orthopedic Procedures")
    def get_orthopedic_procedures(self):
        """Returns supported orthopedic diagnostic procedures and treatments.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Orthopedic Procedures |
        """
        return list(self.PROCEDURES)

    @keyword("Generate Orthopedic Clinic")
    def generate_orthopedic_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates an orthopedic clinic with surgeons, rooms, imaging, services, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``surgeons_count``, ``consultation_rooms``, ``physiotherapy_rooms``, ``xray_room``, ``mri_room``, ``cast_room``, ``operating_rooms``, ``day_surgery_unit``, ``conditions_treated``, ``procedures``, ``sports_medicine``, ``pediatric_orthopedics``, ``spine_service``, ``joint_replacement``, ``rehab_physiotherapy``, ``telehealth``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``xray_price``, ``mri_price``, ``physiotherapy_price``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"ortc_{secrets.token_hex(4)}",
            "clinic_code": f"ORT-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@orthoclinic.example.sa",
            "website": f"https://www.orthoclinic_{secrets.token_hex(2)}.example.sa",
            "surgeons_count": random.randint(1, 18),
            "consultation_rooms": random.randint(3, 18),
            "physiotherapy_rooms": random.randint(0, 12),
            "xray_room": random.choice([True, True, False]),
            "mri_room": random.choice([True, True, False]),
            "cast_room": random.choice([True, True, False]),
            "operating_rooms": random.randint(0, 8),
            "day_surgery_unit": random.choice([True, True, False]),
            "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(6, 11)),
            "procedures": random.sample(self.PROCEDURES, k=random.randint(6, 11)),
            "sports_medicine": random.choice([True, True, False]),
            "pediatric_orthopedics": random.choice([True, False]),
            "spine_service": random.choice([True, True, False]),
            "joint_replacement": random.choice([True, True, False]),
            "rehab_physiotherapy": random.choice([True, True, True, False]),
            "telehealth": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "consultation_fee": round(random.uniform(250, 700), 2),
            "follow_up_fee": round(random.uniform(120, 320), 2),
            "xray_price": round(random.uniform(120, 350), 2),
            "mri_price": round(random.uniform(600, 1800), 2),
            "physiotherapy_price": round(random.uniform(200, 550), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(8, 100),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1400),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Rehab physiotherapy", "Joint replacement center", "Sports medicine", "Telehealth available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Surgeon")
    def generate_orthopedic_surgeon(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates an orthopedic surgeon with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``surgeon_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``languages``, ``patients_treated``, ``surgeries_performed``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Surgeon |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        name = name or self._person()
        record = {
            "surgeon_id": f"ortd_{secrets.token_hex(4)}",
            "doctor_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@doctor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Knee Surgery", "Hip Surgery", "Spine Surgery", "Sports Medicine", "Shoulder Surgery", "Foot & Ankle", "Pediatric Orthopedics", "Trauma", "Hand Surgery"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Saudi Board", "Arab Board", "Fellowship Joint Replacement", "Sports Medicine Fellowship", "Spine Fellowship", "ATLS", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(50, 4500),
            "surgeries_performed": random.randint(20, 3500),
            "consultation_fee": float(clinic.get("consultation_fee", 350.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Joint replacement specialist", "Sports surgeon", "Bilingual", "Spine expert"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Patient")
    def generate_orthopedic_patient(self, clinic=None, name=None, condition=None, pain_score=None, status=None, overrides=None):
        """Generates a patient profile with condition, injury details, pain score, severity and history.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``pain_score`` (default ``None``): Optional pain score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``affected_side``, ``affected_body_part``, ``pain_score``, ``pain_severity``, ``pain_duration_weeks``, ``injury_cause``, ``mobility_status``, ``previous_surgery``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Patient |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        name = name or self._person()
        condition = condition or random.choice(self.CONDITIONS)
        pain = int(pain_score) if pain_score is not None else random.randint(2, 9)
        severity = "Mild" if pain <= 3 else ("Moderate" if pain <= 6 else ("Severe" if pain <= 8 else "Very Severe"))
        record = {
            "patient_id": f"ortp_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age": random.randint(8, 88),
            "gender": random.choice(["Male", "Female"]),
            "primary_condition": condition,
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)),
            "affected_side": random.choice(["Left", "Right", "Bilateral", "Center"]),
            "affected_body_part": random.choice(["Knee", "Hip", "Shoulder", "Back", "Neck", "Ankle", "Wrist", "Elbow", "Foot", "Spine"]),
            "pain_score": pain,
            "pain_severity": severity,
            "pain_duration_weeks": random.randint(1, 120),
            "injury_cause": random.choice(["Sports injury", "Fall", "Road accident", "Work injury", "Overuse", "Age-related wear", "Unknown"]),
            "mobility_status": random.choice(["Independent", "Crutches", "Walker", "Wheelchair", "Bed rest"]),
            "previous_surgery": random.choice(["None", "None", "None", "Knee arthroscopy", "ACL repair", "Hip replacement", "Spine surgery"]),
            "allergies": random.sample(["Penicillin", "NSAIDs", "Latex", "Contrast dye", "None"], k=random.randint(1, 2)),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["new", "active", "active", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "Needs imaging", "Physiotherapy referral", "Post-op review", "High pain reported"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Consultation")
    def generate_orthopedic_consultation(self, clinic=None, patient=None, surgeon=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a consultation with diagnosis, mobility, recommendations, fee, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``surgeon`` (default ``None``): Optional surgeon value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``surgeon_id``, ``surgeon_name``, ``date``, ``start_time``, ``duration_minutes``, ``condition``, ``diagnosis``, ``severity``, ``range_of_motion``, ``recommended_imaging``, ``recommended_treatment``, ``surgery_recommended``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``surgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Consultation |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        patient = patient or self.generate_orthopedic_patient(clinic=clinic)
        surgeon = surgeon or self.generate_orthopedic_surgeon(clinic=clinic)
        condition = condition or patient.get("primary_condition") or random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([15, 20, 30, 45])
        fee = float(surgeon.get("consultation_fee", clinic.get("consultation_fee", 350.0)))
        vat = round(fee * 0.15, 2)
        record = {
            "consultation_id": f"ortc2_{secrets.token_hex(4)}",
            "consultation_code": f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "surgeon_id": surgeon.get("surgeon_id"),
            "surgeon_name": surgeon.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"]),
            "duration_minutes": duration,
            "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Suspected " + str(condition), "Chronic " + str(condition)]),
            "severity": random.choice(["Mild", "Moderate", "Severe"]),
            "range_of_motion": random.choice(["Full", "Mildly limited", "Moderately limited", "Severely limited"]),
            "recommended_imaging": random.sample(clinic.get("procedures", self.PROCEDURES), k=min(len(clinic.get("procedures", self.PROCEDURES)), random.randint(0, 2))),
            "recommended_treatment": random.choice(["Conservative", "Physiotherapy", "Medication", "Injection", "Surgery", "Observation"]),
            "surgery_recommended": random.choice([False, False, False, True]),
            "follow_up_weeks": random.choice([2, 4, 6, 8, 12]),
            "next_follow_up_date": (day + timedelta(weeks=random.choice([2, 4, 6, 8, 12]))).isoformat(),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "surgeon": surgeon,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "X-ray ordered", "Physiotherapy advised", "Surgery discussed", "Follow-up booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Imaging Study")
    def generate_orthopedic_imaging_study(self, clinic=None, patient=None, surgeon=None, scan_type=None, scan_date=None, status=None, overrides=None):
        """Generates an imaging study with findings, score, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``surgeon`` (default ``None``): Optional surgeon value; the default or a generated value is used when omitted.
        - ``scan_type`` (default ``None``): Optional scan type override; a realistic value is chosen when omitted.
        - ``scan_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``study_id``, ``study_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``surgeon_id``, ``surgeon_name``, ``scan_type``, ``date``, ``body_part``, ``contrast_used``, ``radiologist_name``, ``findings_count``, ``findings``, ``impression``, ``severity_score``, ``abnormal``, ``report_ready``, ``images_count``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``surgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Imaging Study |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        patient = patient or self.generate_orthopedic_patient(clinic=clinic)
        surgeon = surgeon or self.generate_orthopedic_surgeon(clinic=clinic)
        scan_type = scan_type or random.choice(["X-Ray", "MRI", "CT Scan", "Ultrasound", "Bone Scan", "DEXA Scan"])
        day = date.fromisoformat(str(scan_date)) if scan_date else self._date_from_days(0)
        base = float(clinic.get("mri_price", 900.0)) if scan_type in ("MRI", "CT Scan", "Bone Scan") else float(clinic.get("xray_price", 200.0))
        cost = round(base, 2)
        vat = round(cost * 0.15, 2)
        findings_count = random.randint(0, 4)
        score = random.randint(1, 10)
        record = {
            "study_id": f"orti_{secrets.token_hex(4)}",
            "study_code": f"IMG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "surgeon_id": surgeon.get("surgeon_id"),
            "surgeon_name": surgeon.get("name"),
            "scan_type": scan_type,
            "date": day.isoformat(),
            "body_part": patient.get("affected_body_part"),
            "contrast_used": random.choice([True, False]),
            "radiologist_name": self._person(),
            "findings_count": findings_count,
            "findings": random.sample(["Joint space narrowing", "Ligament tear", "Meniscus tear", "Fracture line", "Bone spur", "Inflammation", "Disc herniation", "Normal alignment"], k=findings_count),
            "impression": random.choice(["Normal", "Mild degeneration", "Moderate joint disease", "Significant injury", "Post-operative changes"]),
            "severity_score": score,
            "abnormal": score >= 7,
            "report_ready": random.choice([True, True, False]),
            "images_count": random.randint(2, 40),
            "cost": cost,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(cost + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "surgeon": surgeon,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Report sent to surgeon", "Images uploaded", "Compare with previous scan", "Urgent review requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Procedure")
    def generate_orthopedic_procedure(self, clinic=None, patient=None, surgeon=None, procedure_name=None, procedure_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates an orthopedic procedure with type, room, anesthesia, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``surgeon`` (default ``None``): Optional surgeon value; the default or a generated value is used when omitted.
        - ``procedure_name`` (default ``None``): Optional procedure name override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``surgeon_id``, ``surgeon_name``, ``procedure_name``, ``date``, ``start_time``, ``duration_minutes``, ``room``, ``anesthesia``, ``implant_used``, ``implant_type``, ``success``, ``complications``, ``cost``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``physiotherapy_sessions_advised``, ``clinic``, ``patient``, ``surgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Procedure |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        patient = patient or self.generate_orthopedic_patient(clinic=clinic)
        surgeon = surgeon or self.generate_orthopedic_surgeon(clinic=clinic)
        procedure_name = procedure_name or random.choice(clinic.get("procedures", self.PROCEDURES))
        day = date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 90, 120, 180])
        major = procedure_name in ("Knee Replacement", "Hip Replacement", "Fracture Fixation", "Ligament Repair", "Shoulder Repair", "Spine Injection")
        base = round(random.uniform(1200, 9000), 2) if major else round(random.uniform(350, 2600), 2)
        cost = round(base * (0.7 + duration / 240.0), 2)
        discount_pct = 10 if major else 0
        discount = round(cost * discount_pct / 100.0, 2)
        vat = round((cost - discount) * 0.15, 2)
        record = {
            "procedure_id": f"ortpr_{secrets.token_hex(4)}",
            "procedure_code": f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "surgeon_id": surgeon.get("surgeon_id"),
            "surgeon_name": surgeon.get("name"),
            "procedure_name": procedure_name,
            "date": day.isoformat(),
            "start_time": random.choice(["07:30", "08:00", "09:00", "10:30", "12:00", "14:00"]),
            "duration_minutes": duration,
            "room": random.choice(["OR 1", "OR 2", "Procedure Room", "Day Surgery", "Cast Room", "Physiotherapy Gym"]),
            "anesthesia": random.choice(["None", "Local", "Sedation", "General", "Spinal"]),
            "implant_used": random.choice([True, False]) if major else False,
            "implant_type": random.choice(["Titanium knee", "Ceramic hip", "Plate and screws", "Suture anchor", "None"]),
            "success": random.choice([True, True, True, False]),
            "complications": random.choice(["None", "None", "None", "Minor swelling", "Bruising"]),
            "cost": cost,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(cost - discount + vat, 2),
            "physiotherapy_sessions_advised": random.choice([0, 4, 6, 8, 12, 16]),
            "clinic": clinic,
            "patient": patient,
            "surgeon": surgeon,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Procedure completed", "Discharge instructions given", "Follow-up in two weeks", "Physiotherapy referral"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Treatment Plan")
    def generate_orthopedic_treatment_plan(self, clinic=None, patient=None, surgeon=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a treatment plan with physiotherapy sessions, duration, fees, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``surgeon`` (default ``None``): Optional surgeon value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``surgeon_id``, ``surgeon_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``physiotherapy_sessions``, ``sessions_completed``, ``sessions_remaining``, ``goals``, ``exercises``, ``medications``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``surgeon``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Treatment Plan |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        patient = patient or self.generate_orthopedic_patient(clinic=clinic)
        surgeon = surgeon or self.generate_orthopedic_surgeon(clinic=clinic)
        consultation = consultation or self.generate_orthopedic_consultation(clinic=clinic, patient=patient, surgeon=surgeon)
        plan_name = plan_name or random.choice(["Knee Rehab", "Post-Op Recovery", "Back Pain Program", "Shoulder Rehab", "Sports Injury Recovery", "Fracture Recovery", "Arthritis Management"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12, 16])
        sessions = max(1, (duration + 1) // 2)
        per_session = float(clinic.get("physiotherapy_price", 300.0))
        subtotal = round(per_session * sessions, 2)
        discount_pct = 10 if sessions >= 6 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"ortpl_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "surgeon_id": surgeon.get("surgeon_id"),
            "surgeon_name": surgeon.get("name"),
            "consultation_id": consultation.get("consultation_id"),
            "condition": consultation.get("condition"),
            "plan_name": plan_name,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "physiotherapy_sessions": sessions,
            "sessions_completed": random.randint(0, sessions),
            "sessions_remaining": 0,
            "goals": random.sample(["Reduce pain", "Restore range of motion", "Strengthen muscles", "Improve balance", "Return to sport", "Improve walking", "Post-op healing"], k=random.randint(2, 4)),
            "exercises": random.sample(["Quad sets", "Straight leg raises", "Resistance band rows", "Balance drills", "Shoulder mobility", "Core stability", "Stretching"], k=random.randint(2, 4)),
            "medications": random.sample(self.MEDICATIONS, k=random.randint(1, 2)),
            "per_session_fee": per_session,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "review_date": (day + timedelta(weeks=random.choice([2, 4, 6]))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "surgeon": surgeon,
            "consultation": consultation,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Home exercises provided", "Physiotherapy referral", "Review in 4 weeks", "Patient educated"]),
        }
        record["sessions_remaining"] = max(0, sessions - int(record["sessions_completed"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Appointment")
    def generate_orthopedic_appointment(self, clinic=None, patient=None, surgeon=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``surgeon`` (default ``None``): Optional surgeon value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``surgeon_id``, ``surgeon_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``insurance_copay``, ``new_patient``, ``bring_previous_images``, ``reminder_sent``, ``clinic``, ``patient``, ``surgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Appointment |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        patient = patient or self.generate_orthopedic_patient(clinic=clinic)
        surgeon = surgeon or self.generate_orthopedic_surgeon(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Follow-up", "X-Ray", "MRI", "Physiotherapy", "Cast Check", "Post-op Review", "Telehealth"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([15, 20, 30, 45, 60])
        fee = float(clinic.get("consultation_fee", 350.0)) if appointment_type in ("Consultation", "Telehealth", "Post-op Review") else float(clinic.get("follow_up_fee", 200.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"orta_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "surgeon_id": surgeon.get("surgeon_id"),
            "surgeon_name": surgeon.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "X-Ray Room", "MRI Suite", "Physiotherapy Gym", "Cast Room", "Telehealth"]),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "new_patient": random.choice([True, False]),
            "bring_previous_images": appointment_type in ("Consultation", "Post-op Review"),
            "reminder_sent": random.choice([True, True, False]),
            "clinic": clinic,
            "patient": patient,
            "surgeon": surgeon,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring scans", "Bring crutches", "Telehealth link sent", "Follow-up review"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Prescription")
    def generate_orthopedic_prescription(self, clinic=None, patient=None, surgeon=None, medication_name=None, prescription_date=None, duration_days=None, status=None, overrides=None):
        """Generates a prescription with medication, dosage, frequency, duration, refills and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``surgeon`` (default ``None``): Optional surgeon value; the default or a generated value is used when omitted.
        - ``medication_name`` (default ``None``): Optional medication name override; a realistic value is chosen when omitted.
        - ``prescription_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``surgeon_id``, ``surgeon_name``, ``medication_name``, ``dosage``, ``frequency``, ``take_with_food``, ``duration_days``, ``refills_allowed``, ``refills_used``, ``warnings``, ``prescription_date``, ``expiry_date``, ``pharmacy``, ``clinic``, ``patient``, ``surgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Prescription |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        patient = patient or self.generate_orthopedic_patient(clinic=clinic)
        surgeon = surgeon or self.generate_orthopedic_surgeon(clinic=clinic)
        medication_name = medication_name or random.choice(self.MEDICATIONS)
        day = date.fromisoformat(str(prescription_date)) if prescription_date else self._date_from_days(0)
        duration = int(duration_days) if duration_days is not None else random.choice([7, 14, 30, 60, 90])
        refills = random.randint(0, 3)
        record = {
            "prescription_id": f"ortrx_{secrets.token_hex(4)}",
            "prescription_number": f"RX-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "surgeon_id": surgeon.get("surgeon_id"),
            "surgeon_name": surgeon.get("name"),
            "medication_name": medication_name,
            "dosage": random.choice(["1 tablet", "1 tablet", "2 tablets", "1 capsule", "Apply gel"]),
            "frequency": random.choice(["Once daily", "Twice daily", "Three times daily", "Every 8 hours", "As needed"]),
            "take_with_food": random.choice([True, True, False]),
            "duration_days": duration,
            "refills_allowed": refills,
            "refills_used": random.randint(0, refills),
            "warnings": random.sample(["Take with food", "Avoid alcohol", "May cause drowsiness", "Do not exceed dose", "Use with physiotherapy", "Monitor stomach irritation"], k=random.randint(1, 3)),
            "prescription_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=max(30, duration))).isoformat(),
            "pharmacy": random.choice(["Al Nahdi Pharmacy", "Al Dawaa Pharmacy", "Clinic Pharmacy", "Hospital Pharmacy"]),
            "clinic": clinic,
            "patient": patient,
            "surgeon": surgeon,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["issued", "issued", "active", "dispensed", "expired", "cancelled"]),
            "notes": random.choice(["", "Take with food", "Physiotherapy advised", "Patient educated", "Pharmacy contacted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthopedic Clinic Invoice")
    def generate_orthopedic_clinic_invoice(self, clinic=None, consultation=None, imaging_study=None, procedure=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled orthopedic invoice from consultations, imaging, procedures, plans and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``imaging_study`` (default ``None``): Optional imaging study value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthopedic Clinic Invoice |
        """
        clinic = clinic or self.generate_orthopedic_clinic()
        items = []
        if consultation:
            items.append({"description": f"Consultation: {consultation.get('condition', '')}", "quantity": 1, "unit_price": float(consultation.get("fee", 0.0))})
        if imaging_study:
            items.append({"description": f"{imaging_study.get('scan_type', 'Imaging')} {imaging_study.get('body_part', '')}", "quantity": 1, "unit_price": float(imaging_study.get("cost", 0.0))})
        if procedure:
            items.append({"description": f"Procedure: {procedure.get('procedure_name', '')}", "quantity": 1, "unit_price": float(procedure.get("cost", 0.0))})
        if treatment_plan:
            items.append({"description": f"Treatment plan: {treatment_plan.get('plan_name', '')}", "quantity": 1, "unit_price": float(treatment_plan.get("subtotal", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if not items:
            items.append({"description": "Orthopedic consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"orti2_{secrets.token_hex(4)}",
            "invoice_number": f"INV-ORT-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Insurance claim ready", "Procedure included", "Consultation completed"]),
        }
        return self._merge_overrides(record, overrides)
