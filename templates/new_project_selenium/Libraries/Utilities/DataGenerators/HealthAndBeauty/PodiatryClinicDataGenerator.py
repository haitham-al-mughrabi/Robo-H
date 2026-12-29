import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PodiatryClinicDataGenerator:
    """
    Robot Framework library for podiatry-clinic test data: clinics, podiatrists,
    patients, foot assessments, treatments, orthotic insoles, appointments,
    care plans, referrals and invoices.

    Generators are dynamic, derive treatment totals and review schedules from
    linked records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${clinic}= | Generate Podiatry Clinic | city=Riyadh |
    | ${assessment}= | Generate Foot Assessment | pain_score=7 |
    | ${treatment}= | Generate Podiatry Treatment | treatment_type=Nail Surgery |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Plantar Fasciitis", "Ingrown Toenail", "Diabetic Foot", "Heel Pain", "Flat Feet", "Bunion", "Fungal Infection", "Ankle Sprain", "Verruca", "Sports Injury", "Achilles Tendinitis", "Corns and Calluses"]
    TREATMENT_TYPES = ["Consultation", "Nail Surgery", "Orthotics Fitting", "Debridement", "Wound Care", "Shockwave Therapy", "Casting", "Dressing Change", "Fungal Treatment", "Verruca Treatment"]
    ORTHOTIC_TYPES = ["Custom Sport", "Custom Dress", "Diabetic", "Kids", "Accommodative", "Temporary", "Carbon Fiber", "EVA"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Foot Care Clinic", "Step Health", "Podiatry Plus", "Healthy Feet", "Al Noor Podiatry", "Motion Foot Clinic", "Walk Well", "Foot & Ankle Center"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PodiatryClinicDataGenerator.FIRST_NAMES)} {random.choice(PodiatryClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Podiatry Conditions")
    def get_podiatry_conditions(self):
        """Returns supported podiatry conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Podiatry Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Podiatry Treatment Types")
    def get_podiatry_treatment_types(self):
        """Returns supported podiatry treatment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Podiatry Treatment Types |
        """
        return list(self.TREATMENT_TYPES)

    @keyword("Generate Podiatry Clinic")
    def generate_podiatry_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a podiatry clinic with rooms, equipment, podiatrists, services, insurers and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``podiatrists_count``, ``treatment_rooms``, ``minor_surgery_room``, ``conditions_treated``, ``treatment_types``, ``orthotics_lab``, ``orthotic_types``, ``diabetic_foot_program``, ``sports_podiatry``, ``pediatric_podiatry``, ``shockwave_therapy``, ``nail_surgery``, ``x_ray``, ``3d_scan``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``treatment_price_from``, ``orthotic_price_range_min``, ``orthotic_price_range_max``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"pdc_{secrets.token_hex(4)}",
            "clinic_code": f"PDC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@podiatry.example.sa",
            "website": f"https://www.podiatry_{secrets.token_hex(2)}.example.sa",
            "podiatrists_count": random.randint(1, 12),
            "treatment_rooms": random.randint(2, 14),
            "minor_surgery_room": random.choice([True, True, False]),
            "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(6, 10)),
            "treatment_types": random.sample(self.TREATMENT_TYPES, k=random.randint(5, 9)),
            "orthotics_lab": random.choice([True, True, False]),
            "orthotic_types": random.sample(self.ORTHOTIC_TYPES, k=random.randint(3, 6)),
            "diabetic_foot_program": random.choice([True, True, False]),
            "sports_podiatry": random.choice([True, True, False]),
            "pediatric_podiatry": random.choice([True, True, False]),
            "shockwave_therapy": random.choice([True, False]),
            "nail_surgery": random.choice([True, True, False]),
            "x_ray": random.choice([False, False, True]),
            "3d_scan": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "consultation_fee": round(random.uniform(150, 450), 2),
            "follow_up_fee": round(random.uniform(80, 220), 2),
            "treatment_price_from": round(random.uniform(100, 500), 2),
            "orthotic_price_range_min": round(random.uniform(800, 2200), 2),
            "orthotic_price_range_max": round(random.uniform(3000, 7000), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(5, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Diabetic foot clinic", "Sports podiatry", "Custom orthotics lab", "Same-day appointments"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatrist")
    def generate_podiatrist(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a podiatrist profile with specialty, certifications, languages, fee and rating.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``podiatrist_id``, ``podiatrist_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``years_experience``, ``languages``, ``patients_treated``, ``surgeries_performed``, ``orthotics_fitted``, ``consultation_fee``, ``rating``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatrist |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        name = name or self._person()
        record = {
            "podiatrist_id": f"pdd_{secrets.token_hex(4)}",
            "podiatrist_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@podiatrist.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["General Podiatry", "Diabetic Foot", "Sports Podiatry", "Pediatric Podiatry", "Surgery", "Orthotics", "Wound Care", "Biomechanics"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Podiatry Board", "Diabetic Foot Care", "Surgery Fellowship", "Orthotics Specialist", "Sports Podiatry", "First Aid", "Wound Care"], k=random.randint(1, 4)),
            "years_experience": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(50, 3500),
            "surgeries_performed": random.randint(0, 800),
            "orthotics_fitted": random.randint(10, 1500),
            "consultation_fee": float(clinic.get("consultation_fee", 300.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Diabetic foot specialist", "Sports injury focus", "Bilingual", "Surgery certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatry Patient")
    def generate_podiatry_patient(self, clinic=None, name=None, age_group=None, status=None, overrides=None):
        """Generates a podiatry patient profile with conditions, medical history, referral and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``age_group`` (default ``None``): Optional age group value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age_group``, ``gender``, ``conditions``, ``diabetic``, ``foot_surgery_history``, ``smoker``, ``occupation``, ``activity_level``, ``shoe_size_eu``, ``referral_source``, ``insurance_provider``, ``preferred_language``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Patient |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        name = name or self._person()
        record = {
            "patient_id": f"pdp_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age_group": age_group or random.choice(["Child", "Teen", "Adult", "Senior"]),
            "gender": random.choice(["Male", "Female"]),
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)),
            "diabetic": random.choice([False, False, False, True]),
            "foot_surgery_history": random.choice([False, False, False, True]),
            "smoker": random.choice([False, False, False, True]),
            "occupation": random.choice(["Office", "Teacher", "Healthcare", "Retail", "Driver", "Athlete", "Engineer", "Retired"]),
            "activity_level": random.choice(["Low", "Moderate", "Active", "Athlete"]),
            "shoe_size_eu": random.randint(34, 48),
            "referral_source": random.choice(["Self", "GP", "Diabetes clinic", "Physiotherapist", "Orthopedic", "Sports doctor", "Insurance"]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "preferred_language": random.choice(["Arabic", "English", "Bilingual"]),
            "clinic": clinic,
            "status": status or random.choice(["new", "active", "active", "scheduled", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "First visit", "Diabetic patient", "Sports injury", "Follow-up required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foot Assessment")
    def generate_foot_assessment(self, clinic=None, patient=None, podiatrist=None, condition=None, assessment_date=None, pain_score=None, status=None, overrides=None):
        """Generates a foot assessment with diagnosis, pain score, vascular/neuro status, fee and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``podiatrist`` (default ``None``): Optional existing podiatrist record to link or reuse.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``pain_score`` (default ``None``): Optional pain score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``podiatrist_id``, ``podiatrist_name``, ``date``, ``condition``, ``diagnosis``, ``pain_score``, ``severity``, ``affected_foot``, ``duration_weeks``, ``gait_analysis``, ``vascular_status``, ``neuro_status``, ``skin_condition``, ``nail_condition``, ``range_of_motion``, ``recommended_treatment``, ``orthotics_recommended``, ``imaging_required``, ``fee``, ``clinic``, ``patient``, ``podiatrist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foot Assessment |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        patient = patient or self.generate_podiatry_patient(clinic=clinic)
        podiatrist = podiatrist or self.generate_podiatrist(clinic=clinic)
        if not condition:
            conditions = patient.get("conditions")
            condition = conditions[0] if isinstance(conditions, list) and conditions else random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0)
        pain = int(pain_score) if pain_score is not None else random.randint(0, 10)
        severity = "Low" if pain <= 3 else ("Moderate" if pain <= 6 else "High")
        fee = float(podiatrist.get("consultation_fee", clinic.get("consultation_fee", 300.0)))
        record = {
            "assessment_id": f"pda_{secrets.token_hex(4)}",
            "assessment_code": f"ASM-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "podiatrist_id": podiatrist.get("podiatrist_id"),
            "podiatrist_name": podiatrist.get("name"),
            "date": day.isoformat(),
            "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Possible " + str(condition), "Mild " + str(condition)]),
            "pain_score": pain,
            "severity": severity,
            "affected_foot": random.choice(["Left", "Right", "Both"]),
            "duration_weeks": random.randint(1, 104),
            "gait_analysis": random.choice(["Normal", "Overpronation", "Supination", "Antalgic", "Flat-foot gait"]),
            "vascular_status": random.choice(["Normal", "Reduced pulses", "Edema", "Cold foot"]),
            "neuro_status": random.choice(["Normal", "Reduced sensation", "Loss of protective sensation"]),
            "skin_condition": random.choice(["Intact", "Callus", "Dry skin", "Ulcer", "Fungal changes", "Bruising"]),
            "nail_condition": random.choice(["Normal", "Thickened", "Ingrown", "Fungal", "Discolored"]),
            "range_of_motion": random.choice(["Full", "Restricted", "Limited dorsiflexion"]),
            "recommended_treatment": random.choice(clinic.get("treatment_types", self.TREATMENT_TYPES)),
            "orthotics_recommended": random.choice([True, False]),
            "imaging_required": random.choice([False, False, True]),
            "fee": fee,
            "clinic": clinic,
            "patient": patient,
            "podiatrist": podiatrist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Patient education provided", "Follow-up in 2 weeks", "Orthotic scan taken", "Diabetic foot review"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatry Treatment")
    def generate_podiatry_treatment(self, clinic=None, patient=None, podiatrist=None, treatment_type=None, treatment_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a podiatry treatment with schedule, duration, anesthesia, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``podiatrist`` (default ``None``): Optional existing podiatrist record to link or reuse.
        - ``treatment_type`` (default ``None``): Optional treatment type override.
        - ``treatment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``treatment_id``, ``treatment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``podiatrist_id``, ``podiatrist_name``, ``treatment_type``, ``date``, ``start_time``, ``duration_minutes``, ``room``, ``anesthesia``, ``instrumentation``, ``post_op_instructions``, ``wound_dressing``, ``outcome``, ``cost``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``podiatrist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Treatment |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        patient = patient or self.generate_podiatry_patient(clinic=clinic)
        podiatrist = podiatrist or self.generate_podiatrist(clinic=clinic)
        treatment_type = treatment_type or random.choice(clinic.get("treatment_types", self.TREATMENT_TYPES))
        day = date.fromisoformat(str(treatment_date)) if treatment_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([15, 20, 30, 45, 60])
        base = float(clinic.get("treatment_price_from", 200.0))
        cost = round(base * {"Consultation": 1.0, "Nail Surgery": 4.5, "Orthotics Fitting": 2.0, "Debridement": 1.5, "Wound Care": 1.8, "Shockwave Therapy": 2.5, "Casting": 1.5, "Dressing Change": 0.8, "Fungal Treatment": 1.3, "Verruca Treatment": 1.6}.get(treatment_type, 1.2), 2)
        vat = round(cost * 0.15, 2)
        record = {
            "treatment_id": f"pdt_{secrets.token_hex(4)}",
            "treatment_code": f"TRT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "podiatrist_id": podiatrist.get("podiatrist_id"),
            "podiatrist_name": podiatrist.get("name"),
            "treatment_type": treatment_type,
            "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00"]),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Procedure Room", "Surgery Room"]),
            "anesthesia": random.choice(["None", "Local", "Local with sedation"]) if treatment_type == "Nail Surgery" else random.choice(["None", "Topical"]),
            "instrumentation": random.choice(["Sterile set", "Minor surgery kit", "Shockwave probe", "Nail surgery kit"]),
            "post_op_instructions": random.choice([True, True, False]),
            "wound_dressing": treatment_type in ("Nail Surgery", "Wound Care", "Debridement", "Dressing Change") or random.choice([False, False, True]),
            "outcome": random.choice(["Completed successfully", "Completed successfully", "Partial relief", "Review required"]),
            "cost": cost,
            "vat_amount": vat,
            "total": round(cost + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "podiatrist": podiatrist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Well tolerated", "Patient advised rest", "Dressing review in 3 days", "Follow-up booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Orthotic Insole")
    def generate_orthotic_insole(self, clinic=None, patient=None, orthotic_type=None, price=None, status=None, overrides=None):
        """Generates a custom/orthotic insole with type, material, size, features, price and production time.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``orthotic_type`` (default ``None``): Optional orthotic type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``orthotic_id``, ``orthotic_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``orthotic_type``, ``material``, ``top_cover``, ``size_eu``, ``foot``, ``custom``, ``3d_scan``, ``arch_support``, ``heel_cup``, ``metatarsal_pad``, ``posting``, ``sports_plate``, ``diabetic_safe``, ``price``, ``vat_amount``, ``total``, ``production_days``, ``fitting_date``, ``warranty_months``, ``clinic``, ``patient``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Orthotic Insole |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        patient = patient or self.generate_podiatry_patient(clinic=clinic)
        orthotic_type = orthotic_type or random.choice(clinic.get("orthotic_types", self.ORTHOTIC_TYPES))
        unit_price = round(float(price) if price is not None else random.uniform(float(clinic.get("orthotic_price_range_min", 1200.0)), float(clinic.get("orthotic_price_range_max", 5000.0))), 2)
        record = {
            "orthotic_id": f"pdo_{secrets.token_hex(4)}",
            "orthotic_code": f"ORT-{random.randint(1000, 9999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "orthotic_type": orthotic_type,
            "material": random.choice(["Carbon Fiber", "EVA", "Polypropylene", "Leather", "Cork", "3D Printed TPU"]),
            "top_cover": random.choice(["Leather", "Microfiber", "EVA", "Neoprene", "Fabric"]),
            "size_eu": int(patient.get("shoe_size_eu", random.randint(36, 46)) or 38),
            "foot": random.choice(["Left", "Right", "Pair"]),
            "custom": orthotic_type != "Temporary",
            "3d_scan": random.choice([True, True, False]),
            "arch_support": random.choice(["Low", "Medium", "High"]),
            "heel_cup": random.choice([True, True, False]),
            "metatarsal_pad": random.choice([True, False]),
            "posting": random.choice(["None", "Medial", "Lateral", "Both"]),
            "sports_plate": "Sport" in orthotic_type,
            "diabetic_safe": orthotic_type == "Diabetic",
            "price": unit_price,
            "vat_amount": round(unit_price * 0.15, 2),
            "total": round(unit_price * 1.15, 2),
            "production_days": random.choice([2, 3, 5, 7, 10, 14]),
            "fitting_date": self._date_from_days(random.randint(3, 21)).isoformat(),
            "warranty_months": random.choice([6, 12]),
            "clinic": clinic,
            "patient": patient,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["ordered", "scanning", "in_production", "ready", "fitted", "fitted", "adjustment", "cancelled"]),
            "notes": random.choice(["", "Sports-specific", "Diabetic protection", "3D scan completed", "Patient requested soft top cover"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatry Appointment")
    def generate_podiatry_appointment(self, clinic=None, patient=None, podiatrist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates a podiatry appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``podiatrist`` (default ``None``): Optional existing podiatrist record to link or reuse.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``podiatrist_id``, ``podiatrist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_amount``, ``total``, ``insurance_copay``, ``new_patient``, ``clinic``, ``patient``, ``podiatrist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Appointment |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        patient = patient or self.generate_podiatry_patient(clinic=clinic)
        podiatrist = podiatrist or self.generate_podiatrist(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Assessment", "Treatment", "Follow-up", "Orthotic Fitting", "Nail Surgery", "Dressing Change", "Diabetic Review"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([15, 20, 30, 45, 60])
        fee = float(clinic.get("follow_up_fee", 160.0)) if appointment_type in ("Follow-up", "Dressing Change") else float(podiatrist.get("consultation_fee", 300.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"pdap_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "podiatrist_id": podiatrist.get("podiatrist_id"),
            "podiatrist_name": podiatrist.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Procedure Room", "Surgery Room"]),
            "fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "new_patient": random.choice([True, False]),
            "clinic": clinic,
            "patient": patient,
            "podiatrist": podiatrist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring footwear", "Bring orthotics", "Diabetic patient", "Interpreter not needed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatry Care Plan")
    def generate_podiatry_care_plan(self, clinic=None, patient=None, podiatrist=None, assessment=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a podiatry care plan with goals, visits, review date, fees and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``podiatrist`` (default ``None``): Optional existing podiatrist record to link or reuse.
        - ``assessment`` (default ``None``): Optional existing assessment record to link or reuse.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``podiatrist_id``, ``podiatrist_name``, ``assessment_id``, ``condition``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_used``, ``goals``, ``treatment_items``, ``orthotic_included``, ``home_exercises``, ``review_weeks``, ``next_review_date``, ``visit_fee``, ``subtotal``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``podiatrist``, ``assessment``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Care Plan |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        patient = patient or self.generate_podiatry_patient(clinic=clinic)
        podiatrist = podiatrist or self.generate_podiatrist(clinic=clinic)
        assessment = assessment or self.generate_foot_assessment(clinic=clinic, patient=patient, podiatrist=podiatrist)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12])
        visits = max(1, duration // 2)
        visit_fee = float(clinic.get("follow_up_fee", 160.0))
        subtotal = round(visit_fee * visits, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "plan_id": f"pdpl_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "podiatrist_id": podiatrist.get("podiatrist_id"),
            "podiatrist_name": podiatrist.get("name"),
            "assessment_id": assessment.get("assessment_id"),
            "condition": assessment.get("condition"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "visits_included": visits,
            "visits_used": random.randint(0, visits),
            "goals": random.sample(["Reduce pain", "Improve mobility", "Heal wound", "Diabetic foot protection", "Return to sport", "Improve footwear fit"], k=random.randint(2, 4)),
            "treatment_items": random.sample(clinic.get("treatment_types", self.TREATMENT_TYPES), k=min(len(clinic.get("treatment_types", self.TREATMENT_TYPES)), random.randint(1, 3))),
            "orthotic_included": random.choice([True, False]),
            "home_exercises": random.sample(["Calf stretches", "Towel curls", "Ankle mobility", "Foot intrinsic exercises", "Night splint"], k=random.randint(1, 3)),
            "review_weeks": random.choice([2, 3, 4]),
            "next_review_date": (day + timedelta(weeks=random.choice([2, 3, 4]))).isoformat(),
            "visit_fee": visit_fee,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "podiatrist": podiatrist,
            "assessment": assessment,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Review at next visit", "Diabetic foot plan", "Wound healing plan", "Sports return plan"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatry Referral")
    def generate_podiatry_referral(self, clinic=None, patient=None, podiatrist=None, referred_to=None, referral_date=None, status=None, overrides=None):
        """Generates a podiatry referral with destination, reason, urgency, date and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional existing patient record to link or reuse.
        - ``podiatrist`` (default ``None``): Optional existing podiatrist record to link or reuse.
        - ``referred_to`` (default ``None``): Optional referred to value; the default or a generated value is used when omitted.
        - ``referral_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``referral_id``, ``referral_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``podiatrist_id``, ``podiatrist_name``, ``date``, ``referred_to``, ``reason``, ``urgency``, ``findings_summary``, ``imaging_requested``, ``report_attached``, ``appointment_booked``, ``response_received``, ``clinic``, ``patient``, ``podiatrist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Referral |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        patient = patient or self.generate_podiatry_patient(clinic=clinic)
        podiatrist = podiatrist or self.generate_podiatrist(clinic=clinic)
        day = date.fromisoformat(str(referral_date)) if referral_date else self._date_from_days(0)
        record = {
            "referral_id": f"pdref_{secrets.token_hex(4)}",
            "referral_number": f"REF-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "podiatrist_id": podiatrist.get("podiatrist_id"),
            "podiatrist_name": podiatrist.get("name"),
            "date": day.isoformat(),
            "referred_to": referred_to or random.choice(["Vascular Surgery", "Orthopedic Surgeon", "Dermatology", "Endocrinology", "Physiotherapy", "Radiology", "Emergency Department"]),
            "reason": random.choice(["Suspected peripheral arterial disease", "Non-healing wound", "Bone infection suspected", "Complex nail surgery", "Diabetic foot emergency", "Second opinion", "Imaging required"]),
            "urgency": random.choice(["Routine", "Routine", "Priority", "Urgent", "Emergency"]),
            "findings_summary": random.choice(["Reduced pulses", "Deep ulcer", "Spreading infection", "Suspected fracture", "Abnormal biomechanics", "Persistent pain"]),
            "imaging_requested": random.sample(["X-ray", "MRI", "Ultrasound", "Doppler", "CT"], k=random.randint(0, 2)),
            "report_attached": random.choice([True, True, False]),
            "appointment_booked": random.choice([True, False]),
            "response_received": random.choice([True, False]),
            "clinic": clinic,
            "patient": patient,
            "podiatrist": podiatrist,
            "status": status or random.choice(["draft", "sent", "sent", "acknowledged", "scheduled", "completed", "declined"]),
            "notes": random.choice(["", "Urgent review requested", "Imaging attached", "Patient informed", "Awaiting specialist response"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Podiatry Clinic Invoice")
    def generate_podiatry_clinic_invoice(self, clinic=None, assessment=None, treatment=None, orthotic=None, appointment=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled podiatry invoice from assessments, treatments, orthotics and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional existing assessment record to link or reuse.
        - ``treatment`` (default ``None``): Optional treatment dictionary used to link follow-up or invoice fields.
        - ``orthotic`` (default ``None``): Optional existing orthotic record to link or reuse.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Podiatry Clinic Invoice |
        """
        clinic = clinic or self.generate_podiatry_clinic()
        items = []
        if assessment:
            items.append({"description": f"Foot assessment: {assessment.get('condition', '')}", "quantity": 1, "unit_price": float(assessment.get("fee", 0.0))})
        if treatment:
            items.append({"description": f"{treatment.get('treatment_type', 'Treatment')}", "quantity": 1, "unit_price": float(treatment.get("cost", 0.0))})
        if orthotic:
            items.append({"description": f"{orthotic.get('orthotic_type', 'Orthotic')} insole", "quantity": 1, "unit_price": float(orthotic.get("price", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if not items:
            items.append({"description": "Podiatry consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 300.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"pdi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PDC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Insurance claim ready", "Orthotics included", "Treatment completed"]),
        }
        return self._merge_overrides(record, overrides)
