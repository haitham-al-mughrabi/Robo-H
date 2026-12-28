import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LawFirmDataGenerator:
    """
    Robot Framework library for law-firm/legal test data: firms, attorneys, law
    clients, legal matters, court hearings, legal documents, billable time
    entries and invoices.

    Examples:
    | ${firm}= | Generate Law Firm | city=Riyadh |
    | ${attorney}= | Generate Attorney | practice_area=Corporate Law |
    | ${matter}= | Generate Law Firm Matter | client=${client} | attorney=${attorney} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRACTICE_AREAS = ["Corporate Law", "Commercial Contracts", "Litigation", "Labor & Employment", "Real Estate", "Family Law", "Criminal Defense", "Intellectual Property", "Tax & Zakat", "Banking & Finance", "Construction & Arbitration", "Immigration", "Insurance", "Compliance & Governance", "Estate & Inheritance"]
    COURT_TYPES = ["General Court", "Commercial Court", "Labor Court", "Criminal Court", "Personal Status Court", "Administrative Court", "Appeals Court", "Supreme Court", "Arbitration Center", "Execution Court"]
    MATTER_STATUSES = ["intake", "conflict_check", "open", "open", "in_progress", "in_progress", "awaiting_client", "awaiting_court", "on_hold", "resolved", "resolved", "closed", "withdrawn"]
    DOCUMENT_TYPES = ["Engagement Letter", "Power of Attorney", "Statement of Claim", "Statement of Defense", "Legal Opinion", "Memorandum of Understanding", "Contract Draft", "Court Submission", "Evidence Bundle", "Settlement Agreement", "Appeal Brief", "Minutes of Meeting"]
    DOCUMENT_STATUSES = ["draft", "draft", "internal_review", "client_review", "approved", "filed", "served", "signed", "archived"]
    HEARING_STATUSES = ["scheduled", "scheduled", "confirmed", "rescheduled", "in_progress", "held", "held", "adjourned", "judgment_reserved", "cancelled"]
    TIME_ACTIVITIES = ["Client meeting", "Phone call", "Legal research", "Document drafting", "Document review", "Court appearance", "Negotiation", "Filing", "Email correspondence", "Travel", "Due diligence", "Strategy meeting"]
    CLIENT_TYPES = ["Individual", "Individual", "Corporate", "SME", "Government", "Family Business", "Investor", "Startup", "NGO"]
    FEE_STRUCTURES = ["Hourly", "Hourly", "Fixed Fee", "Retainer", "Success Fee", "Contingency", "Hybrid"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FIRM_NAMES = ["Al Noor Law Firm", "Riyadh Legal Associates", "Kingdom Advocates", "Gulf Law Group", "Al Harbi & Partners", "Counsel KSA", "Lex Arabia", "Justice & Partners"]
    COMPANY_NAMES = ["Al Noor Holding", "Gulf Tech Co.", "Riyadh Contracting", "Saudi Retail Group", "Oasis Logistics", "Blue Wave Energy", "Desert Properties", "City Finance"]
    ROLES = ["Partner", "Senior Associate", "Associate", "Junior Associate", "Legal Consultant", "Paralegal", "Trainee", "Of Counsel"]
    PRIORITIES = ["low", "normal", "normal", "normal", "high", "urgent"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(LawFirmDataGenerator.FIRST_NAMES)} {random.choice(LawFirmDataGenerator.LAST_NAMES)}"

    @keyword("Get Legal Practice Areas")
    def get_legal_practice_areas(self):
        """Returns supported legal practice areas.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Legal Practice Areas |
        """
        return list(self.PRACTICE_AREAS)

    @keyword("Get Court Types")
    def get_court_types(self):
        """Returns supported court types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Court Types |
        """
        return list(self.COURT_TYPES)

    @keyword("Generate Law Firm")
    def generate_law_firm(self, name=None, city=None, status=None):
        """Generates a law firm with practice areas, attorneys, clients, offices, billing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``firm_id``, ``firm_code``, ``name``, ``managing_partner``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``founded_year``, ``license_number``, ``license_expiry``, ``offices_count``, ``office_cities``, ``attorneys_count``, ``partners_count``, ``associates_count``, ``paralegals_count``, ``support_staff_count``, ``legal_consultants_count``, ``practice_areas``, ``core_practice_area``, ``languages``, ``court_admissions``, ``fee_structures``, ``default_hourly_rate``, ``partner_hourly_rate``, ``associate_hourly_rate``, ``paralegal_hourly_rate``, ``currency``, ``billing_increment_minutes``, ``trust_account``, ``client_portal``, ``e_filing``, ``e_signature``, ``document_management_system``, ``legal_aid_program``, ``pro_bono_hours_year``, ``active_clients``, ``active_matters``, ``matters_closed_year``, ``annual_revenue``, ``awards``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Law Firm |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FIRM_NAMES)} {city}"
        return {
            "firm_id": f"lawf_{secrets.token_hex(4)}",
            "firm_code": f"LF-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "managing_partner": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@lawfirm.example.sa",
            "website": f"https://www.lawfirm_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(1995, 2023),
            "license_number": f"MOJ-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 1000))).isoformat(),
            "offices_count": random.randint(1, 5),
            "office_cities": random.sample(self.CITIES, k=random.randint(1, 3)),
            "attorneys_count": random.randint(2, 120),
            "partners_count": random.randint(1, 20),
            "associates_count": random.randint(2, 80),
            "paralegals_count": random.randint(1, 30),
            "support_staff_count": random.randint(2, 40),
            "legal_consultants_count": random.randint(0, 10),
            "practice_areas": random.sample(self.PRACTICE_AREAS, k=random.randint(4, 10)),
            "core_practice_area": random.choice(self.PRACTICE_AREAS),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "court_admissions": random.sample(self.COURT_TYPES, k=random.randint(3, 7)),
            "fee_structures": random.sample(self.FEE_STRUCTURES, k=random.randint(2, 5)),
            "default_hourly_rate": round(random.uniform(400, 2500), 2),
            "partner_hourly_rate": round(random.uniform(1000, 4500), 2),
            "associate_hourly_rate": round(random.uniform(300, 1200), 2),
            "paralegal_hourly_rate": round(random.uniform(150, 600), 2),
            "currency": "SAR",
            "billing_increment_minutes": random.choice([6, 10, 15, 30, 60]),
            "trust_account": random.choice([True, True, False]),
            "client_portal": random.choice([True, True, False]),
            "e_filing": random.choice([True, True, False]),
            "e_signature": random.choice([True, True, False]),
            "document_management_system": random.choice(["iManage", "NetDocuments", "Clio", "LexisNexis", "Local DMS", "Shared Drive"]),
            "legal_aid_program": random.choice([False, False, True]),
            "pro_bono_hours_year": random.randint(0, 3000),
            "active_clients": random.randint(10, 1500),
            "active_matters": random.randint(20, 3000),
            "matters_closed_year": random.randint(10, 1200),
            "annual_revenue": round(random.uniform(500000, 40000000), 2),
            "awards": random.sample(["Chambers Ranked", "Legal 500", "Best Law Firm KSA", "Client Choice Award", "None"], k=random.randint(0, 2)),
            "status": status or random.choice(["active", "active", "active", "expanding", "merging", "inactive"]),
            "notes": random.choice(["", "Full-service corporate firm", "Strong litigation team", "New arbitration practice", "Bilingual services", "SME-focused firm"]),
        }

    @keyword("Generate Attorney")
    def generate_attorney(self, firm=None, name=None, practice_area=None, status=None):
        """Generates an attorney/lawyer with practice areas, license, admissions, rates, caseload and status.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``practice_area`` (default ``None``): Optional practice area value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``attorney_id``, ``attorney_code``, ``name``, ``gender``, ``firm_id``, ``firm_name``, ``city``, ``role``, ``title``, ``primary_practice_area``, ``practice_areas``, ``bar_license_number``, ``bar_license_expiry``, ``license_active``, ``court_admissions``, ``law_degree``, ``law_school``, ``graduation_year``, ``languages``, ``phone``, ``email``, ``experience_years``, ``hourly_rate``, ``currency``, ``billable_target_hours``, ``billable_hours_this_year``, ``active_cases``, ``cases_closed``, ``court_appearances_this_year``, ``trial_experience``, ``arbitration_qualified``, ``mediator_certified``, ``notary_licensed``, ``client_rating``, ``reviews_count``, ``win_rate_percent``, ``languages_legal_capacity``, ``practice_start_date``, ``specializations``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Attorney |
        """
        firm = firm or self.generate_law_firm()
        name = name or self._person()
        practice_area = practice_area or random.choice(firm.get("practice_areas", self.PRACTICE_AREAS))
        if practice_area not in self.PRACTICE_AREAS:
            practice_area = "Corporate Law"
        role = random.choice(self.ROLES)
        return {
            "attorney_id": f"lav_{secrets.token_hex(4)}",
            "attorney_code": f"AT-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "firm_id": firm.get("firm_id"),
            "firm_name": firm.get("name"),
            "city": firm.get("city"),
            "role": role,
            "title": f"{role} - {practice_area}",
            "primary_practice_area": practice_area,
            "practice_areas": list(dict.fromkeys([practice_area] + random.sample(self.PRACTICE_AREAS, k=random.randint(1, 3)))),
            "bar_license_number": f"BAR-{random.randint(100000, 999999)}",
            "bar_license_expiry": (date.today() + timedelta(days=random.randint(-10, 900))).isoformat(),
            "license_active": random.choice([True, True, True, False]),
            "court_admissions": random.sample(self.COURT_TYPES, k=random.randint(2, 6)),
            "law_degree": random.choice(["LLB", "LLM", "LLB with Honors", "PhD Law", "LLM International Business Law", "Sharia Law Degree"]),
            "law_school": random.choice(["King Saud University", "Imam Muhammad Ibn Saud University", "Harvard Law", "London School of Economics", "Sorbonne", "Auckland University"]),
            "graduation_year": random.randint(1995, 2024),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"attorney_{secrets.token_hex(3)}@lawfirm.example.sa",
            "experience_years": random.randint(1, 35),
            "hourly_rate": round(random.uniform(300, 2500), 2),
            "currency": "SAR",
            "billable_target_hours": random.choice([1400, 1600, 1800, 2000, 2200]),
            "billable_hours_this_year": random.randint(200, 2300),
            "active_cases": random.randint(2, 50),
            "cases_closed": random.randint(10, 1500),
            "court_appearances_this_year": random.randint(0, 120),
            "trial_experience": random.choice([True, True, True, False]),
            "arbitration_qualified": random.choice([True, False]),
            "mediator_certified": random.choice([False, False, True]),
            "notary_licensed": random.choice([False, False, True]),
            "client_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 600),
            "win_rate_percent": round(random.uniform(45, 95), 1),
            "languages_legal_capacity": random.sample(["Arabic", "English"], k=2),
            "practice_start_date": (date.today() - timedelta(days=random.randint(365, 12000))).isoformat(),
            "specializations": random.sample(["M&A", "Contracts", "Disputes", "Regulatory compliance", "Restructuring", "IP portfolio", "Labor disputes", "Tax appeals", "Real estate development", "Capital markets"], k=random.randint(1, 4)),
            "status": status or random.choice(["active", "active", "active", "active", "on_leave", "consultant", "inactive"]),
            "notes": random.choice(["", "Top biller", "Excellent litigator", "Strong corporate practice", "Bilingual", "Mentors associates", "Recently promoted"]),
        }

    @keyword("Generate Law Client")
    def generate_law_client(self, name=None, client_type=None, city=None, status=None):
        """Generates a law-firm client with contacts, billing, engagement, preferences and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``client_type`` (default ``None``): Optional client type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_number``, ``name``, ``contact_person``, ``client_type``, ``gender``, ``company_name``, ``commercial_registration``, ``vat_number``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``preferred_language``, ``preferred_contact``, ``primary_contact``, ``billing_contact``, ``billing_email``, ``fee_structure``, ``billing_cycle``, ``payment_terms_days``, ``hourly_rate_discount_percent``, ``retainer_amount``, ``retainer_balance``, ``trust_deposit_balance``, ``conflict_check_completed``, ``engagement_letter_signed``, ``kyc_verified``, ``anti_money_laundering_check``, ``power_of_attorney_on_file``, ``active_matters_count``, ``total_matters_count``, ``lifetime_billed``, ``outstanding_balance``, ``referral_source``, ``account_manager``, ``client_since``, ``credit_terms_approved``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Law Client |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        client_type = client_type or random.choice(self.CLIENT_TYPES)
        if client_type not in self.CLIENT_TYPES:
            client_type = "Individual"
        company = f"{random.choice(self.COMPANY_NAMES)}" if client_type not in ("Individual",) else None
        return {
            "client_id": f"lcli_{secrets.token_hex(4)}",
            "client_number": f"LC-{random.randint(100000, 999999)}",
            "name": name if not company else company,
            "contact_person": name if company else None,
            "client_type": client_type,
            "gender": random.choice(["male", "female"]) if client_type == "Individual" else None,
            "company_name": company,
            "commercial_registration": f"1010{random.randint(1000, 9999)}" if company else None,
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03" if company else None,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"client_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "preferred_language": random.choice(["Arabic", "English", "Bilingual"]),
            "preferred_contact": random.choice(["Email", "Phone", "WhatsApp", "Portal"]),
            "primary_contact": self._person() if company else name,
            "billing_contact": self._person() if company else name,
            "billing_email": f"billing_{secrets.token_hex(3)}@example.sa",
            "fee_structure": random.choice(self.FEE_STRUCTURES),
            "billing_cycle": random.choice(["Monthly", "Quarterly", "Per Matter", "Upon Completion"]),
            "payment_terms_days": random.choice([0, 7, 15, 30, 45, 60]),
            "hourly_rate_discount_percent": random.choice([0, 0, 0, 5, 10, 15]),
            "retainer_amount": round(random.uniform(0, 250000), 2) if random.choice([False, True]) else 0.0,
            "retainer_balance": round(random.uniform(0, 250000), 2) if random.choice([False, True]) else 0.0,
            "trust_deposit_balance": round(random.uniform(0, 150000), 2) if random.choice([False, True]) else 0.0,
            "conflict_check_completed": random.choice([True, True, False]),
            "engagement_letter_signed": random.choice([True, True, False]),
            "kyc_verified": random.choice([True, True, False]),
            "anti_money_laundering_check": random.choice([True, True, False]),
            "power_of_attorney_on_file": random.choice([False, True]),
            "active_matters_count": random.randint(0, 12),
            "total_matters_count": random.randint(1, 40),
            "lifetime_billed": round(random.uniform(0, 1800000), 2),
            "outstanding_balance": round(random.uniform(0, 250000), 2),
            "referral_source": random.choice(["Existing client", "Website", "LinkedIn", "Friends/Family", "Bank referral", "Court appointment", "Walk-in"]),
            "account_manager": self._person(),
            "client_since": (date.today() - timedelta(days=random.randint(10, 3000))).isoformat(),
            "credit_terms_approved": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "active", "prospect", "on_hold", "former"]),
            "notes": random.choice(["", "Sensitive client", "Prefers weekly updates", "Corporate group", "Requires detailed billing", "VIP client", "Referred by partner"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Law Firm Matter")
    def generate_legal_matter(self, client=None, attorney=None, practice_area=None, status=None):
        """Generates a legal matter with case details, court, parties, fees, dates, team and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``attorney`` (default ``None``): Optional attorney value; the default or a generated value is used when omitted.
        - ``practice_area`` (default ``None``): Optional practice area value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``matter_id``, ``matter_number``, ``matter_name``, ``client_id``, ``client_name``, ``client_type``, ``attorney_id``, ``lead_attorney``, ``lead_attorney_role``, ``team_members``, ``practice_area``, ``matter_type``, ``description``, ``opening_date``, ``target_completion_date``, ``actual_completion_date``, ``priority``, ``court``, ``case_number``, ``judge_name``, ``opposing_party``, ``opposing_counsel``, ``jurisdiction``, ``fee_structure``, ``hourly_rate``, ``fixed_fee``, ``retainer_amount``, ``success_fee_percent``, ``budget_estimate``, ``billed_to_date``, ``hours_billed``, ``hours_budgeted``, ``billable_hours_to_date``, ``unbilled_wip``, ``trust_balance``, ``next_deadline``, ``next_action``, ``conflict_check_passed``, ``engagement_letter_signed``, ``statute_of_limitations_date``, ``risk_level``, ``outcome``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Law Firm Matter |
        """
        client = client or self.generate_law_client()
        attorney = attorney or self.generate_attorney()
        practice_area = practice_area or attorney.get("primary_practice_area", random.choice(self.PRACTICE_AREAS))
        if practice_area not in self.PRACTICE_AREAS:
            practice_area = random.choice(self.PRACTICE_AREAS)
        opened = date.today() - timedelta(days=random.randint(1, 500))
        fee_structure = client.get("fee_structure", random.choice(self.FEE_STRUCTURES))
        rate = round(float(attorney.get("hourly_rate", 800)) * random.uniform(0.9, 1.15), 2)
        return {
            "matter_id": f"lmat_{secrets.token_hex(5)}",
            "matter_number": f"M-{opened.year}-{random.randint(10000, 99999)}",
            "matter_name": f"{client.get('name')} - {practice_area}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_type": client.get("client_type"),
            "attorney_id": attorney.get("attorney_id"),
            "lead_attorney": attorney.get("name"),
            "lead_attorney_role": attorney.get("role"),
            "team_members": [self._person() for _ in range(random.randint(0, 3))],
            "practice_area": practice_area,
            "matter_type": random.choice(["Contract Review", "Dispute Resolution", "Litigation", "Merger & Acquisition", "Labor Case", "Real Estate Transaction", "IP Registration", "Tax Appeal", "Criminal Defense", "Family Case", "Arbitration", "Regulatory Filing", "Debt Recovery", "Compliance Audit"]),
            "description": f"{practice_area} engagement for {client.get('name')}.",
            "opening_date": opened.isoformat(),
            "target_completion_date": (opened + timedelta(days=random.randint(30, 365))).isoformat(),
            "actual_completion_date": (opened + timedelta(days=random.randint(60, 400))).isoformat() if random.choice([False, False, True]) else None,
            "priority": random.choice(self.PRIORITIES),
            "court": random.choice(self.COURT_TYPES) if practice_area in ("Litigation", "Criminal Defense", "Family Law", "Labor & Employment", "Construction & Arbitration", "Commercial Contracts") or random.choice([False, True]) else None,
            "case_number": f"CASE-{opened.year}-{random.randint(10000, 99999)}" if random.choice([False, True]) else None,
            "judge_name": self._person() if random.choice([False, True]) else None,
            "opposing_party": self._person() if client.get("client_type") == "Individual" else f"{random.choice(self.COMPANY_NAMES)}",
            "opposing_counsel": f"{self._person()} Law Office" if random.choice([False, True]) else None,
            "jurisdiction": random.choice(["Riyadh", "Jeddah", "Dammam", "Kingdom-wide", "GCC", "International"]),
            "fee_structure": fee_structure,
            "hourly_rate": rate,
            "fixed_fee": round(random.uniform(5000, 500000), 2) if fee_structure == "Fixed Fee" else 0.0,
            "retainer_amount": round(random.uniform(0, 200000), 2) if fee_structure in ("Retainer", "Hybrid") else 0.0,
            "success_fee_percent": random.choice([0, 5, 10, 15, 20]) if fee_structure in ("Success Fee", "Contingency", "Hybrid") else 0.0,
            "budget_estimate": round(random.uniform(10000, 900000), 2),
            "billed_to_date": round(random.uniform(0, 400000), 2),
            "hours_billed": round(random.uniform(0, 400), 1),
            "hours_budgeted": round(random.uniform(5, 300), 1),
            "billable_hours_to_date": round(random.uniform(0, 350), 1),
            "unbilled_wip": round(random.uniform(0, 60000), 2),
            "trust_balance": round(random.uniform(0, 100000), 2),
            "next_deadline": (date.today() + timedelta(days=random.randint(1, 45))).isoformat(),
            "next_action": random.choice(["File court submission", "Client meeting", "Review contract", "Prepare settlement offer", "Collect evidence", "Schedule hearing", "Draft legal opinion", "Submit regulator response"]),
            "conflict_check_passed": random.choice([True, True, False]),
            "engagement_letter_signed": random.choice([True, True, False]),
            "statute_of_limitations_date": (date.today() + timedelta(days=random.randint(20, 800))).isoformat() if random.choice([False, True]) else None,
            "risk_level": random.choice(["low", "low", "medium", "medium", "high"]),
            "outcome": random.choice([None, None, "Favorable settlement", "Won", "Lost", "Dismissed", "Withdrawn", "Pending"]) if random.choice([True, False]) else None,
            "currency": "SAR",
            "status": status or random.choice(self.MATTER_STATUSES),
            "notes": random.choice(["", "Client priority", "Complex evidence", "Hearing approaching", "Negotiation ongoing", "Awaiting translation", "Settlement discussion"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 500))),
        }

    @keyword("Generate Court Hearing")
    def generate_court_hearing(self, matter=None, attorney=None, days_from_now=None, status=None):
        """Generates a court hearing with date, court, judge, parties, purpose, outcome and status.

        Arguments:
        - ``matter`` (default ``None``): Optional matter value; the default or a generated value is used when omitted.
        - ``attorney`` (default ``None``): Optional attorney value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``hearing_id``, ``hearing_number``, ``matter_id``, ``matter_number``, ``matter_name``, ``client_name``, ``court``, ``court_city``, ``circuit_number``, ``case_number``, ``judge_name``, ``hearing_date``, ``start_time``, ``estimated_duration_minutes``, ``hearing_type``, ``hearing_purpose``, ``attorney_id``, ``attending_attorney``, ``second_attorney``, ``client_attending``, ``opposing_counsel``, ``witnesses``, ``exhibits_submitted``, ``documents_due_date``, ``documents_due``, ``hearing_outcome``, ``judgment_delivered``, ``judgment_summary``, ``next_hearing_date``, ``court_room``, ``interpreter_required``, ``travel_required``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Court Hearing |
        """
        matter = matter or self.generate_legal_matter()
        attorney = attorney or self.generate_attorney()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-20, -3, 0, 0, 1, 2, 3, 5, 7, 14, 30]))
        hour = random.choice([8, 9, 10, 11, 12, 13, 14])
        court = matter.get("court") or random.choice(self.COURT_TYPES)
        if court not in self.COURT_TYPES:
            court = "Commercial Court"
        return {
            "hearing_id": f"lhrg_{secrets.token_hex(5)}",
            "hearing_number": f"HRG-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "matter_id": matter.get("matter_id"),
            "matter_number": matter.get("matter_number"),
            "matter_name": matter.get("matter_name"),
            "client_name": matter.get("client_name"),
            "court": court,
            "court_city": random.choice(self.CITIES),
            "circuit_number": f"CIR-{random.randint(1, 20)}",
            "case_number": matter.get("case_number", f"CASE-{random.randint(10000, 99999)}"),
            "judge_name": matter.get("judge_name") or self._person(),
            "hearing_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '30'])}",
            "estimated_duration_minutes": random.choice([15, 30, 45, 60, 90, 120, 180]),
            "hearing_type": random.choice(["First Hearing", "Procedural Hearing", "Preliminary Hearing", "Evidence Hearing", "Witness Hearing", "Plea Hearing", "Case Management", "Mediation Session", "Verdict Hearing", "Enforcement Hearing"]),
            "hearing_purpose": random.choice(["Present claim", "Submit documents", "Hear witness testimony", "Plead response", "Receive expert report", "Mediation", "Deliver judgment", "Set next date"]),
            "attorney_id": attorney.get("attorney_id") or matter.get("attorney_id"),
            "attending_attorney": attorney.get("name") or matter.get("lead_attorney"),
            "second_attorney": self._person() if random.choice([False, True]) else None,
            "client_attending": random.choice([True, True, False]),
            "opposing_counsel": matter.get("opposing_counsel"),
            "witnesses": random.sample(["Witness A", "Witness B", "Expert witness", "Company representative", "None"], k=random.randint(1, 3)),
            "exhibits_submitted": random.randint(0, 20),
            "documents_due_date": (day - timedelta(days=random.randint(1, 10))).isoformat(),
            "documents_due": random.choice([35, 50, 65]),
            "hearing_outcome": random.choice([None, "Hearing held", "Case adjourned", "Next step ordered", "Documents submitted", "Settlement recommended", "Judgment reserved"]) if day <= date.today() else None,
            "judgment_delivered": random.choice([False, False, True]) if day <= date.today() else False,
            "judgment_summary": random.choice([None, None, "Judgment in client's favor", "Partially in favor", "Case dismissed", "Damages awarded"]) if day <= date.today() and random.choice([True, False]) else None,
            "next_hearing_date": (day + timedelta(days=random.choice([14, 30, 45, 60]))).isoformat() if random.choice([True, False]) or day <= date.today() and random.choice([False, True]) else None,
            "court_room": f"Room {random.randint(1, 40)}",
            "interpreter_required": random.choice([False, False, True]),
            "travel_required": random.choice([False, False, True]),
            "notes": random.choice(["", "Clients arriving 30 min early", "Bring original contracts", "Opposing counsel may request adjournment", "Power of attorney required", "Wear formal attire"]),
            "status": status or ("held" if day < date.today() else random.choice(self.HEARING_STATUSES)),
        }

    @keyword("Generate Legal Document")
    def generate_legal_document(self, matter=None, document_type=None, status=None):
        """Generates a legal document with type, version, authorship, review, filing and status.

        Arguments:
        - ``matter`` (default ``None``): Optional matter value; the default or a generated value is used when omitted.
        - ``document_type`` (default ``None``): Optional document type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``document_id``, ``document_number``, ``title``, ``document_type``, ``matter_id``, ``matter_number``, ``client_id``, ``client_name``, ``court``, ``case_number``, ``author_name``, ``reviewer_name``, ``created_date``, ``last_modified_date``, ``version``, ``version_count``, ``language``, ``pages``, ``word_count``, ``status``, ``template_used``, ``parties_named``, ``summary``, ``key_clauses``, ``risk_rating``, ``requires_client_review``, ``client_approved``, ``partner_approved``, ``notarized``, ``signed``, ``filed_with_court``, ``filing_number``, ``filed_date``, ``served_on_opposing_party``, ``next_deadline``, ``storage_folder``, ``file_url``, ``hash_sha256``, ``notes``.

        Example:
        | ${result}= | Generate Legal Document |
        """
        matter = matter or self.generate_legal_matter()
        document_type = document_type or random.choice(self.DOCUMENT_TYPES)
        if document_type not in self.DOCUMENT_TYPES:
            document_type = "Legal Opinion"
        created = date.today() - timedelta(days=random.randint(0, 60))
        version_major = random.randint(1, 5)
        version_minor = random.randint(0, 9)
        return {
            "document_id": f"ldoc_{secrets.token_hex(5)}",
            "document_number": f"DOC-{created.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "title": f"{document_type} - {matter.get('matter_name')}",
            "document_type": document_type,
            "matter_id": matter.get("matter_id"),
            "matter_number": matter.get("matter_number"),
            "client_id": matter.get("client_id"),
            "client_name": matter.get("client_name"),
            "court": matter.get("court"),
            "case_number": matter.get("case_number"),
            "author_name": matter.get("lead_attorney") or self._person(),
            "reviewer_name": self._person(),
            "created_date": created.isoformat(),
            "last_modified_date": (created + timedelta(days=random.randint(0, 15))).isoformat(),
            "version": f"v{version_major}.{version_minor}",
            "version_count": random.randint(1, 12),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "pages": random.randint(1, 120),
            "word_count": random.randint(150, 18000),
            "status": status or random.choice(self.DOCUMENT_STATUSES),
            "template_used": random.choice([None, None, "Standard Claim Template", "Contract Template", "Legal Opinion Template", "Engagement Letter Template", "Complaint Template"]),
            "parties_named": random.sample([matter.get("client_name"), matter.get("opposing_party"), "The Court", "Regulator", "Bank", "Guarantor"], k=random.randint(1, 3)),
            "summary": random.choice(["Sets out the factual and legal basis of the claim.", "Documents the agreed commercial terms.", "Provides legal analysis and recommendations.", "Responds to opposing party submissions.", "Requests authorization to proceed.", "Outlines settlement terms."]),
            "key_clauses": random.sample(["Confidentiality", "Governing law", "Termination", "Indemnity", "Payment terms", "Dispute resolution", "Force majeure", "Representations", "Warranties", "Jurisdiction"], k=random.randint(1, 4)),
            "risk_rating": random.choice(["low", "low", "medium", "high"]),
            "requires_client_review": random.choice([True, True, False]),
            "client_approved": random.choice([True, True, False]),
            "partner_approved": random.choice([True, True, False]),
            "notarized": random.choice([False, False, True]),
            "signed": random.choice([True, True, False]),
            "filed_with_court": document_type in ("Statement of Claim", "Statement of Defense", "Court Submission", "Appeal Brief") and random.choice([True, False]),
            "filing_number": f"FILE-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "filed_date": (created + timedelta(days=random.randint(0, 10))).isoformat() if random.choice([False, True]) else None,
            "served_on_opposing_party": random.choice([True, True, False]),
            "next_deadline": (date.today() + timedelta(days=random.randint(1, 30))).isoformat() if random.choice([False, True]) else None,
            "storage_folder": f"/matters/{matter.get('matter_number')}/documents/",
            "file_url": f"https://dms.lawfirm.example.sa/docs/{secrets.token_hex(4)}.pdf",
            "hash_sha256": secrets.token_hex(32),
            "notes": random.choice(["", "Awaiting final partner review", "Client changes received", "Filed on time", "Original copy in archive", "Urgent submission"]),
        }

    @keyword("Generate Billable Time Entry")
    def generate_billable_time_entry(self, matter=None, attorney=None, activity=None, status=None):
        """Generates a billable time entry with date, duration, rate, narrative, write-off and status.

        Arguments:
        - ``matter`` (default ``None``): Optional matter value; the default or a generated value is used when omitted.
        - ``attorney`` (default ``None``): Optional attorney value; the default or a generated value is used when omitted.
        - ``activity`` (default ``None``): Optional activity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_number``, ``matter_id``, ``matter_number``, ``client_id``, ``client_name``, ``attorney_id``, ``attorney_name``, ``attorney_role``, ``work_date``, ``start_time``, ``duration_hours``, ``duration_minutes``, ``activity``, ``task_code``, ``narrative``, ``billable``, ``hourly_rate``, ``amount``, ``currency``, ``discount_percent``, ``amount_after_discount``, ``write_off_amount``, ``billable_amount``, ``invoiced``, ``invoice_id``, ``billing_period``, ``approved_by_partner``, ``auto_generated``, ``timer_based``, ``travel_included``, ``expense_amount``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Billable Time Entry |
        """
        matter = matter or self.generate_legal_matter()
        attorney = attorney or self.generate_attorney()
        activity = activity or random.choice(self.TIME_ACTIVITIES)
        work_date = date.today() - timedelta(days=random.randint(0, 45))
        duration = random.choice([0.2, 0.3, 0.5, 0.8, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0, 8.0])
        rate = round(float(attorney.get("hourly_rate", 700)) * random.uniform(0.9, 1.15), 2)
        amount = round(duration * rate, 2)
        write_off = round(amount * random.choice([0.0, 0.0, 0.0, 0.1, 0.25]), 2) if random.choice([False, False, False, True]) else 0.0
        billed = amount if random.choice([True, True, False]) else 0.0
        return {
            "entry_id": f"ltim_{secrets.token_hex(5)}",
            "entry_number": f"TE-{work_date.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "matter_id": matter.get("matter_id"),
            "matter_number": matter.get("matter_number"),
            "client_id": matter.get("client_id"),
            "client_name": matter.get("client_name"),
            "attorney_id": attorney.get("attorney_id"),
            "attorney_name": attorney.get("name"),
            "attorney_role": attorney.get("role"),
            "work_date": work_date.isoformat(),
            "start_time": f"{random.randint(8, 17):02d}:{random.choice(['00', '15', '30', '45'])}",
            "duration_hours": duration,
            "duration_minutes": int(duration * 60),
            "activity": activity,
            "task_code": f"{random.choice(['L100', 'L200', 'L300', 'L400', 'L500', 'E100', 'E200'])}",
            "narrative": f"{activity} regarding {matter.get('matter_name')}.",
            "billable": random.choice([True, True, True, False]),
            "hourly_rate": rate,
            "amount": amount,
            "currency": "SAR",
            "discount_percent": random.choice([0, 0, 0, 5, 10]),
            "amount_after_discount": round(amount * (1 - random.choice([0, 0, 0, 0.05, 0.1])), 2),
            "write_off_amount": write_off,
            "billable_amount": round(max(0.0, amount - write_off), 2),
            "invoiced": billed > 0,
            "invoice_id": f"linv_{secrets.token_hex(3)}" if billed > 0 else None,
            "billing_period": work_date.strftime("%Y-%m"),
            "approved_by_partner": random.choice([True, True, True, False]),
            "auto_generated": random.choice([False, False, True]),
            "timer_based": random.choice([False, False, True]),
            "travel_included": activity == "Travel",
            "expense_amount": round(random.uniform(0, 2500), 2) if random.choice([False, False, True]) else 0.0,
            "notes": random.choice(["", "Reviewed contract clauses", "Court attendance", "Client approved extra work", "Included in monthly invoice", "Write-off approved by partner"]),
            "status": status or random.choice(["draft", "submitted", "approved", "approved", "billed", "billed", "written_off", "rejected"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 45))),
        }

    @keyword("Generate Legal Invoice")
    def generate_legal_invoice(self, matter=None, client=None, discount_percent=None, days_from_now=0, status=None):
        """Generates a legal invoice with time entries, expenses, fees, discount, VAT, retainer and status.

        Arguments:
        - ``matter`` (default ``None``): Optional matter value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``days_from_now`` (default ``0``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``matter_id``, ``matter_number``, ``client_id``, ``client_name``, ``client_type``, ``billing_contact``, ``billing_email``, ``fee_structure``, ``invoice_purpose``, ``period_start``, ``period_end``, ``issue_date``, ``due_date``, ``lines``, ``lines_count``, ``total_hours``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``retainer_applied``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``trust_balance_after``, ``tax_invoice``, ``vat_number``, ``bank_account``, ``billing_attorney``, ``billing_partner``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Legal Invoice |
        """
        matter = matter or self.generate_legal_matter()
        client = client or {"client_name": matter.get("client_name"), "client_id": matter.get("client_id")}
        fee_structure = matter.get("fee_structure", "Hourly")
        lines = []
        if fee_structure in ("Fixed Fee", "Hybrid"):
            fixed_fee = round(float(matter.get("fixed_fee", random.uniform(10000, 200000))), 2)
            lines.append({"description": f"Professional fees - {matter.get('matter_type', 'Legal matters')}", "quantity": 1, "unit_price": fixed_fee, "line_total": fixed_fee})
        for _ in range(random.randint(1, 5)):
            attorney = self.generate_attorney()
            hours = round(random.uniform(0.5, 12.0), 1)
            rate = float(attorney.get("hourly_rate", 700))
            lines.append({"description": f"{attorney.get('role', 'Associate')} - {random.choice(self.TIME_ACTIVITIES)}", "quantity": hours, "unit_price": rate, "line_total": round(hours * rate, 2)})
        for desc, cost in random.sample([("Court filing fees", 500), ("Translation fees", 800), ("Courier fees", 150), ("Notary fees", 300), ("Expert fees", 5000), ("Travel expenses", 750), ("Copying/printing", 200)], k=random.randint(0, 3)):
            lines.append({"description": desc, "quantity": 1, "unit_price": float(cost), "line_total": float(cost)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        retainer_applied = round(min(total, random.uniform(0, float(matter.get("trust_balance", 0) or 0))) if random.choice([False, False, True]) else 0.0, 2)
        paid = round(total - retainer_applied if random.choice([True, True, False]) else 0.0, 2)
        issue = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-15, 0, 0, 1, 2, 5]))
        return {
            "invoice_id": f"linv_{secrets.token_hex(5)}",
            "invoice_number": f"LINV-{issue.year}-{random.randint(10000, 99999)}",
            "matter_id": matter.get("matter_id"),
            "matter_number": matter.get("matter_number"),
            "client_id": client.get("client_id") or matter.get("client_id"),
            "client_name": client.get("client_name") or matter.get("client_name"),
            "client_type": matter.get("client_type"),
            "billing_contact": self._person(),
            "billing_email": f"billing_{secrets.token_hex(3)}@example.sa",
            "fee_structure": fee_structure,
            "invoice_purpose": random.choice(["Monthly Fees", "Milestone Billing", "Final Invoice", "Fixed Fee Invoice", "Retainer Replenishment", "Expense Reimbursement"]),
            "period_start": (issue - timedelta(days=random.randint(15, 45))).isoformat(),
            "period_end": issue.isoformat(),
            "issue_date": issue.isoformat(),
            "due_date": (issue + timedelta(days=int(client.get("payment_terms_days", 30) if isinstance(client, dict) else 30) or 7)).isoformat(),
            "lines": lines,
            "lines_count": len(lines),
            "total_hours": round(sum(l["quantity"] for l in lines if "unit_price" in l and l["quantity"] != 1), 1),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "retainer_applied": retainer_applied,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - retainer_applied - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Wire", "Cheque", "Credit Card", "Client Account"]),
            "payment_status": "paid" if paid + retainer_applied >= total else ("partial" if (paid + retainer_applied) > 0 else random.choice(["unpaid", "pending", "overdue"])),
            "trust_balance_after": round(max(0.0, float(matter.get("trust_balance", 0) or 0) - retainer_applied), 2),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "bank_account": f"SA{random.randint(10, 99)}{''.join(random.choices('0123456789', k=18))}",
            "billing_attorney": matter.get("lead_attorney"),
            "billing_partner": self._person(),
            "status": status or random.choice(["draft", "draft", "sent", "sent", "partial", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Payment due within 30 days", "Retainer applied", "Please reference invoice number", "Client requested installment plan", "Fees reviewed by partner"]),
        }
