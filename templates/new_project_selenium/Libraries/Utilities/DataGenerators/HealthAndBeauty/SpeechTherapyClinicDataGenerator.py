import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SpeechTherapyClinicDataGenerator:
    """
    Robot Framework library for speech-therapy test data: clinics, therapists,
    patients, assessments, therapy sessions, treatment plans, appointments,
    progress reports, exercise programs and invoices.

    Generators are dynamic, derive assessment severity, fee totals and review
    schedules from linked records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Speech Therapy Clinic | city=Riyadh |
    | ${assessment}= | Generate Speech Assessment | condition="Speech Delay" |
    | ${session}= | Generate Speech Therapy Session | duration_minutes=45 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Speech Delay", "Articulation Disorder", "Stuttering", "Language Delay", "Dyslexia", "Autism Communication", "Voice Disorder", "Swallowing Disorder", "Aphasia", "Hearing-Related Speech", "Social Communication", "Fluency"]
    METHODS = ["Play-Based Therapy", "Articulation Therapy", "Language Intervention", "Fluency Shaping", "Augmentative Communication", "Oral Motor Therapy", "Phonological Awareness", "Social Skills Group", "Voice Therapy", "Swallowing Therapy"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLINIC_NAMES = ["Speech Care Clinic", "Talk Well Center", "Clear Voice", "Language Bridge", "Speak Up Clinic", "Al Noor Speech", "Voice & Word", "Bright Speech"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SpeechTherapyClinicDataGenerator.FIRST_NAMES)} {random.choice(SpeechTherapyClinicDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Speech Therapy Conditions")
    def get_speech_therapy_conditions(self):
        """Returns supported speech and language conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Speech Therapy Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Speech Therapy Methods")
    def get_speech_therapy_methods(self):
        """Returns supported speech therapy methods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Speech Therapy Methods |
        """
        return list(self.METHODS)

    @keyword("Generate Speech Therapy Clinic")
    def generate_speech_therapy_clinic(self, name=None, city=None, status=None, overrides=None):
        """Generates a speech-therapy clinic with rooms, therapists, services, equipment, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``therapists_count``, ``therapy_rooms``, ``conditions_treated``, ``methods``, ``pediatric_service``, ``adult_service``, ``autism_program``, ``stuttering_program``, ``voice_lab``, ``swallowing_service``, ``group_sessions``, ``telehealth``, ``hearing_screening``, ``parent_training``, ``wheelchair_accessible``, ``insurance_accepted``, ``accepted_insurers``, ``assessment_fee``, ``session_fee``, ``follow_up_fee``, ``package_price_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Clinic |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLINIC_NAMES)} {city}"
        record = {
            "clinic_id": f"stc_{secrets.token_hex(4)}",
            "clinic_code": f"STC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "medical_director": self._person(),
            "clinic_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@speechclinic.example.sa",
            "website": f"https://www.speech_{secrets.token_hex(2)}.example.sa",
            "therapists_count": random.randint(1, 16),
            "therapy_rooms": random.randint(2, 14),
            "conditions_treated": random.sample(self.CONDITIONS, k=random.randint(6, 10)),
            "methods": random.sample(self.METHODS, k=random.randint(5, 9)),
            "pediatric_service": random.choice([True, True, False]),
            "adult_service": random.choice([True, True, False]),
            "autism_program": random.choice([True, True, False]),
            "stuttering_program": random.choice([True, False]),
            "voice_lab": random.choice([True, False]),
            "swallowing_service": random.choice([True, False]),
            "group_sessions": random.choice([True, True, False]),
            "telehealth": random.choice([True, True, False]),
            "hearing_screening": random.choice([True, False]),
            "parent_training": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "insurance_accepted": random.choice([True, True, False]),
            "accepted_insurers": random.sample(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Saudi Enaya"], k=random.randint(1, 4)),
            "assessment_fee": round(random.uniform(250, 700), 2),
            "session_fee": round(random.uniform(180, 550), 2),
            "follow_up_fee": round(random.uniform(100, 280), 2),
            "package_price_from": round(random.uniform(1000, 3500), 2),
            "opening_hours": random.choice(["08:00-20:00", "09:00-21:00", "08:30-18:00", "Sunday-Thursday 09:00-19:00"]),
            "staff_count": random.randint(5, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1000),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Autism program", "Parent training", "Telehealth available", "Pediatric speech therapy"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapist")
    def generate_speech_therapist(self, clinic=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a speech therapist with specialty, certifications, languages, experience and rating.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``therapist_id``, ``therapist_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``years_experience``, ``languages``, ``patients_treated``, ``sessions_conducted``, ``consultation_fee``, ``rating``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapist |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        name = name or self._person()
        record = {
            "therapist_id": f"sth_{secrets.token_hex(4)}",
            "therapist_code": f"DR-{random.randint(10000, 99999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@therapist.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Pediatric Speech", "Autism Communication", "Fluency", "Articulation", "Language Disorders", "Voice", "Swallowing", "Aphasia", "Dyslexia"]),
            "license_number": f"MED-{random.randint(10000, 99999)}",
            "certifications": random.sample(["CCC-SLP", "Hanen Certified", "PROMPT Trained", "PECS", "Fluency Specialist", "Voice Therapy", "Swallowing Specialist", "First Aid"], k=random.randint(1, 4)),
            "years_experience": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "patients_treated": random.randint(30, 2500),
            "sessions_conducted": random.randint(100, 9000),
            "consultation_fee": float(clinic.get("assessment_fee", 350.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "clinic": clinic,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Autism specialist", "Bilingual", "Fluency expert", "Parent coaching"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Patient")
    def generate_speech_therapy_patient(self, clinic=None, name=None, age_group=None, status=None, overrides=None):
        """Generates a patient profile with conditions, age, communication level, referral and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``age_group`` (default ``None``): Optional age group value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age_group``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``communication_level``, ``languages``, ``hearing_test_done``, ``previous_therapy``, ``school_or_work``, ``referral_source``, ``insurance_provider``, ``preferred_language``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Patient |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        name = name or self._person()
        record = {
            "patient_id": f"stp_{secrets.token_hex(4)}",
            "patient_code": f"PAT-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@patient.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "age_group": age_group or random.choice(["Toddler", "Child", "Teen", "Adult", "Senior"]),
            "age": random.randint(2, 75),
            "gender": random.choice(["Male", "Female"]),
            "primary_condition": random.choice(self.CONDITIONS),
            "conditions": random.sample(self.CONDITIONS, k=random.randint(1, 3)),
            "communication_level": random.choice(["Non-verbal", "Single words", "Short phrases", "Conversational", "Fluent"]),
            "languages": random.sample(["Arabic", "English", "Bilingual", "French"], k=random.randint(1, 3)),
            "hearing_test_done": random.choice([True, True, False]),
            "previous_therapy": random.choice(["None", "School therapy", "Private clinic", "Hospital", "Early intervention"]),
            "school_or_work": random.choice(["Nursery", "School", "University", "Employed", "Homemaker", "Retired"]),
            "referral_source": random.choice(["Self", "Pediatrician", "ENT", "School", "Neurologist", "Insurance", "Family"]),
            "insurance_provider": random.choice(["Bupa", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Self-pay"]),
            "preferred_language": random.choice(["Arabic", "English", "Bilingual"]),
            "clinic": clinic,
            "status": status or random.choice(["new", "active", "active", "scheduled", "in_treatment", "follow_up", "discharged"]),
            "notes": random.choice(["", "First assessment", "Parent involved", "School reports attached", "Needs bilingual therapist"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Assessment")
    def generate_speech_assessment(self, clinic=None, patient=None, therapist=None, condition=None, assessment_date=None, status=None, overrides=None):
        """Generates a speech assessment with domain scores, overall score, severity, diagnosis and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``date``, ``condition``, ``diagnosis``, ``articulation_score``, ``language_score``, ``fluency_score``, ``voice_score``, ``social_communication_score``, ``overall_score``, ``severity``, ``recommended_method``, ``recommended_sessions_per_week``, ``recommended_duration_weeks``, ``parent_training_recommended``, ``hearing_referral``, ``medical_referral``, ``fee``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Assessment |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        patient = patient or self.generate_speech_therapy_patient(clinic=clinic)
        therapist = therapist or self.generate_speech_therapist(clinic=clinic)
        condition = condition or patient.get("primary_condition") or random.choice(self.CONDITIONS)
        day = date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0)
        articulation = random.randint(30, 100)
        language = random.randint(30, 100)
        fluency = random.randint(35, 100)
        voice = random.randint(40, 100)
        social = random.randint(30, 100)
        overall = round((articulation + language + fluency + voice + social) / 5.0, 1)
        severity = "Mild" if overall >= 80 else ("Moderate" if overall >= 60 else ("Severe" if overall >= 40 else "Profound"))
        fee = float(therapist.get("consultation_fee", clinic.get("assessment_fee", 350.0)))
        record = {
            "assessment_id": f"sta_{secrets.token_hex(4)}",
            "assessment_code": f"ASM-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "date": day.isoformat(),
            "condition": condition,
            "diagnosis": random.choice(["Confirmed " + str(condition), condition, "Possible " + str(condition), "Mild " + str(condition)]),
            "articulation_score": articulation,
            "language_score": language,
            "fluency_score": fluency,
            "voice_score": voice,
            "social_communication_score": social,
            "overall_score": overall,
            "severity": severity,
            "recommended_method": random.choice(clinic.get("methods", self.METHODS)),
            "recommended_sessions_per_week": random.choice([1, 2, 3]),
            "recommended_duration_weeks": random.choice([6, 8, 12, 16, 24]),
            "parent_training_recommended": random.choice([True, True, False]),
            "hearing_referral": random.choice([False, False, True]),
            "medical_referral": random.choice([False, False, True]),
            "fee": fee,
            "clinic": clinic,
            "patient": patient,
            "therapist": therapist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Parent educated", "School report requested", "Therapy plan recommended", "Follow-up in 2 weeks"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Session")
    def generate_speech_therapy_session(self, clinic=None, patient=None, therapist=None, method=None, session_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a therapy session with method, schedule, goals, progress rating, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``method``, ``date``, ``start_time``, ``duration_minutes``, ``room``, ``target_skills``, ``activities``, ``progress_rating``, ``tasks_completed``, ``homework_assigned``, ``parent_present``, ``cost``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Session |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        patient = patient or self.generate_speech_therapy_patient(clinic=clinic)
        therapist = therapist or self.generate_speech_therapist(clinic=clinic)
        method = method or random.choice(clinic.get("methods", self.METHODS))
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 90])
        base = float(clinic.get("session_fee", 250.0))
        cost = round(base * duration / 45.0, 2)
        vat = round(cost * 0.15, 2)
        record = {
            "session_id": f"sts_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "method": method,
            "date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"]),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Therapy Room", "Group Room", "Telehealth"]),
            "target_skills": random.sample(["Articulation", "Receptive language", "Expressive language", "Turn-taking", "Fluency", "Vocabulary", "Social scripts", "Voice projection", "Swallowing"], k=random.randint(2, 4)),
            "activities": random.sample(["Picture cards", "Play therapy", "Reading task", "Role-play", "Mirror practice", "App-based exercise", "Storytelling"], k=random.randint(2, 4)),
            "progress_rating": random.randint(1, 5),
            "tasks_completed": random.randint(2, 10),
            "homework_assigned": random.choice([True, True, False]),
            "parent_present": random.choice([True, True, False]),
            "cost": cost,
            "vat_amount": vat,
            "total": round(cost + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "therapist": therapist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Good participation", "Parent practiced with child", "Progress noted", "Homework sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Plan")
    def generate_speech_therapy_plan(self, clinic=None, patient=None, therapist=None, assessment=None, start_date=None, weeks=None, sessions_per_week=None, status=None, overrides=None):
        """Generates a therapy plan with duration, sessions included, goals, fees, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``sessions_per_week`` (default ``None``): Optional sessions per week value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``assessment_id``, ``condition``, ``start_date``, ``end_date``, ``weeks``, ``sessions_per_week``, ``sessions_included``, ``sessions_used``, ``sessions_remaining``, ``therapy_methods``, ``goals``, ``parent_training_included``, ``review_weeks``, ``next_review_date``, ``session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``therapist``, ``assessment``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Plan |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        patient = patient or self.generate_speech_therapy_patient(clinic=clinic)
        therapist = therapist or self.generate_speech_therapist(clinic=clinic)
        assessment = assessment or self.generate_speech_assessment(clinic=clinic, patient=patient, therapist=therapist)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([6, 8, 12, 16, 24])
        per_week = int(sessions_per_week) if sessions_per_week is not None else random.choice([1, 2, 3])
        sessions = duration * per_week
        fee = float(clinic.get("session_fee", 250.0))
        subtotal = round(fee * sessions, 2)
        discount_pct = 10 if sessions >= 16 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"stpl_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "assessment_id": assessment.get("assessment_id"),
            "condition": assessment.get("condition"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "sessions_per_week": per_week,
            "sessions_included": sessions,
            "sessions_used": random.randint(0, sessions),
            "sessions_remaining": 0,
            "therapy_methods": random.sample(clinic.get("methods", self.METHODS), k=min(len(clinic.get("methods", self.METHODS)), random.randint(1, 3))),
            "goals": random.sample(["Improve articulation", "Increase vocabulary", "Reduce stuttering", "Improve social communication", "Clearer voice", "Safe swallowing", "Phonological awareness"], k=random.randint(2, 4)),
            "parent_training_included": random.choice([True, True, False]),
            "review_weeks": random.choice([3, 4, 6, 8]),
            "next_review_date": (day + timedelta(weeks=random.choice([3, 4, 6, 8]))).isoformat(),
            "session_fee": fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "clinic": clinic,
            "patient": patient,
            "therapist": therapist,
            "assessment": assessment,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Insurance pre-approved", "Parent training included", "Reviewed at week 6", "Home program provided"]),
        }
        record["sessions_remaining"] = max(0, sessions - int(record["sessions_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Appointment")
    def generate_speech_therapy_appointment(self, clinic=None, patient=None, therapist=None, appointment_type=None, start_date=None, start_time=None, status=None, overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_amount``, ``total``, ``insurance_copay``, ``new_patient``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Appointment |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        patient = patient or self.generate_speech_therapy_patient(clinic=clinic)
        therapist = therapist or self.generate_speech_therapist(clinic=clinic)
        appointment_type = appointment_type or random.choice(["Assessment", "Therapy Session", "Follow-up", "Parent Consultation", "Progress Review", "Group Session", "Telehealth"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["08:30", "09:30", "10:30", "11:30", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = random.choice([30, 45, 60, 90])
        fee = float(clinic.get("assessment_fee", 350.0)) if appointment_type == "Assessment" else float(clinic.get("session_fee", 250.0))
        vat = round(fee * 0.15, 2)
        record = {
            "appointment_id": f"stap_{secrets.token_hex(4)}",
            "appointment_code": f"APT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "clinic_name": clinic.get("name"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "appointment_type": appointment_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "room": random.choice(["Room 1", "Room 2", "Therapy Room", "Group Room", "Telehealth"]),
            "fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "insurance_copay": round(fee * random.uniform(0.1, 0.35), 2),
            "new_patient": random.choice([True, False]),
            "clinic": clinic,
            "patient": patient,
            "therapist": therapist,
            "currency": clinic.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Bring reports", "Parent attending", "Telehealth link sent", "Homework review"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Progress Report")
    def generate_speech_therapy_progress_report(self, clinic=None, patient=None, therapist=None, plan=None, report_date=None, status=None, overrides=None):
        """Generates a progress report with sessions attended, goal progress, recommendation and review date.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``plan_id``, ``condition``, ``date``, ``sessions_attended``, ``sessions_scheduled``, ``attendance_percent``, ``goal_progress_percent``, ``progress_status``, ``skills_improved``, ``still_working_on``, ``home_practice_percent``, ``parent_feedback``, ``recommendation``, ``next_review_date``, ``plan``, ``clinic``, ``patient``, ``therapist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Progress Report |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        patient = patient or self.generate_speech_therapy_patient(clinic=clinic)
        therapist = therapist or self.generate_speech_therapist(clinic=clinic)
        plan = plan or self.generate_speech_therapy_plan(clinic=clinic, patient=patient, therapist=therapist)
        day = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0)
        included = int(plan.get("sessions_included", 12) or 12)
        attended = random.randint(max(1, included // 2), included)
        progress = random.randint(35, 100)
        record = {
            "report_id": f"strp_{secrets.token_hex(4)}",
            "report_code": f"RPT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "plan_id": plan.get("plan_id"),
            "condition": plan.get("condition"),
            "date": day.isoformat(),
            "sessions_attended": attended,
            "sessions_scheduled": included,
            "attendance_percent": round(attended / max(1, included) * 100.0, 1),
            "goal_progress_percent": progress,
            "progress_status": "excellent" if progress >= 85 else ("good" if progress >= 70 else ("moderate" if progress >= 50 else "slow")),
            "skills_improved": random.sample(["Articulation", "Vocabulary", "Fluency", "Turn-taking", "Social communication", "Voice", "Receptive language"], k=random.randint(2, 4)),
            "still_working_on": random.sample(["Complex sentences", "Fluency in conversation", "Sound blends", "Social scripts", "Voice projection"], k=random.randint(1, 3)),
            "home_practice_percent": random.randint(40, 100),
            "parent_feedback": random.choice(["Very positive", "Positive", "Some concerns", "Needs more practice", "Excellent participation"]),
            "recommendation": random.choice(["Continue plan", "Reduce frequency", "Increase frequency", "Prepare discharge", "Refer for medical review", "Review in 4 weeks"]),
            "next_review_date": (day + timedelta(days=random.choice([14, 21, 28, 42]))).isoformat(),
            "plan": plan,
            "clinic": clinic,
            "patient": patient,
            "therapist": therapist,
            "status": status or random.choice(["draft", "draft", "completed", "completed", "approved", "shared_with_parent"]),
            "notes": random.choice(["", "Shared with family", "School copy requested", "Continue therapy", "Progress discussed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Exercise Program")
    def generate_speech_therapy_exercise_program(self, clinic=None, patient=None, therapist=None, program_name=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a home practice program with exercises, daily minutes, duration, review date and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``program_name`` (default ``None``): Optional program name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``program_id``, ``program_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``program_name``, ``category``, ``start_date``, ``weeks``, ``end_date``, ``practice_minutes_daily``, ``frequency_per_week``, ``exercises``, ``materials``, ``parent_coaching``, ``daily_log_sheet``, ``review_weeks``, ``next_review_date``, ``clinic``, ``patient``, ``therapist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Exercise Program |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        patient = patient or self.generate_speech_therapy_patient(clinic=clinic)
        therapist = therapist or self.generate_speech_therapist(clinic=clinic)
        program_name = program_name or random.choice(["Articulation Practice", "Language at Home", "Fluency Practice", "Social Scripts", "Voice Care", "Swallowing Exercises", "Phonological Games"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12])
        minutes = random.choice([5, 10, 15, 20, 30])
        record = {
            "program_id": f"stex_{secrets.token_hex(4)}",
            "program_code": f"EX-{random.randint(1000, 9999)}",
            "clinic_id": clinic.get("clinic_id"),
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "therapist_id": therapist.get("therapist_id"),
            "therapist_name": therapist.get("name"),
            "program_name": program_name,
            "category": random.choice(["Speech", "Language", "Fluency", "Voice", "Swallowing", "Social", "Phonological"]),
            "start_date": day.isoformat(),
            "weeks": duration,
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "practice_minutes_daily": minutes,
            "frequency_per_week": random.randint(3, 7),
            "exercises": random.sample(["Mirror sounds", "Picture naming", "Story retell", "Slow speech game", "Breathing exercise", "Rhyme matching", "Social question cards", "Word lists", "Reading aloud"], k=random.randint(3, 6)),
            "materials": random.sample(["Flashcards", "Worksheets", "Audio clips", "Mirror", "App", "Picture book", "Toy set"], k=random.randint(1, 3)),
            "parent_coaching": random.choice([True, True, False]),
            "daily_log_sheet": random.choice([True, True, False]),
            "review_weeks": random.choice([2, 3, 4]),
            "next_review_date": (day + timedelta(weeks=random.choice([2, 3, 4]))).isoformat(),
            "clinic": clinic,
            "patient": patient,
            "therapist": therapist,
            "status": status or random.choice(["assigned", "active", "active", "completed", "completed", "discontinued"]),
            "notes": random.choice(["", "Parent trained", "Practice log provided", "Review in 3 weeks", "Activities sent by WhatsApp"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Speech Therapy Clinic Invoice")
    def generate_speech_therapy_clinic_invoice(self, clinic=None, assessment=None, session=None, treatment_plan=None, appointment=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled speech-therapy invoice from assessments, sessions, plans and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Speech Therapy Clinic Invoice |
        """
        clinic = clinic or self.generate_speech_therapy_clinic()
        items = []
        if assessment:
            items.append({"description": f"Speech assessment: {assessment.get('condition', '')}", "quantity": 1, "unit_price": float(assessment.get("fee", 0.0))})
        if session:
            items.append({"description": f"{session.get('method', 'Therapy session')}", "quantity": 1, "unit_price": float(session.get("cost", 0.0))})
        if treatment_plan:
            items.append({"description": f"Therapy plan ({treatment_plan.get('weeks', 1)} weeks)", "quantity": 1, "unit_price": float(treatment_plan.get("subtotal", 0.0))})
        if appointment:
            items.append({"description": f"{appointment.get('appointment_type', 'Appointment')}", "quantity": 1, "unit_price": float(appointment.get("fee", 0.0))})
        if not items:
            items.append({"description": "Speech therapy consultation", "quantity": 1, "unit_price": float(clinic.get("assessment_fee", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sti_{secrets.token_hex(4)}",
            "invoice_number": f"INV-STC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Insurance claim ready", "Therapy plan included", "Session completed"]),
        }
        return self._merge_overrides(record, overrides)
