import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FertilityClinicDataGenerator:
    """
    Robot Framework library for fertility-clinic test data: clinics, specialists,
    patients, consultations, diagnostic tests, treatment cycles, medications,
    ultrasounds, embryo transfers and invoices.

    Generators are dynamic, derive risk and outcome metrics, cycle and
    medication costs, ultrasound and transfer totals and invoice totals from
    linked records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${clinic}= | Generate Fertility Clinic | city=Riyadh |
    | ${cycle}= | Generate Fertility Treatment Cycle | treatment=IVF |
    | ${test}= | Generate Fertility Diagnostic Test | test_name=Semen Analysis |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Infertility", "PCOS", "Endometriosis", "Low Sperm Count", "Blocked Fallopian Tubes", "Ovulation Disorder", "Recurrent Miscarriage", "Age-Related Fertility", "Unexplained Infertility", "Hormonal Imbalance", "Fibroids", "Thyroid Disorder"]
    TREATMENTS = ["IVF", "IUI", "ICSI", "Egg Freezing", "Embryo Freezing", "Fertility Assessment", "Ovulation Induction", "Semen Analysis", "Genetic Screening", "Donor Program", "Surrogacy Consultation", "Fertility Preservation"]
    MEDICATIONS = ["Gonal-F 300 IU", "Menopur 150 IU", "Cetrotide 0.25mg", "Ovitrelle 250mcg", "Progesterone 400mg", "Estradiol 2mg", "Letrozole 2.5mg", "Clomiphene 50mg"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Hope Fertility Clinic", "New Life Center", "Al Noor Fertility", "Family Beginnings", "Bloom Fertility", "Genesis Clinic", "Sunrise Fertility", "Crescent Fertility"]

    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self, dt): return dt.isoformat().replace("+00:00", "Z")
    @staticmethod
    def _person(): return f"{random.choice(FertilityClinicDataGenerator.FIRST_NAMES)} {random.choice(FertilityClinicDataGenerator.LAST_NAMES)}"
    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self, days_from_now):
        return self._now().date() + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Fertility Conditions")
    def get_fertility_conditions(self):
        """Returns supported fertility conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fertility Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Fertility Treatments")
    def get_fertility_treatments(self):
        """Returns supported fertility treatments and services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fertility Treatments |
        """
        return list(self.TREATMENTS)

    @keyword("Generate Fertility Clinic")
    def generate_fertility_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a fertility clinic with labs, specialists, services, certifications, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``specialists_count``, ``consultation_rooms``, ``ultrasound_rooms``, ``ivf_lab``, ``andrology_lab``, ``cryostorage``, ``operating_rooms``, ``conditions_treated``, ``treatments``, ``genetic_testing``, ``egg_freezing``, ``donor_program``, ``counseling_service``, ``telehealth``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``ultrasound_price``, ``semen_analysis_price``, ``ivf_cycle_from``, ``iui_cycle_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"ferc_{secrets.token_hex(4)}", "clinic_code": f"FER-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name, "medical_director": self._person(), "clinic_manager": self._person(), "city": city,
            "district": random.choice(self.DISTRICTS), "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}", "email": f"care_{secrets.token_hex(3)}@fertilityclinic.example.sa",
            "website": f"https://www.fertility_{secrets.token_hex(2)}.example.sa",
            "specialists_count": random.randint(1, 14), "consultation_rooms": random.randint(2, 14), "ultrasound_rooms": random.randint(1, 8),
            "ivf_lab": random.choice([True, True, False]), "andrology_lab": random.choice([True, True, False]), "cryostorage": random.choice([True, True, False]),
            "operating_rooms": random.randint(0, 5), "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(5, 10)),
            "treatments": random.sample(self.TREATMENTS, k=random.randint(6, 10)), "genetic_testing": random.choice([True, True, False]),
            "egg_freezing": random.choice([True, True, False]), "donor_program": random.choice([True, False]),
            "counseling_service": random.choice([True, True, False]), "telehealth": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]), "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "consultation_fee": round(random.uniform(250, 750), 2), "follow_up_fee": round(random.uniform(120, 350), 2),
            "ultrasound_price": round(random.uniform(200, 550), 2), "semen_analysis_price": round(random.uniform(150, 450), 2),
            "ivf_cycle_from": round(random.uniform(18000, 42000), 2), "iui_cycle_from": round(random.uniform(3500, 9000), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(10, 100), "rating": round(random.uniform(4.0, 4.9), 1), "reviews_count": random.randint(10, 1200),
            "currency": "SAR", "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "IVF lab on site", "Genetic testing", "Cryostorage available", "Counseling included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Specialist")
    def generate_fertility_specialist(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a fertility specialist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``specialist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``cycles_completed``, ``success_rate_percent``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Specialist |
        """
        clinic = clinic or self.generate_fertility_clinic()
        name = name or self._person()
        record = {
            "specialist_id": f"ferd_{secrets.token_hex(4)}", "doctor_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"), "clinic_name": clinic.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@doctor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["IVF", "Reproductive Endocrinology", "Male Infertility", "IUI", "Egg Freezing", "Fertility Preservation", "Endometriosis", "Recurrent Pregnancy Loss", "Andrology"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Saudi Board", "Arab Board", "Reproductive Medicine Fellowship", "ESHRE Certification", "Andrology Fellowship", "First Aid", "Genetic Counseling"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 30), "cycles_completed": random.randint(50, 4000), "success_rate_percent": round(random.uniform(28, 58), 1),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "consultation_fee": float(clinic.get("consultation_fee", 350.0)), "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "IVF specialist", "Male infertility", "Bilingual", "Budapest protocol"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Patient")
    def generate_fertility_patient(self, clinic=None, name=None, condition=None, age=None, status=None, overrides=None):
        """Generates a patient profile with condition, age, partner, history, risk profile and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``age`` (default ``None``): Optional age in years.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``years_trying``, ``partner_name``, ``partner_age``, ``previous_pregnancies``, ``previous_cycles``, ``pcos``, ``endometriosis``, ``male_factor``, ``amh_ng_ml``, ``fsh_iu_l``, ``bmi``, ``smoker``, ``insurance_provider``, ``allocated_budget``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Patient |
        """
        clinic = clinic or self.generate_fertility_clinic()
        name = name or self._person()
        condition = condition or random.choice(self.CONDITIONS)
        patient_age = int(age) if age is not None else random.randint(22, 45)
        record = {
            "patient_id": f"ferp_{secrets.token_hex(4)}", "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"), "clinic_name": clinic.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age": patient_age, "gender": random.choice(["Female", "Female", "Male"]), "primary_condition": condition,
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)), "years_trying": random.randint(1, 12),
            "partner_name": self._person(), "partner_age": random.randint(25, 55), "previous_pregnancies": random.randint(0, 5),
            "previous_cycles": random.choice([0, 0, 0, 1, 2, 3, 4]), "pcos": random.choice([True, False]),
            "endometriosis": random.choice([True, False]), "male_factor": random.choice([True, False]),
            "amh_ng_ml": round(random.uniform(0.5, 6.5), 2), "fsh_iu_l": round(random.uniform(4.0, 18.0), 1),
            "bmi": round(random.uniform(18.5, 35.0), 1), "smoker": random.choice([True, False]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "allocated_budget": round(random.uniform(5000, 60000), 2),
            "clinic": clinic, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["new", "active", "active", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "First consultation", "Needs partner testing", "IVF discussion", "High AMH"]),
        }
        if patient_age >= 38: record["age_factor"] = "Advanced"
        elif patient_age >= 35: record["age_factor"] = "Moderate"
        else: record["age_factor"] = "Normal"
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Consultation")
    def generate_fertility_consultation(self, clinic=None, patient=None, specialist=None, condition=None, consultation_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a consultation with diagnosis, recommendations, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``date``, ``start_time``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``recommended_treatment``, ``treatment_urgency``, ``cycle_start_weeks``, ``counseling_required``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Consultation |
        """
        clinic = clinic or self.generate_fertility_clinic()
        patient = patient or self.generate_fertility_patient(clinic=clinic)
        specialist = specialist or self.generate_fertility_specialist(clinic=clinic)
        condition = condition or patient.get("primary_condition") or random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([20, 30, 45, 60])
        fee = float(specialist.get("consultation_fee", clinic.get("consultation_fee", 350.0)))
        vat = round(fee * 0.15, 2)
        record = {
            "consultation_id": f"ferc2_{secrets.token_hex(4)}", "consultation_code": f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"), "patient_id": patient.get("patient_id"), "patient_name": patient.get("name"),
            "specialist_id": specialist.get("specialist_id"), "specialist_name": specialist.get("name"), "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"]),
            "duration_minutes": duration, "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Suspected " + str(condition), "Unexplained infertility"]),
            "recommended_tests": random.sample(["AMH", "FSH", "Semen Analysis", "Ultrasound", "HSG", "Genetic Screening", "Hormone Panel"], k=random.randint(1, 4)),
            "recommended_treatment": random.choice(["Observation", "IUI", "IVF", "ICSI", "Ovulation Induction", "Egg Freezing", "Lifestyle Changes"]),
            "treatment_urgency": random.choice(["Routine", "Routine", "Soon", "Urgent"]),
            "cycle_start_weeks": random.choice([1, 2, 4, 6]),
            "counseling_required": random.choice([True, True, False]),
            "follow_up_weeks": random.choice([2, 4, 6, 8]),
            "next_follow_up_date": (day + timedelta(weeks=random.choice([2, 4, 6, 8]))).isoformat(),
            "fee": fee, "vat_percent": 15.0, "vat_amount": vat, "total": round(fee + vat, 2),
            "clinic": clinic, "patient": patient, "specialist": specialist, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Testing ordered", "Partner included", "IVF explained", "Follow-up booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Diagnostic Test")
    def generate_fertility_diagnostic_test(self, clinic=None, patient=None, specialist=None, test_name=None, test_date=None, status=None, overrides=None):
        """Generates a fertility diagnostic test with results, result status, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``result_status``, ``abnormal``, ``partner_tested``, ``technician_name``, ``report_ready``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Diagnostic Test |
        """
        clinic = clinic or self.generate_fertility_clinic()
        patient = patient or self.generate_fertility_patient(clinic=clinic)
        specialist = specialist or self.generate_fertility_specialist(clinic=clinic)
        test_name = test_name or random.choice(["AMH", "FSH", "LH", "Estradiol", "Progesterone", "Semen Analysis", "Ultrasound", "HSG", "Thyroid Panel", "Genetic Screening"])
        day = date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0)
        base = float(clinic.get("semen_analysis_price", 250.0)) if test_name == "Semen Analysis" else float(clinic.get("ultrasound_price", 300.0))
        if test_name == "Genetic Screening": base = round(base * 3.0, 2)
        cost = round(base, 2)
        vat = round(cost * 0.15, 2)
        value = round(random.uniform(1.0, 6.0), 2)
        record = {
            "test_id": f"fert_{secrets.token_hex(4)}", "test_code": f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"), "patient_id": patient.get("patient_id"), "patient_name": patient.get("name"),
            "specialist_id": specialist.get("specialist_id"), "specialist_name": specialist.get("name"), "test_name": test_name,
            "date": day.isoformat(), "value": value, "unit": random.choice(["ng/mL", "IU/L", "pg/mL", "million/mL", "mm", "mL"]),
            "reference_range": random.choice(["1.0-4.0", "2.0-8.0", "20-40", "0-4", "4-10"]),
            "result_status": random.choice(["Normal", "Normal", "Low", "High", "Borderline"]),
            "abnormal": random.choice([False, False, True]), "partner_tested": random.choice([True, False]),
            "technician_name": self._person(), "report_ready": random.choice([True, True, False]),
            "cost": cost, "vat_percent": 15.0, "vat_amount": vat, "total": round(cost + vat, 2),
            "clinic": clinic, "patient": patient, "specialist": specialist, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["ordered", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Report sent to doctor", "Repeat in 2 weeks", "Partner results attached", "Reviewed in consultation"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Treatment Cycle")
    def generate_fertility_treatment_cycle(self, clinic=None, patient=None, specialist=None, treatment=None, start_date=None, eggs_retrieved=None, embryos_created=None, transfer_date=None, status=None, overrides=None):
        """Generates a treatment cycle with dates, resolved embryo count, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``treatment`` (default ``None``): Optional treatment dictionary used to link follow-up or invoice fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``eggs_retrieved`` (default ``None``): Optional eggs retrieved value; the default or a generated value is used when omitted.
        - ``embryos_created`` (default ``None``): Optional embryos created value; the default or a generated value is used when omitted.
        - ``transfer_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``cycle_id``, ``cycle_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``treatment``, ``protocol``, ``start_date``, ``egg_retrieval_date``, ``transfer_date``, ``cycle_days``, ``eggs_retrieved``, ``embryos_created``, ``embryos_frozen``, ``fertilization_method``, ``genetic_screening``, ``freeze_all``, ``cost``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Treatment Cycle |
        """
        clinic = clinic or self.generate_fertility_clinic()
        patient = patient or self.generate_fertility_patient(clinic=clinic)
        specialist = specialist or self.generate_fertility_specialist(clinic=clinic)
        treatment = treatment or random.choice(["IVF", "IUI", "ICSI", "Egg Freezing", "Embryo Freezing", "Fertility Preservation"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        eggs = int(eggs_retrieved) if eggs_retrieved is not None else random.randint(3, 20)
        embryos = int(embryos_created) if embryos_created is not None else max(0, int(eggs * random.uniform(0.35, 0.8)))
        base = float(clinic.get("iui_cycle_from", 5000.0)) if treatment == "IUI" else float(clinic.get("ivf_cycle_from", 24000.0))
        cost = round(base * random.uniform(0.85, 1.25), 2)
        discount_pct = 10 if treatment in ("IVF", "ICSI") else 0
        discount = round(cost * discount_pct / 100.0, 2)
        vat = round((cost - discount) * 0.15, 2)
        tdate = date.fromisoformat(str(transfer_date)) if transfer_date else day + timedelta(days=random.randint(16, 24))
        record = {
            "cycle_id": f"fercy_{secrets.token_hex(4)}", "cycle_code": f"CYC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"), "patient_id": patient.get("patient_id"), "patient_name": patient.get("name"),
            "specialist_id": specialist.get("specialist_id"), "specialist_name": specialist.get("name"), "treatment": treatment,
            "protocol": random.choice(["Antagonist", "Long Agonist", "Short Flare", "Natural Cycle", "Modified Natural", "Mini IVF"]),
            "start_date": day.isoformat(), "egg_retrieval_date": (day + timedelta(days=12)).isoformat(),
            "transfer_date": tdate.isoformat(), "cycle_days": (tdate - day).days,
            "eggs_retrieved": eggs, "embryos_created": embryos, "embryos_frozen": max(0, embryos - random.choice([0, 1, 1, 2])),
            "fertilization_method": random.choice(["IVF", "ICSI", "Split IVF/ICSI", "Donor"]),
            "genetic_screening": random.choice([True, False]), "freeze_all": treatment in ("Egg Freezing", "Embryo Freezing", "Fertility Preservation"),
            "cost": cost, "discount_percent": discount_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(cost - discount + vat, 2),
            "clinic": clinic, "patient": patient, "specialist": specialist, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["planned", "stimulating", "retrieval", "lab", "transfer", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Good response", "Freeze all", "ICSI performed", "Transfer completed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Medication")
    def generate_fertility_medication(self, clinic=None, patient=None, specialist=None, medication_name=None, start_date=None, days=None, quantity=None, status=None, overrides=None):
        """Generates a fertility medication order with dosage, days, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``medication_name`` (default ``None``): Optional medication name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``medication_id``, ``order_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``medication_name``, ``dosage``, ``route``, ``frequency``, ``start_date``, ``days``, ``end_date``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``storage``, ``injection_training_given``, ``delivered``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Medication |
        """
        clinic = clinic or self.generate_fertility_clinic()
        patient = patient or self.generate_fertility_patient(clinic=clinic)
        specialist = specialist or self.generate_fertility_specialist(clinic=clinic)
        medication_name = medication_name or random.choice(self.MEDICATIONS)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(days) if days is not None else random.choice([5, 8, 10, 12, 14, 21])
        qty = int(quantity) if quantity is not None else random.randint(1, 20)
        unit_price = round(random.uniform(80, 650), 2)
        cost = round(unit_price * qty, 2)
        vat = round(cost * 0.15, 2)
        record = {
            "medication_id": f"ferm_{secrets.token_hex(4)}", "order_code": f"MED-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"), "patient_id": patient.get("patient_id"), "patient_name": patient.get("name"),
            "specialist_id": specialist.get("specialist_id"), "specialist_name": specialist.get("name"), "medication_name": medication_name,
            "dosage": random.choice(["75 IU", "150 IU", "300 IU", "0.25 mg", "250 mcg", "2 mg", "2.5 mg", "50 mg"]),
            "route": random.choice(["Subcutaneous", "Intramuscular", "Oral", "Vaginal"]), "frequency": random.choice(["Once daily", "Twice daily", "Single dose", "Every other day"]),
            "start_date": day.isoformat(), "days": duration, "end_date": (day + timedelta(days=duration)).isoformat(),
            "quantity": qty, "unit_price": unit_price, "cost": cost, "vat_percent": 15.0, "vat_amount": vat, "total": round(cost + vat, 2),
            "storage": random.choice(["Room temperature", "Refrigerated 2-8C", "Protect from light"]),
            "injection_training_given": random.choice([True, True, False]), "delivered": random.choice([True, True, False]),
            "clinic": clinic, "patient": patient, "specialist": specialist, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["prescribed", "prescribed", "ordered", "dispensed", "in_use", "completed", "cancelled"]),
            "notes": random.choice(["", "Injection training given", "Keep refrigerated", "Refill requested", "Partner trained"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Ultrasound")
    def generate_fertility_ultrasound(self, clinic=None, patient=None, specialist=None, scan_date=None, follicles_count=None, lining_mm=None, status=None, overrides=None):
        """Generates a fertility ultrasound with follicle counts, lining thickness, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``scan_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``follicles_count`` (default ``None``): Optional number of follicles items; randomized when omitted.
        - ``lining_mm`` (default ``None``): Optional lining mm value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ultrasound_id``, ``scan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``date``, ``scan_type``, ``cycle_day``, ``follicles_count``, ``follicle_sizes_mm``, ``largest_follicle_mm``, ``lining_mm``, ``ovaries``, ``fluid``, ``ready_for_trigger``, ``trigger_recommended``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Ultrasound |
        """
        clinic = clinic or self.generate_fertility_clinic()
        patient = patient or self.generate_fertility_patient(clinic=clinic)
        specialist = specialist or self.generate_fertility_specialist(clinic=clinic)
        day = date.fromisoformat(str(scan_date)) if scan_date else self._date_from_days(0)
        follicles = int(follicles_count) if follicles_count is not None else random.randint(2, 22)
        lining = float(lining_mm) if lining_mm is not None else round(random.uniform(4.0, 13.0), 1)
        base = float(clinic.get("ultrasound_price", 300.0))
        cost = round(base, 2)
        vat = round(cost * 0.15, 2)
        record = {
            "ultrasound_id": f"feru_{secrets.token_hex(4)}", "scan_code": f"US-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"), "patient_id": patient.get("patient_id"), "patient_name": patient.get("name"),
            "specialist_id": specialist.get("specialist_id"), "specialist_name": specialist.get("name"), "date": day.isoformat(),
            "scan_type": random.choice(["Follicle Tracking", "Baseline Scan", "Lining Scan", "Pregnancy Scan", "Ovarian Scan"]),
            "cycle_day": random.randint(2, 14), "follicles_count": follicles,
            "follicle_sizes_mm": sorted([round(random.uniform(8.0, 22.0), 1) for _ in range(min(follicles, 8))]),
            "largest_follicle_mm": round(random.uniform(8.0, 22.0), 1), "lining_mm": lining,
            "ovaries": random.choice(["Normal", "Normal", "Polycystic", "Enlarged", "Small"]), "fluid": random.choice(["None", "None", "Minimal"]),
            "ready_for_trigger": follicles >= 3 and lining >= 7.0, "trigger_recommended": follicles >= 10,
            "cost": cost, "vat_percent": 15.0, "vat_amount": vat, "total": round(cost + vat, 2),
            "clinic": clinic, "patient": patient, "specialist": specialist, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "completed", "completed", "completed", "reviewed"]),
            "notes": random.choice(["", "Good follicle growth", "Trigger advised", "Rescan in 2 days", "Lining improved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Embryo Transfer")
    def generate_fertility_embryo_transfer(self, clinic=None, patient=None, specialist=None, transfer_date=None, embryos_transferred=None, grade=None, status=None, overrides=None):
        """Generates an embryo transfer with embryo count, grade, procedure cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``transfer_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``embryos_transferred`` (default ``None``): Optional embryos transferred value; the default or a generated value is used when omitted.
        - ``grade`` (default ``None``): Optional grade value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``transfer_id``, ``transfer_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``date``, ``start_time``, ``embryos_transferred``, ``embryo_grade``, ``transfer_type``, ``embryo_day``, ``assisted_hatching``, ``ultrasound_guided``, ``bed_rest_minutes``, ``difficulty``, ``pregnancy_test_date``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Embryo Transfer |
        """
        clinic = clinic or self.generate_fertility_clinic()
        patient = patient or self.generate_fertility_patient(clinic=clinic)
        specialist = specialist or self.generate_fertility_specialist(clinic=clinic)
        day = date.fromisoformat(str(transfer_date)) if transfer_date else self._date_from_days(0)
        embryos = int(embryos_transferred) if embryos_transferred is not None else random.choice([1, 1, 2])
        grade = grade or random.choice(["4AA", "4AB", "4BB", "3AA", "3AB", "5AA", "Blastocyst"])
        cost = round(random.uniform(2200, 4800), 2)
        vat = round(cost * 0.15, 2)
        record = {
            "transfer_id": f"fert2_{secrets.token_hex(4)}", "transfer_code": f"ET-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"), "patient_id": patient.get("patient_id"), "patient_name": patient.get("name"),
            "specialist_id": specialist.get("specialist_id"), "specialist_name": specialist.get("name"), "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "13:00", "14:00"]),
            "embryos_transferred": embryos, "embryo_grade": grade, "transfer_type": random.choice(["Fresh", "Frozen"]),
            "embryo_day": random.choice([3, 5, 5, 6]), "assisted_hatching": random.choice([True, False]),
            "ultrasound_guided": True, "bed_rest_minutes": random.choice([15, 20, 30, 45]),
            "difficulty": random.choice(["Easy", "Easy", "Moderate"]), "pregnancy_test_date": (day + timedelta(days=12)).isoformat(),
            "cost": cost, "vat_percent": 15.0, "vat_amount": vat, "total": round(cost + vat, 2),
            "clinic": clinic, "patient": patient, "specialist": specialist, "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Procedure smooth", "Frozen embryo used", "Follow-up beta test booked", "Patient comfortable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fertility Clinic Invoice")
    def generate_fertility_clinic_invoice(self, clinic=None, consultation=None, diagnostic_test=None, treatment_cycle=None, medication=None, ultrasound=None, embryo_transfer=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled fertility invoice from consultations, tests, cycles, medications, ultrasounds and transfers.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``diagnostic_test`` (default ``None``): Optional diagnostic test value; the default or a generated value is used when omitted.
        - ``treatment_cycle`` (default ``None``): Optional treatment cycle value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``ultrasound`` (default ``None``): Optional ultrasound value; the default or a generated value is used when omitted.
        - ``embryo_transfer`` (default ``None``): Optional embryo transfer value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fertility Clinic Invoice |
        """
        clinic = clinic or self.generate_fertility_clinic()
        items = []
        if consultation:
            items.append({"description": f"Consultation: {consultation.get('condition', '')}", "quantity": 1, "unit_price": float(consultation.get("fee", 0.0))})
        if diagnostic_test:
            items.append({"description": f"Diagnostic test: {diagnostic_test.get('test_name', '')}", "quantity": 1, "unit_price": float(diagnostic_test.get("cost", 0.0))})
        if treatment_cycle:
            items.append({"description": f"Treatment cycle: {treatment_cycle.get('treatment', '')}", "quantity": 1, "unit_price": float(treatment_cycle.get("cost", 0.0))})
        if medication:
            items.append({"description": f"Medication: {medication.get('medication_name', '')}", "quantity": 1, "unit_price": float(medication.get("cost", 0.0))})
        if ultrasound:
            items.append({"description": f"Ultrasound: {ultrasound.get('scan_type', '')}", "quantity": 1, "unit_price": float(ultrasound.get("cost", 0.0))})
        if embryo_transfer:
            items.append({"description": f"Embryo transfer ({embryo_transfer.get('embryos_transferred', 0)} embryo(s))", "quantity": 1, "unit_price": float(embryo_transfer.get("cost", 0.0))})
        if not items:
            items.append({"description": "Fertility consultation", "quantity": 1, "unit_price": float(clinic.get("consultation_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"feri_{secrets.token_hex(4)}", "invoice_number": f"INV-FER-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"), "clinic_name": clinic.get("name"), "line_items": items, "subtotal": subtotal,
            "discount_percent": extra_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2), "currency": clinic.get("currency", "SAR"),
            "issued_at": self._iso(self._now()), "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "insurance_covered_percent": random.choice([0, 20, 40, 60, 80]), "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Insurance", "Cash"]),
            "clinic": clinic, "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Insurance claim ready", "Cycle included", "Medication included"]),
        }
        return self._merge_overrides(record, overrides)
