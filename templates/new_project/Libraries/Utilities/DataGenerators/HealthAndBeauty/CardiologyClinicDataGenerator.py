import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CardiologyClinicDataGenerator:
    """
    Robot Framework library for cardiology-clinic test data: clinics,
    cardiologists, patients, consultations, diagnostic tests, procedures,
    treatment plans, appointments, prescriptions and invoices.

    Generators are dynamic, derive cardiovascular risk scores, test and procedure
    costs, plan totals, prescription dates and invoice totals from linked records
    and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Cardiology Clinic | city=Riyadh |
    | ${patient}= | Generate Cardiology Patient | condition=Hypertension |
    | ${test}= | Generate Cardiology Diagnostic Test | test_name=ECG |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Hypertension", "Arrhythmia", "Heart Failure", "Coronary Artery Disease", "Valve Disease", "High Cholesterol", "Atrial Fibrillation", "Chest Pain", "Palpitations", "Congenital Heart Disease", "Myocarditis", "Pericarditis"]
    PROCEDURES = ["ECG", "Echocardiogram", "Stress Test", "Holter Monitor", "Angiography", "Angioplasty", "Pacemaker Implant", "Ablation", "Valve Repair", "Bypass Surgery", "Cardiac MRI", "Event Monitor"]
    MEDICATIONS = ["Aspirin 81mg", "Atorvastatin 20mg", "Metoprolol 50mg", "Amlodipine 5mg", "Losartan 50mg", "Clopidogrel 75mg", "Warfarin 5mg", "Furosemide 40mg", "Bisoprolol 5mg", "Nitroglycerin"]
    RISK_FACTORS = ["Smoking", "Diabetes", "High blood pressure", "High cholesterol", "Obesity", "Family history", "Sedentary lifestyle", "Stress", "Age over 60", "Kidney disease"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Heart Care Clinic", "Cardio Center", "Al Noor Cardiology", "Pulse Clinic", "Heart Health Institute", "Cardio Plus", "Rhythm Clinic", "Vital Heart"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CardiologyClinicDataGenerator.FIRST_NAMES)} {random.choice(CardiologyClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Cardiology Conditions")
    def get_cardiology_conditions(self):
        """Returns supported cardiology conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cardiology Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Cardiology Procedures")
    def get_cardiology_procedures(self):
        """Returns supported cardiology diagnostic procedures and tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cardiology Procedures |
        """
        return list(self.PROCEDURES)

    @keyword("Generate Cardiology Clinic")
    def generate_cardiology_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a cardiology clinic with cardiologists, labs, equipment, services, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``cardiologists_count``, ``consultation_rooms``, ``ecg_rooms``, ``echo_rooms``, ``catheter_lab``, ``stress_test_room``, ``holter_units``, ``conditions_treated``, ``procedures``, ``emergency_service``, ``cardiac_rehab``, ``pediatric_cardiology``, ``telecardiology``, ``pacemaker_clinic``, ``pharmacy_on_site``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``ecg_price``, ``echo_price``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"card_{secrets.token_hex(4)}",
            "clinic_code": f"CRD-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@cardioclinic.example.sa",
            "website": f"https://www.cardioclinic_{secrets.token_hex(2)}.example.sa",
            "cardiologists_count": random.randint(1, 18),
            "consultation_rooms": random.randint(3, 18),
            "ecg_rooms": random.randint(1, 6),
            "echo_rooms": random.randint(1, 5),
            "catheter_lab": random.choice([True, True, False]),
            "stress_test_room": random.choice([True, True, False]),
            "holter_units": random.randint(2, 20),
            "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(5, 10)),
            "procedures": random.sample(self.PROCEDURES, k=random.randint(6, 10)),
            "emergency_service": random.choice([True, True, False]),
            "cardiac_rehab": random.choice([True, True, False]),
            "pediatric_cardiology": random.choice([True, True, False]),
            "telecardiology": random.choice([True, True, False]),
            "pacemaker_clinic": random.choice([True, True, False]),
            "pharmacy_on_site": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "consultation_fee": round(random.uniform(250, 700), 2),
            "follow_up_fee": round(random.uniform(120, 320), 2),
            "ecg_price": round(random.uniform(150, 400), 2),
            "echo_price": round(random.uniform(450, 1100), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(8, 80),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1400),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Catheter lab", "Cardiac rehab", "Telecardiology available", "Pacemaker clinic"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiologist")
    def generate_cardiology_cardiologist(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a cardiologist with specialty, certifications, languages, experience and consultation fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``cardiologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``languages``, ``patients_treated``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiologist |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        name = name or self._person()
        record = {
            "cardiologist_id": f"cardd_{secrets.token_hex(4)}",
            "doctor_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@doctor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Interventional Cardiology", "Electrophysiology", "Heart Failure", "Preventive Cardiology", "Pediatric Cardiology", "Cardiac Imaging", "Valve Disease", "Cardiac Rehabilitation"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Saudi Board", "Arab Board", "Fellowship ACC", "Interventional Fellowship", "Echocardiography Certification", "First Aid", "Cardiac CT Certification"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(50, 4000),
            "consultation_fee": float(clinic.get("consultation_fee", 350.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Interventional specialist", "Echo expert", "Bilingual", "Preventive cardiology"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Patient")
    def generate_cardiology_patient(self, clinic=None, name=None, condition=None, status=None, overrides=None):
        """Generates a patient profile with condition, risk factors, vitals, history and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``risk_factors``, ``systolic_bp``, ``diastolic_bp``, ``heart_rate_bpm``, ``cholesterol_mg_dl``, ``blood_sugar_mg_dl``, ``bmi``, ``smoker``, ``diabetic``, ``family_history``, ``previous_cardiac_event``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Patient |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        name = name or self._person()
        condition = condition or random.choice(self.CONDITIONS)
        record = {
            "patient_id": f"cardp_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age": random.randint(18, 88),
            "gender": random.choice(["Male", "Female"]),
            "primary_condition": condition,
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)),
            "risk_factors": random.sample(self.RISK_FACTORS, k=random.randint(0, 4)),
            "systolic_bp": random.randint(100, 180),
            "diastolic_bp": random.randint(60, 110),
            "heart_rate_bpm": random.randint(50, 115),
            "cholesterol_mg_dl": random.randint(120, 300),
            "blood_sugar_mg_dl": random.randint(70, 220),
            "bmi": round(random.uniform(18.5, 39.0), 1),
            "smoker": random.choice([True, False]),
            "diabetic": random.choice([True, False]),
            "family_history": random.choice([True, False]),
            "previous_cardiac_event": random.choice(["None", "None", "None", "Angioplasty", "Bypass", "Heart attack", "Pacemaker"]),
            "allergies": random.sample(["Penicillin", "Aspirin", "Contrast dye", "Sulfa", "None"], k=random.randint(1, 2)),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["new", "active", "active", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "Cardiac rehab candidate", "Needs follow-up labs", "First visit", "High risk review"]),
        }
        # Simple dynamic risk score from risk factors and vitals.
        risk_points = len(record["risk_factors"])
        if record["smoker"]: risk_points += 1
        if record["diabetic"]: risk_points += 1
        if record["systolic_bp"] >= 140: risk_points += 1
        if record["cholesterol_mg_dl"] >= 240: risk_points += 1
        if record["age"] >= 65: risk_points += 1
        record["risk_score"] = risk_points
        record["risk_level"] = "Low" if risk_points <= 2 else ("Moderate" if risk_points <= 4 else ("High" if risk_points <= 6 else "Very High"))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Consultation")
    def generate_cardiology_consultation(self, clinic=None, patient=None, cardiologist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a consultation with diagnosis, vitals, risk assessment, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``cardiologist`` (default ``None``): Optional cardiologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``cardiologist_id``, ``cardiologist_name``, ``date``, ``start_time``, ``duration_minutes``, ``condition``, ``diagnosis``, ``severity``, ``symptoms``, ``recommended_tests``, ``recommended_medication``, ``lifestyle_advice``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``cardiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Consultation |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        patient = patient or self.generate_cardiology_patient(clinic=clinic)
        cardiologist = cardiologist or self.generate_cardiology_cardiologist(clinic=clinic)
        condition = condition or patient.get("primary_condition") or random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([15, 20, 30, 45])
        fee = float(cardiologist.get("consultation_fee", clinic.get("consultation_fee", 350.0)))
        vat = round(fee * 0.15, 2)
        record = {
            "consultation_id": f"cardc_{secrets.token_hex(4)}",
            "consultation_code": f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "cardiologist_id": cardiologist.get("cardiologist_id"),
            "cardiologist_name": cardiologist.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"]),
            "duration_minutes": duration,
            "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Suspected " + str(condition), "Controlled " + str(condition)]),
            "severity": random.choice(["Mild", "Moderate", "Severe"]),
            "symptoms": random.sample(["Chest pain", "Shortness of breath", "Palpitations", "Fatigue", "Dizziness", "Swelling", "None"], k=random.randint(1, 3)),
            "recommended_tests": random.sample(clinic.get("procedures", self.PROCEDURES), k=min(len(clinic.get("procedures", self.PROCEDURES)), random.randint(1, 3))),
            "recommended_medication": random.choice(self.MEDICATIONS),
            "lifestyle_advice": random.sample(["Low-salt diet", "Regular walking", "Stop smoking", "Weight management", "Stress reduction", "Cardiac rehab"], k=random.randint(1, 3)),
            "follow_up_weeks": random.choice([2, 4, 6, 12, 24]),
            "next_follow_up_date": (day + timedelta(weeks=random.choice([2, 4, 6, 12, 24]))).isoformat(),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "cardiologist": cardiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "ECG ordered", "Medication adjusted", "Patient educated", "Follow-up booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Diagnostic Test")
    def generate_cardiology_diagnostic_test(self, clinic=None, patient=None, cardiologist=None, test_name=None, test_date=None, status=None, overrides=None):
        """Generates a diagnostic test with results, findings, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``cardiologist`` (default ``None``): Optional cardiologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``cardiologist_id``, ``cardiologist_name``, ``test_name``, ``date``, ``start_time``, ``duration_minutes``, ``heart_rate_bpm``, ``blood_pressure``, ``ejection_fraction_percent``, ``result_summary``, ``severity_score``, ``abnormal``, ``findings``, ``technician_name``, ``report_ready``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``cardiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Diagnostic Test |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        patient = patient or self.generate_cardiology_patient(clinic=clinic)
        cardiologist = cardiologist or self.generate_cardiology_cardiologist(clinic=clinic)
        test_name = test_name or random.choice(["ECG", "Echocardiogram", "Stress Test", "Holter Monitor", "Cardiac MRI", "Event Monitor", "Blood Panel", "Chest X-Ray"])
        day = date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0)
        base = float(clinic.get("ecg_price", 250.0)) if test_name in ("ECG", "Stress Test", "Holter Monitor", "Event Monitor") else float(clinic.get("echo_price", 650.0))
        if test_name == "Cardiac MRI":
            base = round(base * 2.2, 2)
        cost = round(base, 2)
        vat = round(cost * 0.15, 2)
        score = random.randint(1, 10)
        record = {
            "test_id": f"cardt_{secrets.token_hex(4)}",
            "test_code": f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "cardiologist_id": cardiologist.get("cardiologist_id"),
            "cardiologist_name": cardiologist.get("name"),
            "test_name": test_name,
            "date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "15:00"]),
            "duration_minutes": random.choice([10, 15, 20, 30, 45, 60]),
            "heart_rate_bpm": random.randint(50, 115),
            "blood_pressure": f"{random.randint(100, 180)}/{random.randint(60, 110)}",
            "ejection_fraction_percent": random.randint(35, 70),
            "result_summary": random.choice(["Normal", "Borderline", "Abnormal", "Needs review", "Improved since last test"]),
            "severity_score": score,
            "abnormal": score >= 7,
            "findings": random.sample(["Normal rhythm", "ST changes", "Mild valve regurgitation", "Left ventricular hypertrophy", "Arrhythmia detected", "Reduced ejection fraction", "No acute findings"], k=random.randint(1, 3)),
            "technician_name": self._person(),
            "report_ready": random.choice([True, True, False]),
            "cost": cost,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(cost + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "cardiologist": cardiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Report sent to doctor", "Technician reviewed", "Compare with previous test", "Urgent review requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Procedure")
    def generate_cardiology_procedure(self, clinic=None, patient=None, cardiologist=None, procedure_name=None, procedure_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a cardiac procedure with type, duration, room, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``cardiologist`` (default ``None``): Optional cardiologist value; the default or a generated value is used when omitted.
        - ``procedure_name`` (default ``None``): Optional procedure name override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``cardiologist_id``, ``cardiologist_name``, ``procedure_name``, ``date``, ``start_time``, ``duration_minutes``, ``room``, ``anesthesia``, ``catheter_used``, ``contrast_used``, ``stent_placed``, ``device_implanted``, ``success``, ``complications``, ``cost``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``cardiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Procedure |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        patient = patient or self.generate_cardiology_patient(clinic=clinic)
        cardiologist = cardiologist or self.generate_cardiology_cardiologist(clinic=clinic)
        procedure_name = procedure_name or random.choice(clinic.get("procedures", self.PROCEDURES))
        day = date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 90, 120, 180])
        base = round(random.uniform(1200, 15000), 2)
        severity_mult = 1.0 if procedure_name in ("ECG", "Holter Monitor", "Stress Test") else (1.6 if procedure_name in ("Echocardiogram", "Cardiac MRI") else 2.4)
        cost = round(base * severity_mult * (0.6 + duration / 180.0), 2)
        discount_pct = 10 if procedure_name in ("Angioplasty", "Pacemaker Implant", "Ablation") else 0
        discount = round(cost * discount_pct / 100.0, 2)
        vat = round((cost - discount) * 0.15, 2)
        record = {
            "procedure_id": f"cardpr_{secrets.token_hex(4)}",
            "procedure_code": f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "cardiologist_id": cardiologist.get("cardiologist_id"),
            "cardiologist_name": cardiologist.get("name"),
            "procedure_name": procedure_name,
            "date": day.isoformat(),
            "start_time": random.choice(["07:30", "08:00", "09:00", "10:30", "12:00", "14:00"]),
            "duration_minutes": duration,
            "room": random.choice(["Cath Lab 1", "Cath Lab 2", "Procedure Room", "EP Lab", "Day Case Unit"]),
            "anesthesia": random.choice(["None", "Local", "Sedation", "General"]),
            "catheter_used": random.choice([True, False]),
            "contrast_used": random.choice([True, False]),
            "stent_placed": random.choice([False, False, True]) if procedure_name == "Angioplasty" else False,
            "device_implanted": procedure_name in ("Pacemaker Implant",),
            "success": random.choice([True, True, True, False]),
            "complications": random.choice(["None", "None", "None", "Minor bleeding", "Bruising"]),
            "cost": cost,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(cost - discount + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "cardiologist": cardiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Procedure completed", "Discharge instructions given", "Follow-up in two weeks", "Driving advised avoided"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Treatment Plan")
    def generate_cardiology_treatment_plan(self, clinic=None, patient=None, cardiologist=None, consultation=None, plan_name=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a treatment plan with medications, monitoring, duration, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``cardiologist`` (default ``None``): Optional cardiologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``cardiologist_id``, ``cardiologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``medications``, ``targets``, ``monitoring``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``cardiologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Treatment Plan |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        patient = patient or self.generate_cardiology_patient(clinic=clinic)
        cardiologist = cardiologist or self.generate_cardiology_cardiologist(clinic=clinic)
        consultation = consultation or self.generate_cardiology_consultation(clinic=clinic, patient=patient, cardiologist=cardiologist)
        plan_name = plan_name or random.choice(["Hypertension Control", "Post-Angioplasty Care", "Heart Failure Management", "Arrhythmia Monitoring", "Cardiac Rehabilitation", "Cholesterol Management"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12, 24])
        visits = max(1, (duration + 3) // 4)
        per_visit = round(random.uniform(180, 500), 2)
        subtotal = round(per_visit * visits, 2)
        discount_pct = 10 if duration >= 12 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"cardpl_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "cardiologist_id": cardiologist.get("cardiologist_id"),
            "cardiologist_name": cardiologist.get("name"),
            "consultation_id": consultation.get("consultation_id"),
            "condition": consultation.get("condition"),
            "plan_name": plan_name,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "visits_included": visits,
            "visits_completed": random.randint(0, visits),
            "visits_remaining": 0,
            "medications": random.sample(self.MEDICATIONS, k=random.randint(1, 3)),
            "targets": random.sample(["BP below 130/80", "LDL below 100", "Weight reduction", "Regular exercise", "Stop smoking", "Resting HR below 80"], k=random.randint(2, 4)),
            "monitoring": random.sample(["Home BP log", "Weekly weight", "ECG every visit", "Lipid panel", "Renal function", "Holter follow-up"], k=random.randint(1, 3)),
            "per_visit_fee": per_visit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "review_date": (day + timedelta(weeks=random.choice([2, 4, 6]))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "cardiologist": cardiologist,
            "consultation": consultation,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Home BP log requested", "Dietitian referral", "Cardiac rehab enrolled", "Review in 4 weeks"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_completed"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Appointment")
    def generate_cardiology_appointment(self, clinic=None, patient=None, cardiologist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``cardiologist`` (default ``None``): Optional cardiologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``cardiologist_id``, ``cardiologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``insurance_copay``, ``new_patient``, ``fasting_required``, ``reminder_sent``, ``clinic``, ``patient``, ``cardiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Appointment |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        patient = patient or self.generate_cardiology_patient(clinic=clinic)
        cardiologist = cardiologist or self.generate_cardiology_cardiologist(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Follow-up", "ECG", "Echocardiogram", "Stress Test", "Holter Fitting", "Cardiac Rehab", "Telecardiology"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([15, 20, 30, 45, 60])
        fee = float(clinic.get("consultation_fee", 350.0)) if appointment_type in ("Consultation", "Telecardiology") else float(clinic.get("follow_up_fee", 200.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"carda_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "cardiologist_id": cardiologist.get("cardiologist_id"),
            "cardiologist_name": cardiologist.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "ECG Room", "Echo Room", "Stress Lab", "Telecardiology"]),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "new_patient": random.choice([True, False]),
            "fasting_required": appointment_type in ("Stress Test", "Blood Panel"),
            "reminder_sent": random.choice([True, True, False]),
            "clinic": clinic,
            "patient": patient,
            "cardiologist": cardiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring previous ECG", "Fasting advised", "Telecardiology link sent", "Follow-up review"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Prescription")
    def generate_cardiology_prescription(self, clinic=None, patient=None, cardiologist=None, medication_name=None, prescription_date=None, duration_days=None, status=None, overrides=None):
        """Generates a prescription with medication, dosage, frequency, duration, refills and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``cardiologist`` (default ``None``): Optional cardiologist value; the default or a generated value is used when omitted.
        - ``medication_name`` (default ``None``): Optional medication name override; a realistic value is chosen when omitted.
        - ``prescription_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``cardiologist_id``, ``cardiologist_name``, ``medication_name``, ``dosage``, ``frequency``, ``take_with_food``, ``duration_days``, ``refills_allowed``, ``refills_used``, ``warnings``, ``prescription_date``, ``expiry_date``, ``pharmacy``, ``clinic``, ``patient``, ``cardiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Prescription |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        patient = patient or self.generate_cardiology_patient(clinic=clinic)
        cardiologist = cardiologist or self.generate_cardiology_cardiologist(clinic=clinic)
        medication_name = medication_name or random.choice(self.MEDICATIONS)
        day = date.fromisoformat(str(prescription_date)) if prescription_date else self._date_from_days(0)
        duration = int(duration_days) if duration_days is not None else random.choice([30, 60, 90, 180])
        refills = random.randint(0, 4)
        record = {
            "prescription_id": f"cardrx_{secrets.token_hex(4)}",
            "prescription_number": f"RX-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "cardiologist_id": cardiologist.get("cardiologist_id"),
            "cardiologist_name": cardiologist.get("name"),
            "medication_name": medication_name,
            "dosage": random.choice(["1 tablet", "1 tablet", "2 tablets", "1 capsule", "5mg", "10mg"]),
            "frequency": random.choice(["Once daily", "Twice daily", "Every morning", "Every evening", "As needed"]),
            "take_with_food": random.choice([True, False]),
            "duration_days": duration,
            "refills_allowed": refills,
            "refills_used": random.randint(0, refills),
            "warnings": random.sample(["Monitor blood pressure", "Avoid grapefruit", "Avoid NSAIDs", "Check INR regularly", "Take at same time daily", "May cause dizziness"], k=random.randint(1, 3)),
            "prescription_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=max(30, duration))).isoformat(),
            "pharmacy": random.choice(["Al Nahdi Pharmacy", "Al Dawaa Pharmacy", "Clinic Pharmacy", "Hospital Pharmacy"]),
            "clinic": clinic,
            "patient": patient,
            "cardiologist": cardiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["issued", "issued", "active", "dispensed", "expired", "cancelled"]),
            "notes": random.choice(["", "Refill after labs", "Monitor BP log", "Patient educated", "Pharmacy contacted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cardiology Clinic Invoice")
    def generate_cardiology_clinic_invoice(self, clinic=None, consultation=None, diagnostic_test=None, procedure=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled cardiology invoice from consultations, tests, procedures, plans and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``diagnostic_test`` (default ``None``): Optional diagnostic test value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cardiology Clinic Invoice |
        """
        clinic = clinic or self.generate_cardiology_clinic()
        items = []
        if consultation:
            items.append({"description": f"Consultation: {consultation.get('condition', '')}", "quantity": 1, "unit_price": float(consultation.get("fee", 0.0))})
        if diagnostic_test:
            items.append({"description": f"Diagnostic test: {diagnostic_test.get('test_name', '')}", "quantity": 1, "unit_price": float(diagnostic_test.get("cost", 0.0))})
        if procedure:
            items.append({"description": f"Procedure: {procedure.get('procedure_name', '')}", "quantity": 1, "unit_price": float(procedure.get("cost", 0.0))})
        if treatment_plan:
            items.append({"description": f"Treatment plan: {treatment_plan.get('plan_name', '')}", "quantity": 1, "unit_price": float(treatment_plan.get("subtotal", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if not items:
            items.append({"description": "Cardiology consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cardi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CRD-{random.randint(100000, 999999)}",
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
