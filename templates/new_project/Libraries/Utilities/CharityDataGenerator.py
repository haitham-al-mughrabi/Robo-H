import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CharityDataGenerator:
    """
    Robot Framework library for charity/nonprofit test data: donors, donation
    campaigns, donations, volunteers, shifts, grants and beneficiaries.

    Examples:
    | ${campaign}= | Generate Donation Campaign |
    | ${donation}= | Generate Donation | campaign=${campaign} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CAMPAIGN_TYPES = ["Zakat", "Sadaqah", "Waqf", "Emergency Relief", "Education", "Health", "Orphan Sponsorship", "Water"]
    DONATION_METHODS = ["card", "apple_pay", "stc_pay", "bank_transfer", "cash", "wallet"]
    DONATION_STATUSES = ["pending", "completed", "completed", "completed", "failed", "refunded"]
    FREQUENCIES = ["one_time", "monthly", "quarterly", "yearly"]
    DONOR_TYPES = ["individual", "individual", "corporate", "foundation"]
    VOLUNTEER_SKILLS = ["First Aid", "Teaching", "Logistics", "Translation", "Photography", "IT Support", "Event Management"]
    VOLUNTEER_STATUSES = ["active", "active", "pending", "inactive"]
    SHIFT_STATUSES = ["scheduled", "completed", "completed", "cancelled", "no_show"]
    REGIONS = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha", "Tabuk"]
    BENEFICIARY_CATEGORIES = ["Orphan", "Widow", "Low Income", "Student", "Elderly", "Disabled", "Refugee"]
    GRANT_STATUSES = ["submitted", "approved", "active", "completed", "rejected"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _person(self):
        return f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla', 'Faisal', 'Huda'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari', 'Al-Ghamdi'])}"

    @keyword("Get Campaign Types")
    def get_campaign_types(self):
        """Returns supported charity campaign types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Campaign Types |
        """
        return list(self.CAMPAIGN_TYPES)

    @keyword("Get Donation Methods")
    def get_donation_methods(self):
        """Returns supported donation payment methods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Donation Methods |
        """
        return list(self.DONATION_METHODS)

    @keyword("Generate Donor")
    def generate_donor(self, donor_type=None, country="Saudi Arabia"):
        """Generates a donor profile.

        Arguments:
        - ``donor_type`` (default ``None``): Optional donor type override; a realistic value is chosen when omitted.
        - ``country`` (default ``'Saudi Arabia'``): Country name override.

        Returns:
        Dictionary with keys: ``donor_id``, ``name``, ``donor_type``, ``email``, ``phone``, ``country``, ``total_donated``, ``currency``, ``recurring_donor``, ``created_at``.

        Example:
        | ${result}= | Generate Donor |
        """
        donor_type = donor_type or random.choice(self.DONOR_TYPES)
        return {
            "donor_id": f"dnr_{secrets.token_hex(5)}",
            "name": self._person() if donor_type == "individual" else random.choice(["Al Noor Foundation", "Gulf Charity Fund", "Riyadh Holdings", "Saudi Development Co."]),
            "donor_type": donor_type,
            "email": f"donor_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "country": country,
            "total_donated": round(random.uniform(0, 500000), 2),
            "currency": "SAR",
            "recurring_donor": random.choice([True, False]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1000))),
        }

    @keyword("Generate Donation Campaign")
    def generate_donation_campaign(
        self,
        name=None,
        campaign_type=None,
        goal_amount=None,
        status=None,
    ):
        """Generates a fundraising campaign with progress percentage.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``campaign_type`` (default ``None``): Optional campaign type override; a realistic value is chosen when omitted.
        - ``goal_amount`` (default ``None``): Optional goal amount override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``campaign_id``, ``name``, ``campaign_type``, ``goal_amount``, ``raised_amount``, ``progress_percent``, ``donors_count``, ``currency``, ``start_date``, ``end_date``, ``status``, ``description``.

        Example:
        | ${result}= | Generate Donation Campaign |
        """
        campaign_type = campaign_type or random.choice(self.CAMPAIGN_TYPES)
        if campaign_type not in self.CAMPAIGN_TYPES:
            raise ValueError(f"Unsupported campaign_type '{campaign_type}'")
        goal = round(float(goal_amount), 2) if goal_amount is not None else round(random.uniform(50000, 5000000), 2)
        raised = round(goal * random.uniform(0.0, 1.15), 2)
        start = date.today() - timedelta(days=random.randint(0, 60))
        end = start + timedelta(days=random.randint(15, 120))
        status = status or random.choice(["draft", "active", "active", "completed", "paused"])
        return {
            "campaign_id": f"cmp_{secrets.token_hex(5)}",
            "name": name or f"{campaign_type} Campaign {random.choice(['Ramadan', 'Winter', 'Back to School', 'Emergency', 'Water for All'])}",
            "campaign_type": campaign_type,
            "goal_amount": goal,
            "raised_amount": raised,
            "progress_percent": round(min(100.0, raised / goal * 100), 1) if goal else 0.0,
            "donors_count": random.randint(0, 5000),
            "currency": "SAR",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "status": status,
            "description": f"Fundraising campaign for {campaign_type.lower()} initiatives.",
        }

    @keyword("Generate Donation")
    def generate_donation(
        self,
        campaign=None,
        donor=None,
        amount=None,
        method=None,
        status=None,
        frequency=None,
    ):
        """Generates a donation transaction with receipt number.

        Arguments:
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``donor`` (default ``None``): Optional donor dictionary used to link donation fields.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``donation_id``, ``campaign_id``, ``campaign_type``, ``donor_id``, ``amount``, ``currency``, ``method``, ``status``, ``frequency``, ``is_recurring``, ``created_at``, ``receipt_number``, ``tax_deductible``.

        Example:
        | ${result}= | Generate Donation |
        """
        campaign = campaign or self.generate_donation_campaign()
        donor = donor or self.generate_donor()
        amount = round(float(amount), 2) if amount is not None else round(random.choice([50, 100, 250, 500, 1000, 2500, 5000]), 2)
        frequency = frequency or random.choice(self.FREQUENCIES)
        return {
            "donation_id": f"don_{secrets.token_hex(5)}",
            "campaign_id": campaign.get("campaign_id"),
            "campaign_type": campaign.get("campaign_type"),
            "donor_id": donor.get("donor_id"),
            "amount": amount,
            "currency": campaign.get("currency", "SAR"),
            "method": method or random.choice(self.DONATION_METHODS),
            "status": status or random.choice(self.DONATION_STATUSES),
            "frequency": frequency,
            "is_recurring": frequency != "one_time",
            "created_at": self._iso(self._now()),
            "receipt_number": f"RCPT-{random.randint(100000, 999999)}",
            "tax_deductible": random.choice([True, False]),
        }

    @keyword("Generate Volunteer")
    def generate_volunteer(self, name=None, status=None):
        """Generates a volunteer profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``volunteer_id``, ``name``, ``email``, ``phone``, ``skills``, ``availability``, ``city``, ``status``, ``total_hours``, ``background_check``, ``joined_at``.

        Example:
        | ${result}= | Generate Volunteer |
        """
        return {
            "volunteer_id": f"vol_{secrets.token_hex(5)}",
            "name": name or self._person(),
            "email": f"volunteer_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "skills": random.sample(self.VOLUNTEER_SKILLS, k=random.randint(1, 3)),
            "availability": random.choice(["weekdays", "weekends", "evenings", "flexible"]),
            "city": random.choice(self.REGIONS),
            "status": status or random.choice(self.VOLUNTEER_STATUSES),
            "total_hours": random.randint(0, 500),
            "background_check": random.choice([True, True, False]),
            "joined_at": self._iso(self._now() - timedelta(days=random.randint(1, 700))),
        }

    @keyword("Generate Volunteer Shift")
    def generate_volunteer_shift(self, volunteer=None, campaign=None, status=None):
        """Generates a volunteer shift assignment with computed hours.

        Arguments:
        - ``volunteer`` (default ``None``): Optional volunteer value; the default or a generated value is used when omitted.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``volunteer_id``, ``campaign_id``, ``role``, ``date``, ``start_time``, ``end_time``, ``hours``, ``status``, ``supervisor``.

        Example:
        | ${result}= | Generate Volunteer Shift |
        """
        volunteer = volunteer or self.generate_volunteer()
        campaign = campaign or self.generate_donation_campaign()
        shift_date = date.today() + timedelta(days=random.randint(-10, 14))
        start_hour = random.randint(8, 15)
        duration = random.choice([2, 3, 4, 6, 8])
        return {
            "shift_id": f"shf_{secrets.token_hex(5)}",
            "volunteer_id": volunteer.get("volunteer_id"),
            "campaign_id": campaign.get("campaign_id"),
            "role": random.choice(["Coordinator", "Helper", "Driver", "Translator", "First Aid", "Registration"]),
            "date": shift_date.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "end_time": f"{start_hour + duration:02d}:00",
            "hours": duration,
            "status": status or random.choice(self.SHIFT_STATUSES),
            "supervisor": self._person(),
        }

    @keyword("Generate Grant")
    def generate_grant(self, program_name=None, amount=None, currency="SAR", status=None):
        """Generates an institutional grant record.

        Arguments:
        - ``program_name`` (default ``None``): Optional program name override; a realistic value is chosen when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``grant_id``, ``program_name``, ``donor_organization``, ``amount``, ``currency``, ``status``, ``submitted_at``, ``approved_at``, ``reporting_due_date``, ``impact_metrics``, ``manager``, ``beneficiaries_target``, ``beneficiaries_reached``, ``regions``.

        Example:
        | ${result}= | Generate Grant |
        """
        submitted = date.today() - timedelta(days=random.randint(10, 200))
        return {
            "grant_id": f"grnt_{secrets.token_hex(5)}",
            "program_name": program_name or random.choice(["Education Support", "Clean Water", "Orphan Care", "Disaster Relief", "Healthcare Access"]),
            "donor_organization": random.choice(["King Salman Foundation", "Alwaleed Philanthropies", "Islamic Development Bank", "Global Relief Fund"]),
            "amount": round(float(amount), 2) if amount is not None else round(random.uniform(50000, 5000000), 2),
            "currency": currency,
            "status": status or random.choice(self.GRANT_STATUSES),
            "submitted_at": submitted.isoformat(),
            "approved_at": (submitted + timedelta(days=random.randint(5, 30))).isoformat() if random.random() < 0.7 else None,
            "reporting_due_date": (date.today() + timedelta(days=random.randint(15, 120))).isoformat(),
            "impact_metrics": {
                "beneficiaries_target": random.randint(50, 20000),
                "beneficiaries_reached": random.randint(0, 15000),
                "regions": random.sample(self.REGIONS, k=random.randint(1, 3)),
            },
            "manager": self._person(),
        }

    @keyword("Generate Beneficiary")
    def generate_beneficiary(self, category=None, region=None):
        """Generates a beneficiary registration record (privacy-light test data).

        Arguments:
        - ``category`` (default ``None``): Category value override.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``beneficiary_id``, ``category``, ``region``, ``household_size``, ``status``, ``registered_at``, ``assistance_type``, ``monthly_amount``, ``currency``.

        Example:
        | ${result}= | Generate Beneficiary |
        """
        return {
            "beneficiary_id": f"bnf_{secrets.token_hex(5)}",
            "category": category or random.choice(self.BENEFICIARY_CATEGORIES),
            "region": region or random.choice(self.REGIONS),
            "household_size": random.randint(1, 10),
            "status": random.choice(["registered", "verified", "active", "closed"]),
            "registered_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
            "assistance_type": random.choice(["Monthly Stipend", "Food Basket", "Education Grant", "Medical Assistance", "Housing Support"]),
            "monthly_amount": round(random.choice([0, 500, 1000, 1500, 2000]), 2),
            "currency": "SAR",
        }
