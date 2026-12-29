import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DebtCollectionDataGenerator:
    """
    Robot Framework library for debt-collection test data: collection agencies,
    collectors, debtors, debt accounts, collection calls, promises to pay,
    payment plans, settlements and receipts.

    Examples:
    | ${agency}= | Generate Collection Agency | city=Riyadh |
    | ${debtor}= | Generate Debtor | city=Riyadh |
    | ${account}= | Generate Debt Account | agency=${agency} | debtor=${debtor} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DEBT_TYPES = ["Credit Card", "Personal Loan", "Auto Loan", "Mortgage Arrears", "Telecom Bill", "Utility Bill", "Medical Bill", "Retail Installment", "Student Loan", "Business Loan", "Overdraft", "Cheque Return", "Rent Arrears", "Tax Arrears"]
    ACCOUNT_STATUSES = ["new", "new", "contacted", "promise_to_pay", "payment_plan", "partially_paid", "in_legal", "settled", "settled", "written_off", "disputed", "closed"]
    COLLECTION_STATUSES = ["open", "open", "open", "active", "active", "on_hold", "legal", "closed", "settled"]
    DEBTOR_STATUSES = ["active", "active", "active", "located", "unreachable", "deceased", "bankrupt", "settled", "inactive"]
    CALL_OUTCOMES = ["promise_to_pay", "promise_to_pay", "partial_payment", "paid_in_full", "no_answer", "voicemail", "wrong_number", "disputed", "callback_requested", "refused", "hardship_reported"]
    CONTACT_METHODS = ["Phone", "SMS", "WhatsApp", "Email", "Letter", "Door Visit", "Field Collection"]
    CHANNELS = ["Phone Call", "SMS Reminder", "WhatsApp Message", "Email", "Collection Letter", "Field Visit", "Automated Call"]
    RISK_GRADES = ["A", "B", "C", "D", "E"]
    PRIORITIES = ["low", "normal", "normal", "high", "urgent"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Cedar Financial", "Gulf Collection Services", "Al Noor Receivables", "Kingdom Debt Solutions", "Trust Recovery", "Saudi Collection Bureau", "First Recovery", "United Debt Services"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    CREDITORS = ["Saudi National Bank", "Al Rajhi Bank", "Riyad Bank", "STC", "Mobily", "Electricity Company", "Tawuniya", "Al Nahdi", "Property Manager", "Auto Finance Co."]
    SETTLEMENT_TYPES = ["Lump Sum", "Short Pay", "Discount", "Installment Settlement", "Final Settlement"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DebtCollectionDataGenerator.FIRST_NAMES)} {random.choice(DebtCollectionDataGenerator.LAST_NAMES)}"

    @keyword("Get Debt Collection Account Statuses")
    def get_debt_collection_account_statuses(self):
        """Returns supported debt collection account statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Debt Collection Account Statuses |
        """
        return list(self.ACCOUNT_STATUSES)

    @keyword("Get Debt Types")
    def get_debt_types(self):
        """Returns supported debt types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Debt Types |
        """
        return list(self.DEBT_TYPES)

    @keyword("Generate Collection Agency")
    def generate_collection_agency(self, name=None, city=None, status=None):
        """Generates a collection agency with license, staff, services, performance metrics, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``agency_id``, ``agency_code``, ``name``, ``owner_name``, ``compliance_officer``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``collectors_count``, ``call_agents_count``, ``field_agents_count``, ``legal_team_count``, ``debt_types_handled``, ``creditor_partners``, ``collection_channels``, ``call_center_hours``, ``max_contact_attempts_per_week``, ``portfolios_active``, ``accounts_managed``, ``outstanding_balance``, ``recovery_rate_percent``, ``commission_percent``, ``success_fee_percent``, ``currency``, ``call_recording_enabled``, ``compliance_audits_yearly``, ``complaints_count``, ``complaints_resolved_percent``, ``iso_certified``, ``data_encryption``, ``debtor_portal``, ``payment_gateway``, ``legal_referral_available``, ``settlement_authority_percent``, ``first_contact_days``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Collection Agency |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        return {
            "agency_id": f"dcag_{secrets.token_hex(4)}",
            "agency_code": f"DCA-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "compliance_officer": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@collection.example.sa",
            "website": f"https://www.collection_{secrets.token_hex(2)}.example.sa",
            "license_number": f"SAMA-COL-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 1200))).isoformat(),
            "founded_year": random.randint(2005, 2023),
            "collectors_count": random.randint(5, 250),
            "call_agents_count": random.randint(5, 180),
            "field_agents_count": random.randint(0, 40),
            "legal_team_count": random.randint(0, 15),
            "debt_types_handled": random.sample(self.DEBT_TYPES, k=random.randint(5, 11)),
            "creditor_partners": random.sample(self.CREDITORS, k=random.randint(2, 6)),
            "collection_channels": random.sample(self.CHANNELS, k=random.randint(3, 6)),
            "call_center_hours": random.choice(["08:00-20:00", "08:00-18:00", "09:00-21:00", "08:00-22:00", "24/7"]),
            "max_contact_attempts_per_week": random.choice([2, 3, 4, 5]),
            "portfolios_active": random.randint(5, 400),
            "accounts_managed": random.randint(100, 50000),
            "outstanding_balance": round(random.uniform(100000, 250000000), 2),
            "recovery_rate_percent": round(random.uniform(12, 55), 1),
            "commission_percent": round(random.uniform(8, 35), 1),
            "success_fee_percent": round(random.uniform(10, 40), 1),
            "currency": "SAR",
            "call_recording_enabled": random.choice([True, True, True, False]),
            "compliance_audits_yearly": random.choice([1, 2, 4]),
            "complaints_count": random.randint(0, 30),
            "complaints_resolved_percent": round(random.uniform(70, 100), 1),
            "iso_certified": random.choice([False, False, True]),
            "data_encryption": random.choice([True, True, False]),
            "debtor_portal": random.choice([True, True, False]),
            "payment_gateway": random.choice([True, True, False]),
            "legal_referral_available": random.choice([True, True, False]),
            "settlement_authority_percent": random.choice([20, 30, 40, 50]),
            "first_contact_days": random.choice([1, 3, 5, 7, 10]),
            "rating": round(random.uniform(3.6, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "status": status or random.choice(["active", "active", "active", "active", "limited", "inactive"]),
            "notes": random.choice(["", "Strict compliance culture", "High recovery rate", "Focus on retail debt", "Banking portfolio", "Strong legal team", "24/7 call center"]),
        }

    @keyword("Generate Debt Collector")
    def generate_debt_collector(self, agency=None, name=None, status=None):
        """Generates a debt collector with role, portfolio, certifications, performance metrics and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``collector_id``, ``collector_code``, ``name``, ``gender``, ``age``, ``agency_id``, ``agency_name``, ``city``, ``phone``, ``email``, ``employee_id``, ``role``, ``team``, ``employment_type``, ``experience_years``, ``languages``, ``debt_portfolio_types``, ``certifications``, ``certification_expiry``, ``assigned_accounts_count``, ``daily_call_target``, ``calls_made_today``, ``calls_made_this_month``, ``connected_calls_this_month``, ``promises_obtained_this_month``, ``amount_recovered_this_month``, ``recovery_rate_percent``, ``quality_score``, ``complaints_count``, ``compliance_violations``, ``shift``, ``work_days``, ``hourly_rate``, ``commission_percent``, ``hire_date``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Debt Collector |
        """
        agency = agency or self.generate_collection_agency()
        name = name or self._person()
        role = random.choice(["Call Agent", "Senior Collector", "Field Collector", "Team Leader", "Skip Tracer", "Compliance Officer", "Legal Officer", "Collections Supervisor"])
        return {
            "collector_id": f"dcol_{secrets.token_hex(4)}",
            "collector_code": f"CL-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(22, 55),
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"collector_{secrets.token_hex(3)}@collection.example.sa",
            "employee_id": f"EMP-{random.randint(100000, 999999)}",
            "role": role,
            "team": random.choice(["Team A", "Team B", "Team C", "Field Team", "Legal Team", "Special Accounts"]),
            "employment_type": random.choice(["Full-time", "Full-time", "Part-time", "Contract"]),
            "experience_years": random.randint(1, 20),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog", "Egyptian Arabic"], k=random.randint(1, 3)),
            "debt_portfolio_types": random.sample(self.DEBT_TYPES, k=random.randint(2, 5)),
            "certifications": random.sample(["Certified Collector", "Negotiation Training", "Compliance Essentials", "Skip Tracing", "Conflict Resolution", "Data Privacy", "First Aid"], k=random.randint(2, 4)),
            "certification_expiry": (date.today() + timedelta(days=random.randint(30, 700))).isoformat(),
            "assigned_accounts_count": random.randint(0, 500),
            "daily_call_target": random.choice([30, 40, 50, 60, 80]),
            "calls_made_today": random.randint(0, 70),
            "calls_made_this_month": random.randint(50, 1500),
            "connected_calls_this_month": random.randint(20, 900),
            "promises_obtained_this_month": random.randint(0, 120),
            "amount_recovered_this_month": round(random.uniform(0, 180000), 2),
            "recovery_rate_percent": round(random.uniform(10, 55), 1),
            "quality_score": round(random.uniform(70, 100), 1),
            "complaints_count": random.randint(0, 4),
            "compliance_violations": random.randint(0, 2),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Field Hours", "Rotating"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "hourly_rate": round(random.uniform(35, 110), 2),
            "commission_percent": round(random.uniform(0, 12), 1),
            "hire_date": (date.today() - timedelta(days=random.randint(30, 4000))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "on_call", "training", "on_leave", "inactive"]),
            "notes": random.choice(["", "Top collector", "Great negotiator", "Handles VIP accounts", "Arabic and English", "Field specialist", "Compliance champion"]),
        }

    @keyword("Generate Debtor")
    def generate_debtor(self, name=None, city=None, status=None):
        """Generates a debtor profile with contact info, employment, income, risk indicators and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``debtor_id``, ``debtor_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``national_id``, ``phone``, ``secondary_phone``, ``email``, ``city``, ``district``, ``address``, ``residence_type``, ``employment_status``, ``employer_name``, ``occupation``, ``monthly_income``, ``monthly_obligations``, ``marital_status``, ``dependents_count``, ``preferred_language``, ``preferred_contact_method``, ``best_call_time``, ``risk_grade``, ``locatable``, ``skip_trace_required``, ``bankruptcy_flag``, ``deceased_flag``, ``vulnerable_flag``, ``hardship_flag``, ``dispute_flag``, ``cease_contact_requested``, ``accounts_count``, ``total_outstanding``, ``total_repaid``, ``last_payment_date``, ``last_contact_date``, ``contact_attempts_total``, ``promises_kept``, ``promises_broken``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Debtor |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "debtor_id": f"dbt_{secrets.token_hex(4)}",
            "debtor_number": f"DB-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(22, 70),
            "date_of_birth": (date.today() - timedelta(days=random.randint(22 * 365, 70 * 365))).isoformat(),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "secondary_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if random.choice([False, True]) else None,
            "email": f"debtor_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "residence_type": random.choice(["Owned", "Rented", "Family Home", "Company Housing"]),
            "employment_status": random.choice(["Employed", "Employed", "Self-employed", "Government", "Unemployed", "Retired", "Business Owner"]),
            "employer_name": random.choice(["Saudi Retail Group", "Gulf Tech", "Riyadh Contracting", "Desert Logistics", "City Hospital", "Self-employed", "Government Sector", "Unemployed"]),
            "occupation": random.choice(["Engineer", "Sales Manager", "Teacher", "Driver", "Accountant", "Contractor", "Trader", "Technician", "Nurse"]),
            "monthly_income": round(random.uniform(2500, 35000), 2),
            "monthly_obligations": round(random.uniform(1000, 30000), 2),
            "marital_status": random.choice(["Single", "Married", "Divorced", "Widowed"]),
            "dependents_count": random.randint(0, 8),
            "preferred_language": random.choice(["Arabic", "English", "Urdu", "Hindi"]),
            "preferred_contact_method": random.choice(self.CONTACT_METHODS),
            "best_call_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend", "Never"]),
            "risk_grade": random.choice(self.RISK_GRADES),
            "locatable": random.choice([True, True, True, False]),
            "skip_trace_required": random.choice([False, False, False, True]),
            "bankruptcy_flag": random.choice([False, False, False, True]),
            "deceased_flag": False,
            "vulnerable_flag": random.choice([False, False, False, True]),
            "hardship_flag": random.choice([False, False, False, True]),
            "dispute_flag": random.choice([False, False, False, True]),
            "cease_contact_requested": random.choice([False, False, False, True]),
            "accounts_count": random.randint(1, 5),
            "total_outstanding": round(random.uniform(500, 250000), 2),
            "total_repaid": round(random.uniform(0, 80000), 2),
            "last_payment_date": (date.today() - timedelta(days=random.randint(5, 500))).isoformat(),
            "last_contact_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat() if random.choice([False, True]) else None,
            "contact_attempts_total": random.randint(0, 40),
            "promises_kept": random.randint(0, 10),
            "promises_broken": random.randint(0, 8),
            "currency": "SAR",
            "status": status or random.choice(self.DEBTOR_STATUSES),
            "notes": random.choice(["", "Responds to SMS", "Prefers WhatsApp", "Works day shift", "Cooperative", "Hard to reach", "Requested payment plan", "Disputes amount"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1000))),
        }

    @keyword("Generate Debt Account")
    def generate_debt_account(self, agency=None, debtor=None, collector=None, debt_type=None, status=None):
        """Generates a debt account with creditor, balances, aging, interest, contact history, priority and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``debtor`` (default ``None``): Optional debtor value; the default or a generated value is used when omitted.
        - ``collector`` (default ``None``): Optional collector value; the default or a generated value is used when omitted.
        - ``debt_type`` (default ``None``): Optional debt type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``account_id``, ``account_number``, ``agency_id``, ``agency_name``, ``city``, ``debtor_id``, ``debtor_name``, ``debtor_phone``, ``collector_id``, ``collector_name``, ``creditor_name``, ``creditor_reference``, ``debt_type``, ``original_creditor``, ``account_open_date``, ``default_date``, ``due_date``, ``days_past_due``, ``aging_bucket``, ``currency``, ``principal_amount``, ``interest_amount``, ``fees_amount``, ``total_due``, ``amount_paid``, ``balance``, ``minimum_payment``, ``installment_amount``, ``interest_rate_percent``, ``late_fee_policy``, ``last_payment_date``, ``last_payment_amount``, ``last_payment_method``, ``promises_made``, ``promises_kept``, ``contact_attempts``, ``last_contact_date``, ``last_contact_outcome``, ``next_action``, ``next_action_date``, ``auto_dial``, ``priority``, ``risk_grade``, ``disputed``, ``hardship``, ``settlement_eligible``, ``settlement_floor_percent``, ``legal_eligible``, ``legal_referred``, ``write_off_eligible``, ``status``, ``notes``, ``created_at``, ``updated_at``.

        Example:
        | ${result}= | Generate Debt Account |
        """
        agency = agency or self.generate_collection_agency()
        debtor = debtor or self.generate_debtor(city=agency.get("city"))
        collector = collector or self.generate_debt_collector(agency)
        debt_type = debt_type or random.choice(agency.get("debt_types_handled", self.DEBT_TYPES))
        if debt_type not in self.DEBT_TYPES:
            debt_type = "Credit Card"
        principal = round(random.uniform(500, 150000), 2)
        interest = round(principal * random.uniform(0.0, 0.35), 2)
        fees = round(random.uniform(0, 2000), 2)
        paid = round(random.uniform(0, principal * 0.6), 2)
        balance = round(max(0.0, principal + interest + fees - paid), 2)
        due = date.today() - timedelta(days=random.randint(30, 900))
        return {
            "account_id": f"dacct_{secrets.token_hex(4)}",
            "account_number": f"DA-{random.randint(1000000, 9999999)}",
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "debtor_id": debtor.get("debtor_id"),
            "debtor_name": debtor.get("name"),
            "debtor_phone": debtor.get("phone"),
            "collector_id": collector.get("collector_id"),
            "collector_name": collector.get("name"),
            "creditor_name": random.choice(self.CREDITORS),
            "creditor_reference": f"CR-{random.randint(100000, 999999)}",
            "debt_type": debt_type,
            "original_creditor": random.choice(self.CREDITORS),
            "account_open_date": (due - timedelta(days=random.randint(90, 900))).isoformat(),
            "default_date": due.isoformat(),
            "due_date": due.isoformat(),
            "days_past_due": max(0, (date.today() - due).days),
            "aging_bucket": random.choice(["1-30", "31-60", "61-90", "91-180", "181-365", "365+"]),
            "currency": "SAR",
            "principal_amount": principal,
            "interest_amount": interest,
            "fees_amount": fees,
            "total_due": round(principal + interest + fees, 2),
            "amount_paid": paid,
            "balance": balance,
            "minimum_payment": round(balance * random.uniform(0.02, 0.1), 2),
            "installment_amount": round(balance / random.choice([6, 12, 18, 24, 36]), 2),
            "interest_rate_percent": round(random.uniform(0, 24), 2),
            "late_fee_policy": random.choice(["None", "Fixed 50 SAR", "2% monthly", "5% monthly", "Daily 1%"]),
            "last_payment_date": debtor.get("last_payment_date"),
            "last_payment_amount": round(random.uniform(0, 5000), 2),
            "last_payment_method": random.choice(["Bank Transfer", "Mada", "Cash", "Salary Deduction", "Cheque", "Online Payment"]),
            "promises_made": random.randint(0, 8),
            "promises_kept": min(random.randint(0, 5), debtor.get("promises_kept", 5)),
            "contact_attempts": random.randint(0, 30),
            "last_contact_date": debtor.get("last_contact_date"),
            "last_contact_outcome": random.choice(self.CALL_OUTCOMES),
            "next_action": random.choice(["Call debtor", "Send SMS reminder", "Send final notice", "Offer settlement", "Field visit", "Legal referral", "Close account"]),
            "next_action_date": (date.today() + timedelta(days=random.randint(0, 14))).isoformat(),
            "auto_dial": random.choice([True, True, False]),
            "priority": random.choice(self.PRIORITIES),
            "risk_grade": debtor.get("risk_grade", random.choice(self.RISK_GRADES)),
            "disputed": bool(debtor.get("dispute_flag", False)),
            "hardship": bool(debtor.get("hardship_flag", False)),
            "settlement_eligible": balance > 2000 and random.choice([True, False]),
            "settlement_floor_percent": random.choice([50, 60, 70, 75, 80]),
            "legal_eligible": balance > 20000 and random.choice([False, True]),
            "legal_referred": random.choice([False, False, False, True]) if balance > 20000 else False,
            "write_off_eligible": random.choice([False, False, True]),
            "status": status or random.choice(self.ACCOUNT_STATUSES),
            "notes": random.choice(["", "Debtor agreed to pay next salary", "Requested settlement", "Disputing interest", "Hardship case", "Locate via employer", "High priority account"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 700))),
            "updated_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Collection Call")
    def generate_collection_call(self, account=None, collector=None, debtor=None, outcome=None, status=None):
        """Generates a collection call record with contact, duration, outcome, recording, compliance and status.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``collector`` (default ``None``): Optional collector value; the default or a generated value is used when omitted.
        - ``debtor`` (default ``None``): Optional debtor value; the default or a generated value is used when omitted.
        - ``outcome`` (default ``None``): Optional outcome value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``call_id``, ``call_number``, ``agency_id``, ``agency_name``, ``account_id``, ``account_number``, ``debtor_id``, ``debtor_name``, ``phone_number``, ``collector_id``, ``collector_name``, ``call_datetime``, ``call_direction``, ``call_channel``, ``call_attempt_number``, ``connected``, ``duration_seconds``, ``outcome``, ``right_party_reached``, ``identity_verified``, ``mini_miranda_delivered``, ``debt_acknowledged``, ``amount_discussed``, ``promise_amount``, ``promise_date``, ``partial_payment_taken``, ``payment_method_offered``, ``settlement_offered``, ``settlement_amount_offered``, ``hardship_mentioned``, ``dispute_raised``, ``callback_requested``, ``callback_datetime``, ``call_recording_id``, ``recording_consent``, ``call_quality_score``, ``compliance_flag``, ``compliance_note``, ``next_action``, ``next_action_date``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Collection Call |
        """
        account = account or self.generate_debt_account()
        collector = collector or self.generate_debt_collector()
        debtor = debtor or {"debtor_id": account.get("debtor_id"), "name": account.get("debtor_name"), "phone": account.get("debtor_phone"), "city": account.get("city")}
        outcome = outcome or random.choice(self.CALL_OUTCOMES)
        if outcome not in self.CALL_OUTCOMES:
            outcome = "callback_requested"
        call_at = self._now() - timedelta(hours=random.randint(1, 120), minutes=random.randint(0, 59))
        connected = outcome not in ("no_answer", "voicemail", "wrong_number")
        duration = random.randint(15, 600) if connected else random.randint(0, 45)
        promised = outcome == "promise_to_pay"
        return {
            "call_id": f"dcall_{secrets.token_hex(5)}",
            "call_number": f"CALL-{call_at.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "agency_id": account.get("agency_id"),
            "agency_name": account.get("agency_name"),
            "account_id": account.get("account_id"),
            "account_number": account.get("account_number"),
            "debtor_id": debtor.get("debtor_id") or account.get("debtor_id"),
            "debtor_name": debtor.get("name") or account.get("debtor_name"),
            "phone_number": debtor.get("phone") or account.get("debtor_phone"),
            "collector_id": collector.get("collector_id"),
            "collector_name": collector.get("name"),
            "call_datetime": self._iso(call_at),
            "call_direction": random.choice(["Outbound", "Outbound", "Outbound", "Inbound"]),
            "call_channel": random.choice(["Outbound Dialer", "Manual Call", "Field Visit", "Callback"]),
            "call_attempt_number": random.randint(1, 12),
            "connected": connected,
            "duration_seconds": duration,
            "outcome": outcome,
            "right_party_reached": connected and random.choice([True, True, False]),
            "identity_verified": connected and random.choice([True, True, False]),
            "mini_miranda_delivered": connected and random.choice([True, True, True, False]),
            "debt_acknowledged": connected and outcome not in ("disputed", "refused", "wrong_number") and random.choice([True, True, False]),
            "amount_discussed": float(account.get("balance", 0) or 0) if connected else 0.0,
            "promise_amount": round(float(account.get("balance", 0) or 0) * random.uniform(0.1, 0.5), 2) if promised else 0.0,
            "promise_date": (call_at.date() + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat() if promised else None,
            "partial_payment_taken": outcome == "partial_payment",
            "payment_method_offered": random.choice([None, "Bank Transfer", "Mada", "Online Link", "Salary Deduction", "Cheque"]) if connected else None,
            "settlement_offered": random.choice([False, False, True]) if connected else False,
            "settlement_amount_offered": round(float(account.get("balance", 0) or 0) * random.uniform(0.6, 0.85), 2) if connected and random.choice([False, True]) else 0.0,
            "hardship_mentioned": outcome == "hardship_reported" or (connected and random.choice([False, False, True])),
            "dispute_raised": outcome == "disputed",
            "callback_requested": outcome == "callback_requested" or (connected and random.choice([False, False, True])),
            "callback_datetime": self._iso(call_at + timedelta(hours=random.randint(2, 48))) if outcome == "callback_requested" or random.choice([False, True]) else None,
            "call_recording_id": f"REC-{secrets.token_hex(5).upper()}" if random.choice([True, True, False]) else None,
            "recording_consent": random.choice([True, True, False]) if connected else False,
            "call_quality_score": round(random.uniform(65, 100), 1) if connected else None,
            "compliance_flag": random.choice([False, False, False, True]),
            "compliance_note": random.choice([None, None, None, "Called outside permitted hours", "Third party disclosure concern", "Missed mini-miranda", "Tone warning"]),
            "next_action": random.choice(["Send payment link", "Follow up on promise", "Offer payment plan", "Escalate to legal", "Close account", "Retry call"]),
            "next_action_date": (call_at.date() + timedelta(days=random.choice([1, 3, 7, 14]))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "completed", "pending_follow_up", "disputed", "escalated", "cancelled"]),
            "notes": random.choice(["", "Debtor cooperative", "Requested email summary", "Angry tone", "Paid part now", "Promised on salary day", "Number disconnected"]),
        }

    @keyword("Generate Promise To Pay")
    def generate_promise_to_pay(self, account=None, caller=None, amount=None, days_from_now=None, status=None):
        """Generates a promise-to-pay record with promised amount, date, channel, kept status and notes.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``caller`` (default ``None``): Optional caller value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``promise_id``, ``promise_number``, ``agency_id``, ``agency_name``, ``account_id``, ``account_number``, ``debtor_id``, ``debtor_name``, ``debtor_phone``, ``created_by_collector_id``, ``created_by_collector_name``, ``created_at``, ``promise_channel``, ``promise_date``, ``promise_amount``, ``account_balance_at_promise``, ``percentage_of_balance``, ``currency``, ``payment_method``, ``commitment_level``, ``reason_for_delay``, ``requires_reminder``, ``reminder_days_before``, ``reminder_sent``, ``reminder_channel``, ``kept``, ``paid_amount``, ``paid_date``, ``partially_kept``, ``broken``, ``broken_reason``, ``follow_up_required``, ``next_follow_up_date``, ``escalation_triggered``, ``notes``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Promise To Pay |
        """
        account = account or self.generate_debt_account()
        balance = float(account.get("balance", 10000) or 10000)
        amount = round(float(amount) if amount is not None else min(balance, max(200, balance * random.uniform(0.1, 0.5))), 2)
        promise_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([1, 3, 7, 14, 30]))
        created = self._now() - timedelta(days=random.randint(0, 20))
        kept = random.choice([True, False]) if promise_day < date.today() else None
        return {
            "promise_id": f"dptp_{secrets.token_hex(5)}",
            "promise_number": f"PTP-{random.randint(100000, 999999)}",
            "agency_id": account.get("agency_id"),
            "agency_name": account.get("agency_name"),
            "account_id": account.get("account_id"),
            "account_number": account.get("account_number"),
            "debtor_id": account.get("debtor_id"),
            "debtor_name": account.get("debtor_name"),
            "debtor_phone": account.get("debtor_phone"),
            "created_by_collector_id": caller.get("collector_id") if isinstance(caller, dict) else account.get("collector_id"),
            "created_by_collector_name": caller.get("name") if isinstance(caller, dict) else account.get("collector_name"),
            "created_at": self._iso(created),
            "promise_channel": random.choice(["Phone", "WhatsApp", "Email", "SMS Response", "Online Portal"]),
            "promise_date": promise_day.isoformat(),
            "promise_amount": amount,
            "account_balance_at_promise": balance,
            "percentage_of_balance": round(amount * 100.0 / max(1, balance), 1),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Mada", "Cash", "Salary Deduction", "Cheque", "Online Payment"]),
            "commitment_level": random.choice(["strong", "strong", "moderate", "weak"]),
            "reason_for_delay": random.choice(["Waiting for salary", "Awaiting bonus", "Medical expenses", "Business cash flow", "Family obligations", "No reason provided", "Job loss"]),
            "requires_reminder": random.choice([True, True, True, False]),
            "reminder_days_before": random.choice([1, 2, 3, 7]),
            "reminder_sent": random.choice([False, True]),
            "reminder_channel": random.choice([None, "SMS", "WhatsApp", "Call"]),
            "kept": kept,
            "paid_amount": amount if kept else 0.0,
            "paid_date": promise_day.isoformat() if kept else None,
            "partially_kept": (not kept) and random.choice([False, True]) if kept is not None else None,
            "broken": (kept is False),
            "broken_reason": random.choice([None, None, "Did not answer", "Said funds unavailable", "Paid different amount", "Cancelled promise"]) if kept is False else None,
            "follow_up_required": kept is not True,
            "next_follow_up_date": (promise_day + timedelta(days=random.randint(1, 7))).isoformat() if kept is False else promise_day.isoformat() if kept is None else None,
            "escalation_triggered": kept is False and random.choice([False, True]),
            "notes": random.choice(["", "Debtor confirmed by WhatsApp", "Salary date confirmed", "Asked for receipt", "Requested split payment", "Spouse aware of debt"]),
            "status": status or ("kept" if kept else "broken" if kept is False else random.choice(["pending", "pending", "confirmed", "confirmed"])),
            "updated_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
        }

    @keyword("Generate Debt Payment Plan")
    def generate_debt_payment_plan(self, account=None, collector=None, installments_count=None, status=None):
        """Generates a debt payment plan with installments schedule, totals, approval, compliance and status.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``collector`` (default ``None``): Optional collector value; the default or a generated value is used when omitted.
        - ``installments_count`` (default ``None``): Optional number of installments items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``agency_id``, ``agency_name``, ``account_id``, ``account_number``, ``debtor_id``, ``debtor_name``, ``collector_id``, ``collector_name``, ``created_date``, ``original_balance``, ``down_payment``, ``financed_amount``, ``installments_count``, ``installment_amount``, ``frequency``, ``first_due_date``, ``last_due_date``, ``interest_or_fee_percent``, ``total_plan_amount``, ``currency``, ``paid_installments``, ``amount_paid_to_date``, ``remaining_balance``, ``schedule``, ``payment_method``, ``auto_pay_enabled``, ``auto_pay_token``, ``first_payment_missed``, ``grace_period_days``, ``late_fee``, ``hardship_plan``, ``hardship_reason``, ``customer_signed``, ``agreement_document_url``, ``approved_by``, ``approval_date``, ``review_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Debt Payment Plan |
        """
        account = account or self.generate_debt_account()
        collector = collector or self.generate_debt_collector()
        balance = float(account.get("balance", 10000) or 10000)
        count = int(installments_count) if installments_count is not None else random.choice([3, 6, 9, 12, 18, 24, 36])
        down = round(balance * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        remaining = round(balance - down, 2)
        installment_amount = round(remaining / count, 2)
        start = date.today() + timedelta(days=random.choice([0, 0, 7, 14]))
        schedule = []
        for i in range(min(count, 12)):
            schedule.append({"number": i + 1, "due_date": (start + timedelta(days=30 * i)).isoformat(), "amount": installment_amount, "paid": random.choice([False, True]) if i == 0 else False})
        paid_so_far = round(sum(i["amount"] for i in schedule if i["paid"]), 2)
        return {
            "plan_id": f"dpp_{secrets.token_hex(5)}",
            "plan_number": f"PLAN-{random.randint(100000, 999999)}",
            "agency_id": account.get("agency_id"),
            "agency_name": account.get("agency_name"),
            "account_id": account.get("account_id"),
            "account_number": account.get("account_number"),
            "debtor_id": account.get("debtor_id"),
            "debtor_name": account.get("debtor_name"),
            "collector_id": collector.get("collector_id"),
            "collector_name": collector.get("name"),
            "created_date": date.today().isoformat(),
            "original_balance": balance,
            "down_payment": down,
            "financed_amount": remaining,
            "installments_count": count,
            "installment_amount": installment_amount,
            "frequency": random.choice(["Monthly", "Monthly", "Biweekly", "Weekly"]),
            "first_due_date": start.isoformat(),
            "last_due_date": (start + timedelta(days=30 * (count - 1))).isoformat(),
            "interest_or_fee_percent": round(random.uniform(0, 6), 2),
            "total_plan_amount": round(down + installment_amount * count, 2),
            "currency": "SAR",
            "paid_installments": sum(1 for i in schedule if i["paid"]),
            "amount_paid_to_date": paid_so_far,
            "remaining_balance": round(max(0.0, balance - paid_so_far), 2),
            "schedule": schedule,
            "payment_method": random.choice(["Bank Transfer", "Salary Deduction", "Mada Recurring", "Online Payment", "Cheque"]),
            "auto_pay_enabled": random.choice([True, True, False]),
            "auto_pay_token": f"AP-{secrets.token_hex(4).upper()}" if random.choice([False, True]) else None,
            "first_payment_missed": random.choice([False, False, False, True]),
            "grace_period_days": random.choice([3, 5, 7, 10]),
            "late_fee": round(random.uniform(0, 150), 2),
            "hardship_plan": random.choice([False, False, False, True]),
            "hardship_reason": random.choice([None, None, "Job loss", "Medical issue", "Reduced hours", "Family emergency"]),
            "customer_signed": random.choice([True, True, False]),
            "agreement_document_url": f"https://docs.collection.example.sa/plans/{secrets.token_hex(4)}.pdf",
            "approved_by": self._person(),
            "approval_date": date.today().isoformat(),
            "review_date": (date.today() + timedelta(days=random.choice([30, 60, 90]))).isoformat(),
            "status": status or random.choice(["draft", "pending_approval", "active", "active", "active", "completed", "completed", "defaulted", "cancelled"]),
            "notes": random.choice(["", "Debtor requested low installment", "Salary deduction arranged", "First payment received", "Plan approved by supervisor", "Set reminder before due date"]),
        }

    @keyword("Generate Debt Settlement")
    def generate_debt_settlement(self, account=None, collector=None, settlement_type=None, status=None):
        """Generates a debt settlement offer with original balance, settlement amount, approvals, payment and status.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``collector`` (default ``None``): Optional collector value; the default or a generated value is used when omitted.
        - ``settlement_type`` (default ``None``): Optional settlement type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``settlement_id``, ``settlement_number``, ``agency_id``, ``agency_name``, ``account_id``, ``account_number``, ``debtor_id``, ``debtor_name``, ``debtor_phone``, ``creditor_name``, ``collector_id``, ``collector_name``, ``settlement_type``, ``original_balance``, ``settlement_amount``, ``savings_amount``, ``savings_percent``, ``settlement_percent``, ``reason``, ``payment_terms``, ``expiration_date``, ``offer_date``, ``currency``, ``approved_by_creditor``, ``approval_date``, ``approval_reference``, ``debtor_accepted``, ``acceptance_date``, ``accepted_channel``, ``payment_received``, ``amount_received``, ``payment_date``, ``payment_method``, ``remaining_balance_after``, ``credit_report_updated``, ``release_letter_sent``, ``legal_review_required``, ``legal_review_completed``, ``tax_implications_noted``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Debt Settlement |
        """
        account = account or self.generate_debt_account()
        collector = collector or self.generate_debt_collector()
        balance = float(account.get("balance", 10000) or 10000)
        settlement_type = settlement_type or random.choice(self.SETTLEMENT_TYPES)
        if settlement_type not in self.SETTLEMENT_TYPES:
            settlement_type = "Lump Sum"
        percent = random.uniform(0.55, 0.9)
        settlement_amount = round(balance * percent, 2)
        savings = round(balance - settlement_amount, 2)
        expiration = date.today() + timedelta(days=random.choice([7, 14, 21, 30]))
        accepted = random.choice([True, True, False])
        paid = accepted and random.choice([True, False])
        return {
            "settlement_id": f"dset_{secrets.token_hex(5)}",
            "settlement_number": f"SET-{random.randint(100000, 999999)}",
            "agency_id": account.get("agency_id"),
            "agency_name": account.get("agency_name"),
            "account_id": account.get("account_id"),
            "account_number": account.get("account_number"),
            "debtor_id": account.get("debtor_id"),
            "debtor_name": account.get("debtor_name"),
            "debtor_phone": account.get("debtor_phone"),
            "creditor_name": account.get("creditor_name"),
            "collector_id": collector.get("collector_id"),
            "collector_name": collector.get("name"),
            "settlement_type": settlement_type,
            "original_balance": balance,
            "settlement_amount": settlement_amount,
            "savings_amount": savings,
            "savings_percent": round(savings * 100.0 / max(1, balance), 1),
            "settlement_percent": round(percent * 100, 1),
            "reason": random.choice(["Lump sum payment", "Hardship", "Settlement program", "Legal cost reduction", "Long outstanding debt", "Portfolio recovery", "Prompt payment offer"]),
            "payment_terms": random.choice(["Single payment", "2 payments in 30 days", "3 payments in 60 days", "4 payments in 90 days", "6 payments in 180 days"]),
            "expiration_date": expiration.isoformat(),
            "offer_date": date.today().isoformat(),
            "currency": "SAR",
            "approved_by_creditor": accepted,
            "approval_date": date.today().isoformat() if accepted else None,
            "approval_reference": f"APR-{random.randint(100000, 999999)}" if accepted else None,
            "debtor_accepted": accepted and random.choice([True, True, False]),
            "acceptance_date": date.today().isoformat() if accepted else None,
            "accepted_channel": random.choice(["Phone", "Email", "WhatsApp", "Signed Form", "Online Portal"]) if accepted else None,
            "payment_received": paid,
            "amount_received": settlement_amount if paid else 0.0,
            "payment_date": date.today().isoformat() if paid else None,
            "payment_method": random.choice(["Bank Transfer", "Cash", "Cheque", "Mada", "Online Payment"]) if accepted else None,
            "remaining_balance_after": 0.0 if paid else balance,
            "credit_report_updated": random.choice([False, True]) if paid else False,
            "release_letter_sent": random.choice([False, True]) if paid else False,
            "legal_review_required": savings > 50000 or random.choice([False, False, True]),
            "legal_review_completed": random.choice([False, True]) if accepted else False,
            "tax_implications_noted": random.choice([False, False, True]),
            "notes": random.choice(["", "Debtor paying lump sum", "Hardship approved", "Collection stopped after payment", "Final settlement offer", "Awaiting creditor approval"]),
            "status": status or ("completed" if paid else random.choice(["draft", "pending_approval", "offered", "offered", "accepted", "accepted", "rejected", "expired", "cancelled"])),
        }

    @keyword("Generate Debt Collection Receipt")
    def generate_debt_collection_receipt(self, account=None, payment_amount=None, payment_method=None, status=None):
        """Generates a debt collection payment receipt with allocation, balance after, method, reference and status.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``payment_amount`` (default ``None``): Optional payment amount override; calculated when omitted.
        - ``payment_method`` (default ``None``): Optional payment method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``receipt_id``, ``receipt_number``, ``agency_id``, ``agency_name``, ``account_id``, ``account_number``, ``debtor_id``, ``debtor_name``, ``paying_party_name``, ``payment_datetime``, ``payment_date``, ``payment_amount``, ``principal_paid``, ``interest_paid``, ``fees_paid``, ``previous_balance``, ``new_balance``, ``payment_method``, ``payment_reference``, ``bank_name``, ``cheque_number``, ``cashier_or_collector``, ``branch_city``, ``currency``, ``settlement_related``, ``settlement_id``, ``plan_related``, ``plan_installment_number``, ``account_closed``, ``closure_letter_required``, ``credit_bureau_updated``, ``receipt_printed``, ``receipt_emailed``, ``sms_confirmation_sent``, ``reconciled``, ``reconciled_date``, ``refunded``, ``refund_amount``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Debt Collection Receipt |
        """
        account = account or self.generate_debt_account()
        balance = float(account.get("balance", 10000) or 10000)
        amount = round(float(payment_amount) if payment_amount is not None else min(balance, max(100, balance * random.uniform(0.1, 1.0))), 2)
        paid_at = self._now() - timedelta(hours=random.randint(1, 240))
        principal_paid = round(min(amount, float(account.get("principal_amount", amount) or amount)), 2)
        interest_paid = round(max(0.0, min(amount - principal_paid, float(account.get("interest_amount", 0) or 0))), 2)
        fees_paid = round(max(0.0, amount - principal_paid - interest_paid), 2)
        new_balance = round(max(0.0, balance - amount), 2)
        return {
            "receipt_id": f"drcp_{secrets.token_hex(5)}",
            "receipt_number": f"DRC-{paid_at.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "agency_id": account.get("agency_id"),
            "agency_name": account.get("agency_name"),
            "account_id": account.get("account_id"),
            "account_number": account.get("account_number"),
            "debtor_id": account.get("debtor_id"),
            "debtor_name": account.get("debtor_name"),
            "paying_party_name": account.get("debtor_name"),
            "payment_datetime": self._iso(paid_at),
            "payment_date": paid_at.date().isoformat(),
            "payment_amount": amount,
            "principal_paid": principal_paid,
            "interest_paid": interest_paid,
            "fees_paid": fees_paid,
            "previous_balance": balance,
            "new_balance": new_balance,
            "payment_method": payment_method or random.choice(["Bank Transfer", "Mada", "Cash", "Cheque", "STC Pay", "Online Payment", "Salary Deduction"]),
            "payment_reference": f"REF-{secrets.token_hex(5).upper()}",
            "bank_name": random.choice(["Al Rajhi Bank", "Saudi National Bank", "Riyad Bank", "Alinma Bank", "Bank Albilad", "Cash Office"]),
            "cheque_number": f"CHQ-{random.randint(100000, 999999)}" if random.choice([False, False, True]) else None,
            "cashier_or_collector": self._person(),
            "branch_city": account.get("city", random.choice(self.CITIES)),
            "currency": "SAR",
            "settlement_related": random.choice([False, False, False, True]),
            "settlement_id": f"dset_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "plan_related": random.choice([False, False, True]),
            "plan_installment_number": random.randint(1, 12) if random.choice([False, True]) else None,
            "account_closed": new_balance <= 0.01,
            "closure_letter_required": new_balance <= 0.01 and random.choice([True, True, False]),
            "credit_bureau_updated": new_balance <= 0.01 and random.choice([False, True]),
            "receipt_printed": random.choice([True, True, False]),
            "receipt_emailed": random.choice([True, False]),
            "sms_confirmation_sent": random.choice([True, True, False]),
            "reconciled": random.choice([True, True, True, False]),
            "reconciled_date": (paid_at.date() + timedelta(days=1)).isoformat() if random.choice([False, True]) else None,
            "refunded": random.choice([False, False, False, True]),
            "refund_amount": round(amount, 2) if random.choice([False, False, False, True]) else 0.0,
            "status": status or random.choice(["completed", "completed", "completed", "completed", "pending_clearance", "reversed", "refunded"]),
            "notes": random.choice(["", "Paid in full - account closed", "Partial payment received", "Debtor requested receipt by email", "Payment under clearance", "Installment payment"]),
        }
