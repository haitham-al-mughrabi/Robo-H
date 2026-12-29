import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MortgageDataGenerator:
    """
    Robot Framework library for mortgage/home-loan test data: lenders, borrowers,
    properties, applications, rate locks, appraisals, underwriting conditions,
    closing disclosures and payments.

    Examples:
    | ${lender}= | Generate Mortgage Lender | lender_type=Bank |
    | ${borrower}= | Generate Mortgage Borrower | city=Riyadh |
    | ${application}= | Generate Mortgage Application | borrower=${borrower} | lender=${lender} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LOAN_TYPES = ["Conventional", "FHA", "VA", "Jumbo", "Interest-Only", "Fixed-Rate", "Adjustable-Rate", "Bridge Loan", "Construction Loan", "Home Equity", "Sukuk Mortgage", "Islamic Murabaha", "Islamic Ijara"]
    PROPERTY_TYPES = ["Villa", "Apartment", "Townhouse", "Compound Unit", "Land Plot", "Commercial Office", "Retail Unit", "Warehouse", "Farm", "Mixed-use Building"]
    LENDER_TYPES = ["Bank", "Islamic Bank", "Mortgage Company", "Credit Union", "Government Housing Program", "Private Lender", "Fintech Lender"]
    APPLICATION_STATUSES = ["inquiry", "pre_qualified", "pre_approved", "submitted", "under_review", "conditional_approval", "approved", "approved", "ready_to_close", "funded", "denied", "withdrawn", "expired"]
    CONDITION_STATUSES = ["open", "open", "submitted", "under_review", "satisfied", "satisfied", "waived", "escalated"]
    CONDITION_TYPES = ["Income verification", "Employment verification", "Bank statement", "Tax return", "Appraisal review", "Title search", "Insurance binder", "Gift letter", "Down payment source", "Credit explanation", "Property survey", "HOA documents"]
    EMPLOYMENT_TYPES = ["Salaried", "Self-employed", "Freelancer", "Government employee", "Retired", "Business owner", "Contractor"]
    LOCK_PERIODS = [15, 30, 45, 60, 90, 120, 180]
    PAYMENT_METHODS = ["Bank Transfer", "SADAD", "Direct Debit", "Mada", "Cheque", "Cash"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    LENDERS = ["Al Rajhi Bank", "Saudi National Bank", "Riyad Bank", "SAB", "Alinma Bank", "Bank Albilad", "Kingdom Mortgage", "Gulf Finance House", "Saudi Housing Program"]
    APPRAISERS = ["Saudi Valuation Co.", "Gulf Appraisal Group", "PropertyPro", "Al Noor Valuations", "National Appraisal Center", "Independent Appraiser"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MortgageDataGenerator.FIRST_NAMES)} {random.choice(MortgageDataGenerator.LAST_NAMES)}"

    @keyword("Get Mortgage Loan Types")
    def get_mortgage_loan_types(self):
        """Returns supported mortgage loan types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mortgage Loan Types |
        """
        return list(self.LOAN_TYPES)

    @keyword("Get Mortgage Property Types")
    def get_mortgage_property_types(self):
        """Returns supported mortgaged property types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mortgage Property Types |
        """
        return list(self.PROPERTY_TYPES)

    @keyword("Generate Mortgage Lender")
    def generate_mortgage_lender(self, name=None, lender_type=None, city=None, status=None):
        """Generates a mortgage lender with rates, fees, loan types, approval turnaround and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``lender_type`` (default ``None``): Optional lender type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lender_id``, ``lender_code``, ``name``, ``lender_type``, ``city``, ``website``, ``phone``, ``contact_email``, ``license_number``, ``license_valid_until``, ``supported_loan_types``, ``supported_property_types``, ``min_down_payment_percent``, ``min_loan_amount``, ``max_loan_amount``, ``min_salary``, ``max_term_years``, ``indicative_rate_percent``, ``fixed_rate_percent``, ``variable_rate_percent``, ``apr_percent``, ``origination_fee_percent``, ``origination_fee_flat``, ``processing_fee``, ``valuation_fee``, ``early_settlement_fee_percent``, ``preapproval_days``, ``underwriting_days``, ``funding_days``, ``max_ltv_percent``, ``max_dti_percent``, ``sharia_compliant``, ``online_application``, ``branch_network``, ``customer_rating``, ``reviews_count``, ``market_share_percent``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mortgage Lender |
        """
        city = city or random.choice(self.CITIES)
        lender_type = lender_type or random.choice(self.LENDER_TYPES)
        if lender_type not in self.LENDER_TYPES:
            lender_type = "Bank"
        name = name or random.choice(self.LENDERS)
        return {
            "lender_id": f"mlnd_{secrets.token_hex(4)}",
            "lender_code": f"LN-{random.randint(100, 999)}",
            "name": name,
            "lender_type": lender_type,
            "city": city,
            "website": f"https://www.{name.lower().replace(' ', '')}.example.sa",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "contact_email": f"mortgage_{secrets.token_hex(3)}@lender.example.sa",
            "license_number": f"SAMA-{random.randint(10000, 99999)}",
            "license_valid_until": (date.today() + timedelta(days=random.randint(30, 1200))).isoformat(),
            "supported_loan_types": random.sample(self.LOAN_TYPES, k=random.randint(3, 7)),
            "supported_property_types": random.sample(self.PROPERTY_TYPES, k=random.randint(3, 7)),
            "min_down_payment_percent": random.choice([0, 5, 10, 15, 20]),
            "min_loan_amount": round(random.uniform(200000, 1000000), 2),
            "max_loan_amount": round(random.uniform(3000000, 15000000), 2),
            "min_salary": round(random.uniform(3000, 15000), 2),
            "max_term_years": random.choice([20, 25, 30]),
            "indicative_rate_percent": round(random.uniform(3.2, 6.5), 2),
            "fixed_rate_percent": round(random.uniform(4.0, 7.0), 2),
            "variable_rate_percent": round(random.uniform(3.5, 6.8), 2),
            "apr_percent": round(random.uniform(3.8, 7.2), 2),
            "origination_fee_percent": round(random.uniform(0.0, 1.5), 2),
            "origination_fee_flat": round(random.uniform(0, 5000), 2),
            "processing_fee": round(random.uniform(500, 5000), 2),
            "valuation_fee": round(random.uniform(1000, 4000), 2),
            "early_settlement_fee_percent": random.choice([0, 0, 0.5, 1.0, 1.5]),
            "preapproval_days": random.randint(1, 10),
            "underwriting_days": random.randint(3, 21),
            "funding_days": random.randint(3, 15),
            "max_ltv_percent": random.choice([80, 85, 90, 95, 100]),
            "max_dti_percent": random.choice([40, 45, 50, 55]),
            "sharia_compliant": "Islamic" in lender_type or random.choice([True, False]),
            "online_application": random.choice([True, True, False]),
            "branch_network": random.choice([True, True, False]),
            "customer_rating": round(random.uniform(3.2, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "market_share_percent": round(random.uniform(1, 35), 1),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "limited_products", "inactive"]),
            "notes": random.choice(["", "Fast pre-approval", "Strong for first-time buyers", "Sukuk-compliant products", "High service fees", "Expanding to new cities"]),
        }

    @keyword("Generate Mortgage Borrower")
    def generate_mortgage_borrower(self, name=None, employment_type=None, city=None, status=None):
        """Generates a mortgage borrower with income, credit, obligations, savings and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``employment_type`` (default ``None``): Optional employment type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``borrower_id``, ``borrower_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``national_id``, ``nationality``, ``phone``, ``email``, ``city``, ``address``, ``marital_status``, ``dependents``, ``employment_type``, ``employer_name``, ``job_title``, ``years_employed``, ``monthly_salary``, ``other_income``, ``monthly_obligations``, ``rent_payment``, ``savings``, ``down_payment_available``, ``credit_score``, ``credit_band``, ``bankruptcy_history``, ``late_payments_last_year``, ``existing_mortgage``, ``first_time_buyer``, ``co_borrower``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mortgage Borrower |
        """
        name = name or self._person()
        employment_type = employment_type or random.choice(self.EMPLOYMENT_TYPES)
        if employment_type not in self.EMPLOYMENT_TYPES:
            employment_type = "Salaried"
        city = city or random.choice(self.CITIES)
        salary = round(random.uniform(6000, 65000), 2)
        credit = random.randint(580, 830)
        obligations = round(salary * random.uniform(0.05, 0.3), 2)
        return {
            "borrower_id": f"mbor_{secrets.token_hex(4)}",
            "borrower_number": f"BR-{random.randint(10000, 99999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "age": random.randint(22, 62),
            "date_of_birth": (date.today() - timedelta(days=random.randint(22, 62) * 365)).isoformat(),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Resident", "GCC National"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"borrower_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "marital_status": random.choice(["Single", "Married", "Married", "Divorced", "Widowed"]),
            "dependents": random.randint(0, 5),
            "employment_type": employment_type,
            "employer_name": random.choice(["Government Ministry", "Saudi Aramco", "SABIC", "Tech Company", "Private Corporation", "Medical Group", "School", "Own Business", "Self-employed"]),
            "job_title": random.choice(["Engineer", "Teacher", "Manager", "Doctor", "Accountant", "Consultant", "Sales Manager", "Nurse", "IT Specialist", "Business Owner"]),
            "years_employed": round(random.uniform(0.5, 20), 1),
            "monthly_salary": salary,
            "other_income": round(random.uniform(0, 15000), 2) if random.random() < 0.4 else 0.0,
            "monthly_obligations": obligations,
            "rent_payment": round(random.uniform(0, 8000), 2) if random.random() < 0.4 else 0.0,
            "savings": round(random.uniform(10000, 600000), 2),
            "down_payment_available": round(random.uniform(30000, 900000), 2),
            "credit_score": credit,
            "credit_band": "excellent" if credit >= 760 else "good" if credit >= 700 else "fair" if credit >= 640 else "poor",
            "bankruptcy_history": random.choice([False, False, False, True]),
            "late_payments_last_year": random.choice([0, 0, 0, 0, 1, 2, 3]),
            "existing_mortgage": random.choice([False, False, True]),
            "first_time_buyer": random.choice([True, True, False]),
            "co_borrower": random.choice([False, False, True]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "pre_qualified", "under_review", "closed", "inactive"]),
            "notes": random.choice(["", "Stable government job", "Self-employed - needs extra documents", "Good savings history", "First-time buyer", "Co-borrower spouse"]),
        }

    @keyword("Generate Mortgage Property")
    def generate_mortgage_property(self, property_type=None, city=None, price=None, status=None):
        """Generates a mortgaged property with type, area, valuation, occupancy and legal details.

        Arguments:
        - ``property_type`` (default ``None``): Optional property type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``property_id``, ``property_code``, ``property_type``, ``city``, ``district``, ``address``, ``plot_area_sqm``, ``building_area_sqm``, ``bedrooms``, ``bathrooms``, ``parking_spaces``, ``year_built``, ``construction_status``, ``finishing``, ``ownership_type``, ``title_deed_number``, ``title_deed_verified``, ``buyer_name``, ``seller_name``, ``seller_type``, ``asking_price``, ``agreed_price``, ``appraised_value``, ``currency``, ``occupied``, ``tenant_occupied``, ``rental_income_monthly``, ``mortgage_required``, ``land_facing``, ``street_width_m``, ``has_pool``, ``has_elevator``, ``utilities_connected``, ``commission_agreement_signed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mortgage Property |
        """
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            property_type = "Villa"
        city = city or random.choice(self.CITIES)
        district = random.choice(self.DISTRICTS)
        area = round(random.uniform(60, 1200) if property_type in ("Villa", "Land Plot", "Farm", "Warehouse") else random.uniform(50, 450), 1)
        price = round(float(price), 2) if price is not None else round(area * random.uniform(2500, 7500), 2)
        return {
            "property_id": f"mprp_{secrets.token_hex(4)}",
            "property_code": f"MP-{city[:3].upper()}-{random.randint(10000, 99999)}",
            "property_type": property_type,
            "city": city,
            "district": district,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street', 'Corniche Road'])}, {district}, {city}",
            "plot_area_sqm": round(area * random.uniform(1.1, 2.0), 1),
            "building_area_sqm": area,
            "bedrooms": random.randint(0, 7),
            "bathrooms": random.randint(1, 6),
            "parking_spaces": random.randint(0, 6),
            "year_built": random.randint(1990, 2025),
            "construction_status": random.choice(["Ready", "Ready", "Ready", "Off-plan", "Under Construction"]),
            "finishing": random.choice(["Standard", "Good", "Luxury", "Super Lux", "Shell & Core"]),
            "ownership_type": random.choice(["Freehold", "Leasehold", "Fractional", "Government Grant", "Inherited"]),
            "title_deed_number": f"TD-{random.randint(100000, 999999)}",
            "title_deed_verified": random.choice([True, True, False]),
            "buyer_name": self._person(),
            "seller_name": self._person(),
            "seller_type": random.choice(["Individual", "Developer", "Auction", "Bank Sale", "Government"]),
            "asking_price": price,
            "agreed_price": round(price * random.uniform(0.94, 1.0), 2),
            "appraised_value": None,
            "currency": "SAR",
            "occupied": random.choice([False, True]),
            "tenant_occupied": random.choice([False, False, True]),
            "rental_income_monthly": round(random.uniform(0, 18000), 2) if random.random() < 0.3 else 0.0,
            "mortgage_required": random.choice([True, True, True, False]),
            "land_facing": random.choice(["North", "South", "East", "West", "Corner"]),
            "street_width_m": round(random.uniform(6, 35), 1),
            "has_pool": random.choice([False, False, False, True]),
            "has_elevator": random.choice([False, False, True]),
            "utilities_connected": random.choice([True, True, False]),
            "commission_agreement_signed": random.choice([True, True, False]),
            "status": status or random.choice(["listed", "reserved", "under_offer", "sale_pending", "appraised", "sold", "under_construction", "withdrawn"]),
            "notes": random.choice(["", "Motivated seller", "Vacant on transfer", "Tenant in place", "Prime location", "Needs minor renovation", "New developer project"]),
        }

    @keyword("Generate Mortgage Application")
    def generate_mortgage_application(self, borrower=None, property=None, lender=None, loan_type=None, status=None):
        """Generates a mortgage application with loan amount, LTV, DTI, rate, fees, dates and status.

        Arguments:
        - ``borrower`` (default ``None``): Optional borrower value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``lender`` (default ``None``): Optional lender value; the default or a generated value is used when omitted.
        - ``loan_type`` (default ``None``): Optional loan type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``application_id``, ``application_number``, ``borrower_id``, ``borrower_name``, ``borrower_credit_score``, ``property_id``, ``property_address``, ``property_type``, ``city``, ``lender_id``, ``lender_name``, ``lender_type``, ``loan_type``, ``loan_purpose``, ``property_price``, ``down_payment_percent``, ``down_payment_amount``, ``loan_amount``, ``term_years``, ``interest_rate_percent``, ``apr_percent``, ``monthly_payment``, ``monthly_income``, ``monthly_obligations``, ``dti_percent``, ``ltv_percent``, ``origination_fee``, ``application_fee``, ``estimated_closing_costs``, ``currency``, ``application_channel``, ``mortgage_advisor``, ``submitted_date``, ``target_decision_date``, ``expected_funding_date``, ``days_in_process``, ``insurance_required``, ``insurance_premium``, ``property_insurance_quote``, ``documents_uploaded``, ``documents_required``, ``conditions_open``, ``underwriter_name``, ``risk_grade``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mortgage Application |
        """
        borrower = borrower or self.generate_mortgage_borrower()
        property = property or self.generate_mortgage_property(city=borrower.get("city"))
        lender = lender or self.generate_mortgage_lender()
        loan_type = loan_type or random.choice(self.LOAN_TYPES)
        if loan_type not in self.LOAN_TYPES:
            loan_type = "Conventional"
        price = float(property.get("agreed_price", random.uniform(500000, 3000000)))
        down_percent = random.choice([5, 10, 15, 20, 25, 30])
        down_payment = round(price * down_percent / 100.0, 2)
        loan_amount = round(price - down_payment, 2)
        term_years = random.choice([15, 20, 25, 30])
        rate = float(lender.get("fixed_rate_percent", 4.8)) * random.uniform(0.9, 1.15)
        monthly_rate = rate / 100.0 / 12.0
        months = term_years * 12
        monthly_payment = round(loan_amount * monthly_rate / max(1e-9, 1 - (1 + monthly_rate) ** (-months)), 2)
        monthly_income = float(borrower.get("monthly_salary", 20000)) + float(borrower.get("other_income", 0))
        obligations = float(borrower.get("monthly_obligations", 0)) + float(borrower.get("rent_payment", 0))
        dti = round((monthly_payment + obligations) * 100.0 / max(1, monthly_income), 1)
        ltv = round(loan_amount * 100.0 / max(1, price), 1)
        app_fee = round(float(lender.get("processing_fee", 1500)) + float(lender.get("valuation_fee", 2500)), 2)
        origination = round(loan_amount * float(lender.get("origination_fee_percent", 0.5)) / 100.0 + float(lender.get("origination_fee_flat", 0)), 2)
        submitted = date.today() - timedelta(days=random.randint(0, 45))
        return {
            "application_id": f"mapp_{secrets.token_hex(5)}",
            "application_number": f"MA-{submitted.year}-{random.randint(100000, 999999)}",
            "borrower_id": borrower.get("borrower_id"),
            "borrower_name": borrower.get("name"),
            "borrower_credit_score": borrower.get("credit_score"),
            "property_id": property.get("property_id"),
            "property_address": property.get("address"),
            "property_type": property.get("property_type"),
            "city": property.get("city"),
            "lender_id": lender.get("lender_id"),
            "lender_name": lender.get("name"),
            "lender_type": lender.get("lender_type"),
            "loan_type": loan_type,
            "loan_purpose": random.choice(["Home Purchase", "Home Purchase", "Refinance", "Construction", "Equity Release", "Investment Purchase"]),
            "property_price": price,
            "down_payment_percent": down_percent,
            "down_payment_amount": down_payment,
            "loan_amount": loan_amount,
            "term_years": term_years,
            "interest_rate_percent": round(rate, 2),
            "apr_percent": round(float(lender.get("apr_percent", rate + 0.3)) * random.uniform(0.95, 1.1), 2),
            "monthly_payment": monthly_payment,
            "monthly_income": monthly_income,
            "monthly_obligations": round(obligations, 2),
            "dti_percent": dti,
            "ltv_percent": ltv,
            "origination_fee": round(origination, 2),
            "application_fee": app_fee,
            "estimated_closing_costs": round(price * random.uniform(0.01, 0.03) + origination + app_fee, 2),
            "currency": "SAR",
            "application_channel": random.choice(["Bank Branch", "Online", "Mobile App", "Mortgage Broker", "Developer Sales Office", "Call Center"]),
            "mortgage_advisor": self._person(),
            "submitted_date": submitted.isoformat(),
            "target_decision_date": (submitted + timedelta(days=random.randint(5, 30))).isoformat(),
            "expected_funding_date": (submitted + timedelta(days=random.randint(20, 75))).isoformat(),
            "days_in_process": (date.today() - submitted).days,
            "insurance_required": down_percent < 20,
            "insurance_premium": round(loan_amount * 0.01, 2) if down_percent < 20 else 0.0,
            "property_insurance_quote": round(price * random.uniform(0.001, 0.003), 2),
            "documents_uploaded": random.randint(2, 12),
            "documents_required": random.randint(4, 14),
            "conditions_open": random.randint(0, 6),
            "underwriter_name": self._person(),
            "risk_grade": random.choice(["A", "B", "C", "D"]),
            "status": status or random.choice(self.APPLICATION_STATUSES),
            "notes": random.choice(["", "Fast-track pre-approval", "Waiting on property appraisal", "Additional income documents requested", "First-time buyer program", "Rate lock recommended"]),
        }

    @keyword("Generate Rate Lock")
    def generate_rate_lock(self, application=None, days=None, status=None):
        """Generates a mortgage rate-lock confirmation with rate, period, expiry, fee and status.

        Arguments:
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rate_lock_id``, ``lock_number``, ``application_id``, ``application_number``, ``borrower_name``, ``lender_name``, ``property_address``, ``loan_amount``, ``loan_type``, ``locked_rate_percent``, ``locked_apr_percent``, ``lock_days``, ``lock_date``, ``expiry_date``, ``days_remaining``, ``lock_fee_percent``, ``lock_fee_amount``, ``float_down_allowed``, ``one_time_extension_available``, ``extension_fee``, ``extension_days``, ``rate_sheet_version``, ``locked_by``, ``borrower_acknowledged``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rate Lock |
        """
        application = application or self.generate_mortgage_application()
        days = int(days) if days is not None else random.choice(self.LOCK_PERIODS)
        locked = date.today() - timedelta(days=random.randint(0, 10))
        expires = locked + timedelta(days=days)
        rate = float(application.get("interest_rate_percent", 4.5))
        return {
            "rate_lock_id": f"mrl_{secrets.token_hex(4)}",
            "lock_number": f"RL-{locked.year}-{random.randint(10000, 99999)}",
            "application_id": application.get("application_id"),
            "application_number": application.get("application_number"),
            "borrower_name": application.get("borrower_name"),
            "lender_name": application.get("lender_name"),
            "property_address": application.get("property_address"),
            "loan_amount": application.get("loan_amount"),
            "loan_type": application.get("loan_type"),
            "locked_rate_percent": round(rate, 2),
            "locked_apr_percent": application.get("apr_percent"),
            "lock_days": days,
            "lock_date": locked.isoformat(),
            "expiry_date": expires.isoformat(),
            "days_remaining": (expires - date.today()).days,
            "lock_fee_percent": random.choice([0, 0, 0, 0.25, 0.5]),
            "lock_fee_amount": round(float(application.get("loan_amount", 1000000)) * random.choice([0, 0, 0.0025, 0.005]), 2),
            "float_down_allowed": random.choice([True, True, False]),
            "one_time_extension_available": random.choice([True, True, False]),
            "extension_fee": round(random.uniform(0, 2500), 2),
            "extension_days": random.choice([7, 15, 30]),
            "rate_sheet_version": f"RS-{random.randint(1000, 9999)}",
            "locked_by": self._person(),
            "borrower_acknowledged": random.choice([True, True, False]),
            "currency": "SAR",
            "status": status or ("expired" if expires < date.today() else random.choice(["active", "active", "active", "active", "extended", "cancelled", "expired"])),
            "notes": random.choice(["", "Customer advised to close before expiry", "Rate improved after lock", "Extension fee paid", "Locked at application approval"]),
        }

    @keyword("Generate Property Appraisal")
    def generate_property_appraisal(self, application=None, property=None, appraiser_name=None, status=None):
        """Generates a property appraisal with appraised value, comparables, condition and status.

        Arguments:
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``appraiser_name`` (default ``None``): Optional appraiser name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appraisal_id``, ``appraisal_number``, ``application_id``, ``application_number``, ``property_id``, ``property_address``, ``property_type``, ``city``, ``lender_name``, ``borrower_name``, ``appraiser_name``, ``appraisal_company``, ``inspected_date``, ``report_date``, ``inspection_type``, ``contract_price``, ``appraised_value``, ``value_difference``, ``value_per_sqm``, ``valuation_approach``, ``comparables``, ``comparable_count``, ``property_condition``, ``market_trend``, ``market_dom``, ``estimated_rent_monthly``, ``usage_type``, ``repair_cost_estimate``, ``functional_obsolescence``, ``flood_zone``, ``photos_count``, ``report_url``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Property Appraisal |
        """
        application = application or self.generate_mortgage_application()
        property = property or self.generate_mortgage_property(city=application.get("city"))
        appraiser_name = appraiser_name or self._person()
        agreed = float(property.get("agreed_price", 1000000))
        appraised = round(agreed * random.uniform(0.88, 1.06), 2)
        inspected = date.today() - timedelta(days=random.randint(0, 20))
        comparables = []
        for _ in range(random.randint(2, 4)):
            comparables.append({"address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.DISTRICTS)}", "sale_price": round(appraised * random.uniform(0.92, 1.08), 2), "area_sqm": round(random.uniform(100, 600), 1), "sale_date": (inspected - timedelta(days=random.randint(10, 180))).isoformat()})
        return {
            "appraisal_id": f"mval_{secrets.token_hex(4)}",
            "appraisal_number": f"APR-{inspected.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "application_id": application.get("application_id"),
            "application_number": application.get("application_number"),
            "property_id": property.get("property_id"),
            "property_address": property.get("address"),
            "property_type": property.get("property_type"),
            "city": property.get("city"),
            "lender_name": application.get("lender_name"),
            "borrower_name": application.get("borrower_name"),
            "appraiser_name": appraiser_name,
            "appraisal_company": random.choice(self.APPRAISERS),
            "inspected_date": inspected.isoformat(),
            "report_date": (inspected + timedelta(days=random.randint(1, 7))).isoformat(),
            "inspection_type": random.choice(["Interior & Exterior", "Exterior Only", "Desktop Evaluation", "Drive-by", "New Construction"]),
            "contract_price": agreed,
            "appraised_value": appraised,
            "value_difference": round(appraised - agreed, 2),
            "value_per_sqm": round(appraised / max(1.0, float(property.get("building_area_sqm", 250))), 2),
            "valuation_approach": random.choice(["Sales Comparison", "Cost Approach", "Income Capitalization", "Combined"]),
            "comparables": comparables,
            "comparable_count": len(comparables),
            "property_condition": random.choice(["excellent", "good", "good", "fair", "poor"]),
            "market_trend": random.choice(["stable", "appreciating", "declining"]),
            "market_dom": random.randint(10, 150),
            "estimated_rent_monthly": round(appraised * random.uniform(0.003, 0.007), 2),
            "usage_type": random.choice(["Owner-occupied", "Investment", "Second home"]),
            "repair_cost_estimate": round(random.uniform(0, 50000), 2) if random.random() < 0.3 else 0.0,
            "functional_obsolescence": random.choice([False, False, False, True]),
            "flood_zone": random.choice(["None", "None", "Zone A", "Zone X"]),
            "photos_count": random.randint(4, 30),
            "report_url": f"https://valuations.example.sa/reports/{secrets.token_hex(4)}.pdf",
            "currency": "SAR",
            "status": status or random.choice(["ordered", "scheduled", "completed", "completed", "completed", "reviewed", "revised", "cancelled"]),
            "notes": random.choice(["", "Value supports contract price", "Appraisal below purchase price", "Comparables limited in area", "Repair cost noted", "Recheck value required"]),
        }

    @keyword("Generate Underwriting Condition")
    def generate_underwriting_condition(self, application=None, condition_type=None, status=None):
        """Generates a mortgage underwriting condition with requirement, due date, owner and status.

        Arguments:
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``condition_type`` (default ``None``): Optional condition type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``condition_id``, ``condition_number``, ``application_id``, ``application_number``, ``borrower_name``, ``lender_name``, ``condition_type``, ``requirement``, ``requested_date``, ``due_date``, ``days_until_due``, ``priority``, ``owner``, ``requested_by``, ``assigned_to``, ``documents_received``, ``documents_required``, ``review_notes``, ``waived``, ``waived_by``, ``waiver_reason``, ``escalated``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Underwriting Condition |
        """
        application = application or self.generate_mortgage_application()
        condition_type = condition_type or random.choice(self.CONDITION_TYPES)
        if condition_type not in self.CONDITION_TYPES:
            condition_type = "Income verification"
        due = date.today() + timedelta(days=random.randint(-5, 14))
        requirements = {
            "Income verification": "Provide last 3 months of payslips and salary certificate.",
            "Employment verification": "Submit employment verification letter from your employer.",
            "Bank statement": "Provide 3 months of bank statements for all accounts used for down payment.",
            "Tax return": "Provide last two years of filed tax returns or financial statements.",
            "Appraisal review": "Complete and submit signed appraisal review.",
            "Title search": "Clear title search and property ownership confirmation.",
            "Insurance binder": "Provide home insurance binder with lender as loss payee.",
            "Gift letter": "Provide signed gift letter and proof of transfer for gifted funds.",
            "Down payment source": "Document source of down payment funds.",
            "Credit explanation": "Provide written explanation for recent credit inquiries or late payments.",
            "Property survey": "Submit official property survey.",
            "HOA documents": "Provide HOA rules, financials and maintenance fees.",
        }
        return {
            "condition_id": f"mcond_{secrets.token_hex(4)}",
            "condition_number": f"CND-{random.randint(10000, 99999)}",
            "application_id": application.get("application_id"),
            "application_number": application.get("application_number"),
            "borrower_name": application.get("borrower_name"),
            "lender_name": application.get("lender_name"),
            "condition_type": condition_type,
            "requirement": requirements.get(condition_type, "Provide required supporting document."),
            "requested_date": (date.today() - timedelta(days=random.randint(1, 10))).isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - date.today()).days,
            "priority": random.choice(["normal", "normal", "normal", "high", "critical"]),
            "owner": random.choice(["Borrower", "Borrower", "Loan Officer", "Appraiser", "Title Company", "Property Seller"]),
            "requested_by": self._person(),
            "assigned_to": self._person(),
            "documents_received": random.randint(0, 3),
            "documents_required": random.randint(1, 3),
            "review_notes": random.choice(["", "Awaiting clearer copy", "Received but unsigned", "Verified against original", "Need translation or attestation", "Satisfied after review"]),
            "waived": random.choice([False, False, False, True]) if random.random() < 0.1 else False,
            "waived_by": self._person() if random.random() < 0.05 else None,
            "waiver_reason": random.choice([None, None, None, "Document not applicable", "Alternative verification accepted"]),
            "escalated": random.choice([False, False, False, True]),
            "currency": "SAR",
            "status": status or random.choice(self.CONDITION_STATUSES),
            "notes": random.choice(["", "Borrower notified", "Uploaded via portal", "Follow up call needed", "Urgent before closing", "Satisfied by loan officer"]),
        }

    @keyword("Generate Closing Disclosure")
    def generate_closing_disclosure(self, application=None, status=None):
        """Generates a closing disclosure with loan terms, closing costs, credits, cash to close and status.

        Arguments:
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``disclosure_id``, ``disclosure_number``, ``application_id``, ``application_number``, ``borrower_name``, ``lender_name``, ``property_address``, ``closing_date``, ``disbursement_date``, ``loan_type``, ``loan_amount``, ``purchase_price``, ``down_payment``, ``interest_rate_percent``, ``apr_percent``, ``term_years``, ``monthly_principal_interest``, ``escrow_monthly``, ``estimated_insurance_monthly``, ``estimated_tax_monthly``, ``origination_charges``, ``appraisal_fee``, ``title_fees``, ``recording_fees``, ``escrow_setup``, ``government_fees``, ``closing_costs_total``, ``seller_credits``, ``lender_credits``, ``deposit_paid``, ``cash_to_close``, ``currency``, ``closing_channel``, ``loan_officer``, ``notary_name``, ``signed_by_borrower``, ``signed_date``, ``cooling_off_waived``, ``funds_disbursed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Closing Disclosure |
        """
        application = application or self.generate_mortgage_application()
        price = float(application.get("property_price", 1000000))
        loan = float(application.get("loan_amount", 800000))
        down = float(application.get("down_payment_amount", 200000))
        rate = float(application.get("interest_rate_percent", 4.5))
        term = int(application.get("term_years", 25))
        monthly = float(application.get("monthly_payment", 4500))
        closing_costs = round(float(application.get("estimated_closing_costs", 25000)) * random.uniform(0.9, 1.12), 2)
        seller_credit = round(random.uniform(0, price * 0.02), 2) if random.choice([False, True]) else 0.0
        lender_credit = round(random.uniform(0, 3000), 2) if random.choice([False, True]) else 0.0
        deposit = round(random.uniform(0, price * 0.05), 2)
        cash_to_close = round(down + closing_costs - seller_credit - lender_credit - deposit, 2)
        closing = date.today() + timedelta(days=random.choice([0, 1, 2, 3, 5, 7, 10]))
        return {
            "disclosure_id": f"mcd_{secrets.token_hex(4)}",
            "disclosure_number": f"CD-{closing.year}-{random.randint(100000, 999999)}",
            "application_id": application.get("application_id"),
            "application_number": application.get("application_number"),
            "borrower_name": application.get("borrower_name"),
            "lender_name": application.get("lender_name"),
            "property_address": application.get("property_address"),
            "closing_date": closing.isoformat(),
            "disbursement_date": (closing + timedelta(days=random.choice([0, 1, 2, 3]))).isoformat(),
            "loan_type": application.get("loan_type"),
            "loan_amount": loan,
            "purchase_price": price,
            "down_payment": down,
            "interest_rate_percent": rate,
            "apr_percent": application.get("apr_percent"),
            "term_years": term,
            "monthly_principal_interest": monthly,
            "escrow_monthly": round(random.uniform(300, 2200), 2),
            "estimated_insurance_monthly": round(random.uniform(100, 800), 2),
            "estimated_tax_monthly": round(random.uniform(200, 1800), 2),
            "origination_charges": round(float(application.get("origination_fee", 0)), 2),
            "appraisal_fee": round(random.uniform(1500, 4000), 2),
            "title_fees": round(random.uniform(1000, 9000), 2),
            "recording_fees": round(random.uniform(100, 1500), 2),
            "escrow_setup": round(random.uniform(0, 2500), 2),
            "government_fees": round(random.uniform(0, 6000), 2),
            "closing_costs_total": closing_costs,
            "seller_credits": seller_credit,
            "lender_credits": lender_credit,
            "deposit_paid": deposit,
            "cash_to_close": cash_to_close,
            "currency": "SAR",
            "closing_channel": random.choice(["In-person at office", "Electronic signing", "Title company", "Bank branch", "Remote online notary"]),
            "loan_officer": self._person(),
            "notary_name": self._person(),
            "signed_by_borrower": random.choice([True, True, False]) if closing <= date.today() else False,
            "signed_date": closing.isoformat() if random.random() < 0.7 else None,
            "cooling_off_waived": random.choice([False, False, True]),
            "funds_disbursed": closing <= date.today() and random.choice([True, False]),
            "status": status or ("funded" if closing <= date.today() - timedelta(days=3) and random.random() < 0.7 else random.choice(["issued", "issued", "sent", "sent", "revised", "signed", "signed", "funded", "cancelled"])),
            "notes": random.choice(["", "Borrower signed electronically", "Final figures confirmed with lender", "Waiting for seller signature", "Cashier check required", "Closing funds received"]),
        }

    @keyword("Generate Mortgage Payment")
    def generate_mortgage_payment(self, application=None, status=None):
        """Generates a mortgage payment record with instalment, breakdown, balances and status.

        Arguments:
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``payment_id``, ``payment_number``, ``application_id``, ``application_number``, ``borrower_name``, ``lender_name``, ``loan_amount``, ``payment_date``, ``billing_period``, ``installment_number``, ``opening_balance``, ``principal_amount``, ``interest_amount``, ``escrow_amount``, ``insurance_amount``, ``fees``, ``other_charges``, ``total_due``, ``amount_paid``, ``late_fee``, ``closing_balance``, ``days_late``, ``payment_method``, ``payment_status``, ``receipt_number``, ``paid_off``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mortgage Payment |
        """
        application = application or self.generate_mortgage_application()
        loan = float(application.get("loan_amount", 800000))
        rate = float(application.get("interest_rate_percent", 4.5))
        monthly_rate = rate / 100.0 / 12.0
        monthly = float(application.get("monthly_payment", 4500))
        months = int(application.get("term_years", 25)) * 12
        balance = round(loan * random.uniform(0.55, 1.0), 2)
        interest = round(balance * monthly_rate, 2)
        principal = round(max(0.0, monthly - interest), 2)
        if monthly <= interest:
            monthly = round(interest + 100.0, 2)
            principal = 100.0
        installment = random.randint(1, max(1, months))
        payment_day = date.today() - timedelta(days=random.randint(0, 35))
        late = random.choice([False, False, False, False, True])
        other = round(random.uniform(0, 250), 2)
        fees = round(random.uniform(0, 120), 2) if late else 0.0
        total = round(monthly + other + fees, 2)
        return {
            "payment_id": f"mpay_{secrets.token_hex(5)}",
            "payment_number": f"PAY-{payment_day.strftime('%y%m')}-{random.randint(1000, 9999)}",
            "application_id": application.get("application_id"),
            "application_number": application.get("application_number"),
            "borrower_name": application.get("borrower_name"),
            "lender_name": application.get("lender_name"),
            "loan_amount": loan,
            "payment_date": payment_day.isoformat(),
            "billing_period": payment_day.strftime("%Y-%m"),
            "installment_number": installment,
            "opening_balance": balance,
            "principal_amount": principal,
            "interest_amount": interest,
            "escrow_amount": round(random.uniform(0, 900), 2),
            "insurance_amount": round(random.uniform(0, 400), 2),
            "fees": fees,
            "other_charges": other,
            "total_due": total,
            "amount_paid": total if not late else round(total - fees, 2),
            "late_fee": fees,
            "closing_balance": round(max(0.0, balance - principal), 2),
            "days_late": random.choice([0, 0, 0, 0, 1, 3, 10]) if late else 0,
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": "overdue" if late else random.choice(["paid", "paid", "paid", "scheduled", "paid"]),
            "receipt_number": f"RCPT-{random.randint(100000, 999999)}",
            "paid_off": random.choice([False, False, False, True]) and balance < 50000,
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "paid", "paid", "paid", "paid", "overdue", "reversed", "failed"]),
            "notes": random.choice(["", "Auto-debit successful", "Paid via SADAD", "Grace period applied", "Partial payment received", "Customer requested statement"]),
        }
