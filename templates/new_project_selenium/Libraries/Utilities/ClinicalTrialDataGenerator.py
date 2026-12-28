import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ClinicalTrialDataGenerator:
    """
    Robot Framework library for clinical-trial test data: trials, sites,
    participants, visits, randomization and adverse events.

    Examples:
    | ${trial}= | Generate Clinical Trial |
    | ${participant}= | Generate Trial Participant | trial=${trial} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PHASES = ["Phase I", "Phase II", "Phase III", "Phase IV"]
    TRIAL_STATUSES = ["planning", "recruiting", "active", "active", "completed", "suspended", "terminated"]
    CONDITIONS = ["Type 2 Diabetes", "Hypertension", "Breast Cancer", "Asthma", "Chronic Kidney Disease", "Obesity", "Migraine", "Rheumatoid Arthritis"]
    SPONSORS = ["Saudi Pharma", "Gulf Biotech", "National Research Center", "Global Trials Inc.", "King Saud University"]
    SITE_TYPES = ["Hospital", "Clinic", "Research Center", "University Hospital"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    GENDERS = ["male", "female"]
    PARTICIPANT_STATUSES = ["screening", "enrolled", "active", "active", "completed", "withdrawn", "screen_failed"]
    ARMS = ["Placebo", "Treatment A", "Treatment B", "Dose Low", "Dose High"]
    VISIT_TYPES = ["Screening", "Baseline", "Week 4", "Week 8", "Week 12", "Week 24", "End of Study", "Unscheduled"]
    VISIT_STATUSES = ["scheduled", "completed", "completed", "missed", "cancelled"]
    AE_SEVERITIES = ["mild", "moderate", "severe", "life_threatening"]
    AE_OUTCOMES = ["recovered", "recovering", "not_recovered", "fatal", "unknown"]
    AE_RELATIONSHIPS = ["unrelated", "unlikely", "possible", "probable", "definite"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Trial Phases")
    def get_trial_phases(self):
        """Returns supported clinical trial phases.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Trial Phases |
        """
        return list(self.PHASES)

    @keyword("Get Trial Conditions")
    def get_trial_conditions(self):
        """Returns sample trial medical conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Trial Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Generate Clinical Trial")
    def generate_clinical_trial(self, title=None, phase=None, condition=None, status=None):
        """Generates a clinical trial protocol record.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``phase`` (default ``None``): Optional phase value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``trial_id``, ``registry_id``, ``title``, ``phase``, ``condition``, ``sponsor``, ``status``, ``target_enrollment``, ``enrolled``, ``enrollment_percent``, ``arms``, ``duration_months``, ``start_date``, ``estimated_end_date``, ``primary_endpoint``, ``randomized``, ``blinding``.

        Example:
        | ${result}= | Generate Clinical Trial |
        """
        phase = phase or random.choice(self.PHASES)
        if phase not in self.PHASES:
            raise ValueError(f"Unsupported phase '{phase}'")
        condition = condition or random.choice(self.CONDITIONS)
        start = date.today() - timedelta(days=random.randint(0, 400))
        target = random.randint(30, 1000)
        enrolled = random.randint(0, target)
        return {
            "trial_id": f"ctr_{secrets.token_hex(5)}",
            "registry_id": f"NCT{random.randint(10000000, 99999999)}",
            "title": title or f"A {phase} Study of a Novel Therapy in {condition}",
            "phase": phase,
            "condition": condition,
            "sponsor": random.choice(self.SPONSORS),
            "status": status or random.choice(self.TRIAL_STATUSES),
            "target_enrollment": target,
            "enrolled": enrolled,
            "enrollment_percent": round(enrolled / target * 100, 1) if target else 0.0,
            "arms": random.sample(self.ARMS, k=random.randint(2, 3)),
            "duration_months": random.choice([6, 12, 18, 24, 36, 48]),
            "start_date": start.isoformat(),
            "estimated_end_date": (start + timedelta(days=random.randint(180, 1800))).isoformat(),
            "primary_endpoint": random.choice(["Change in HbA1c", "Overall survival", "Blood pressure reduction", "Adverse event rate", "Symptom improvement"]),
            "randomized": random.choice([True, True, False]),
            "blinding": random.choice(["open_label", "single_blind", "double_blind"]),
        }

    @keyword("Generate Trial Site")
    def generate_trial_site(self, trial=None, city=None, site_type=None):
        """Generates a participating clinical trial site.

        Arguments:
        - ``trial`` (default ``None``): Optional trial value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``site_type`` (default ``None``): Optional site type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``site_id``, ``site_number``, ``trial_id``, ``name``, ``city``, ``principal_investigator``, ``ethics_approval_date``, ``status``, ``target_participants``, ``enrolled``, ``facilities``.

        Example:
        | ${result}= | Generate Trial Site |
        """
        trial = trial or self.generate_clinical_trial()
        city = city or random.choice(self.CITIES)
        return {
            "site_id": f"site_{secrets.token_hex(4)}",
            "site_number": f"S{random.randint(100, 999)}",
            "trial_id": trial.get("trial_id"),
            "name": f"{city} {site_type or random.choice(self.SITE_TYPES)}",
            "city": city,
            "principal_investigator": f"Dr. {random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "ethics_approval_date": (date.today() - timedelta(days=random.randint(20, 300))).isoformat(),
            "status": random.choice(["active", "active", "active", "pending", "closed"]),
            "target_participants": random.randint(10, 150),
            "enrolled": random.randint(0, 100),
            "facilities": random.sample(["Pharmacy", "Lab", "Imaging", "ICU", "Outpatient Clinic"], k=random.randint(2, 4)),
        }

    @keyword("Generate Trial Participant")
    def generate_trial_participant(self, trial=None, site=None, status=None):
        """Generates a trial participant with demographics and enrollment status.

        Arguments:
        - ``trial`` (default ``None``): Optional trial value; the default or a generated value is used when omitted.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``participant_id``, ``screening_number``, ``trial_id``, ``site_id``, ``age``, ``birth_year``, ``gender``, ``country``, ``status``, ``informed_consent``, ``enrolled_at``, ``arm``, ``withdrawal_reason``.

        Example:
        | ${result}= | Generate Trial Participant |
        """
        trial = trial or self.generate_clinical_trial()
        site = site or self.generate_trial_site(trial)
        status = status or random.choice(self.PARTICIPANT_STATUSES)
        birth_year = random.randint(1940, 2005)
        return {
            "participant_id": f"pt_{secrets.token_hex(5)}",
            "screening_number": f"SCR-{random.randint(10000, 99999)}",
            "trial_id": trial.get("trial_id"),
            "site_id": site.get("site_id"),
            "age": date.today().year - birth_year,
            "birth_year": birth_year,
            "gender": random.choice(self.GENDERS),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Egypt", "Jordan"]),
            "status": status,
            "informed_consent": random.choice([True, True, True, False]),
            "enrolled_at": (date.today() - timedelta(days=random.randint(0, 300))).isoformat() if status not in ("screening", "screen_failed") else None,
            "arm": random.choice(trial.get("arms", self.ARMS)) if status in ("enrolled", "active", "completed", "withdrawn") else None,
            "withdrawal_reason": random.choice(["Adverse event", "Lost to follow-up", "Withdrew consent", "Protocol deviation"]) if status == "withdrawn" else None,
        }

    @keyword("Generate Randomization")
    def generate_randomization(self, participant=None, arm=None):
        """Generates a randomization/allocation record for a participant.

        Arguments:
        - ``participant`` (default ``None``): Optional participant value; the default or a generated value is used when omitted.
        - ``arm`` (default ``None``): Optional arm value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``randomization_id``, ``participant_id``, ``trial_id``, ``arm``, ``allocation_number``, ``randomization_date``, ``stratum``, ``blinded``, ``kit_number``.

        Example:
        | ${result}= | Generate Randomization |
        """
        participant = participant or self.generate_trial_participant()
        arm = arm or random.choice(self.ARMS)
        if arm not in self.ARMS:
            raise ValueError(f"Unsupported arm '{arm}'")
        return {
            "randomization_id": f"rnd_{secrets.token_hex(5)}",
            "participant_id": participant.get("participant_id"),
            "trial_id": participant.get("trial_id"),
            "arm": arm,
            "allocation_number": f"ALLOC-{random.randint(1000, 9999)}",
            "randomization_date": date.today().isoformat(),
            "stratum": random.choice(["age<60", "age>=60", "baseline_severity_low", "baseline_severity_high"]),
            "blinded": True,
            "kit_number": f"KIT-{random.randint(1000, 9999)}",
        }

    @keyword("Generate Trial Visit")
    def generate_trial_visit(self, participant=None, visit_type=None, status=None):
        """Generates a scheduled/completed trial visit with procedures.

        Arguments:
        - ``participant`` (default ``None``): Optional participant value; the default or a generated value is used when omitted.
        - ``visit_type`` (default ``None``): Optional visit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``participant_id``, ``trial_id``, ``visit_type``, ``scheduled_at``, ``actual_at``, ``status``, ``procedures``, ``investigator``, ``deviations``, ``notes``.

        Example:
        | ${result}= | Generate Trial Visit |
        """
        participant = participant or self.generate_trial_participant()
        visit_type = visit_type or random.choice(self.VISIT_TYPES)
        status = status or random.choice(self.VISIT_STATUSES)
        scheduled = self._now() + timedelta(days=random.randint(-15, 30))
        return {
            "visit_id": f"vis_{secrets.token_hex(5)}",
            "participant_id": participant.get("participant_id"),
            "trial_id": participant.get("trial_id"),
            "visit_type": visit_type,
            "scheduled_at": self._iso(scheduled),
            "actual_at": self._iso(scheduled + timedelta(days=random.randint(-2, 2))) if status == "completed" else None,
            "status": status,
            "procedures": random.sample(["Vitals", "Blood draw", "Questionnaire", "Physical exam", "ECG", "Study drug dispensing", "Imaging"], k=random.randint(1, 4)),
            "investigator": f"Dr. {random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])}",
            "deviations": random.randint(0, 1),
            "notes": random.choice(["", "Participant compliant", "Lab sample hemolyzed", "Rescheduled"]),
        }

    @keyword("Generate Adverse Event")
    def generate_adverse_event(self, participant=None, severity=None, relationship=None):
        """Generates an adverse event/serious adverse event report.

        Arguments:
        - ``participant`` (default ``None``): Optional participant value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``relationship`` (default ``None``): Optional relationship value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``adverse_event_id``, ``participant_id``, ``trial_id``, ``term``, ``severity``, ``serious``, ``relationship``, ``outcome``, ``onset_date``, ``resolved_date``, ``action_taken``, ``reported_by``, ``reported_at``.

        Example:
        | ${result}= | Generate Adverse Event |
        """
        participant = participant or self.generate_trial_participant()
        severity = severity or random.choice(self.AE_SEVERITIES)
        if severity not in self.AE_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        return {
            "adverse_event_id": f"ae_{secrets.token_hex(5)}",
            "participant_id": participant.get("participant_id"),
            "trial_id": participant.get("trial_id"),
            "term": random.choice(["Headache", "Nausea", "Dizziness", "Rash", "Elevated liver enzymes", "Fatigue", "Hypertension"]),
            "severity": severity,
            "serious": severity in ("severe", "life_threatening") and random.random() < 0.7,
            "relationship": relationship or random.choice(self.AE_RELATIONSHIPS),
            "outcome": random.choice(self.AE_OUTCOMES),
            "onset_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "resolved_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat() if random.random() < 0.5 else None,
            "action_taken": random.choice(["none", "dose_reduced", "drug_interrupted", "drug_withdrawn", "hospitalized"]),
            "reported_by": f"site_{random.randint(100, 999)}",
            "reported_at": self._iso(self._now()),
        }
