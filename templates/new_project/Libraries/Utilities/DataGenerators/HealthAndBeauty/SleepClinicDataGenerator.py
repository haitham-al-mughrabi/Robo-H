import random
import secrets
from datetime import date, datetime, timedelta, timezone
from datetime import date as date_type
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SleepClinicDataGenerator:
    """
    Robot Framework library for sleep-clinic test data: clinics, physicians,
    patients, sleep studies, CPAP devices, treatment plans, appointments,
    CPAP rentals, follow-ups and invoices.

    Generators are dynamic, derive diagnoses and costs from study results and
    accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Sleep Clinic | city=Riyadh |
    | ${study}= | Generate Sleep Study | duration_hours=7 |
    | ${device}= | Generate CPAP Device | pressure_cmh2o=10 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STUDY_TYPES = ["Polysomnography", "Home Sleep Apnea Test", "CPAP Titration", "MSLT", "Insomnia Assessment", "Pediatric Sleep Study", "Split-Night Study", "Overnight Oximetry"]
    DEVICE_TYPES = ["CPAP", "BiPAP", "APAP", "Oral Appliance", "Oxygen Concentrator", "Positional Therapy Device"]
    PERIODICITIES = ["One-time", "Annual", "Every 6 months", "Every 2 years", "As needed"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Restful Nights", "Sleep Well Center", "Dream Care Clinic", "Night Health", "Calm Sleep Institute", "Breathe Sleep Clinic", "Serenity Sleep", "Healthy Dreams"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SleepClinicDataGenerator.FIRST_NAMES)} {random.choice(SleepClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Sleep Clinic Study Types")
    def get_sleep_clinic_study_types(self):
        """Returns supported sleep-study types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sleep Clinic Study Types |
        """
        return list(self.STUDY_TYPES)

    @keyword("Get Sleep Clinic Device Types")
    def get_sleep_clinic_device_types(self):
        """Returns supported sleep-therapy device types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sleep Clinic Device Types |
        """
        return list(self.DEVICE_TYPES)

    @keyword("Generate Sleep Clinic")
    def generate_sleep_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a sleep clinic with rooms, beds, physicians, study types, equipment and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``study_rooms``, ``sleep_beds``, ``physicians_count``, ``technicians_count``, ``study_types``, ``device_types``, ``home_sleep_testing``, ``cpap_store``, ``oxygen_therapy``, ``pediatric_service``, ``telemedicine``, ``study_cost``, ``home_test_cost``, ``consultation_fee``, ``cpap_trial_price``, ``cpap_monthly_rental``, ``insurance_accepted``, ``accepted_insurers``, ``accreditation``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"slc_{secrets.token_hex(4)}",
            "clinic_code": f"SLEEP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@sleepclinic.example.sa",
            "website": f"https://www.sleepclinic_{secrets.token_hex(2)}.example.sa",
            "study_rooms": random.randint(2, 12),
            "sleep_beds": random.randint(2, 14),
            "physicians_count": random.randint(2, 16),
            "technicians_count": random.randint(3, 20),
            "study_types": random.sample(self.STUDY_TYPES, k=random.randint(3, 6)),
            "device_types": random.sample(self.DEVICE_TYPES, k=random.randint(2, 5)),
            "home_sleep_testing": random.choice([True, True, False]),
            "cpap_store": random.choice([True, True, False]),
            "oxygen_therapy": random.choice([True, False]),
            "pediatric_service": random.choice([True, True, False]),
            "telemedicine": random.choice([True, True, False]),
            "study_cost": round(random.uniform(1200, 4500), 2),
            "home_test_cost": round(random.uniform(450, 1800), 2),
            "consultation_fee": round(random.uniform(200, 550), 2),
            "cpap_trial_price": round(random.uniform(300, 900), 2),
            "cpap_monthly_rental": round(random.uniform(150, 500), 2),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya", "Malath"], k=random.randint(1, 4)),
            "accreditation": random.choice(["CBAHI", "JCI", "AASM", "National License", "ISO 9001"]),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "07:30-22:00", "24 hours"]),
            "staff_count": random.randint(8, 80),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1800),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Home study available", "Pediatric sleep specialist", "CPAP masks in stock", "Insurance direct billing"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Physician")
    def generate_sleep_physician(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a sleep physician profile with specialty, certifications, languages and rating.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``physician_id``, ``physician_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``subspecialties``, ``license_number``, ``licensing_body``, ``certifications``, ``years_experience``, ``languages``, ``consultation_fee``, ``telemedicine``, ``rating``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Physician |
        """
        clinic = clinic or self.generate_sleep_clinic()
        name = name or self._person()
        record = {
            "physician_id": f"slp_{secrets.token_hex(4)}",
            "physician_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@sleepdoctor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Sleep Medicine", "Pulmonology", "Neurology", "Pediatrics", "ENT", "Psychiatry"]),
            "subspecialties": random.sample(["Sleep Apnea", "Insomnia", "Narcolepsy", "Restless Legs", "Pediatric Sleep", "Circadian Rhythm", "CPAP Therapy"], k=random.randint(1, 4)),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "licensing_body": random.choice(["Saudi Commission for Health Specialties", "Ministry of Health", "DHA"]),
            "certifications": random.sample(["Sleep Medicine Board", "AASM Member", "CPAP Titration", "Cognitive Behavioral Therapy for Insomnia", "Pediatric Sleep"], k=random.randint(1, 3)),
            "years_experience": random.randint(2, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 3)),
            "consultation_fee": float(clinic.get("consultation_fee", 350.0)),
            "telemedicine": random.choice([True, True, False]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "inactive"]),
            "notes": random.choice(["", "Pediatric specialist", "Bilingual", "Sleep apnea focus", "Telehealth available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Patient")
    def generate_sleep_patient(self, clinic=None, name=None, age_group=None, status=None, overrides=None):
        """Generates a sleep patient profile with symptoms, risk factors, BMI and referral.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``age_group`` (default ``None``): Optional age group value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age_group``, ``gender``, ``height_cm``, ``weight_kg``, ``bmi``, ``smoker``, ``symptoms``, ``epworth_score``, ``neck_circumference_cm``, ``blood_pressure``, ``comorbidities``, ``medications``, ``referral_source``, ``insurance_provider``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Patient |
        """
        clinic = clinic or self.generate_sleep_clinic()
        name = name or self._person()
        height_cm = random.randint(150, 195)
        weight_kg = round(random.uniform(45, 140), 1)
        bmi = round(weight_kg / ((height_cm / 100.0) ** 2), 1)
        record = {
            "patient_id": f"slpt_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age_group": age_group or random.choice(["Child", "Teen", "Adult", "Senior"]),
            "gender": random.choice(["Male", "Female"]),
            "height_cm": height_cm,
            "weight_kg": weight_kg,
            "bmi": bmi,
            "smoker": random.choice([False, False, False, True]),
            "symptoms": random.sample(["Snoring", "Daytime sleepiness", "Gasping", "Insomnia", "Morning headache", "Restless legs", "Witnessed apnea", "Frequent waking"], k=random.randint(2, 5)),
            "epworth_score": random.randint(2, 22),
            "neck_circumference_cm": round(random.uniform(30, 48), 1),
            "blood_pressure": f"{random.randint(100, 165)}/{random.randint(60, 105)}",
            "comorbidities": random.sample(["Hypertension", "Diabetes", "Obesity", "Asthma", "Heart disease", "None"], k=random.randint(1, 3)),
            "medications": random.choice(["None", "Antihypertensive", "Metformin", "Inhaler", "Sleep aid"]),
            "referral_source": random.choice(["Self", "Primary care", "Cardiologist", "ENT", "Neurologist", "Insurance"]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "clinic": clinic,
            "status": status or random.choice(["referred", "active", "active", "scheduled", "in_treatment", "discharged", "inactive"]),
            "notes": random.choice(["", "High risk of OSA", "Prefers home study", "CPAP naive", "Follow-up required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Study")
    def generate_sleep_study(self, clinic=None, patient=None, physician=None, study_type=None, start_date=None, duration_hours=None, apnea_hypopnea_index=None, status=None, overrides=None):
        """Generates a sleep study with schedule, sleep metrics, diagnosis and cost.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``physician`` (default ``None``): Optional physician value; the default or a generated value is used when omitted.
        - ``study_type`` (default ``None``): Optional study type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``apnea_hypopnea_index`` (default ``None``): Optional apnea hypopnea index value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``study_id``, ``study_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``physician_id``, ``physician_name``, ``study_type``, ``date``, ``start_time``, ``duration_hours``, ``sleep_efficiency_percent``, ``apnea_hypopnea_index``, ``oxygen_min_percent``, ``oxygen_average_percent``, ``snoring_events``, ``position``, ``arousals``, ``diagnosis``, ``severity``, ``recommended_cpap_pressure``, ``cost``, ``clinic``, ``patient``, ``physician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Study |
        """
        clinic = clinic or self.generate_sleep_clinic()
        patient = patient or self.generate_sleep_patient(clinic=clinic)
        physician = physician or self.generate_sleep_physician(clinic=clinic)
        study_type = study_type or random.choice(clinic.get("study_types", self.STUDY_TYPES))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(duration_hours) if duration_hours is not None else round(random.uniform(6.0, 9.0), 1)
        ahi = float(apnea_hypopnea_index) if apnea_hypopnea_index is not None else round(random.uniform(1.0, 65.0), 1)
        severity = "Normal" if ahi < 5 else ("Mild" if ahi < 15 else ("Moderate" if ahi < 30 else "Severe"))
        efficiency = round(max(45.0, min(98.0, random.uniform(58, 96) - (ahi * 0.25))), 1)
        oxygen_min = max(70, int(96 - (ahi * 0.45) + random.randint(-4, 3)))
        cost = float(clinic.get("home_test_cost", 800.0)) if study_type == "Home Sleep Apnea Test" else float(clinic.get("study_cost", 2500.0))
        record = {
            "study_id": f"sls_{secrets.token_hex(4)}",
            "study_code": f"STUDY-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "physician_id": physician.get("physician_id"),
            "physician_name": physician.get("name"),
            "study_type": study_type,
            "date": day.isoformat(),
            "start_time": random.choice(["20:00", "20:30", "21:00", "22:00", "23:00"]),
            "duration_hours": duration,
            "sleep_efficiency_percent": efficiency,
            "apnea_hypopnea_index": ahi,
            "oxygen_min_percent": oxygen_min,
            "oxygen_average_percent": min(99, oxygen_min + random.randint(2, 6)),
            "snoring_events": random.randint(0, 350),
            "position": random.choice(["Supine", "Side", "Prone", "Mixed"]),
            "arousals": random.randint(0, 120),
            "diagnosis": severity + " obstructive sleep apnea" if ahi >= 5 else "No significant sleep apnea",
            "severity": severity,
            "recommended_cpap_pressure": random.randint(6, 16) if ahi >= 15 else None,
            "cost": cost,
            "clinic": clinic,
            "patient": patient,
            "physician": physician,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Home study kit provided", "CPAP titration needed", "Pediatric study", "Follow-up in 2 weeks"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate CPAP Device")
    def generate_cpap_device(self, clinic=None, device_type=None, pressure_cmh2o=None, status=None, overrides=None):
        """Generates a CPAP/therapy device with serial, pressure, mask, rental rate and maintenance.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``device_type`` (default ``None``): Optional therapy device type override.
        - ``pressure_cmh2o`` (default ``None``): Optional pressure cmh2o value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``device_id``, ``device_serial``, ``clinic_id``, ``clinic_name``, ``device_type``, ``brand``, ``model``, ``pressure_cmh2o``, ``mask_type``, ``mask_size``, ``humidifier``, ``heated_tubing``, ``auto_adjusting``, ``battery_backup``, ``data_connectivity``, ``purchase_price``, ``rental_monthly``, ``deposit``, ``last_service_date``, ``next_service_date``, ``hours_used``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CPAP Device |
        """
        clinic = clinic or self.generate_sleep_clinic()
        device_type = device_type or random.choice(clinic.get("device_types", self.DEVICE_TYPES))
        pressure = int(pressure_cmh2o) if pressure_cmh2o is not None else random.randint(4, 20)
        last_service = self._now().date() - timedelta(days=random.randint(1, 180))
        record = {
            "device_id": f"sld_{secrets.token_hex(4)}",
            "device_serial": f"CPAP-{secrets.token_hex(4).upper()}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "device_type": device_type,
            "brand": random.choice(["ResMed", "Philips Respironics", "Fisher & Paykel", "DeVilbiss", "Breas"]),
            "model": f"{device_type}-{random.randint(100, 999)}",
            "pressure_cmh2o": pressure,
            "mask_type": random.choice(["Nasal Pillows", "Full Face", "Nasal Mask", "Hybrid", "Auto"]),
            "mask_size": random.choice(["S", "M", "L"]),
            "humidifier": random.choice([True, True, False]),
            "heated_tubing": random.choice([True, False]),
            "auto_adjusting": device_type in ("APAP", "BiPAP"),
            "battery_backup": random.choice([True, False]),
            "data_connectivity": random.choice(["Bluetooth", "Cellular", "SD card", "Wi-Fi"]),
            "purchase_price": round(random.uniform(1800, 7500), 2),
            "rental_monthly": float(clinic.get("cpap_monthly_rental", 300.0)),
            "deposit": round(float(clinic.get("cpap_monthly_rental", 300.0)) * 2, 2),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "hours_used": random.randint(0, 5000),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "rented", "reserved", "maintenance", "retired"]),
            "notes": random.choice(["", "Quiet model", "Includes travel case", "Data-enabled", "Recently sanitized"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Treatment Plan")
    def generate_sleep_treatment_plan(self, clinic=None, patient=None, physician=None, study=None, plan_type=None, weeks=None, status=None, overrides=None):
        """Generates a treatment plan with type, duration, visits, monthly cost and total cost.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``physician`` (default ``None``): Optional physician value; the default or a generated value is used when omitted.
        - ``study`` (default ``None``): Optional study value; the default or a generated value is used when omitted.
        - ``plan_type`` (default ``None``): Optional service plan type override.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``physician_id``, ``physician_name``, ``study_id``, ``diagnosis``, ``plan_type``, ``start_date``, ``weeks``, ``end_date``, ``sessions_included``, ``goals``, ``devices``, ``monthly_cost``, ``total_cost``, ``follow_up_weeks``, ``adherence_target_hours``, ``clinic``, ``patient``, ``physician``, ``study``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Treatment Plan |
        """
        clinic = clinic or self.generate_sleep_clinic()
        patient = patient or self.generate_sleep_patient(clinic=clinic)
        physician = physician or self.generate_sleep_physician(clinic=clinic)
        study = study or self.generate_sleep_study(clinic=clinic, patient=patient, physician=physician)
        severity = study.get("severity", "Mild")
        plan_type = plan_type or ("CPAP Therapy" if severity in ("Moderate", "Severe") else random.choice(["Behavioral Therapy", "Oral Appliance", "Positional Therapy", "Lifestyle Modification", "CPAP Trial"]))
        duration = int(weeks) if weeks is not None else random.choice([4, 8, 12, 24])
        monthly = round(random.uniform(250, 900), 2)
        months = max(1, round(duration / 4.0))
        record = {
            "plan_id": f"slt_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "physician_id": physician.get("physician_id"),
            "physician_name": physician.get("name"),
            "study_id": study.get("study_id"),
            "diagnosis": study.get("diagnosis"),
            "plan_type": plan_type,
            "start_date": self._now().date().isoformat(),
            "weeks": duration,
            "end_date": (self._now().date() + timedelta(weeks=duration)).isoformat(),
            "sessions_included": max(1, duration // 2),
            "goals": random.sample(["Reduce daytime sleepiness", "Improve sleep efficiency", "Resolve snoring", "Lower blood pressure", "Increase CPAP compliance", "Establish sleep routine"], k=random.randint(2, 4)),
            "devices": [plan_type] if plan_type in ("CPAP Therapy", "CPAP Trial", "Oral Appliance") else [],
            "monthly_cost": monthly,
            "total_cost": round(monthly * months, 2),
            "follow_up_weeks": random.choice([2, 4, 6, 8]),
            "adherence_target_hours": 4 if "CPAP" in plan_type else None,
            "clinic": clinic,
            "patient": patient,
            "physician": physician,
            "study": study,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Review at next visit", "Insurance pre-approved", "Patient education provided"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Clinic Appointment")
    def generate_sleep_clinic_appointment(self, clinic=None, patient=None, physician=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates a clinic appointment with schedule, duration, copay and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``physician`` (default ``None``): Optional physician value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``physician_id``, ``physician_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``in_person``, ``fee``, ``insurance_copay``, ``patient_due``, ``clinic``, ``patient``, ``physician``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Clinic Appointment |
        """
        clinic = clinic or self.generate_sleep_clinic()
        patient = patient or self.generate_sleep_patient(clinic=clinic)
        physician = physician or self.generate_sleep_physician(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Study Review", "CPAP Follow-up", "Post-Study Consultation", "Telemedicine", "Device Fitting", "Pediatric Consultation"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([20, 30, 45, 60])
        fee = float(clinic.get("consultation_fee", 350.0))
        copay = round(fee * random.uniform(0.1, 0.35), 2)
        record = {
            "appointment_id": f"sla_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "physician_id": physician.get("physician_id"),
            "physician_name": physician.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Room 3", "Consultation 1", "Telemedicine"]),
            "in_person": appointment_type != "Telemedicine",
            "fee": fee,
            "insurance_copay": copay,
            "patient_due": round(max(0.0, fee - copay), 2),
            "clinic": clinic,
            "patient": patient,
            "physician": physician,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring CPAP SD card", "Fast overnight", "Telehealth link sent", "Interpreter requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate CPAP Rental")
    def generate_cpap_rental(self, clinic=None, device=None, patient=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a CPAP rental with duration, monthly rate, deposit, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``device`` (default ``None``): Optional device value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``clinic_id``, ``clinic_name``, ``device_id``, ``device_serial``, ``patient_id``, ``patient_name``, ``start_date``, ``end_date``, ``months``, ``monthly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``deposit``, ``vat_amount``, ``total``, ``due_now``, ``mask_included``, ``setup_training``, ``clinic``, ``device``, ``patient``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CPAP Rental |
        """
        clinic = clinic or self.generate_sleep_clinic()
        device = device or self.generate_cpap_device(clinic=clinic)
        patient = patient or self.generate_sleep_patient(clinic=clinic)
        duration = int(months) if months is not None else random.choice([1, 2, 3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        monthly = float(device.get("rental_monthly", 300.0))
        subtotal = round(monthly * duration, 2)
        deposit = float(device.get("deposit", monthly * 2))
        discount_pct = 15 if duration >= 6 else (5 if duration >= 3 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "rental_id": f"slr_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "device_id": device.get("device_id"),
            "device_serial": device.get("device_serial"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_rate": monthly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "deposit": deposit,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "due_now": round(subtotal - discount + vat + deposit, 2),
            "mask_included": random.choice([True, True, False]),
            "setup_training": True,
            "clinic": clinic,
            "device": device,
            "patient": patient,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["pending", "approved", "active", "active", "returned", "overdue", "cancelled"]),
            "notes": random.choice(["", "Mask fitted in clinic", "Data review next month", "Deposit refundable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Clinic Follow Up")
    def generate_sleep_clinic_follow_up(self, clinic=None, patient=None, physician=None, plan=None, date=None, status=None, overrides=None):
        """Generates a follow-up visit with adherence, symptom score and next visit date.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``physician`` (default ``None``): Optional physician value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``date`` (default ``None``): Optional date value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``follow_up_id``, ``follow_up_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``physician_id``, ``physician_name``, ``plan_id``, ``plan_type``, ``date``, ``mode``, ``cpap_adherence_hours``, ``epworth_score``, ``symptom_improvement``, ``mask_leak``, ``side_effects``, ``treatment_adjusted``, ``next_follow_up_date``, ``clinic``, ``patient``, ``physician``, ``plan``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Clinic Follow Up |
        """
        clinic = clinic or self.generate_sleep_clinic()
        patient = patient or self.generate_sleep_patient(clinic=clinic)
        physician = physician or self.generate_sleep_physician(clinic=clinic)
        plan = plan or self.generate_sleep_treatment_plan(clinic=clinic, patient=patient, physician=physician)
        day = date_type.fromisoformat(str(date)) if date else self._date_from_days(0)
        adherence = round(random.uniform(1.5, 8.0), 1)
        record = {
            "follow_up_id": f"slf_{secrets.token_hex(4)}",
            "follow_up_code": f"FU-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "physician_id": physician.get("physician_id"),
            "physician_name": physician.get("name"),
            "plan_id": plan.get("plan_id"),
            "plan_type": plan.get("plan_type"),
            "date": day.isoformat(),
            "mode": random.choice(["In person", "Telemedicine", "Phone"]),
            "cpap_adherence_hours": adherence if "CPAP" in str(plan.get("plan_type", "")) else None,
            "epworth_score": random.randint(2, 18),
            "symptom_improvement": random.choice(["Much better", "Better", "Unchanged", "Worse"]),
            "mask_leak": random.choice(["None", "Minor", "Moderate", "High"]),
            "side_effects": random.sample(["Dry mouth", "Nasal congestion", "Skin irritation", "Bloating", "None"], k=1),
            "treatment_adjusted": random.choice([True, False]),
            "next_follow_up_date": (day + timedelta(weeks=int(plan.get("follow_up_weeks", 4) or 4))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "physician": physician,
            "plan": plan,
            "status": status or random.choice(["scheduled", "completed", "completed", "completed", "missed", "rescheduled"]),
            "notes": random.choice(["", "Good compliance", "Pressure adjusted", "New mask ordered", "Continue current plan"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Sleep Clinic Invoice")
    def generate_sleep_clinic_invoice(self, clinic=None, study=None, appointment=None, cpap_rental=None, plan=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled sleep-clinic invoice from studies, appointments, rentals and plans.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``study`` (default ``None``): Optional study value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``cpap_rental`` (default ``None``): Optional cpap rental value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``insurance_covered``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``clinic``, ``study``, ``appointment``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sleep Clinic Invoice |
        """
        clinic = clinic or self.generate_sleep_clinic()
        items = []
        if study:
            items.append({"description": f"{study.get('study_type', 'Sleep study')}", "quantity": 1, "unit_price": float(study.get("cost", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Consultation')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if cpap_rental:
            items.append({"description": f"{cpap_rental.get('device_type', 'CPAP')} rental ({cpap_rental.get('months', 1)} months)", "quantity": 1, "unit_price": float(cpap_rental.get("subtotal", 0.0))})
        if plan:
            items.append({"description": f"{plan.get('plan_type', 'Treatment')} plan ({plan.get('weeks', 4)} weeks)", "quantity": 1, "unit_price": float(plan.get("total_cost", 0.0))})
        if not items:
            items.append({"description": "Sleep consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sli_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SLP-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "insurance_covered": round(random.uniform(0, 80), 1),
            "currency": clinic.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Insurance"]),
            "clinic": clinic,
            "study": study,
            "appointment": appointment,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Insurance claim submitted", "Includes VAT", "CPAP rental included"]),
        }
        return self._merge_overrides(record, overrides)
