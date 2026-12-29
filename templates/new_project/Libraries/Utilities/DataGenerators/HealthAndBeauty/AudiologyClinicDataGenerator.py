import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AudiologyClinicDataGenerator:
    """
    Robot Framework library for audiology-clinic test data: clinics, audiologists,
    patients, hearing tests, hearing aids, fittings, appointments, follow-ups,
    repairs and invoices.

    Generators are dynamic, derive hearing-loss grades, fitting totals and visit
    schedules from linked records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Audiology Clinic | city=Riyadh |
    | ${test}= | Generate Hearing Test | test_type=Pure Tone Audiometry |
    | ${aid}= | Generate Hearing Aid | hearing_aid_type=Receiver-in-Canal |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TEST_TYPES = ["Pure Tone Audiometry", "Speech Audiometry", "Tympanometry", "Otoacoustic Emissions", "Auditory Brainstem Response", "Hearing Screening", "Tinnitus Assessment", "Pediatric Assessment"]
    HEARING_AID_TYPES = ["Behind-the-Ear", "Receiver-in-Canal", "In-the-Ear", "In-the-Canal", "Completely-in-Canal", "Bone Conduction", "CROS/BiCROS"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Clear Sound Hearing", "Ear Care Center", "Hearing Plus", "Al Noor Audiology", "Sound Health", "Better Hearing Clinic", "Hear Well", "Audiology Specialists"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AudiologyClinicDataGenerator.FIRST_NAMES)} {random.choice(AudiologyClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Audiology Test Types")
    def get_audiology_test_types(self):
        """Returns supported audiology hearing test types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Audiology Test Types |
        """
        return list(self.TEST_TYPES)

    @keyword("Get Audiology Hearing Aid Types")
    def get_audiology_hearing_aid_types(self):
        """Returns supported hearing aid styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Audiology Hearing Aid Types |
        """
        return list(self.HEARING_AID_TYPES)

    @keyword("Generate Audiology Clinic")
    def generate_audiology_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates an audiology clinic with rooms, booths, equipment, audiologists, services and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``audiologists_count``, ``testing_rooms``, ``sound_booths``, ``test_types``, ``hearing_aid_types``, ``brands``, ``hearing_screening``, ``pediatric_service``, ``tinnitus_service``, ``hearing_aid_trials``, ``hearing_aid_repairs``, ``ear_mould_lab``, ``teleaudiology``, ``insurance_accepted``, ``accepted_insurers``, ``screening_price``, ``hearing_test_price``, ``hearing_aid_price_range_min``, ``hearing_aid_price_range_max``, ``follow_up_price``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Audiology Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"auc_{secrets.token_hex(4)}",
            "clinic_code": f"AUD-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@audiology.example.sa",
            "website": f"https://www.hearing_{secrets.token_hex(2)}.example.sa",
            "audiologists_count": random.randint(1, 12),
            "testing_rooms": random.randint(1, 10),
            "sound_booths": random.randint(1, 6),
            "test_types": random.sample(self.TEST_TYPES, k=random.randint(4, 7)),
            "hearing_aid_types": random.sample(self.HEARING_AID_TYPES, k=random.randint(3, 7)),
            "brands": random.sample(["Phonak", "Oticon", "Signia", "Starkey", "Widex", "Resound", "Unitron"], k=random.randint(2, 5)),
            "hearing_screening": True,
            "pediatric_service": random.choice([True, True, False]),
            "tinnitus_service": random.choice([True, True, False]),
            "hearing_aid_trials": True,
            "hearing_aid_repairs": random.choice([True, True, False]),
            "ear_mould_lab": random.choice([True, False]),
            "teleaudiology": random.choice([True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "screening_price": round(random.uniform(80, 220), 2),
            "hearing_test_price": round(random.uniform(250, 650), 2),
            "hearing_aid_price_range_min": round(random.uniform(1500, 3500), 2),
            "hearing_aid_price_range_max": round(random.uniform(6000, 15000), 2),
            "follow_up_price": round(random.uniform(80, 250), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(5, 60),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1400),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Pediatric audiology", "Free hearing screening", "Latest hearing aid brands", "Home visits available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Audiologist")
    def generate_audiologist(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates an audiologist profile with specialty, certifications, languages and rating.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``audiologist_id``, ``audiologist_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``years_experience``, ``languages``, ``patients_treated``, ``hearing_tests_conducted``, ``hearing_aids_fitted``, ``consultation_fee``, ``rating``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Audiologist |
        """
        clinic = clinic or self.generate_audiology_clinic()
        name = name or self._person()
        record = {
            "audiologist_id": f"aud_{secrets.token_hex(4)}",
            "audiologist_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@audiologist.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Diagnostic Audiology", "Pediatric Audiology", "Hearing Aid Fitting", "Tinnitus Management", "Balance Assessment", "Cochlear Implants", "Industrial Hearing", "Teleaudiology"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["AuD", "CCC-A", "Hearing Aid Dispensing", "Pediatric Audiology", "Tinnitus Specialist", "Cochlear Implant", "First Aid"], k=random.randint(1, 4)),
            "years_experience": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(50, 4000),
            "hearing_tests_conducted": random.randint(50, 6000),
            "hearing_aids_fitted": random.randint(10, 1800),
            "consultation_fee": round(random.uniform(150, 500), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Pediatric specialist", "Hearing aid expert", "Bilingual", "Tinnitus clinic"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Audiology Patient")
    def generate_audiology_patient(self, clinic=None, name=None, age_group=None, status=None, overrides=None):
        """Generates an audiology patient profile with symptoms, history, referral and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``age_group`` (default ``None``): Optional age group value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age_group``, ``gender``, ``symptoms``, ``onset``, ``noise_exposure``, ``ear_surgery_history``, ``hearing_aid_user``, ``tinnitus``, ``referral_source``, ``insurance_provider``, ``preferred_language``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Audiology Patient |
        """
        clinic = clinic or self.generate_audiology_clinic()
        name = name or self._person()
        record = {
            "patient_id": f"aup_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age_group": age_group or random.choice(["Child", "Teen", "Adult", "Senior"]),
            "gender": random.choice(["Male", "Female"]),
            "symptoms": random.sample(["Difficulty hearing speech", "Ringing in ears", "Ear pain", "Dizziness", "Ear discharge", "Asking for repetition", "Turning up TV", "Hearing loss history"], k=random.randint(2, 5)),
            "onset": random.choice(["Recent", "6 months", "1-3 years", "More than 5 years", "Since childhood"]),
            "noise_exposure": random.choice(["None", "Factory", "Construction", "Headphones", "Military", "Music events"]),
            "ear_surgery_history": random.choice([False, False, False, True]),
            "hearing_aid_user": random.choice([False, False, True]),
            "tinnitus": random.choice([False, False, True]),
            "referral_source": random.choice(["Self", "ENT", "Primary care", "School", "Family", "Insurance"]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "preferred_language": random.choice(["Arabic", "English", "Bilingual"]),
            "clinic": clinic,
            "status": status or random.choice(["new", "active", "active", "scheduled", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "First hearing test", "Needs hearing aid trial", "Pediatric patient", "Repeat customer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hearing Test")
    def generate_hearing_test(self, clinic=None, patient=None, audiologist=None, test_type=None, test_date=None, left_threshold_db=None, right_threshold_db=None, status=None, overrides=None):
        """Generates a hearing test with thresholds, hearing-loss grade, cost and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``audiologist`` (default ``None``): Optional audiologist value; the default or a generated value is used when omitted.
        - ``test_type`` (default ``None``): Optional driving test type override.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``left_threshold_db`` (default ``None``): Optional left threshold db value; the default or a generated value is used when omitted.
        - ``right_threshold_db`` (default ``None``): Optional right threshold db value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``audiologist_id``, ``audiologist_name``, ``test_type``, ``date``, ``duration_minutes``, ``left_threshold_db``, ``right_threshold_db``, ``average_threshold_db``, ``hearing_loss_grade``, ``ear_canal_status``, ``tympanometry_type``, ``speech_recognition_percent``, ``tinnitus_reported``, ``recommendation``, ``cost``, ``clinic``, ``patient``, ``audiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hearing Test |
        """
        clinic = clinic or self.generate_audiology_clinic()
        patient = patient or self.generate_audiology_patient(clinic=clinic)
        audiologist = audiologist or self.generate_audiologist(clinic=clinic)
        test_type = test_type or random.choice(clinic.get("test_types", self.TEST_TYPES))
        day = date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0)
        left = float(left_threshold_db) if left_threshold_db is not None else round(random.uniform(10, 95), 1)
        right = float(right_threshold_db) if right_threshold_db is not None else round(random.uniform(10, 95), 1)
        worst = max(left, right)
        grade = "Normal" if worst < 25 else ("Mild" if worst < 40 else ("Moderate" if worst < 55 else ("Moderately Severe" if worst < 70 else ("Severe" if worst < 90 else "Profound"))))
        cost = float(clinic.get("screening_price", 150.0)) if test_type == "Hearing Screening" else float(clinic.get("hearing_test_price", 400.0))
        record = {
            "test_id": f"aut_{secrets.token_hex(4)}",
            "test_code": f"HT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "audiologist_id": audiologist.get("audiologist_id"),
            "audiologist_name": audiologist.get("name"),
            "test_type": test_type,
            "date": day.isoformat(),
            "duration_minutes": random.choice([15, 20, 30, 45, 60]),
            "left_threshold_db": left,
            "right_threshold_db": right,
            "average_threshold_db": round((left + right) / 2.0, 1),
            "hearing_loss_grade": grade,
            "ear_canal_status": random.choice(["Clear", "Clear", "Wax buildup", "Inflammation", "Narrow canal"]),
            "tympanometry_type": random.choice(["Type A", "Type A", "Type B", "Type C", "Type As", "Type Ad"]),
            "speech_recognition_percent": random.randint(55, 100),
            "tinnitus_reported": random.choice([False, False, True]),
            "recommendation": random.choice(["No action", "Hearing aid evaluation", "ENT referral", "Follow-up test", "Cerumen removal", "Hearing protection"]),
            "cost": cost,
            "clinic": clinic,
            "patient": patient,
            "audiologist": audiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Patient cooperative", "Repeat test recommended", "Hearing aid discussion", "ENT referral sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hearing Aid")
    def generate_hearing_aid(self, clinic=None, hearing_aid_type=None, brand=None, price=None, status=None, overrides=None):
        """Generates a hearing aid with style, brand, features, price, warranty and stock status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``hearing_aid_type`` (default ``None``): Optional hearing aid type override; a realistic value is chosen when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``hearing_aid_id``, ``model_code``, ``clinic_id``, ``clinic_name``, ``hearing_aid_type``, ``brand``, ``model``, ``style``, ``channels``, ``bands``, ``battery_type``, ``battery_life_days``, ``bluetooth``, ``rechargeable``, ``water_resistant``, ``noise_reduction``, ``feedback_cancellation``, ``tinnitus_masker``, ``remote_control_app``, ``receiver_power``, ``color``, ``serial_number``, ``unit_price``, ``warranty_months``, ``trial_available``, ``stock_quantity``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hearing Aid |
        """
        clinic = clinic or self.generate_audiology_clinic()
        hearing_aid_type = hearing_aid_type or random.choice(clinic.get("hearing_aid_types", self.HEARING_AID_TYPES))
        brand = brand or random.choice(clinic.get("brands", ["Phonak", "Oticon", "Signia", "Starkey", "Widex", "Resound"]))
        unit_price = round(float(price) if price is not None else random.uniform(1500, 14000), 2)
        record = {
            "hearing_aid_id": f"aua_{secrets.token_hex(4)}",
            "model_code": f"AID-{random.randint(1000, 9999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "hearing_aid_type": hearing_aid_type,
            "brand": brand,
            "model": f"{brand[:3].upper()}-{random.randint(100, 999)}",
            "style": hearing_aid_type,
            "channels": random.choice([8, 12, 16, 20, 24, 32]),
            "bands": random.choice([8, 12, 16, 20, 24]),
            "battery_type": random.choice(["Rechargeable", "Size 13", "Size 312", "Size 10", "Size 675"]),
            "battery_life_days": random.choice([3, 5, 7, 10, 14]),
            "bluetooth": random.choice([True, True, False]),
            "rechargeable": random.choice([True, True, False]),
            "water_resistant": random.choice([True, True, False]),
            "noise_reduction": random.choice([True, True, False]),
            "feedback_cancellation": True,
            "tinnitus_masker": random.choice([True, False]),
            "remote_control_app": random.choice([True, True, False]),
            "receiver_power": random.choice(["S", "M", "P", "SP", "UP"]),
            "color": random.choice(["Beige", "Gray", "Black", "Silver", "Brown", "White"]),
            "serial_number": f"HA-{secrets.token_hex(5).upper()}",
            "unit_price": unit_price,
            "warranty_months": random.choice([12, 24, 36]),
            "trial_available": random.choice([True, True, False]),
            "stock_quantity": random.randint(0, 25),
            "clinic": clinic,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "reserved", "sold", "demo_unit", "discontinued"]),
            "notes": random.choice(["", "Premium model", "Rechargeable", "Bluetooth streaming", "Best seller"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hearing Aid Fitting")
    def generate_hearing_aid_fitting(self, clinic=None, patient=None, audiologist=None, hearing_aid=None, fitting_date=None, ear=None, status=None, overrides=None):
        """Generates a hearing aid fitting with ear selection, pricing, trial dates and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``audiologist`` (default ``None``): Optional audiologist value; the default or a generated value is used when omitted.
        - ``hearing_aid`` (default ``None``): Optional existing hearing aid record to link or reuse.
        - ``fitting_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``ear`` (default ``None``): Optional ear value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``fitting_id``, ``fitting_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``audiologist_id``, ``audiologist_name``, ``hearing_aid_id``, ``brand``, ``model``, ``hearing_aid_type``, ``ear``, ``units``, ``date``, ``trial_days``, ``trial_end_date``, ``follow_up_date``, ``programs_set``, ``volume_start``, ``feedback_test_passed``, ``real_ear_measurement_done``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit_amount``, ``clinic``, ``patient``, ``audiologist``, ``hearing_aid``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hearing Aid Fitting |
        """
        clinic = clinic or self.generate_audiology_clinic()
        patient = patient or self.generate_audiology_patient(clinic=clinic)
        audiologist = audiologist or self.generate_audiologist(clinic=clinic)
        hearing_aid = hearing_aid or self.generate_hearing_aid(clinic=clinic)
        day = date.fromisoformat(str(fitting_date)) if fitting_date else self._date_from_days(0)
        ear = ear or random.choice(["Left", "Right", "Both"])
        units = 2 if ear == "Both" else 1
        trial_days = random.choice([7, 14, 30, 45])
        unit_price = float(hearing_aid.get("unit_price", 3000.0))
        subtotal = round(unit_price * units, 2)
        discount_pct = 10 if units == 2 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "fitting_id": f"auf_{secrets.token_hex(4)}",
            "fitting_code": f"FIT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "audiologist_id": audiologist.get("audiologist_id"),
            "audiologist_name": audiologist.get("name"),
            "hearing_aid_id": hearing_aid.get("hearing_aid_id"),
            "brand": hearing_aid.get("brand"),
            "model": hearing_aid.get("model"),
            "hearing_aid_type": hearing_aid.get("hearing_aid_type"),
            "ear": ear,
            "units": units,
            "date": day.isoformat(),
            "trial_days": trial_days,
            "trial_end_date": (day + timedelta(days=trial_days)).isoformat(),
            "follow_up_date": (day + timedelta(days=random.choice([7, 14, 21, 30]))).isoformat(),
            "programs_set": random.sample(["Quiet", "Conversation", "Noisy Environment", "Music", "Outdoor", "Restaurant"], k=random.randint(2, 4)),
            "volume_start": random.choice(["Low", "Medium", "Moderate"]),
            "feedback_test_passed": random.choice([True, True, False]),
            "real_ear_measurement_done": random.choice([True, True, False]),
            "unit_price": unit_price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "deposit_amount": round((subtotal - discount + vat) * 0.3, 2),
            "clinic": clinic,
            "patient": patient,
            "audiologist": audiologist,
            "hearing_aid": hearing_aid,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "completed", "completed", "trial", "accepted", "returned", "cancelled"]),
            "notes": random.choice(["", "Trial started", "Good comfort", "Needs fine tuning", "Family involved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Audiology Appointment")
    def generate_audiology_appointment(self, clinic=None, patient=None, audiologist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates an audiology appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``audiologist`` (default ``None``): Optional audiologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``audiologist_id``, ``audiologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``telehealth``, ``fee``, ``vat_amount``, ``total``, ``insurance_copay``, ``clinic``, ``patient``, ``audiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Audiology Appointment |
        """
        clinic = clinic or self.generate_audiology_clinic()
        patient = patient or self.generate_audiology_patient(clinic=clinic)
        audiologist = audiologist or self.generate_audiologist(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Consultation", "Hearing Test", "Hearing Aid Fitting", "Follow-up", "Hearing Aid Repair", "Hearing Screening", "Tinnitus Consultation", "Pediatric Assessment"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([15, 20, 30, 45, 60])
        fee = float(clinic.get("hearing_test_price", 400.0)) if appointment_type in ("Hearing Test", "Hearing Screening") else float(clinic.get("follow_up_price", 160.0)) if appointment_type == "Follow-up" else float(audiologist.get("consultation_fee", 300.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"auap_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "audiologist_id": audiologist.get("audiologist_id"),
            "audiologist_name": audiologist.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Booth 1", "Booth 2", "Teleaudiology"]),
            "telehealth": appointment_type == "Follow-up" and random.choice([True, False]),
            "fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "clinic": clinic,
            "patient": patient,
            "audiologist": audiologist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring hearing aids", "Interpreter needed", "Quiet room requested", "First visit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Audiology Follow Up")
    def generate_audiology_follow_up(self, clinic=None, patient=None, audiologist=None, fitting=None, follow_up_date=None, status=None, overrides=None):
        """Generates a follow-up visit with satisfaction, adjustments, recommendations and next visit.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``audiologist`` (default ``None``): Optional audiologist value; the default or a generated value is used when omitted.
        - ``fitting`` (default ``None``): Optional existing hearing aid fitting record to link or reuse.
        - ``follow_up_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``follow_up_id``, ``follow_up_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``audiologist_id``, ``audiologist_name``, ``fitting_id``, ``date``, ``mode``, ``satisfaction_score``, ``comfort_score``, ``hearing_improvement``, ``hours_worn_per_day``, ``adjustments``, ``issues_reported``, ``recommendation``, ``next_follow_up_date``, ``clinic``, ``patient``, ``audiologist``, ``fitting``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Audiology Follow Up |
        """
        clinic = clinic or self.generate_audiology_clinic()
        patient = patient or self.generate_audiology_patient(clinic=clinic)
        audiologist = audiologist or self.generate_audiologist(clinic=clinic)
        fitting = fitting or self.generate_hearing_aid_fitting(clinic=clinic, patient=patient, audiologist=audiologist)
        day = date.fromisoformat(str(follow_up_date)) if follow_up_date else self._date_from_days(0)
        score = random.randint(1, 10)
        record = {
            "follow_up_id": f"auif_{secrets.token_hex(4)}",
            "follow_up_code": f"FU-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "audiologist_id": audiologist.get("audiologist_id"),
            "audiologist_name": audiologist.get("name"),
            "fitting_id": fitting.get("fitting_id"),
            "date": day.isoformat(),
            "mode": random.choice(["In person", "Telehealth", "Phone"]),
            "satisfaction_score": score,
            "comfort_score": random.randint(1, 10),
            "hearing_improvement": random.choice(["Much better", "Better", "Slightly better", "Unchanged", "Worse"]),
            "hours_worn_per_day": round(random.uniform(2, 14), 1),
            "adjustments": random.sample(["Volume increased", "Program adjusted", "New ear mould", "Tubing replaced", "Feedback fix", "None"], k=random.randint(1, 3)),
            "issues_reported": random.sample(["Wind noise", "Whistling", "Discomfort", "Battery drain", "Background noise", "None"], k=1),
            "recommendation": random.choice(["Continue current settings", "Another follow-up", "Reprogram", "Replacement", "Discharge"]),
            "next_follow_up_date": (day + timedelta(days=random.choice([14, 30, 60, 90]))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "audiologist": audiologist,
            "fitting": fitting,
            "status": status or random.choice(["scheduled", "completed", "completed", "completed", "missed", "rescheduled"]),
            "notes": random.choice(["", "Patient happy", "Fine tuning completed", "New programme added", "Continue trial"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hearing Aid Repair")
    def generate_hearing_aid_repair(self, clinic=None, hearing_aid=None, patient=None, repair_date=None, status=None, overrides=None):
        """Generates a hearing aid repair with issue, labor, parts, VAT, total and warranty.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``hearing_aid`` (default ``None``): Optional existing hearing aid record to link or reuse.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``repair_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_code``, ``clinic_id``, ``hearing_aid_id``, ``brand``, ``model``, ``patient_id``, ``patient_name``, ``date``, ``issue``, ``warranty_repair``, ``parts_replaced``, ``labor_cost``, ``parts_cost``, ``subtotal``, ``vat_amount``, ``total``, ``repair_days``, ``return_date``, ``loaner_provided``, ``clinic``, ``hearing_aid``, ``patient``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hearing Aid Repair |
        """
        clinic = clinic or self.generate_audiology_clinic()
        hearing_aid = hearing_aid or self.generate_hearing_aid(clinic=clinic)
        patient = patient or self.generate_audiology_patient(clinic=clinic)
        day = date.fromisoformat(str(repair_date)) if repair_date else self._date_from_days(0)
        labor = round(random.uniform(50, 350), 2)
        parts = round(random.uniform(0, 900), 2)
        subtotal = round(labor + parts, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "repair_id": f"auri_{secrets.token_hex(4)}",
            "repair_code": f"REP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "hearing_aid_id": hearing_aid.get("hearing_aid_id"),
            "brand": hearing_aid.get("brand"),
            "model": hearing_aid.get("model"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "date": day.isoformat(),
            "issue": random.choice(["No sound", "Whistling feedback", "Battery drain", "Cracked shell", "Blocked receiver", "Microphone failure", "Charging failure", "Water damage"]),
            "warranty_repair": random.choice([True, True, False]),
            "parts_replaced": random.sample(["Receiver", "Microphone", "Shell", "Tubing", "Ear hook", "Battery door", "Charger"], k=random.randint(0, 3)),
            "labor_cost": labor,
            "parts_cost": parts,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "repair_days": random.choice([1, 2, 3, 5, 7, 10]),
            "return_date": (day + timedelta(days=random.choice([1, 2, 3, 5, 7, 10]))).isoformat(),
            "loaner_provided": random.choice([True, False]),
            "clinic": clinic,
            "hearing_aid": hearing_aid,
            "patient": patient,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["received", "diagnosed", "repairing", "completed", "completed", "returned", "unrepairable"]),
            "notes": random.choice(["", "Cleaned and tested", "Parts ordered", "Loaner issued", "Customer contacted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Audiology Clinic Invoice")
    def generate_audiology_clinic_invoice(self, clinic=None, hearing_test=None, fitting=None, appointment=None, repair=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled audiology invoice from hearing tests, fittings, appointments and repairs.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``hearing_test`` (default ``None``): Optional hearing test value; the default or a generated value is used when omitted.
        - ``fitting`` (default ``None``): Optional existing hearing aid fitting record to link or reuse.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``repair`` (default ``None``): Optional repair value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Audiology Clinic Invoice |
        """
        clinic = clinic or self.generate_audiology_clinic()
        items = []
        if hearing_test:
            items.append({"description": f"{hearing_test.get('test_type', 'Hearing test')}", "quantity": 1, "unit_price": float(hearing_test.get("cost", 0.0))})
        if fitting:
            items.append({"description": f"{fitting.get('brand', '')} hearing aid x {fitting.get('units', 1)}", "quantity": 1, "unit_price": float(fitting.get("subtotal", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if repair:
            items.append({"description": f"Hearing aid repair: {repair.get('issue', 'repair')}", "quantity": 1, "unit_price": float(repair.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Audiology consultation", "quantity": 1, "unit_price": 300.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"aui_{secrets.token_hex(4)}",
            "invoice_number": f"INV-AUD-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Insurance claim ready", "Hearing aid fitting included", "Repair warranty applied"]),
        }
        return self._merge_overrides(record, overrides)
