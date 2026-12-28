import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TitleEscrowDataGenerator:
    """
    Robot Framework library for title/escrow/settlement test data: title
    companies, escrow officers, title orders, search reports, liens, escrow
    accounts, closing settlements, title policies and disbursements.

    Examples:
    | ${company}= | Generate Title Company | city=Riyadh |
    | ${order}= | Generate Title Order | company=${company} | property_type=Villa |
    | ${settlement}= | Generate Closing Settlement | order=${order} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    POLICY_TYPES = ["Owner's Title Policy", "Lender's Title Policy", "Leasehold Policy", "Condo Policy", "Short Form Policy", "Extended Coverage Policy", "Title Insurance Binder", "Preliminary Title Report"]
    SEARCH_TYPES = ["Full Title Search", "Limited Search", "OGC Search", "Two-Owner Search", "Current Owner Search", "Lot Book Guarantee", "Update Search", "Municipal Lien Search"]
    LIEN_TYPES = ["Mortgage Lien", "Mechanic's Lien", "Tax Lien", "HOA Lien", "Judgment Lien", "Utility Lien", "Easement", "Lis Pendens", "UCC Filing", "Child Support Lien"]
    ORDER_STATUSES = ["opened", "opened", "search_ordered", "search_completed", "curative", "clear_to_close", "scheduled", "closing", "closed", "closed", "cancelled", "on_hold"]
    ESCROW_STATUSES = ["pending", "open", "funding_required", "funds_received", "ready_to_close", "closed", "disbursed", "cancelled", "on_hold"]
    PROPERTY_TYPES = ["Villa", "Apartment", "Townhouse", "Compound Unit", "Land Plot", "Commercial Office", "Retail Unit", "Warehouse", "Mixed-use Building", "Farm"]
    OWNERSHIP_TYPES = ["Freehold", "Leasehold", "Joint Tenancy", "Tenancy in Common", "Government Grant", "Developer Title", "Inherited", "Fractional"]
    PAYMENT_METHODS = ["Bank Transfer", "Wire", "Cheque", "Cashier's Check", "Escrow Account", "Mada"]
    CLOSING_CHANNELS = ["In-person Signing", "Remote Online Notarization", "Mobile Notary", "Attorney Closing", "Developer Office Closing"]
    MUNICIPALITIES = ["Riyadh Municipality", "Jeddah Municipality", "Dammam Municipality", "Makkah Municipality", "Madinah Municipality", "Royal Commission"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Al Noor Title & Escrow", "Kingdom Title Services", "Gulf Settlement Co.", "Riyadh Escrow Center", "SecureDeed Title", "National Title Agency", "Oasis Title & Escrow", "Crown Settlement Services"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TitleEscrowDataGenerator.FIRST_NAMES)} {random.choice(TitleEscrowDataGenerator.LAST_NAMES)}"

    @keyword("Get Title Policy Types")
    def get_title_policy_types(self):
        """Returns supported title policy/endorsement types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Title Policy Types |
        """
        return list(self.POLICY_TYPES)

    @keyword("Get Title Search Types")
    def get_title_search_types(self):
        """Returns supported title search types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Title Search Types |
        """
        return list(self.SEARCH_TYPES)

    @keyword("Generate Title Company")
    def generate_title_company(self, name=None, city=None, status=None):
        """Generates a title and escrow company with licenses, services, staff, coverage and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``underwriting_partner``, ``license_number``, ``license_expiry``, ``established_year``, ``service_areas``, ``escrow_officers_count``, ``title_searchers_count``, ``closers_count``, ``notaries_count``, ``services``, ``policy_types``, ``search_types``, ``online_closing``, ``mobile_notary``, ``bilingual``, ``licensed_escrow_agent``, ``trust_account_available``, ``average_closing_days``, ``orders_monthly``, ``base_title_policy_rate``, ``escrow_fee``, ``closing_fee``, ``notary_fee``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Title Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        return {
            "company_id": f"titco_{secrets.token_hex(4)}",
            "company_code": f"TC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"closings_{secrets.token_hex(3)}@title.example.sa",
            "underwriting_partner": random.choice(["Al Noor Insurance", "Gulf Title Insurance", "Kingdom Underwriters", "Saudi Real Estate Guarantee", "First American Partner", "Lloyd's Partner"]),
            "license_number": f"TIC-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 1200))).isoformat(),
            "established_year": random.randint(2005, 2023),
            "service_areas": random.sample(self.CITIES, k=random.randint(1, 4)),
            "escrow_officers_count": random.randint(2, 25),
            "title_searchers_count": random.randint(2, 20),
            "closers_count": random.randint(1, 10),
            "notaries_count": random.randint(1, 12),
            "services": random.sample(["Title Search", "Title Insurance", "Escrow Services", "Closing & Settlement", "Lien Release", "Document Preparation", "Disbursement", "Title Curative", "1031 Exchange", "Remote Online Notarization"], k=random.randint(4, 8)),
            "policy_types": random.sample(self.POLICY_TYPES, k=random.randint(2, 5)),
            "search_types": random.sample(self.SEARCH_TYPES, k=random.randint(2, 5)),
            "online_closing": random.choice([True, True, False]),
            "mobile_notary": random.choice([True, True, False]),
            "bilingual": random.choice([True, True, False]),
            "licensed_escrow_agent": random.choice([True, True, False]),
            "trust_account_available": random.choice([True, True, False]),
            "average_closing_days": random.randint(10, 60),
            "orders_monthly": random.randint(10, 800),
            "base_title_policy_rate": round(random.uniform(0.25, 0.6), 2),
            "escrow_fee": round(random.uniform(1000, 5000), 2),
            "closing_fee": round(random.uniform(500, 2500), 2),
            "notary_fee": round(random.uniform(100, 600), 2),
            "currency": "SAR",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1500),
            "status": status or random.choice(["active", "active", "active", "expanding", "limited_service", "inactive"]),
            "notes": random.choice(["", "Fast clear-to-close", "Strong developer partnerships", "Mobile closings available", "Specializes in commercial title", "New online portal"]),
        }

    @keyword("Generate Escrow Officer")
    def generate_escrow_officer(self, company=None, name=None, specialty=None, status=None):
        """Generates an escrow officer with license, specialties, languages, closings and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``officer_id``, ``officer_code``, ``name``, ``company_id``, ``company_name``, ``city``, ``phone``, ``email``, ``license_number``, ``license_expiry``, ``specialty``, ``languages``, ``experience_years``, ``certifications``, ``closings_completed``, ``active_files``, ``max_closings_day``, ``average_closing_time_days``, ``closing_rate_percent``, ``trust_account_authorized``, ``wire_authorized``, ``notary_commission_expiry``, ``customer_rating``, ``reviews_count``, ``work_days``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Escrow Officer |
        """
        company = company or self.generate_title_company()
        name = name or self._person()
        specialty = specialty or random.choice(["Residential Resale", "New Construction", "Commercial", "Refinance", "Developer Closings", "Islamic Mortgage", "International Buyers"])
        return {
            "officer_id": f"escof_{secrets.token_hex(4)}",
            "officer_code": f"EO-{random.randint(1000, 9999)}",
            "name": name,
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"officer_{secrets.token_hex(3)}@title.example.sa",
            "license_number": f"EO-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-10, 900))).isoformat(),
            "specialty": specialty,
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "experience_years": random.randint(1, 25),
            "certifications": random.sample(["Licensed Escrow Officer", "Certified Title Professional", "Notary Public", "Remote Online Notary", "Anti-Money Laundering", "Real Estate Compliance"], k=random.randint(2, 4)),
            "closings_completed": random.randint(20, 5000),
            "active_files": random.randint(5, 80),
            "max_closings_day": random.randint(2, 10),
            "average_closing_time_days": random.randint(10, 45),
            "closing_rate_percent": round(random.uniform(80, 99), 1),
            "trust_account_authorized": random.choice([True, True, False]),
            "wire_authorized": random.choice([True, True, False]),
            "notary_commission_expiry": (date.today() + timedelta(days=random.randint(30, 1500))).isoformat(),
            "customer_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "availability": random.choice(["available", "available", "busy", "on_leave", "training", "inactive"]),
            "status": status or random.choice(["active", "active", "active", "senior", "on_leave", "inactive"]),
            "notes": random.choice(["", "Great with developers", "Bilingual Arabic/English", "Fast closings", "Handles commercial deals", "Certified RON"]),
        }

    @keyword("Generate Title Order")
    def generate_title_order(self, company=None, buyer_name=None, seller_name=None, property_type=None, status=None):
        """Generates a title order with property, parties, loan, fees, dates, escrow officer and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``seller_name`` (default ``None``): Optional seller name override; a realistic value is chosen when omitted.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``company_id``, ``company_name``, ``order_type``, ``buyer_name``, ``buyer_phone``, ``seller_name``, ``seller_phone``, ``buyer_agent``, ``seller_agent``, ``lender_name``, ``loan_amount``, ``down_payment``, ``purchase_price``, ``property_type``, ``property_address``, ``city``, ``deed_number``, ``plot_number``, ``municipality``, ``ownership_type``, ``opened_date``, ``search_ordered_date``, ``target_closing_date``, ``actual_closing_date``, ``escrow_officer_id``, ``escrow_officer_name``, ``settlement_agent``, ``title_policy_type``, ``has_hoa``, ``has_existing_mortgage``, ``lien_count``, ``survey_ordered``, ``appraisal_ordered``, ``escrow_fee``, ``title_policy_premium``, ``closing_fee``, ``subtotal``, ``vat``, ``total``, ``currency``, ``priority``, ``wired_funds_received``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Title Order |
        """
        company = company or self.generate_title_company()
        buyer_name = buyer_name or self._person()
        seller_name = seller_name or self._person()
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            property_type = "Villa"
        city = company.get("city") or random.choice(self.CITIES)
        opened = date.today() - timedelta(days=random.randint(0, 30))
        price = round(random.uniform(350000, 6000000), 2)
        loan = round(price * random.uniform(0.5, 0.85), 2) if random.choice([True, True, False]) else 0.0
        down = round(price - loan, 2)
        escrow_fee = round(random.uniform(1000, 4500), 2)
        title_rate = round(price * random.uniform(0.0025, 0.0055), 2)
        closing_fee = round(random.uniform(500, 2200), 2)
        subtotal = round(escrow_fee + title_rate + closing_fee, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "order_id": f"titord_{secrets.token_hex(5)}",
            "order_number": f"TO-{opened.year}-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "order_type": random.choice(["Purchase", "Purchase", "Refinance", "Sale", "New Construction", "Commercial Purchase", "Transfer", "Equity Release"]),
            "buyer_name": buyer_name,
            "buyer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "seller_name": seller_name,
            "seller_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "buyer_agent": self._person(),
            "seller_agent": self._person(),
            "lender_name": random.choice(["Al Rajhi Bank", "SNB", "Riyad Bank", "SAB", "Alinma Bank", "Bank Albilat", "Kingdom Mortgage", "Private Lender"]) if loan > 0 else None,
            "loan_amount": loan,
            "down_payment": down,
            "purchase_price": price,
            "property_type": property_type,
            "property_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {random.choice(self.DISTRICTS)}, {city}",
            "city": city,
            "deed_number": f"DEED-{random.randint(100000, 999999)}",
            "plot_number": f"PLOT-{random.randint(1000, 9999)}",
            "municipality": random.choice(self.MUNICIPALITIES),
            "ownership_type": random.choice(self.OWNERSHIP_TYPES),
            "opened_date": opened.isoformat(),
            "search_ordered_date": (opened + timedelta(days=random.randint(0, 3))).isoformat(),
            "target_closing_date": (opened + timedelta(days=random.randint(15, 45))).isoformat(),
            "actual_closing_date": (opened + timedelta(days=random.randint(10, 50))).isoformat() if random.choice([False, False, True]) else None,
            "escrow_officer_id": f"escof_{secrets.token_hex(3)}",
            "escrow_officer_name": self._person(),
            "settlement_agent": random.choice(["Title Company", "Attorney", "Escrow Agent"]),
            "title_policy_type": random.choice(self.POLICY_TYPES),
            "has_hoa": random.choice([False, False, True]),
            "has_existing_mortgage": loan > 0 or random.choice([False, True]),
            "lien_count": random.randint(0, 5),
            "survey_ordered": random.choice([True, False]),
            "appraisal_ordered": random.choice([True, False]),
            "escrow_fee": escrow_fee,
            "title_policy_premium": title_rate,
            "closing_fee": closing_fee,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "priority": random.choice(["normal", "normal", "normal", "rush", "rush"]),
            "wired_funds_received": random.choice([False, False, True]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Buyer relocating", "Power of attorney required", "Seller overseas", "Cash deal", "Need survey review"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Title Search Report")
    def generate_title_search_report(self, order=None, search_type=None, status=None):
        """Generates a title search report with vesting deed, ownership, encumbrances, liens and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``search_type`` (default ``None``): Optional search type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``order_id``, ``order_number``, ``company_name``, ``property_address``, ``city``, ``deed_number``, ``search_type``, ``search_ordered_date``, ``search_completed_date``, ``searcher_name``, ``municipality``, ``vesting_owner``, ``vesting_deed_number``, ``vesting_deed_date``, ``ownership_type``, ``property_area_sqm``, ``plot_number``, ``legal_description``, ``liens``, ``liens_count``, ``total_liens_amount``, ``easements``, ``covenants``, ``hoa_declaration``, ``tax_status``, ``municipal_lien``, ``bankruptcy_search``, ``judgment_search``, ``multiple_owners_found``, ``exceptions``, ``clear_to_close``, ``curative_items``, ``report_url``, ``reviewed_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Title Search Report |
        """
        order = order or self.generate_title_order()
        search_type = search_type or random.choice(self.SEARCH_TYPES)
        if search_type not in self.SEARCH_TYPES:
            search_type = "Full Title Search"
        completed = date.today() - timedelta(days=random.randint(0, 15))
        liens = []
        for _ in range(random.randint(0, 4)):
            lien_type = random.choice(self.LIEN_TYPES)
            liens.append({"type": lien_type, "holder": random.choice(["Bank", "Municipality", "Tax Authority", "Contractor", "HOA", "Creditor", "Individual"]), "amount": round(random.uniform(0, 500000), 2), "recorded_date": (completed - timedelta(days=random.randint(100, 3000))).isoformat(), "releasable": random.choice([True, True, False])})
        clear = len(liens) == 0 and random.choice([True, True, False])
        return {
            "report_id": f"titsr_{secrets.token_hex(5)}",
            "report_number": f"TSR-{completed.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "company_name": order.get("company_name"),
            "property_address": order.get("property_address"),
            "city": order.get("city"),
            "deed_number": order.get("deed_number"),
            "search_type": search_type,
            "search_ordered_date": order.get("search_ordered_date"),
            "search_completed_date": completed.isoformat(),
            "searcher_name": self._person(),
            "municipality": order.get("municipality"),
            "vesting_owner": order.get("seller_name"),
            "vesting_deed_number": f"VD-{random.randint(100000, 999999)}",
            "vesting_deed_date": (completed - timedelta(days=random.randint(200, 5000))).isoformat(),
            "ownership_type": order.get("ownership_type"),
            "property_area_sqm": round(random.uniform(80, 1500), 1),
            "plot_number": order.get("plot_number"),
            "legal_description": f"Plot {random.randint(1000, 9999)}, Block {random.randint(10, 999)}, {random.choice(['Plan A', 'Plan B', 'Plan C'])}",
            "liens": liens,
            "liens_count": len(liens),
            "total_liens_amount": round(sum(l["amount"] for l in liens), 2),
            "easements": random.sample(["Utility Easement", "Drainage Easement", "Right of Way", "Access Easement", "None"], k=random.randint(1, 2)),
            "covenants": random.sample(["Single-family residential", "No commercial use", "Setback requirements", "Architectural approval", "None"], k=random.randint(1, 2)),
            "hoa_declaration": random.choice([False, True]),
            "tax_status": random.choice(["clear", "clear", "clear", "delinquent"]),
            "municipal_lien": random.choice([False, False, True]),
            "bankruptcy_search": random.choice(["clear", "clear", "no records", "possible record"]),
            "judgment_search": random.choice(["clear", "clear", "no records", "possible record"]),
            "multiple_owners_found": random.choice([False, False, True]),
            "exceptions": random.sample(["Restrictive covenants", "Easement", "Prior mineral reservation", "Lease", "None"], k=random.randint(1, 2)),
            "clear_to_close": clear or (all(l["releasable"] for l in liens) and len(liens) > 0),
            "curative_items": random.sample(["Release prior mortgage", "Correct name spelling", "Affidavit of survivorship", "Missing deed page", "HOA statement required", "None"], k=random.randint(1, 2)),
            "report_url": f"https://title.example.sa/reports/{secrets.token_hex(4)}.pdf",
            "reviewed_by": self._person(),
            "status": status or random.choice(["pending", "pending", "in_progress", "completed", "completed", "needs_curative", "reviewed", "cancelled"]),
            "notes": random.choice(["", "Prior mortgage payoff requested", "HOA statement needed", "Seller name mismatch flagged", "No lien issues", "Tax clearance required"]),
        }

    @keyword("Generate Lien Record")
    def generate_lien_record(self, order=None, property_address=None, lien_type=None, status=None):
        """Generates a lien/encumbrance record with holder, amount, dates, payoff and release status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``property_address`` (default ``None``): Optional property address value; the default or a generated value is used when omitted.
        - ``lien_type`` (default ``None``): Optional lien type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lien_id``, ``recorded_number``, ``order_id``, ``order_number``, ``property_address``, ``city``, ``deed_number``, ``lien_type``, ``holder_name``, ``holder_contact``, ``amount``, ``currency``, ``recorded_date``, ``maturity_date``, ``priority``, ``requires_payoff``, ``payoff_amount``, ``payoff_statement_date``, ``payoff_good_through``, ``releasable``, ``release_requested``, ``release_recorded_date``, ``release_number``, ``disputed``, ``dispute_reason``, ``document_url``, ``verified_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Lien Record |
        """
        order = order or self.generate_title_order()
        lien_type = lien_type or random.choice(self.LIEN_TYPES)
        if lien_type not in self.LIEN_TYPES:
            lien_type = "Mortgage Lien"
        recorded = date.today() - timedelta(days=random.randint(100, 3000))
        amount = round(random.uniform(5000, 1200000), 2)
        releasable = random.choice([True, True, False])
        return {
            "lien_id": f"titln_{secrets.token_hex(4)}",
            "recorded_number": f"REC-{recorded.year}-{random.randint(10000, 99999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "property_address": property_address or order.get("property_address"),
            "city": order.get("city"),
            "deed_number": order.get("deed_number"),
            "lien_type": lien_type,
            "holder_name": random.choice(["Al Rajhi Bank", "SNB", "Riyadh Municipality", "Tax Authority", "City Contracting", "Homeowners Association", "Private Creditor", "Telecom Company"]),
            "holder_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "amount": amount,
            "currency": "SAR",
            "recorded_date": recorded.isoformat(),
            "maturity_date": (recorded + timedelta(days=random.randint(30, 3650))).isoformat() if lien_type == "Mortgage Lien" else None,
            "priority": random.choice(["first", "second", "third", "tax", "statutory"]),
            "requires_payoff": lien_type in ("Mortgage Lien", "Tax Lien", "HOA Lien") or random.choice([True, False]),
            "payoff_amount": round(amount * random.uniform(0.85, 1.15), 2),
            "payoff_statement_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat() if random.choice([True, False]) else None,
            "payoff_good_through": (date.today() + timedelta(days=random.randint(1, 30))).isoformat() if random.choice([True, False]) else None,
            "releasable": releasable,
            "release_requested": random.choice([True, True, False]) if releasable else False,
            "release_recorded_date": (recorded + timedelta(days=random.randint(100, 2000))).isoformat() if not releasable and random.choice([False, True]) else None,
            "release_number": f"REL-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "disputed": random.choice([False, False, False, True]),
            "dispute_reason": random.choice([None, None, None, "Claimed already paid", "Wrong property", "Wrong owner", "Statute of limitations"]),
            "document_url": f"https://title.example.sa/liens/{secrets.token_hex(4)}.pdf",
            "verified_by": self._person(),
            "status": status or random.choice(["active", "active", "needs_payoff", "payoff_requested", "payoff_received", "released", "released", "disputed", "expired"]),
            "notes": random.choice(["", "Payoff to be wired", "Release expected from bank", "Satisfied by prior owner", "Need recorded release", "Lien amount under review"]),
        }

    @keyword("Generate Escrow Account")
    def generate_escrow_account(self, order=None, buyer_name=None, seller_name=None, status=None):
        """Generates an escrow account with opening deposit, receipts, disbursements, balance and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``seller_name`` (default ``None``): Optional seller name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``escrow_id``, ``escrow_number``, ``order_id``, ``order_number``, ``company_name``, ``property_address``, ``buyer_name``, ``seller_name``, ``escrow_officer_name``, ``opened_date``, ``instructions_signed_buyer``, ``instructions_signed_seller``, ``lender_instructions_received``, ``opening_deposit``, ``receipts``, ``receipts_total``, ``pending_receipts``, ``total_funds_received``, ``disbursements``, ``disbursements_total``, ``total_balance``, ``funds_required_to_close``, ``wire_funds_verified``, ``wire_reference``, ``currency``, ``bank_name``, ``trust_account_number``, ``interest_bearing``, ``interest_accrued``, ``third_party_holds``, ``hold_amount``, ``disbursement_authorized``, ``reconciliation_completed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Escrow Account |
        """
        order = order or self.generate_title_order()
        opened = date.today() - timedelta(days=random.randint(0, 25))
        deposit = round(random.uniform(5000, 300000), 2)
        receipts = []
        for desc, base in random.sample([("Earnest money", 50000), ("Closing funds wire", 500000), ("Buyer down payment", 600000), ("Lender proceeds", 900000), ("Seller closing deposit", 25000)], k=random.randint(1, 4)):
            amount = round(base * random.uniform(0.8, 1.2), 2)
            receipts.append({"description": desc, "amount": amount, "received": random.choice([True, True, False]), "date": (opened + timedelta(days=random.randint(0, 10))).isoformat()})
        disbursements = []
        for desc, base in random.sample([("Property purchase price", 1000000), ("First mortgage payoff", 600000), ("Broker commission", 40000), ("Title insurance premium", 6000), ("Escrow fee", 2500), ("Municipal fees", 3500), ("Tax proration", 4500)], k=random.randint(1, 4)):
            amount = round(base * random.uniform(0.8, 1.1), 2)
            disbursements.append({"description": desc, "amount": amount, "disbursed": random.choice([True, True, False]), "payee": random.choice(["Seller", "Lender", "Broker", "Municipality", "Title Company"])})
        total_in = round(deposit + sum(r["amount"] for r in receipts if r["received"]), 2)
        total_out = round(sum(d["amount"] for d in disbursements if d["disbursed"]), 2)
        balance = round(total_in - total_out, 2)
        return {
            "escrow_id": f"titesc_{secrets.token_hex(5)}",
            "escrow_number": f"ESC-{opened.year}-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "company_name": order.get("company_name"),
            "property_address": order.get("property_address"),
            "buyer_name": buyer_name or order.get("buyer_name"),
            "seller_name": seller_name or order.get("seller_name"),
            "escrow_officer_name": order.get("escrow_officer_name"),
            "opened_date": opened.isoformat(),
            "instructions_signed_buyer": random.choice([True, True, False]),
            "instructions_signed_seller": random.choice([True, True, False]),
            "lender_instructions_received": random.choice([True, True, False]),
            "opening_deposit": deposit,
            "receipts": receipts,
            "receipts_total": round(sum(r["amount"] for r in receipts if r["received"]), 2),
            "pending_receipts": round(sum(r["amount"] for r in receipts if not r["received"]), 2),
            "total_funds_received": total_in,
            "disbursements": disbursements,
            "disbursements_total": total_out,
            "total_balance": balance,
            "funds_required_to_close": round(max(0.0, 1200000 - total_in), 2),
            "wire_funds_verified": random.choice([False, False, True]),
            "wire_reference": f"WIRE-{random.randint(1000000, 9999999)}" if random.choice([False, True]) else None,
            "currency": "SAR",
            "bank_name": random.choice(["SNB Escrow", "Al Rajhi Escrow", "Riyad Bank", "SAB Trust", "Alinma Escrow"]),
            "trust_account_number": f"TR-{random.randint(100000, 999999)}",
            "interest_bearing": random.choice([False, False, True]),
            "interest_accrued": round(random.uniform(0, 800), 2) if random.choice([False, True]) else 0.0,
            "third_party_holds": random.choice([False, False, True]),
            "hold_amount": round(random.uniform(0, 25000), 2) if random.choice([False, True]) else 0.0,
            "disbursement_authorized": random.choice([False, True]),
            "reconciliation_completed": random.choice([True, True, False]),
            "status": status or random.choice(self.ESCROW_STATUSES),
            "notes": random.choice(["", "Lender proceeds pending", "Buyer wire received", "Hold for repair escrow", "Seller proceeds held", "Escrow instructions updated"]),
        }

    @keyword("Generate Closing Settlement")
    def generate_closing_settlement(self, order=None, escrow=None, days_from_now=None, status=None):
        """Generates a closing settlement with closing date, payoffs, prorations, commissions, fees, fees due and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``escrow`` (default ``None``): Optional escrow value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``settlement_id``, ``settlement_number``, ``order_id``, ``order_number``, ``escrow_id``, ``escrow_number``, ``company_name``, ``buyer_name``, ``seller_name``, ``property_address``, ``city``, ``settlement_date``, ``settlement_time``, ``closing_channel``, ``escrow_officer``, ``closing_agent``, ``notary_name``, ``purchase_price``, ``loan_amount``, ``down_payment``, ``loan_payoff``, ``seller_proceeds_before_fees``, ``real_estate_commission``, ``commission_percent``, ``title_insurance_premium``, ``escrow_fee``, ``recording_fees``, ``tax_proration``, ``hoa_proration``, ``repair_credit_holder``, ``repairs_credit``, ``buyer_credits``, ``buyer_cash_to_close``, ``seller_net_proceeds``, ``total_closing_costs``, ``currency``, ``wired_funds_verified``, ``documents_prepared``, ``documents_signed``, ``notarization_completed``, ``keys_handover``, ``post_closing_recordings_pending``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Closing Settlement |
        """
        order = order or self.generate_title_order()
        escrow = escrow or self.generate_escrow_account(order=order)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 5, 10]))
        price = float(order.get("purchase_price", random.uniform(500000, 3000000)))
        loan = float(order.get("loan_amount", 0))
        down = float(order.get("down_payment", price - loan))
        payoff = round(loan * random.uniform(0.3, 0.6), 2) if random.choice([True, False]) else 0.0
        commission_pct = random.choice([1.5, 2.0, 2.5, 3.0])
        commissions = round(price * commission_pct / 100.0, 2)
        title_premium = round(price * random.uniform(0.003, 0.006), 2)
        escrow_fee = round(random.uniform(1200, 4500), 2)
        recording_fee = round(random.uniform(100, 1200), 2)
        tax_proration = round(random.uniform(-3000, 6000), 2)
        hoa_proration = round(random.uniform(-1500, 2500), 2) if random.choice([False, True]) else 0.0
        repairs_credit = round(random.uniform(0, 15000), 2) if random.choice([False, False, True]) else 0.0
        buyer_credits = round(price * random.uniform(0, 0.02), 2) if random.choice([False, True]) else 0.0
        total_closing_costs = round(commissions + title_premium + escrow_fee + recording_fee + tax_proration + hoa_proration, 2)
        seller_net = round(price - payoff - commissions - title_premium - escrow_fee - recording_fee - tax_proration - hoa_proration + repairs_credit, 2)
        buyer_cash = round(down + buyer_credits + tax_proration + title_premium + escrow_fee + recording_fee + hoa_proration, 2)
        return {
            "settlement_id": f"titset_{secrets.token_hex(5)}",
            "settlement_number": f"SET-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "escrow_id": escrow.get("escrow_id"),
            "escrow_number": escrow.get("escrow_number"),
            "company_name": order.get("company_name"),
            "buyer_name": order.get("buyer_name"),
            "seller_name": order.get("seller_name"),
            "property_address": order.get("property_address"),
            "city": order.get("city"),
            "settlement_date": day.isoformat(),
            "settlement_time": random.choice(["09:00", "10:00", "11:00", "13:00", "14:00", "15:00", "16:00"]),
            "closing_channel": random.choice(self.CLOSING_CHANNELS),
            "escrow_officer": order.get("escrow_officer_name"),
            "closing_agent": self._person(),
            "notary_name": self._person(),
            "purchase_price": price,
            "loan_amount": loan,
            "down_payment": down,
            "loan_payoff": payoff,
            "seller_proceeds_before_fees": round(price - payoff, 2),
            "real_estate_commission": commissions,
            "commission_percent": commission_pct,
            "title_insurance_premium": title_premium,
            "escrow_fee": escrow_fee,
            "recording_fees": recording_fee,
            "tax_proration": tax_proration,
            "hoa_proration": hoa_proration,
            "repair_credit_holder": random.choice(["Seller", "Buyer", "Escrow", "Contractor"]) if repairs_credit else None,
            "repairs_credit": repairs_credit,
            "buyer_credits": buyer_credits,
            "buyer_cash_to_close": buyer_cash,
            "seller_net_proceeds": seller_net,
            "total_closing_costs": total_closing_costs,
            "currency": "SAR",
            "wired_funds_verified": random.choice([False, True]),
            "documents_prepared": random.sample(["Deed", "Bill of Sale", "Closing Disclosure", "Settlement Statement", "W-9", "Affidavit of Non-Foreign Status", "HOA Transfer Certificate", "Lien Release", "Power of Attorney"], k=random.randint(4, 7)),
            "documents_signed": random.choice([True, True, False]),
            "notarization_completed": random.choice([True, True, False]),
            "keys_handover": random.choice([False, True]),
            "post_closing_recordings_pending": random.choice([False, True]),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "docs_out", "signing", "signed", "funded", "closed", "closed", "disbursed", "cancelled"]),
            "notes": random.choice(["", "Buyer to wire remaining funds", "Seller proceeds split", "HOA transfer pending", "Record deed same day", "Notary visiting hospital"]),
        }

    @keyword("Generate Title Policy")
    def generate_title_policy(self, order=None, policy_type=None, status=None):
        """Generates a title insurance policy with effective date, coverage, premium, endorsements and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``policy_type`` (default ``None``): Optional policy type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``policy_id``, ``policy_number``, ``order_id``, ``order_number``, ``company_name``, ``underwriting_partner``, ``policy_type``, ``insured_name``, ``property_address``, ``city``, ``deed_number``, ``effective_date``, ``policy_issue_date``, ``coverage_amount``, ``property_value``, ``loan_amount``, ``premium``, ``premium_currency``, ``endorsements``, ``endorsements_count``, ``owner_name``, ``lender_name``, ``mortgage_insured``, ``escrow_officer``, ``policy_delivery_method``, ``policy_url``, ``risks_insured``, ``exceptions``, ``claims_count``, ``claims_open``, ``premium_paid``, ``issued_by``, ``issued_to``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Title Policy |
        """
        order = order or self.generate_title_order()
        policy_type = policy_type or random.choice(self.POLICY_TYPES)
        if policy_type not in self.POLICY_TYPES:
            policy_type = "Owner's Title Policy"
        issued = date.today() - timedelta(days=random.randint(0, 20))
        price = float(order.get("purchase_price", random.uniform(500000, 3000000)))
        loan = float(order.get("loan_amount", 0))
        coverage = loan if "Lender" in policy_type and loan > 0 else price
        premium = round(coverage * random.uniform(0.0025, 0.006), 2)
        endorsements = random.sample(["Survey endorsement", "Condominium endorsement", "Easement endorsement", "Access endorsement", "Zoning endorsement", "Tax endorsement", "Environmental protection lien endorsement", "HOA endorsement"], k=random.randint(0, 4))
        return {
            "policy_id": f"titpol_{secrets.token_hex(5)}",
            "policy_number": f"TP-{issued.year}-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "company_name": order.get("company_name"),
            "underwriting_partner": random.choice(["Al Noor Insurance", "Gulf Title Insurance", "Kingdom Underwriters", "Saudi Real Estate Guarantee", "First American Partner"]),
            "policy_type": policy_type,
            "insured_name": order.get("buyer_name") if "Owner" in policy_type else (order.get("lender_name") or order.get("buyer_name")),
            "property_address": order.get("property_address"),
            "city": order.get("city"),
            "deed_number": order.get("deed_number"),
            "effective_date": issued.isoformat(),
            "policy_issue_date": issued.isoformat(),
            "coverage_amount": coverage,
            "property_value": price,
            "loan_amount": loan,
            "premium": premium,
            "premium_currency": "SAR",
            "endorsements": endorsements,
            "endorsements_count": len(endorsements),
            "owner_name": order.get("buyer_name"),
            "lender_name": order.get("lender_name"),
            "mortgage_insured": "Lender" in policy_type or random.choice([False, True]),
            "escrow_officer": order.get("escrow_officer_name"),
            "policy_delivery_method": random.choice(["Email", "Postal Mail", "Portal Download", "Hand Delivery"]),
            "policy_url": f"https://title.example.sa/policies/{secrets.token_hex(4)}.pdf",
            "risks_insured": random.sample(["Prior liens", "Forgery", "Undisclosed heirs", "Improper recording", "Survey defects", "Tax liens", "Fraud"], k=random.randint(3, 6)),
            "exceptions": random.sample(["Easements of record", "Restrictive covenants", "Mineral reservations", "HOA rights", "Public utility easements", "None"], k=random.randint(1, 3)),
            "claims_count": random.randint(0, 1) if random.choice([False, False, False, True]) else 0,
            "claims_open": 0,
            "premium_paid": random.choice([True, True, False]),
            "issued_by": self._person(),
            "issued_to": random.choice(["Buyer", "Buyer and Lender", "Lender", "Owner"]),
            "status": status or random.choice(["pending", "pending", "draft", "issued", "issued", "delivered", "active", "cancelled"]),
            "notes": random.choice(["", "Policy delivered electronically", "Endorsement requested", "Premium billed to closing", "Survey endorsement added"]),
        }

    @keyword("Generate Disbursement Record")
    def generate_disbursement_record(self, settlement=None, escrow=None, status=None):
        """Generates a closing disbursement record with bank/wire details, payees, amounts, confirmation and status.

        Arguments:
        - ``settlement`` (default ``None``): Optional settlement value; the default or a generated value is used when omitted.
        - ``escrow`` (default ``None``): Optional escrow value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``disbursement_id``, ``disbursement_number``, ``settlement_id``, ``settlement_number``, ``escrow_id``, ``escrow_number``, ``company_name``, ``property_address``, ``buyer_name``, ``seller_name``, ``disbursement_date``, ``disbursement_time``, ``payments``, ``payments_count``, ``total_disbursed``, ``currency``, ``bank_name``, ``trust_account``, ``disbursement_method``, ``wire_fee``, ``authorized_by``, ``second_approver``, ``dual_approval``, ``reconciliation_complete``, ``funds_returned_to_buyer``, ``excess_funds_held``, ``wire_confirmation_count``, ``pending_payments``, ``all_payments_sent``, ``post_closing_recording``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disbursement Record |
        """
        settlement = settlement or self.generate_closing_settlement()
        escrow = escrow or {"escrow_id": f"titesc_{secrets.token_hex(3)}", "escrow_number": f"ESC-{random.randint(100000, 999999)}"}
        disbursed = date.today() - timedelta(days=random.randint(0, 10))
        payments = []
        total = 0.0
        for payee, desc, base in random.sample([("Seller", "Net sale proceeds", 900000), ("Bank", "Mortgage payoff", 500000), ("Broker", "Commission", 40000), ("Title Company", "Title premium", 6000), ("Municipality", "Municipal fees", 3500), ("HOA", "HOA transfer fee", 1200)], k=random.randint(2, 5)):
            amount = round(base * random.uniform(0.8, 1.15), 2)
            payments.append({"payee": payee, "description": desc, "amount": amount, "status": random.choice(["sent", "sent", "pending", "confirmed"]), "reference": f"DISB-{random.randint(100000, 999999)}"})
            total += amount
        total = round(total, 2)
        return {
            "disbursement_id": f"titdisb_{secrets.token_hex(5)}",
            "disbursement_number": f"DB-{disbursed.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "settlement_id": settlement.get("settlement_id"),
            "settlement_number": settlement.get("settlement_number"),
            "escrow_id": escrow.get("escrow_id"),
            "escrow_number": escrow.get("escrow_number"),
            "company_name": settlement.get("company_name"),
            "property_address": settlement.get("property_address"),
            "buyer_name": settlement.get("buyer_name"),
            "seller_name": settlement.get("seller_name"),
            "disbursement_date": disbursed.isoformat(),
            "disbursement_time": random.choice(["10:00", "11:00", "13:00", "14:00", "15:00", "16:00"]),
            "payments": payments,
            "payments_count": len(payments),
            "total_disbursed": total,
            "currency": "SAR",
            "bank_name": random.choice(["SNB Escrow", "Al Rajhi Bank", "Riyad Bank", "SAB", "Alinma Bank"]),
            "trust_account": f"TR-{random.randint(100000, 999999)}",
            "disbursement_method": random.choice(["Wire Transfer", "Same-day Wire", "ACH", "Cheque", "Internal Transfer"]),
            "wire_fee": round(random.uniform(0, 75), 2),
            "authorized_by": self._person(),
            "second_approver": self._person(),
            "dual_approval": random.choice([True, True, False]),
            "reconciliation_complete": random.choice([True, True, False]),
            "funds_returned_to_buyer": round(random.uniform(0, 3000), 2) if random.choice([False, False, True]) else 0.0,
            "excess_funds_held": round(random.uniform(0, 5000), 2) if random.choice([False, False, True]) else 0.0,
            "wire_confirmation_count": sum(1 for p in payments if p["status"] in ("sent", "confirmed")),
            "pending_payments": sum(1 for p in payments if p["status"] == "pending"),
            "all_payments_sent": all(p["status"] in ("sent", "confirmed") for p in payments),
            "post_closing_recording": random.choice([False, False, True]),
            "status": status or random.choice(["draft", "pending_approval", "approved", "processing", "sent", "sent", "completed", "completed", "partially_completed", "failed", "cancelled"]),
            "notes": random.choice(["", "Same-day wire confirmed", "Seller requested bank transfer", "Return excess funds by cheque", "Recording confirmation pending", "Dual approval completed"]),
        }
