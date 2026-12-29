import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DermatologyClinicDataGenerator:
    """
    Robot Framework library for dermatology-clinic test data: clinics,
    dermatologists, patients, consultations, procedures, treatment plans,
    appointments, prescriptions, skin analyses and invoices.

    Generators are dynamic, derive treatment fees, skin scores, plan totals and
    invoice totals from linked records and accept optional explicit arguments
    plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Dermatology Clinic | city=Riyadh |
    | ${patient}= | Generate Dermatology Patient | condition=Acne |
    | ${consult}= | Generate Dermatology Consultation | duration_minutes=30 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Acne", "Eczema", "Psoriasis", "Rosacea", "Melasma", "Hair Loss", "Warts", "Vitiligo", "Fungal Infection", "Skin Allergy", "Pigmentation", "Scarring", "Sun Damage", "Hives"]
    TREATMENTS = ["Topical Therapy", "Oral Medication", "Laser Therapy", "Chemical Peel", "Microneedling", "Cryotherapy", "Phototherapy", "Botox", "Fillers", "Excision", "Skin Biopsy", "Hydrafacial"]
    SKIN_TYPES = ["Oily", "Dry", "Combination", "Sensitive", "Normal"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Derma Care Clinic", "Clear Skin Center", "Al Noor Dermatology", "Radiant Skin Clinic", "Skin Health Institute", "Glow Medical", "Luminous Dermatology", "Derma Plus"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DermatologyClinicDataGenerator.FIRST_NAMES)} {random.choice(DermatologyClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Dermatology Conditions")
    def get_dermatology_conditions(self):
        """Returns supported dermatology conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dermatology Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Dermatology Treatments")
    def get_dermatology_treatments(self):
        """Returns supported dermatology treatments.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dermatology Treatments |
        """
        return list(self.TREATMENTS)

    @keyword("Generate Dermatology Clinic")
    def generate_dermatology_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a dermatology clinic with rooms, dermatologists, services, equipment, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``dermatologists_count``, ``treatment_rooms``, ``laser_rooms``, ``conditions_treated``, ``treatments``, ``laser_service``, ``cosmetic_service``, ``pediatric_dermatology``, ``teledermatology``, ``skin_cancer_screening``, ``allergy_testing``, ``phototherapy``, ``pharmacy_on_site``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``procedure_price_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"derm_{secrets.token_hex(4)}",
            "clinic_code": f"DRM-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@dermaclinic.example.sa",
            "website": f"https://www.derma_{secrets.token_hex(2)}.example.sa",
            "dermatologists_count": random.randint(1, 18),
            "treatment_rooms": random.randint(2, 16),
            "laser_rooms": random.randint(0, 6),
            "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(7, 11)),
            "treatments": random.sample(self.TREATMENTS, k=random.randint(6, 10)),
            "laser_service": random.choice([True, True, False]),
            "cosmetic_service": random.choice([True, True, False]),
            "pediatric_dermatology": random.choice([True, True, False]),
            "teledermatology": random.choice([True, True, False]),
            "skin_cancer_screening": random.choice([True, True, False]),
            "allergy_testing": random.choice([True, False]),
            "phototherapy": random.choice([True, False]),
            "pharmacy_on_site": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "consultation_fee": round(random.uniform(200, 650), 2),
            "follow_up_fee": round(random.uniform(100, 300), 2),
            "procedure_price_from": round(random.uniform(600, 3500), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(5, 60),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1300),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Laser services", "Pediatric dermatology", "Teledermatology available", "Cosmetic treatments"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatologist")
    def generate_dermatologist(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a dermatologist with specialty, certifications, languages, experience and consultation fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``dermatologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``languages``, ``patients_treated``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatologist |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        name = name or self._person()
        record = {
            "dermatologist_id": f"dermd_{secrets.token_hex(4)}",
            "doctor_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@doctor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["General Dermatology", "Cosmetic Dermatology", "Pediatric Dermatology", "Surgical Dermatology", "Laser Therapy", "Hair Restoration", "Acne & Scarring", "Skin Cancer", "Phototherapy"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Saudi Board", "Arab Board", "Fellowship AAD", "Laser Certification", "Cosmetic Fellowship", "First Aid", "Hair Transplant Certification"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(30, 3000),
            "consultation_fee": float(clinic.get("consultation_fee", 350.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Laser specialist", "Cosmetic expert", "Bilingual", "Pediatric focus"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Patient")
    def generate_dermatology_patient(self, clinic=None, name=None, condition=None, skin_type=None, status=None, overrides=None):
        """Generates a patient profile with condition, skin type, allergies, history and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``skin_type`` (default ``None``): Optional skin type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``skin_type``, ``fitzpatrick_type``, ``primary_condition``, ``conditions``, ``allergies``, ``current_medications``, ``previous_treatments``, ``family_history``, ``smoker``, ``sun_exposure``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Patient |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        name = name or self._person()
        condition = condition or random.choice(self.CONDITIONS)
        record = {
            "patient_id": f"dermp_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age": random.randint(5, 78),
            "gender": random.choice(["Male", "Female"]),
            "skin_type": skin_type or random.choice(self.SKIN_TYPES),
            "fitzpatrick_type": random.choice(["I", "II", "III", "IV", "V", "VI"]),
            "primary_condition": condition,
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)),
            "allergies": random.sample(["Penicillin", "Sulfa", "Latex", "Fragrance", "Nickel", "None"], k=random.randint(1, 2)),
            "current_medications": random.sample(["None", "Retinol", "Antibiotic cream", "Oral antihistamine", "Isotretinoin", "Corticosteroid"], k=random.randint(1, 2)),
            "previous_treatments": random.choice(["None", "Topical creams", "Laser", "Chemical peel", "Phototherapy", "Surgery"]),
            "family_history": random.choice([True, False]),
            "smoker": random.choice([True, False]),
            "sun_exposure": random.choice(["Low", "Moderate", "High"]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["new", "active", "active", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "Photosensitive", "Sensitive skin", "First visit", "Pre-treatment photos taken"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Consultation")
    def generate_dermatology_consultation(self, clinic=None, patient=None, dermatologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a consultation with diagnosis, duration, fee, VAT, total and follow-up date.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dermatologist`` (default ``None``): Optional dermatologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dermatologist_id``, ``dermatologist_name``, ``date``, ``start_time``, ``duration_minutes``, ``condition``, ``diagnosis``, ``severity``, ``affected_body_areas``, ``recommended_treatment``, ``treatment_sessions_recommended``, ``photos_taken``, ``biopsy_required``, ``patch_test_required``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``dermatologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Consultation |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        patient = patient or self.generate_dermatology_patient(clinic=clinic)
        dermatologist = dermatologist or self.generate_dermatologist(clinic=clinic)
        condition = condition or patient.get("primary_condition") or random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([15, 20, 30, 45])
        fee = float(dermatologist.get("consultation_fee", clinic.get("consultation_fee", 350.0)))
        vat = round(fee * 0.15, 2)
        record = {
            "consultation_id": f"dermc_{secrets.token_hex(4)}",
            "consultation_code": f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dermatologist_id": dermatologist.get("dermatologist_id"),
            "dermatologist_name": dermatologist.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"]),
            "duration_minutes": duration,
            "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Suspected " + str(condition), "Mild " + str(condition)]),
            "severity": random.choice(["Mild", "Moderate", "Severe"]),
            "affected_body_areas": random.sample(["Face", "Scalp", "Neck", "Chest", "Back", "Arms", "Hands", "Legs", "Feet"], k=random.randint(1, 4)),
            "recommended_treatment": random.choice(clinic.get("treatments", self.TREATMENTS)),
            "treatment_sessions_recommended": random.choice([1, 1, 2, 3, 4, 6, 8]),
            "photos_taken": random.choice([True, True, False]),
            "biopsy_required": random.choice([False, False, True]),
            "patch_test_required": random.choice([False, False, True]),
            "follow_up_weeks": random.choice([2, 4, 6, 8, 12]),
            "next_follow_up_date": (day + timedelta(weeks=random.choice([2, 4, 6, 8, 12]))).isoformat(),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "dermatologist": dermatologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Photos reviewed", "Patient educated", "Treatment plan discussed", "Follow-up booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Procedure")
    def generate_dermatology_procedure(self, clinic=None, patient=None, dermatologist=None, procedure_name=None, procedure_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a dermatology procedure with type, area, duration, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dermatologist`` (default ``None``): Optional dermatologist value; the default or a generated value is used when omitted.
        - ``procedure_name`` (default ``None``): Optional procedure name override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dermatologist_id``, ``dermatologist_name``, ``procedure_name``, ``date``, ``start_time``, ``duration_minutes``, ``area``, ``sessions_planned``, ``anesthesia``, ``laser_used``, ``device_name``, ``cost``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``aftercare_provided``, ``photos_before``, ``photos_after``, ``clinic``, ``patient``, ``dermatologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Procedure |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        patient = patient or self.generate_dermatology_patient(clinic=clinic)
        dermatologist = dermatologist or self.generate_dermatologist(clinic=clinic)
        procedure_name = procedure_name or random.choice(clinic.get("treatments", self.TREATMENTS))
        day = date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([20, 30, 45, 60, 90])
        base = round(random.uniform(600, 3200), 2)
        cost = round(base * (duration / 45.0), 2) if duration else base
        discount_pct = 10 if procedure_name in ("Laser Therapy", "Chemical Peel", "Microneedling") else 0
        discount = round(cost * discount_pct / 100.0, 2)
        vat = round((cost - discount) * 0.15, 2)
        record = {
            "procedure_id": f"dermpr_{secrets.token_hex(4)}",
            "procedure_code": f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dermatologist_id": dermatologist.get("dermatologist_id"),
            "dermatologist_name": dermatologist.get("name"),
            "procedure_name": procedure_name,
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "13:30", "15:00", "16:30"]),
            "duration_minutes": duration,
            "area": random.choice(["Face", "Scalp", "Neck", "Chest", "Back", "Arms", "Hands", "Legs", "Full Body"]),
            "sessions_planned": random.randint(1, 8),
            "anesthesia": random.choice(["None", "Topical", "Local", "Sedation"]),
            "laser_used": random.choice([True, True, False]),
            "device_name": random.choice(["CO2 Fractional Laser", "Nd:YAG Laser", "IPL", "Hydrafacial Device", "Microneedling Pen", "Cryotherapy Unit"]),
            "cost": cost,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(cost - discount + vat, 2),
            "aftercare_provided": random.choice([True, True, True, False]),
            "photos_before": random.choice([True, True, False]),
            "photos_after": random.choice([True, True, False]),
            "clinic": clinic,
            "patient": patient,
            "dermatologist": dermatologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Aftercare explained", "Tolerance good", "Photos taken", "Follow-up in two weeks"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Treatment Plan")
    def generate_dermatology_treatment_plan(self, clinic=None, patient=None, dermatologist=None, consultation=None, treatment_name=None, start_date=None, sessions=None, status=None, overrides=None):
        """Generates a treatment plan with sessions, fees, discount, VAT, total and remaining sessions.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dermatologist`` (default ``None``): Optional dermatologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``treatment_name`` (default ``None``): Optional treatment name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``sessions`` (default ``None``): Optional sessions value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dermatologist_id``, ``dermatologist_name``, ``consultation_id``, ``condition``, ``treatment_name``, ``start_date``, ``sessions_included``, ``sessions_used``, ``sessions_remaining``, ``interval_weeks``, ``end_date``, ``goals``, ``home_care_products``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_weeks``, ``next_review_date``, ``clinic``, ``patient``, ``dermatologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Treatment Plan |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        patient = patient or self.generate_dermatology_patient(clinic=clinic)
        dermatologist = dermatologist or self.generate_dermatologist(clinic=clinic)
        consultation = consultation or self.generate_dermatology_consultation(clinic=clinic, patient=patient, dermatologist=dermatologist)
        treatment_name = treatment_name or consultation.get("recommended_treatment") or random.choice(clinic.get("treatments", self.TREATMENTS))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        count = int(sessions) if sessions is not None else random.choice([1, 2, 3, 4, 6, 8])
        per_session = round(random.uniform(350, 1200), 2)
        subtotal = round(per_session * count, 2)
        discount_pct = 15 if count >= 6 else (5 if count >= 3 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"dermpl_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dermatologist_id": dermatologist.get("dermatologist_id"),
            "dermatologist_name": dermatologist.get("name"),
            "consultation_id": consultation.get("consultation_id"),
            "condition": consultation.get("condition"),
            "treatment_name": treatment_name,
            "start_date": day.isoformat(),
            "sessions_included": count,
            "sessions_used": random.randint(0, count),
            "sessions_remaining": 0,
            "interval_weeks": random.choice([1, 2, 3, 4]),
            "end_date": (day + timedelta(weeks=max(1, count * random.choice([1, 2, 3])))).isoformat(),
            "goals": random.sample(["Reduce inflammation", "Clear acne", "Even skin tone", "Reduce scarring", "Restore hair growth", "Protect from sun damage", "Maintain remission"], k=random.randint(2, 4)),
            "home_care_products": random.sample(["Cleanser", "Moisturizer", "Sunscreen SPF50", "Retinoid", "Acne gel", "Scalp serum"], k=random.randint(1, 3)),
            "per_session_fee": per_session,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "review_weeks": random.choice([2, 4, 6]),
            "next_review_date": (day + timedelta(weeks=random.choice([2, 4, 6]))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "dermatologist": dermatologist,
            "consultation": consultation,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Home care explained", "Photos at each visit", "Review in 4 weeks", "Insurance pre-approved"]),
        }
        record["sessions_remaining"] = max(0, count - int(record["sessions_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Appointment")
    def generate_dermatology_appointment(self, clinic=None, patient=None, dermatologist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dermatologist`` (default ``None``): Optional dermatologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``dermatologist_id``, ``dermatologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``insurance_copay``, ``new_patient``, ``reminder_sent``, ``clinic``, ``patient``, ``dermatologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Appointment |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        patient = patient or self.generate_dermatology_patient(clinic=clinic)
        dermatologist = dermatologist or self.generate_dermatologist(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Follow-up", "Procedure", "Laser Session", "Skin Check", "Teledermatology", "Prescription Review"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([15, 20, 30, 45, 60])
        fee = float(clinic.get("consultation_fee", 350.0)) if appointment_type in ("Consultation", "Skin Check", "Teledermatology") else float(clinic.get("follow_up_fee", 200.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"derma_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dermatologist_id": dermatologist.get("dermatologist_id"),
            "dermatologist_name": dermatologist.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Laser Room", "Procedure Room", "Teledermatology"]),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "new_patient": random.choice([True, False]),
            "reminder_sent": random.choice([True, True, False]),
            "clinic": clinic,
            "patient": patient,
            "dermatologist": dermatologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring previous reports", "Photos needed", "Teledermatology link sent", "Follow-up review"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Prescription")
    def generate_dermatology_prescription(self, clinic=None, patient=None, dermatologist=None, medication_name=None, prescription_date=None, duration_days=None, status=None, overrides=None):
        """Generates a prescription with medication, dosage, frequency, duration, refill count and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dermatologist`` (default ``None``): Optional dermatologist value; the default or a generated value is used when omitted.
        - ``medication_name`` (default ``None``): Optional medication name override; a realistic value is chosen when omitted.
        - ``prescription_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dermatologist_id``, ``dermatologist_name``, ``medication_name``, ``dosage``, ``frequency``, ``route``, ``duration_days``, ``refills_allowed``, ``refills_used``, ``take_with_food``, ``sun_protection_advised``, ``notes_for_patient``, ``pharmacy``, ``prescription_date``, ``expiry_date``, ``clinic``, ``patient``, ``dermatologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Prescription |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        patient = patient or self.generate_dermatology_patient(clinic=clinic)
        dermatologist = dermatologist or self.generate_dermatologist(clinic=clinic)
        medication_name = medication_name or random.choice(["Adapalene 0.1% gel", "Tretinoin 0.05% cream", "Clindamycin lotion", "Hydrocortisone 1% cream", "Oral Doxycycline 100mg", "Minoxidil 5% solution", "Ketoconazole shampoo", "Antihistamine 10mg", "Isotretinoin 20mg"])
        day = date.fromisoformat(str(prescription_date)) if prescription_date else self._date_from_days(0)
        duration = int(duration_days) if duration_days is not None else random.choice([7, 14, 30, 60, 90, 180])
        refills = random.randint(0, 4)
        record = {
            "prescription_id": f"dermrx_{secrets.token_hex(4)}",
            "prescription_number": f"RX-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dermatologist_id": dermatologist.get("dermatologist_id"),
            "dermatologist_name": dermatologist.get("name"),
            "medication_name": medication_name,
            "dosage": random.choice(["Apply thin layer", "Take 1 capsule", "Take 1 tablet", "Apply twice daily", "Use on affected area"]),
            "frequency": random.choice(["Once daily", "Twice daily", "Three times daily", "Every other night", "As needed"]),
            "route": random.choice(["Topical", "Oral", "Topical", "Topical"]),
            "duration_days": duration,
            "refills_allowed": refills,
            "refills_used": random.randint(0, refills),
            "take_with_food": random.choice([True, False]),
            "sun_protection_advised": random.choice([True, True, False]),
            "notes_for_patient": random.choice(["Avoid sun exposure", "Apply to clean dry skin", "Stop if severe irritation", "Complete full course", "Use moisturizer"]),
            "pharmacy": random.choice(["Al Nahdi Pharmacy", "Al Dawaa Pharmacy", "Clinic Pharmacy", "Hospital Pharmacy"]),
            "prescription_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=max(30, duration))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "dermatologist": dermatologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["issued", "issued", "active", "dispensed", "expired", "cancelled"]),
            "notes": random.choice(["", "Pregnancy warning", "Photo-sensitivity warning", "Review in 4 weeks", "Refills available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Skin Analysis")
    def generate_dermatology_skin_analysis(self, clinic=None, patient=None, dermatologist=None, analysis_date=None, oiliness=None, hydration=None, sensitivity=None, status=None, overrides=None):
        """Generates a skin analysis with scores, skin type, concerns, overall score and recommendations.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dermatologist`` (default ``None``): Optional dermatologist value; the default or a generated value is used when omitted.
        - ``analysis_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``oiliness`` (default ``None``): Optional oiliness value; the default or a generated value is used when omitted.
        - ``hydration`` (default ``None``): Optional hydration value; the default or a generated value is used when omitted.
        - ``sensitivity`` (default ``None``): Optional sensitivity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``analysis_id``, ``analysis_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dermatologist_id``, ``dermatologist_name``, ``date``, ``device``, ``skin_type``, ``oiliness_score``, ``hydration_score``, ``sensitivity_score``, ``pores_score``, ``pigmentation_score``, ``overall_score``, ``skin_age``, ``concerns``, ``recommended_treatments``, ``recommended_home_care``, ``photo_comparison``, ``treatment_plan_created``, ``clinic``, ``patient``, ``dermatologist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Skin Analysis |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        patient = patient or self.generate_dermatology_patient(clinic=clinic)
        dermatologist = dermatologist or self.generate_dermatologist(clinic=clinic)
        day = date.fromisoformat(str(analysis_date)) if analysis_date else self._date_from_days(0)
        oil = int(oiliness) if oiliness is not None else random.randint(20, 90)
        hyd = int(hydration) if hydration is not None else random.randint(25, 95)
        sens = int(sensitivity) if sensitivity is not None else random.randint(10, 85)
        pores = random.randint(20, 90)
        pigmentation = random.randint(15, 90)
        overall = round((100 - oil + hyd + (100 - sens) + (100 - pores) + (100 - pigmentation)) / 5.0, 1)
        record = {
            "analysis_id": f"dermsa_{secrets.token_hex(4)}",
            "analysis_code": f"SKIN-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dermatologist_id": dermatologist.get("dermatologist_id"),
            "dermatologist_name": dermatologist.get("name"),
            "date": day.isoformat(),
            "device": random.choice(["Skin Analyzer Pro", "Visia", "Dermatoscope", "UV Camera", "AI Skin Scanner"]),
            "skin_type": patient.get("skin_type"),
            "oiliness_score": oil,
            "hydration_score": hyd,
            "sensitivity_score": sens,
            "pores_score": pores,
            "pigmentation_score": pigmentation,
            "overall_score": overall,
            "skin_age": max(16, int(patient.get("age", 30)) + random.randint(-5, 12)),
            "concerns": random.sample(["Large pores", "Dehydration", "Redness", "Dark spots", "Fine lines", "Acne marks", "Dullness", "Sun damage"], k=random.randint(2, 4)),
            "recommended_treatments": random.sample(clinic.get("treatments", self.TREATMENTS), k=min(len(clinic.get("treatments", self.TREATMENTS)), random.randint(2, 4))),
            "recommended_home_care": random.sample(["Gentle cleanser", "Hyaluronic serum", "Niacinamide", "Sunscreen SPF50", "Retinol", "Ceramide cream"], k=random.randint(2, 4)),
            "photo_comparison": random.choice([True, True, False]),
            "treatment_plan_created": random.choice([True, True, False]),
            "clinic": clinic,
            "patient": patient,
            "dermatologist": dermatologist,
            "status": status or random.choice(["in_progress", "completed", "completed", "completed", "reviewed"]),
            "notes": random.choice(["", "Sensitive skin noted", "Hydration below target", "Photo comparison stored", "AI analysis reviewed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Dermatology Clinic Invoice")
    def generate_dermatology_clinic_invoice(self, clinic=None, consultation=None, procedure=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled dermatology invoice from consultations, procedures, plans and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dermatology Clinic Invoice |
        """
        clinic = clinic or self.generate_dermatology_clinic()
        items = []
        if consultation:
            items.append({"description": f"Consultation: {consultation.get('condition', '')}", "quantity": 1, "unit_price": float(consultation.get("fee", 0.0))})
        if procedure:
            items.append({"description": f"Procedure: {procedure.get('procedure_name', '')}", "quantity": 1, "unit_price": float(procedure.get("cost", 0.0))})
        if treatment_plan:
            items.append({"description": f"Treatment plan: {treatment_plan.get('treatment_name', '')}", "quantity": 1, "unit_price": float(treatment_plan.get("subtotal", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if not items:
            items.append({"description": "Dermatology consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"dermi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-DRM-{random.randint(100000, 999999)}",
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
