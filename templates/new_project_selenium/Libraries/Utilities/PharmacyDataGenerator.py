import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PharmacyDataGenerator:
    """
    Robot Framework library for pharmacy test data: drugs, prescriptions,
    dispense records, refill requests, adverse event reports and interaction checks.

    Examples:
    | ${drug}= | Generate Drug |
    | ${rx}= | Generate Prescription | drug=${drug} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DRUG_FORMS = ["Tablet", "Capsule", "Syrup", "Injection", "Cream", "Drops", "Inhaler"]
    DRUG_CATEGORIES = ["Analgesic", "Antibiotic", "Antihypertensive", "Antidiabetic", "Antihistamine", "Statin", "Vitamin"]
    DRUGS = [
        ("Paracetamol", 500, "mg"),
        ("Amoxicillin", 500, "mg"),
        ("Metformin", 850, "mg"),
        ("Amlodipine", 5, "mg"),
        ("Atorvastatin", 20, "mg"),
        ("Cetirizine", 10, "mg"),
        ("Omeprazole", 20, "mg"),
        ("Vitamin D3", 1000, "IU"),
    ]
    FREQUENCIES = ["once daily", "twice daily", "three times daily", "every 8 hours", "as needed"]
    ROUTES = ["oral", "topical", "intravenous", "intramuscular", "inhaled", "ophthalmic"]
    DISPENSE_STATUSES = ["pending", "ready", "dispensed", "partially_dispensed", "cancelled"]
    REFILL_STATUSES = ["requested", "approved", "rejected", "ready", "collected"]
    ADVERSE_SEVERITIES = ["mild", "moderate", "severe", "life_threatening"]
    INTERACTION_SEVERITIES = ["minor", "moderate", "major", "contraindicated"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Drug Forms")
    def get_drug_forms(self):
        """Returns supported pharmaceutical dosage forms.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Drug Forms |
        """
        return list(self.DRUG_FORMS)

    @keyword("Get Dispense Statuses")
    def get_dispense_statuses(self):
        """Returns supported dispense statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dispense Statuses |
        """
        return list(self.DISPENSE_STATUSES)

    @keyword("Generate Drug")
    def generate_drug(self, name=None, form=None, category=None, strength=None):
        """Generates a drug catalog entry.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``form`` (default ``None``): Optional form value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``strength`` (default ``None``): Optional strength value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``drug_id``, ``name``, ``generic_name``, ``brand_name``, ``form``, ``category``, ``strength``, ``route``, ``package_size``, ``unit_price``, ``currency``, ``requires_prescription``, ``manufacturer``.

        Example:
        | ${result}= | Generate Drug |
        """
        if name is None:
            name, default_strength, unit = random.choice(self.DRUGS)
            strength_value = strength or default_strength
        else:
            unit = "mg"
            strength_value = strength or random.choice([5, 10, 20, 50, 100, 250, 500])
        form = form or random.choice(self.DRUG_FORMS)
        return {
            "drug_id": f"drg_{secrets.token_hex(4)}",
            "name": name,
            "generic_name": name.lower(),
            "brand_name": f"{name.split()[0]}{random.choice(['Plus', 'Fort', 'Care', 'X'])}",
            "form": form,
            "category": category or random.choice(self.DRUG_CATEGORIES),
            "strength": f"{strength_value}{unit}",
            "route": random.choice(self.ROUTES),
            "package_size": random.choice([10, 14, 20, 28, 30, 60, 100]),
            "unit_price": round(random.uniform(3, 180), 2),
            "currency": "SAR",
            "requires_prescription": random.choice([True, True, False]),
            "manufacturer": random.choice(["SPIMACO", "Jamjoom Pharma", "Tabuk Pharmaceuticals", "NUPCO", "Riyadh Pharma"]),
        }

    @keyword("Generate Prescription")
    def generate_prescription(self, drug=None, patient_id=None, quantity=None):
        """Generates a prescription with dosing instructions and refills.

        Arguments:
        - ``drug`` (default ``None``): Optional drug value; the default or a generated value is used when omitted.
        - ``patient_id`` (default ``None``): Optional patient identifier; generated when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``prescription_id``, ``patient_id``, ``prescriber_id``, ``drug``, ``dosage``, ``frequency``, ``route``, ``duration_days``, ``quantity``, ``refills_allowed``, ``refills_remaining``, ``issued_date``, ``expires_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Prescription |
        """
        drug = drug or self.generate_drug()
        quantity = int(quantity) if quantity is not None else random.choice([10, 20, 30, 60, 90])
        issued = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "prescription_id": f"rx_{secrets.token_hex(5)}",
            "patient_id": patient_id or f"pat_{secrets.token_hex(4)}",
            "prescriber_id": f"doc_{secrets.token_hex(3)}",
            "drug": drug,
            "dosage": f"{random.choice([1, 1, 1, 2])} {drug.get('form', 'Tablet').lower()}",
            "frequency": random.choice(self.FREQUENCIES),
            "route": drug.get("route", "oral"),
            "duration_days": random.choice([3, 5, 7, 14, 30, 90]),
            "quantity": quantity,
            "refills_allowed": random.randint(0, 4),
            "refills_remaining": random.randint(0, 3),
            "issued_date": issued.isoformat(),
            "expires_date": (issued + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "status": random.choice(["active", "active", "completed", "expired", "cancelled"]),
            "notes": random.choice(["", "Take after meals", "Take with water", "Avoid alcohol", "Complete full course"]),
        }

    @keyword("Generate Dispense Record")
    def generate_dispense_record(self, prescription=None, status=None):
        """Generates a pharmacy dispense record with pricing totals.

        Arguments:
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dispense_id``, ``prescription_id``, ``patient_id``, ``pharmacist_id``, ``drug_id``, ``drug_name``, ``quantity_dispensed``, ``unit_price``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``status``, ``dispensed_at``, ``counseling_provided``.

        Example:
        | ${result}= | Generate Dispense Record |
        """
        prescription = prescription or self.generate_prescription()
        drug = prescription.get("drug", self.generate_drug())
        quantity = int(prescription.get("quantity", 30))
        unit_price = float(drug.get("unit_price", 20.0))
        subtotal = round(quantity * unit_price, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "dispense_id": f"dsp_{secrets.token_hex(5)}",
            "prescription_id": prescription.get("prescription_id"),
            "patient_id": prescription.get("patient_id"),
            "pharmacist_id": f"phm_{secrets.token_hex(3)}",
            "drug_id": drug.get("drug_id"),
            "drug_name": drug.get("name"),
            "quantity_dispensed": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "currency": drug.get("currency", "SAR"),
            "status": status or random.choice(self.DISPENSE_STATUSES),
            "dispensed_at": self._iso(self._now()),
            "counseling_provided": random.choice([True, False]),
        }

    @keyword("Generate Refill Request")
    def generate_refill_request(self, prescription=None, status=None):
        """Generates a prescription refill request.

        Arguments:
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``refill_id``, ``prescription_id``, ``patient_id``, ``drug_name``, ``status``, ``requested_at``, ``ready_at``, ``collected_at``, ``channel``, ``notes``.

        Example:
        | ${result}= | Generate Refill Request |
        """
        prescription = prescription or self.generate_prescription()
        requested = self._now() - timedelta(hours=random.randint(1, 72))
        return {
            "refill_id": f"rfx_{secrets.token_hex(5)}",
            "prescription_id": prescription.get("prescription_id"),
            "patient_id": prescription.get("patient_id"),
            "drug_name": (prescription.get("drug") or {}).get("name"),
            "status": status or random.choice(self.REFILL_STATUSES),
            "requested_at": self._iso(requested),
            "ready_at": self._iso(requested + timedelta(hours=random.randint(1, 24))) if random.random() < 0.6 else None,
            "collected_at": None,
            "channel": random.choice(["app", "call", "web", "walk_in"]),
            "notes": random.choice(["", "Patient requested earlier pickup", "Insurance check required"]),
        }

    @keyword("Generate Adverse Event Report")
    def generate_adverse_event_report(self, drug=None, severity=None):
        """Generates a pharmacovigilance adverse event report.

        Arguments:
        - ``drug`` (default ``None``): Optional drug value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``drug_id``, ``drug_name``, ``patient_id``, ``severity``, ``reaction``, ``onset_date``, ``outcome``, ``reported_to_regulator``, ``reporter_type``, ``reported_at``.

        Example:
        | ${result}= | Generate Adverse Event Report |
        """
        drug = drug or self.generate_drug()
        severity = severity or random.choice(self.ADVERSE_SEVERITIES)
        if severity not in self.ADVERSE_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        return {
            "report_id": f"aer_{secrets.token_hex(5)}",
            "drug_id": drug.get("drug_id"),
            "drug_name": drug.get("name"),
            "patient_id": f"pat_{secrets.token_hex(4)}",
            "severity": severity,
            "reaction": random.choice(["Nausea", "Rash", "Dizziness", "Headache", "Shortness of breath", "Stomach pain"]),
            "onset_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "outcome": random.choice(["recovered", "recovering", "not_recovered", "unknown"]),
            "reported_to_regulator": random.choice([True, False]),
            "reporter_type": random.choice(["patient", "pharmacist", "physician", "caregiver"]),
            "reported_at": self._iso(self._now()),
        }

    @keyword("Generate Drug Interaction Check")
    def generate_drug_interaction_check(self, drug_a=None, drug_b=None, severity=None):
        """Generates a drug-drug interaction check result.

        Arguments:
        - ``drug_a`` (default ``None``): Optional drug a value; the default or a generated value is used when omitted.
        - ``drug_b`` (default ``None``): Optional drug b value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``interaction_id``, ``drug_a``, ``drug_b``, ``severity``, ``description``, ``recommendation``, ``checked_at``.

        Example:
        | ${result}= | Generate Drug Interaction Check |
        """
        drug_a = drug_a or self.generate_drug()
        drug_b = drug_b or self.generate_drug()
        severity = severity or random.choice(self.INTERACTION_SEVERITIES)
        return {
            "interaction_id": f"ddi_{secrets.token_hex(4)}",
            "drug_a": drug_a.get("name"),
            "drug_b": drug_b.get("name"),
            "severity": severity,
            "description": f"Potential {severity} interaction between {drug_a.get('name')} and {drug_b.get('name')}.",
            "recommendation": "Monitor patient and consider alternative therapy." if severity in ("major", "contraindicated") else "No action required.",
            "checked_at": self._iso(self._now()),
        }
