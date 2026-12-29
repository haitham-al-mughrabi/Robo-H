import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ForensicLabDataGenerator:
    """
    Robot Framework library for forensic laboratory test data: labs, examiners,
    cases, evidence items, test requests, results, chain-of-custody transfers
    and reports.

    Examples:
    | ${lab}= | Generate Forensic Lab | lab_type=DNA |
    | ${case}= | Generate Forensic Case | case_type=Homicide |
    | ${evidence}= | Generate Evidence Item | case=${case} | evidence_type=DNA Swab |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DISCIPLINES = ["DNA Analysis", "Toxicology", "Ballistics", "Forensic Chemistry", "Digital Forensics", "Latent Prints", "Document Examination", "Pathology", "Serology", "Trace Evidence", "Forensic Accounting", "Fire Debris"]
    EVIDENCE_TYPES = ["DNA Swab", "Blood Sample", "Urine Sample", "Bullet Casing", "Firearm", "Fingerprint Lift", "Mobile Phone", "Laptop", "Hard Drive", "Handwritten Document", "Fabric Fiber", "Paint Chip", "Glass Fragment", "Fire Debris Sample", "Unknown Powder", "Photograph", "USB Drive", "Tool Mark Cast"]
    CASE_TYPES = ["Homicide", "Assault", "Robbery", "Burglary", "Fraud", "Traffic Fatality", "Drug Offense", "Arson", "Cybercrime", "Missing Person", "Document Forgery", "Poisoning"]
    TEST_STATUSES = ["requested", "received", "queued", "in_analysis", "in_analysis", "on_hold", "completed", "completed", "completed", "rejected", "cancelled"]
    CONCLUSIONS = ["Match", "Exclusion", "Inconclusive", "Positive", "Negative", "Trace Detected", "No Trace Detected", "Pending Interpretation"]
    PRIORITIES = ["routine", "routine", "routine", "high", "urgent", "court_deadline"]
    LAB_TYPES = ["Government Forensic Lab", "Private Forensic Lab", "Regional Crime Lab", "DNA Laboratory", "Toxicology Laboratory", "Digital Forensics Unit", "Document Lab", "Academic Research Lab"]
    AGENCIES = ["Riyadh Police", "Jeddah Police", "Public Prosecution", "General Directorate of Narcotics Control", "Civil Defense", "Customs Authority", "Anti-Fraud Office", "Traffic Department"]
    ACCREDITATIONS = ["ISO/IEC 17025", "ILAC", "ASC LD/LAB", "CAP", "State Accreditation", "Pending"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    TECHNIQUES = ["PCR Amplification", "Capillary Electrophoresis", "GC-MS", "HPLC", "Mass Spectrometry", "Microscopy", "Gas Chromatography", "FTIR", "DNA Sequencing", "Luminol Test", "Silver Nitrate Method", "Ninhydrin Development", "Ballistic Comparison", "Disk Imaging"]
    STORAGE_CONDITIONS = ["Room Temperature", "Refrigerated 4C", "Frozen -20C", "Frozen -80C", "Dry Cabinet", "Evidence Locker", "Faraday Bag", "Temperature Controlled"]
    RESULT_UNITS = ["ng/uL", "mg/dL", "ug/mL", "mm", "match/likelihood ratio", "score", "count", "mg/L", "percent"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ForensicLabDataGenerator.FIRST_NAMES)} {random.choice(ForensicLabDataGenerator.LAST_NAMES)}"

    @keyword("Get Forensic Disciplines")
    def get_forensic_disciplines(self):
        """Returns supported forensic laboratory disciplines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Forensic Disciplines |
        """
        return list(self.DISCIPLINES)

    @keyword("Get Evidence Types")
    def get_evidence_types(self):
        """Returns supported forensic evidence item types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Evidence Types |
        """
        return list(self.EVIDENCE_TYPES)

    @keyword("Generate Forensic Lab")
    def generate_forensic_lab(self, name=None, lab_type=None, city=None, status=None):
        """Generates a forensic laboratory with accreditation, disciplines, capacity and security.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``lab_type`` (default ``None``): Optional lab type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lab_id``, ``lab_code``, ``name``, ``lab_type``, ``city``, ``address``, ``phone``, ``email``, ``director_name``, ``accreditation``, ``accreditation_number``, ``accreditation_valid_until``, ``iso_17025_certified``, ``disciplines``, ``case_types_supported``, ``examiners_count``, ``lab_technicians_count``, ``daily_capacity_tests``, ``backlog_cases``, ``average_turnaround_days``, ``chain_of_custody_system``, ``evidence_vault``, ``secure_entry``, ``cctv_monitoring``, ``independent_quality_audit``, ``languages``, ``annual_budget_sar``, ``currency``, ``established_year``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forensic Lab |
        """
        lab_type = lab_type or random.choice(self.LAB_TYPES)
        if lab_type not in self.LAB_TYPES:
            lab_type = "Government Forensic Lab"
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(['National', 'Regional', 'Central', 'Riyadh', 'Jeddah', 'Gulf', 'Advanced', 'Precision'])} {random.choice(['Forensic Lab', 'Forensic Science Center', 'Crime Laboratory', 'Forensic Institute', 'Evidence Lab'])}"
        return {
            "lab_id": f"flab_{secrets.token_hex(4)}",
            "lab_code": f"FL-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "lab_type": lab_type,
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Government District', 'University Campus'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"lab_{secrets.token_hex(3)}@forensics.example.sa",
            "director_name": self._person(),
            "accreditation": random.choice(self.ACCREDITATIONS),
            "accreditation_number": f"ACC-{random.randint(10000, 99999)}",
            "accreditation_valid_until": (date.today() + timedelta(days=random.randint(-30, 900))).isoformat(),
            "iso_17025_certified": random.choice([True, True, False]),
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(3, 8)),
            "case_types_supported": random.sample(self.CASE_TYPES, k=random.randint(3, 8)),
            "examiners_count": random.randint(4, 90),
            "lab_technicians_count": random.randint(5, 120),
            "daily_capacity_tests": random.randint(20, 600),
            "backlog_cases": random.randint(0, 1200),
            "average_turnaround_days": random.randint(3, 60),
            "chain_of_custody_system": random.choice(["LIMS", "Barcode + LIMS", "Paper Log + LIMS", "Custom Evidence System"]),
            "evidence_vault": random.choice([True, True, False]),
            "secure_entry": random.choice([True, True, False]),
            "cctv_monitoring": True,
            "independent_quality_audit": random.choice([True, True, False]),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "annual_budget_sar": round(random.uniform(500000, 25000000), 2),
            "currency": "SAR",
            "established_year": random.randint(1985, 2022),
            "status": status or random.choice(["active", "active", "active", "accreditation_pending", "limited_operations", "inactive"]),
            "notes": random.choice(["", "DNA lab recently upgraded", "New digital forensics unit", "ISO audit scheduled", "Backlog reduction initiative"]),
        }

    @keyword("Generate Forensic Examiner")
    def generate_forensic_examiner(self, name=None, discipline=None, lab=None, status=None):
        """Generates a forensic examiner with discipline, certifications, caseload and court experience.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``lab`` (default ``None``): Optional lab value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``examiner_id``, ``examiner_code``, ``name``, ``title``, ``discipline``, ``secondary_disciplines``, ``lab_id``, ``lab_name``, ``city``, ``employee_number``, ``phone``, ``email``, ``degree``, ``certifications``, ``experience_years``, ``cases_worked``, ``active_cases``, ``court_testimonies``, ``expert_witness_qualified``, ``training_hours_last_year``, ``publications_count``, ``languages``, ``lab_access_level``, ``available_for_emergency``, ``average_turnaround_days``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forensic Examiner |
        """
        lab = lab or self.generate_forensic_lab()
        name = name or self._person()
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = random.choice(self.DISCIPLINES)
        return {
            "examiner_id": f"fexm_{secrets.token_hex(4)}",
            "examiner_code": f"EX-{random.randint(1000, 9999)}",
            "name": name,
            "title": random.choice(["Forensic Scientist", "Senior Forensic Scientist", "Chief Examiner", "Forensic Specialist", "Lab Manager", "Toxicologist", "DNA Analyst", "Digital Forensics Examiner"]),
            "discipline": discipline,
            "secondary_disciplines": random.sample([d for d in self.DISCIPLINES if d != discipline], k=min(len([d for d in self.DISCIPLINES if d != discipline]), random.randint(0, 2))),
            "lab_id": lab.get("lab_id"),
            "lab_name": lab.get("name"),
            "city": lab.get("city"),
            "employee_number": f"EMP-{random.randint(10000, 99999)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"examiner_{secrets.token_hex(3)}@forensics.example.sa",
            "degree": random.choice(["BSc Forensic Science", "MSc Forensic Science", "PhD Analytical Chemistry", "BSc Biology", "MSc Digital Forensics", "MD Pathology", "BSc Chemistry"]),
            "certifications": random.sample(["DNA Analyst Certification", "Toxicology Board", "Digital Forensics Certified", "Firearms Examiner Certificate", "Latent Print Certification", "Forensic Document Examiner", "ISO 17025 Internal Auditor"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "cases_worked": random.randint(10, 3500),
            "active_cases": random.randint(0, 40),
            "court_testimonies": random.randint(0, 160),
            "expert_witness_qualified": random.choice([True, True, False]),
            "training_hours_last_year": random.randint(0, 120),
            "publications_count": random.randint(0, 25),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "lab_access_level": random.choice(["Level 1", "Level 2", "Level 3", "Senior", "Full"]),
            "available_for_emergency": random.choice([True, True, False]),
            "average_turnaround_days": random.randint(2, 30),
            "status": status or random.choice(["active", "active", "active", "on_leave", "training", "retired", "inactive"]),
            "notes": random.choice(["", "Specializes in touch DNA", "Approved expert witness", "Attending conference", "Handles rush court cases"]),
        }

    @keyword("Generate Forensic Case")
    def generate_forensic_case(self, case_type=None, priority=None, agency=None, status=None):
        """Generates a forensic case with agency, offense details, exhibits, priority and status.

        Arguments:
        - ``case_type`` (default ``None``): Optional case type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``case_id``, ``case_number``, ``case_type``, ``title``, ``priority``, ``requesting_agency``, ``investigator_name``, ``investigator_phone``, ``prosecutor_name``, ``court_case_number``, ``opened_date``, ``received_date``, ``due_date``, ``court_deadline``, ``incident_date``, ``incident_location``, ``requested_disciplines``, ``exhibits_requested``, ``exhibits_received``, ``tests_requested``, ``tests_completed``, ``assignment_lab_id``, ``lead_examiner``, ``suspect_count``, ``victim_count``, ``witness_count``, ``sealed``, ``media_sensitive``, ``chain_of_custody_complete``, ``report_submitted``, ``court_testimony_scheduled``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forensic Case |
        """
        case_type = case_type or random.choice(self.CASE_TYPES)
        if case_type not in self.CASE_TYPES:
            case_type = "Homicide"
        priority = priority or random.choice(self.PRIORITIES)
        if priority not in self.PRIORITIES:
            priority = "routine"
        agency = agency or random.choice(self.AGENCIES)
        if agency not in self.AGENCIES:
            agency = random.choice(self.AGENCIES)
        opened = date.today() - timedelta(days=random.randint(0, 180))
        due_days = {"routine": random.randint(14, 60), "high": random.randint(7, 30), "urgent": random.randint(1, 7), "court_deadline": random.randint(3, 21)}.get(priority, 30)
        return {
            "case_id": f"fcs_{secrets.token_hex(5)}",
            "case_number": f"FC-{opened.year}-{random.randint(10000, 99999)}",
            "case_type": case_type,
            "title": f"{case_type} investigation - {random.choice(['Al Olaya', 'Al Malqa', 'Al Hamra', 'Downtown', 'Corniche', 'Industrial Area'])}",
            "priority": priority,
            "requesting_agency": agency,
            "investigator_name": self._person(),
            "investigator_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "prosecutor_name": f"Dr. {self._person()}",
            "court_case_number": f"{random.randint(10, 99)}/{opened.year}" if random.random() < 0.5 else None,
            "opened_date": opened.isoformat(),
            "received_date": (opened + timedelta(days=random.randint(0, 3))).isoformat(),
            "due_date": (opened + timedelta(days=due_days)).isoformat(),
            "court_deadline": (opened + timedelta(days=random.randint(10, 90))).isoformat() if random.random() < 0.5 else None,
            "incident_date": (opened - timedelta(days=random.randint(0, 30))).isoformat(),
            "incident_location": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Highway 40', 'Residential district'])}, {random.choice(self.CITIES)}",
            "requested_disciplines": random.sample(self.DISCIPLINES, k=random.randint(1, 4)),
            "exhibits_requested": random.randint(0, 40),
            "exhibits_received": random.randint(0, 40),
            "tests_requested": random.randint(0, 30),
            "tests_completed": random.randint(0, 30),
            "assignment_lab_id": f"flab_{secrets.token_hex(3)}",
            "lead_examiner": self._person(),
            "suspect_count": random.randint(0, 5),
            "victim_count": random.randint(0, 4),
            "witness_count": random.randint(0, 12),
            "sealed": random.choice([True, True, False]),
            "media_sensitive": case_type in ("Homicide", "Poisoning", "Trafficking") or random.choice([False, False, True]),
            "chain_of_custody_complete": random.choice([True, True, False]),
            "report_submitted": random.choice([True, True, False]),
            "court_testimony_scheduled": random.choice([False, False, True]),
            "status": status or random.choice(["open", "open", "in_progress", "in_progress", "pending_results", "under_review", "closed", "reopened", "on_hold"]),
            "notes": random.choice(["", "Rush request from prosecution", "Additional exhibits expected", "Defense expert review requested", "Awaiting DNA comparison sample", "Report sent to investigator"]),
        }

    @keyword("Generate Evidence Item")
    def generate_evidence_item(self, case=None, evidence_type=None, status=None):
        """Generates an evidence item with barcode, collection details, storage and custody status.

        Arguments:
        - ``case`` (default ``None``): Optional case value; the default or a generated value is used when omitted.
        - ``evidence_type`` (default ``None``): Optional evidence type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``evidence_id``, ``evidence_number``, ``barcode``, ``case_id``, ``case_number``, ``case_type``, ``evidence_type``, ``description``, ``collection_date``, ``collection_time``, ``collected_by``, ``collector_badge``, ``collection_location``, ``gps_latitude``, ``gps_longitude``, ``quantity``, ``packaging``, ``seal_number``, ``sealed``, ``seal_intact``, ``condition``, ``hazardous``, ``biohazard``, ``storage_condition``, ``storage_location``, ``current_custodian``, ``current_location``, ``photo_count``, ``weight_g``, ``analysis_requested``, ``priority``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Evidence Item |
        """
        case = case or self.generate_forensic_case()
        evidence_type = evidence_type or random.choice(self.EVIDENCE_TYPES)
        if evidence_type not in self.EVIDENCE_TYPES:
            evidence_type = "DNA Swab"
        collected = self._now() - timedelta(days=random.randint(1, 90), hours=random.randint(1, 12))
        condition = random.choice(["sealed", "sealed", "intact", "opened", "damaged", "degraded"])
        return {
            "evidence_id": f"fevd_{secrets.token_hex(5)}",
            "evidence_number": f"EV-{collected.year}-{random.randint(100000, 999999)}",
            "barcode": f"EVD{random.randint(100000000000, 999999999999)}",
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "case_type": case.get("case_type"),
            "evidence_type": evidence_type,
            "description": random.choice(["Swab from door handle", "Recovered mobile phone", "Casing found at scene", "Blood sample from suspect", "Laptop seized from residence", "Handwritten note", "Paint transfer from vehicle", "Fabric piece from fence", "Unknown white powder", "USB drive under bed"]),
            "collection_date": self._iso(collected),
            "collection_time": collected.strftime("%H:%M"),
            "collected_by": self._person(),
            "collector_badge": f"PD-{random.randint(1000, 9999)}",
            "collection_location": f"{random.choice(['Crime scene', 'Residence', 'Vehicle', 'Hospital', 'Roadside', 'Office', 'Hotel room'])}, {random.choice(self.CITIES)}",
            "gps_latitude": round(random.uniform(18.0, 31.0), 5),
            "gps_longitude": round(random.uniform(35.0, 50.0), 5),
            "quantity": random.choice(["1 swab", "1 item", "2 items", "3 items", "5 vials", "1 bag", "1 drive", "1 document"]),
            "packaging": random.choice(["Paper envelope", "Plastic evidence bag", "Tamper-evident bag", "Cardboard box", "Hard case", "Faraday bag", "Sealed vial"]),
            "seal_number": f"SEAL-{random.randint(100000, 999999)}",
            "sealed": random.choice([True, True, True, False]),
            "seal_intact": random.choice([True, True, True, False]),
            "condition": condition,
            "hazardous": evidence_type in ("Blood Sample", "Urine Sample", "Unknown Powder", "Fire Debris Sample") or random.choice([False, False, True]),
            "biohazard": evidence_type in ("Blood Sample", "Urine Sample", "DNA Swab") and random.choice([True, False]),
            "storage_condition": random.choice(self.STORAGE_CONDITIONS),
            "storage_location": random.choice(["Evidence Locker A-12", "Freezer 2 Shelf 3", "Dry Cabinet 4", "Fridge B-2", "Vault Room 1", "Faraday Cabinet 2"]),
            "current_custodian": self._person(),
            "current_location": random.choice(["Evidence Reception", "Forensic Lab", "DNA Lab", "Toxicology Lab", "Digital Unit", "Evidence Vault"]),
            "photo_count": random.randint(0, 12),
            "weight_g": round(random.uniform(1, 3500), 1),
            "analysis_requested": random.choice([True, True, False]),
            "priority": case.get("priority", "routine"),
            "status": status or random.choice(["collected", "received", "stored", "in_analysis", "returned", "released", "disposed", "lost"]),
            "notes": random.choice(["", "Collected wearing gloves", "Keep frozen", "Chain of custody form signed", "Requires specialized handling", "Suspect item - do not release"]),
        }

    @keyword("Generate Forensic Test Request")
    def generate_forensic_test_request(self, case=None, discipline=None, lab=None, priority=None, status=None):
        """Generates a forensic test request with sample, techniques, lab, due date and status.

        Arguments:
        - ``case`` (default ``None``): Optional case value; the default or a generated value is used when omitted.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``lab`` (default ``None``): Optional lab value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``test_request_id``, ``request_number``, ``case_id``, ``case_number``, ``evidence_id``, ``evidence_number``, ``discipline``, ``test_category``, ``requested_tests``, ``requested_by``, ``requesting_agency``, ``lab_id``, ``lab_name``, ``lab_city``, ``priority``, ``requested_at``, ``due_date``, ``estimated_turnaround_days``, ``court_deadline``, ``sample_required``, ``sample_condition``, ``quantity_received``, ``assigned_examiner``, ``external_reference_lab``, ``chain_of_custody_id``, ``authorization_required``, ``authorized_by``, ``special_instructions``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forensic Test Request |
        """
        case = case or self.generate_forensic_case()
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = "DNA Analysis"
        lab = lab or self.generate_forensic_lab(city=random.choice(self.CITIES))
        priority = priority or case.get("priority", random.choice(self.PRIORITIES))
        if priority not in self.PRIORITIES:
            priority = "routine"
        requested = self._now() - timedelta(hours=random.randint(1, 72))
        turnaround = {"routine": random.randint(7, 30), "high": random.randint(3, 14), "urgent": random.randint(1, 5), "court_deadline": random.randint(2, 10)}.get(priority, 14)
        return {
            "test_request_id": f"ftr_{secrets.token_hex(5)}",
            "request_number": f"FR-{requested.year}-{random.randint(100000, 999999)}",
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "evidence_id": f"fevd_{secrets.token_hex(3)}",
            "evidence_number": f"EV-{random.randint(1000, 9999)}",
            "discipline": discipline,
            "test_category": random.choice(["Identification", "Comparison", "Quantitation", "Screening", "Confirmatory", "Presumptive", "Trace Analysis", "Digital Extraction"]),
            "requested_tests": random.sample(["DNA profile", "STR comparison", "Toxicology screen", "Blood alcohol", "Bullet comparison", "Fingerprint comparison", "Document ink analysis", "Disk imaging", "Chemical identification", "Fiber comparison", "Glass comparison", "Accelerant detection"], k=random.randint(1, 3)),
            "requested_by": self._person(),
            "requesting_agency": case.get("requesting_agency", random.choice(self.AGENCIES)),
            "lab_id": lab.get("lab_id"),
            "lab_name": lab.get("name"),
            "lab_city": lab.get("city"),
            "priority": priority,
            "requested_at": self._iso(requested),
            "due_date": (requested.date() + timedelta(days=turnaround)).isoformat(),
            "estimated_turnaround_days": turnaround,
            "court_deadline": case.get("court_deadline"),
            "sample_required": random.choice(["Yes - evidence item", "Yes - reference sample", "Yes - both", "No - document review"]),
            "sample_condition": random.choice(["acceptable", "acceptable", "degraded", "low quantity", "contaminated", "sealed"]),
            "quantity_received": random.choice(["1 swab", "1 mg", "5 mL", "10 mL", "1 device", "1 document", "2 items"]),
            "assigned_examiner": self._person(),
            "external_reference_lab": random.choice([None, None, "Eurofins Forensic", "SGS Labs", "University Lab", "International Reference Lab"]),
            "chain_of_custody_id": f"COC-{random.randint(100000, 999999)}",
            "authorization_required": priority in ("urgent", "court_deadline"),
            "authorized_by": f"Dr. {self._person()}" if random.choice([True, False]) else None,
            "special_instructions": random.choice(["", "Perform extraction within 24h", "Compare with reference sample", "Maintain low temperature", "Video record packaging opening", "Notify investigator immediately"]),
            "status": status or random.choice(self.TEST_STATUSES),
            "notes": random.choice(["", "Court deadline confirmed", "Requested by prosecutor", "Sample collected at hospital", "Reference sample pending"]),
        }

    @keyword("Generate Forensic Test Result")
    def generate_forensic_test_result(self, case=None, evidence=None, conclusion=None, status=None):
        """Generates a laboratory test result with findings, measurements, interpretation and peer review.

        Arguments:
        - ``case`` (default ``None``): Optional case value; the default or a generated value is used when omitted.
        - ``evidence`` (default ``None``): Optional evidence value; the default or a generated value is used when omitted.
        - ``conclusion`` (default ``None``): Optional conclusion value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``result_id``, ``result_number``, ``case_id``, ``case_number``, ``evidence_id``, ``evidence_number``, ``evidence_type``, ``discipline``, ``test_request_id``, ``examiner_name``, ``technique``, ``started_at``, ``completed_at``, ``duration_hours``, ``conclusion``, ``result_value``, ``unit``, ``measurement``, ``target_found``, ``reference_sample_match``, ``confidence_level``, ``likelihood_ratio``, ``detection_limit``, ``interpretation``, ``quality_controls_passed``, ``instrument_id``, ``validation_status``, ``peer_reviewed``, ``peer_reviewer``, ``retest_required``, ``retest_reason``, ``report_included``, ``court_admissible``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forensic Test Result |
        """
        case = case or self.generate_forensic_case()
        evidence = evidence or self.generate_evidence_item(case=case)
        conclusion = conclusion or random.choice(self.CONCLUSIONS)
        if conclusion not in self.CONCLUSIONS:
            conclusion = "Inconclusive"
        completed = self._now() - timedelta(days=random.randint(0, 10), hours=random.randint(0, 20))
        matched = conclusion in ("Match", "Positive", "Trace Detected")
        confidence = random.choice(["high", "high", "moderate", "low"]) if not matched else random.choice(["very high", "high", "high"])
        return {
            "result_id": f"fres_{secrets.token_hex(5)}",
            "result_number": f"RES-{completed.year}-{random.randint(100000, 999999)}",
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "evidence_id": evidence.get("evidence_id"),
            "evidence_number": evidence.get("evidence_number"),
            "evidence_type": evidence.get("evidence_type"),
            "discipline": random.choice(self.DISCIPLINES),
            "test_request_id": f"ftr_{secrets.token_hex(3)}",
            "examiner_name": self._person(),
            "technique": random.choice(self.TECHNIQUES),
            "started_at": self._iso(completed - timedelta(hours=random.randint(2, 48))),
            "completed_at": self._iso(completed),
            "duration_hours": round(random.uniform(0.5, 72), 1),
            "conclusion": conclusion,
            "result_value": random.choice(["1.2", "2.4", "0.08", "15", "99.9%", "28.6", "ND", "Positive", "0.00", "4.1"]) if random.random() < 0.7 else None,
            "unit": random.choice(self.RESULT_UNITS),
            "measurement": f"{random.choice(['1.2', '2.4', '0.08', '15', '28.6', '4.1'])} {random.choice(self.RESULT_UNITS)}",
            "target_found": matched,
            "reference_sample_match": matched if conclusion == "Match" else False,
            "confidence_level": confidence,
            "likelihood_ratio": f"{random.choice(['1 in 10', '1 in 1,000', '1 in 1 million', '1 in 1 billion', 'N/A'])}",
            "detection_limit": f"{round(random.uniform(0.01, 5.0), 2)} {random.choice(self.RESULT_UNITS)}",
            "interpretation": random.choice(["Profile consistent with reference sample.", "Sample does not match known reference.", "Insufficient DNA for reliable comparison.", "Substance confirmed as controlled compound.", "No accelerant detected.", "Toolmark pattern shows common class characteristics.", "Data recovered from device."]),
            "quality_controls_passed": random.choice([True, True, True, False]),
            "instrument_id": f"INST-{random.randint(100, 999)}",
            "validation_status": random.choice(["validated", "validated", "peer_reviewed"]),
            "peer_reviewed": random.choice([True, True, False]),
            "peer_reviewer": self._person() if random.choice([True, True, False]) else None,
            "retest_required": random.choice([False, False, False, True]),
            "retest_reason": random.choice([None, None, None, "Low quantity", "Quality control failure", "Inconclusive result", "Contamination suspected"]),
            "report_included": random.choice([True, True, False]),
            "court_admissible": random.choice([True, True, True, False]),
            "status": status or random.choice(["draft", "preliminary", "completed", "completed", "completed", "peer_review", "amended", "withdrawn"]),
            "notes": random.choice(["", "Result confirmed by second analyst", "Sample consumed during testing", "Retest requested by investigator", "Report pending peer review"]),
        }

    @keyword("Generate Chain Of Custody Transfer")
    def generate_chain_of_custody_transfer(self, evidence=None, from_person=None, to_person=None, status=None):
        """Generates a chain-of-custody transfer record with condition checks, seals and signatures.

        Arguments:
        - ``evidence`` (default ``None``): Optional evidence value; the default or a generated value is used when omitted.
        - ``from_person`` (default ``None``): Optional from person value; the default or a generated value is used when omitted.
        - ``to_person`` (default ``None``): Optional to person value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``transfer_id``, ``transfer_number``, ``evidence_id``, ``evidence_number``, ``evidence_type``, ``case_number``, ``transferred_at``, ``from_person``, ``from_role``, ``from_department``, ``to_person``, ``to_role``, ``to_department``, ``purpose``, ``seal_number``, ``seal_intact``, ``condition_before``, ``condition_after``, ``package_count``, ``storage_condition``, ``temperature_c``, ``location_from``, ``location_to``, ``witness_name``, ``from_signature``, ``to_signature``, ``witness_signature``, ``barcode_scanned``, ``photos_taken``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chain Of Custody Transfer |
        """
        evidence = evidence or self.generate_evidence_item()
        transferred = self._now() - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
        return {
            "transfer_id": f"fcoc_{secrets.token_hex(5)}",
            "transfer_number": f"COC-{transferred.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "evidence_id": evidence.get("evidence_id"),
            "evidence_number": evidence.get("evidence_number"),
            "evidence_type": evidence.get("evidence_type"),
            "case_number": evidence.get("case_number"),
            "transferred_at": self._iso(transferred),
            "from_person": from_person or self._person(),
            "from_role": random.choice(["Evidence Technician", "Investigator", "Lab Receptionist", "Examiner", "Evidence Custodian"]),
            "from_department": random.choice(["Crime Scene Unit", "Investigation Division", "Evidence Reception", "Forensic Lab"]),
            "to_person": to_person or self._person(),
            "to_role": random.choice(["Evidence Custodian", "Lab Technician", "Forensic Examiner", "Evidence Receptionist"]),
            "to_department": random.choice(["Forensic Lab", "Evidence Vault", "Toxicology Lab", "DNA Unit", "Digital Forensics Unit"]),
            "purpose": random.choice(["Analysis request", "Temporary transfer", "Return to vault", "Court presentation", "External lab shipment", "Archive storage"]),
            "seal_number": evidence.get("seal_number", f"SEAL-{random.randint(100000, 999999)}"),
            "seal_intact": random.choice([True, True, True, False]),
            "condition_before": random.choice(["sealed", "intact", "good", "opened"]),
            "condition_after": random.choice(["sealed", "intact", "good", "opened", "damaged"]),
            "package_count": random.randint(1, 6),
            "storage_condition": random.choice(self.STORAGE_CONDITIONS),
            "temperature_c": round(random.uniform(-80, 25), 1),
            "location_from": random.choice(["Evidence Room", "Crime Scene", "Lab Reception", "Vault", "Freezer 1"]),
            "location_to": random.choice(["DNA Lab", "Toxicology Lab", "Evidence Vault", "Regional Lab", "Archive Room"]),
            "witness_name": self._person(),
            "from_signature": random.choice([True, True, False]),
            "to_signature": random.choice([True, True, False]),
            "witness_signature": random.choice([True, True, False]),
            "barcode_scanned": random.choice([True, True, False]),
            "photos_taken": random.randint(0, 4),
            "status": status or random.choice(["completed", "completed", "completed", "pending_signature", "sealed", "in_transit", "rejected"]),
            "notes": random.choice(["", "Package resealed after analysis", "Transferred for rush testing", "Seal broken at destination", "Hand-delivered to examiner"]),
        }

    @keyword("Generate Forensic Report")
    def generate_forensic_report(self, case=None, author=None, days_from_now=None, status=None):
        """Generates a forensic report with findings summary, exhibits, conclusions and distribution.

        Arguments:
        - ``case`` (default ``None``): Optional case value; the default or a generated value is used when omitted.
        - ``author`` (default ``None``): Optional author value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``case_id``, ``case_number``, ``case_type``, ``requesting_agency``, ``investigator_name``, ``author_name``, ``author_title``, ``lab_name``, ``report_date``, ``submission_method``, ``exhibits_examined``, ``exhibits_returned``, ``results_summary``, ``findings_count``, ``positive_findings_count``, ``conclusion``, ``opinion``, ``limitations``, ``attachments``, ``pages``, ``signature``, ``reviewed_by``, ``quality_review_passed``, ``court_submission``, ``distribution_list``, ``confidential``, ``report_url``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forensic Report |
        """
        case = case or self.generate_forensic_case()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 5, 10]))
        conclusions = random.sample(self.CONCLUSIONS[:6], k=min(len(self.CONCLUSIONS[:6]), random.randint(1, 3)))
        return {
            "report_id": f"frep_{secrets.token_hex(5)}",
            "report_number": f"FRP-{day.year}-{random.randint(10000, 99999)}",
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "case_type": case.get("case_type"),
            "requesting_agency": case.get("requesting_agency"),
            "investigator_name": case.get("investigator_name"),
            "author_name": author or self._person(),
            "author_title": random.choice(["Forensic Scientist", "Chief Examiner", "Senior DNA Analyst", "Toxicologist", "Digital Forensics Examiner"]),
            "lab_name": random.choice(["Central Forensic Lab", "Regional Crime Lab", "DNA Laboratory", "Toxicology Laboratory", "Digital Forensics Unit"]),
            "report_date": day.isoformat(),
            "submission_method": random.choice(["LIMS Portal", "Email", "Hand Delivery", "Secure Courier", "Court Filing System"]),
            "exhibits_examined": random.randint(1, 25),
            "exhibits_returned": random.choice([True, True, False]),
            "results_summary": conclusions,
            "findings_count": random.randint(1, 12),
            "positive_findings_count": random.randint(0, 8),
            "conclusion": random.choice(["Evidence supports identification.", "No association detected.", "Results are inconclusive.", "Controlled substance confirmed.", "Digital evidence recovered and preserved.", "Additional testing recommended."]),
            "opinion": random.choice(["Within a reasonable degree of scientific certainty.", "Based on available evidence and validated methods.", "Subject to limitations noted in the report.", "No definitive conclusion can be reached."]),
            "limitations": random.choice(["", "Sample quantity was limited.", "Evidence was partially degraded.", "Device was encrypted.", "Reference samples were not provided."]),
            "attachments": random.sample(["Test results", "Laboratory worksheets", "Chain-of-custody forms", "Evidence photographs", "Instrument printouts", "DNA electropherograms", "Disk image hash report"], k=random.randint(1, 4)),
            "pages": random.randint(4, 45),
            "signature": random.choice([True, True, False]),
            "reviewed_by": self._person(),
            "quality_review_passed": random.choice([True, True, True, False]),
            "court_submission": random.choice([False, False, True]),
            "distribution_list": random.sample(["Investigating Officer", "Public Prosecutor", "Defense Counsel", "Court Clerk", "Lab Director", "Evidence Custodian"], k=random.randint(1, 4)),
            "confidential": True,
            "report_url": f"https://forensics.example.sa/reports/{secrets.token_hex(4)}.pdf",
            "status": status or random.choice(["draft", "draft", "internal_review", "peer_review", "final", "final", "submitted", "amended"]),
            "notes": random.choice(["", "Pending final peer review", "Submitted for court deadline", "Additional exhibit results to follow", "Client requested executive summary"]),
        }
