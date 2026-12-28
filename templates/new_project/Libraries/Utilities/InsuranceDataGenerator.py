import random
from datetime import date, timedelta
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class InsuranceDataGenerator:
    """
    Robot Framework library for generating insurance test data:
    policies, claims, quotes and premium calculations.

    Values are realistic test fixtures, not actuarial pricing.

    Examples:
    | ${policy}= | Generate Policy | policy_type=Auto |
    | ${claim}= | Generate Insurance Claim |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    POLICY_TYPES = ["Auto", "Home", "Health", "Travel", "Life", "Business"]
    CLAIM_STATUSES = ["Submitted", "Under Review", "Approved", "Rejected", "Paid"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Dosari", "Al-Ghamdi", "Al-Zahrani", "Al-Shammari"]

    # Base annual premium rate as a fraction of coverage per policy type.
    BASE_RATES = {
        "Auto": 0.035,
        "Home": 0.012,
        "Health": 0.085,
        "Travel": 0.015,
        "Life": 0.022,
        "Business": 0.045,
    }

    def _digits(self, count):
        return "".join(random.choices("0123456789", k=count))

    def _person_name(self):
        return f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}"

    @keyword("Generate Policy Number")
    def generate_policy_number(self, year=None):
        """Generates a policy number like ``POL-2026-12345678``.

        Arguments:
        - ``year`` (default ``None``): Optional vehicle model year.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Policy Number |
        """
        year = year or date.today().year
        return f"POL-{year}-{self._digits(8)}"

    @keyword("Generate Claim Number")
    def generate_claim_number(self, year=None):
        """Generates a claim number like ``CLM-2026-12345678``.

        Arguments:
        - ``year`` (default ``None``): Optional vehicle model year.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Claim Number |
        """
        year = year or date.today().year
        return f"CLM-{year}-{self._digits(8)}"

    @keyword("Get Insurance Policy Types")
    def get_insurance_policy_types(self):
        """Returns the supported insurance policy types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Insurance Policy Types |
        """
        return list(self.POLICY_TYPES)

    @keyword("Get Claim Statuses")
    def get_claim_statuses(self):
        """Returns the supported claim statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Claim Statuses |
        """
        return list(self.CLAIM_STATUSES)

    @keyword("Generate Policy")
    def generate_policy(self, policy_type=None, holder_name=None, currency="SAR", coverage_amount=None):
        """Generates a complete insurance policy dictionary.

        Returns keys: policy_number, holder_name, policy_type, coverage_amount,
        premium, currency, start_date, end_date, deductible, status.

        Arguments:
        - ``policy_type`` (default ``None``): Optional policy type override; a realistic value is chosen when omitted.
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``coverage_amount`` (default ``None``): Optional coverage amount override; calculated when omitted.

        Returns:
        Dictionary with keys: ``policy_number``, ``holder_name``, ``policy_type``, ``coverage_amount``, ``premium``, ``currency``, ``start_date``, ``end_date``, ``deductible``, ``status``.

        Example:
        | ${result}= | Generate Policy |
        """
        kind = policy_type or random.choice(self.POLICY_TYPES)
        if kind not in self.POLICY_TYPES:
            raise ValueError(f"Unsupported policy_type '{kind}'. Use one of: {', '.join(self.POLICY_TYPES)}")
        holder = holder_name or self._person_name()
        coverage = float(coverage_amount) if coverage_amount is not None else float(random.choice([10000, 50000, 100000, 250000, 500000]))
        rate = self.BASE_RATES.get(kind, 0.03)
        premium = round(coverage * rate * random.uniform(0.85, 1.35), 2)
        start = date.today()
        end = start + timedelta(days=365)
        return {
            "policy_number": self.generate_policy_number(start.year),
            "holder_name": holder,
            "policy_type": kind,
            "coverage_amount": round(coverage, 2),
            "premium": premium,
            "currency": currency,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "deductible": round(random.choice([0, 250, 500, 1000, 2500]), 2),
            "status": random.choice(["Active", "Active", "Active", "Pending", "Lapsed"]),
        }

    @keyword("Generate Insurance Claim")
    def generate_insurance_claim(self, policy=None, claim_type=None, currency=None):
        """Generates a claim dictionary, optionally linked to a policy dictionary.

        Returns keys: claim_number, policy_number, claimant_name, claim_type,
        incident_date, submitted_date, amount, currency, status, description.

        Arguments:
        - ``policy`` (default ``None``): Optional policy value; the default or a generated value is used when omitted.
        - ``claim_type`` (default ``None``): Optional damage claim type override.
        - ``currency`` (default ``None``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``claim_number``, ``policy_number``, ``claimant_name``, ``claim_type``, ``incident_date``, ``submitted_date``, ``amount``, ``currency``, ``status``, ``description``.

        Example:
        | ${result}= | Generate Insurance Claim |
        """
        policy = policy or self.generate_policy()
        kind = policy.get("policy_type", "Auto")
        default_claims = {
            "Auto": ["Collision", "Theft", "Windshield", "Third Party"],
            "Home": ["Fire", "Water Damage", "Burglary", "Storm"],
            "Health": ["Hospitalization", "Dental", "Optical", "Surgery"],
            "Travel": ["Trip Cancellation", "Lost Baggage", "Medical", "Delay"],
            "Life": ["Death Benefit", "Critical Illness", "Disability"],
            "Business": ["Property Damage", "Liability", "Business Interruption"],
        }
        claim_type = claim_type or random.choice(default_claims.get(kind, ["General"]))
        incident = date.today() - timedelta(days=random.randint(1, 45))
        submitted = incident + timedelta(days=random.randint(0, 10))
        max_amount = min(float(policy.get("coverage_amount", 50000)), 50000.0)
        amount = round(random.uniform(250, max(500, max_amount * 0.4)), 2)
        return {
            "claim_number": self.generate_claim_number(submitted.year),
            "policy_number": policy.get("policy_number"),
            "claimant_name": policy.get("holder_name", self._person_name()),
            "claim_type": claim_type,
            "incident_date": incident.isoformat(),
            "submitted_date": submitted.isoformat(),
            "amount": amount,
            "currency": currency or policy.get("currency", "SAR"),
            "status": random.choice(self.CLAIM_STATUSES),
            "description": f"{kind} claim for {claim_type.lower()} incident",
        }

    @keyword("Calculate Premium")
    def calculate_premium(self, policy_type, coverage_amount, age=30, risk_factor=1.0):
        """Calculates a plausible annual premium.

        Arguments:
            policy_type: One of the supported policy types.
            coverage_amount: Sum insured.
            age: Insured age (younger drivers/older health profiles add risk).
            risk_factor: Multiplier for risk adjustments.

        Returns:
            Annual premium rounded to 2 decimals.

        Example:
        | ${result}= | Calculate Premium | ${POLICY_TYPE} | 100 |
        """
        if policy_type not in self.POLICY_TYPES:
            raise ValueError(f"Unsupported policy_type '{policy_type}'")
        base = float(coverage_amount) * self.BASE_RATES[policy_type]
        age = int(age)
        age_multiplier = 1.0
        if policy_type == "Auto" and age < 25:
            age_multiplier = 1.25
        elif policy_type == "Health" and age > 55:
            age_multiplier = 1.4
        elif policy_type == "Life" and age > 45:
            age_multiplier = 1.3
        return round(base * age_multiplier * float(risk_factor), 2)

    @keyword("Generate Quote Request")
    def generate_quote_request(self, policy_type=None, currency="SAR"):
        """Generates an insurance quote request with an estimated premium.

        Arguments:
        - ``policy_type`` (default ``None``): Optional policy type override; a realistic value is chosen when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``quote_id``, ``customer_name``, ``age``, ``policy_type``, ``coverage_amount``, ``risk_factor``, ``estimated_premium``, ``currency``, ``created_at``.

        Example:
        | ${result}= | Generate Quote Request |
        """
        kind = policy_type or random.choice(self.POLICY_TYPES)
        age = random.randint(21, 65)
        coverage = float(random.choice([20000, 50000, 100000, 250000]))
        risk = round(random.uniform(0.8, 1.5), 2)
        return {
            "quote_id": f"QTE-{self._digits(8)}",
            "customer_name": self._person_name(),
            "age": age,
            "policy_type": kind,
            "coverage_amount": coverage,
            "risk_factor": risk,
            "estimated_premium": self.calculate_premium(kind, coverage, age, risk),
            "currency": currency,
            "created_at": date.today().isoformat(),
        }

    @keyword("Generate Claim Batch")
    def generate_claim_batch(self, count=3, policy=None):
        """Generates a list of claims for the same policy.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``policy`` (default ``None``): Optional policy value; the default or a generated value is used when omitted.

        Returns:
        List of generated values.

        Example:
        | ${result}= | Generate Claim Batch |
        """
        policy = policy or self.generate_policy()
        return [self.generate_insurance_claim(policy=policy) for _ in range(int(count))]
