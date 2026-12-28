import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FuneralHomeDataGenerator:
    """
    Robot Framework library for funeral-home test data: funeral homes, staff,
    deceased records, service packages, funeral arrangements, visitations,
    obituaries and invoices.

    Examples:
    | ${home}= | Generate Funeral Home | city=Riyadh |
    | ${deceased}= | Generate Deceased Record | death_date=2026-01-10 |
    | ${arrangement}= | Generate Funeral Arrangement | home=${home} | deceased=${deceased} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Traditional Funeral", "Islamic Burial", "Cremation", "Direct Cremation", "Memorial Service", "Graveside Service", "Viewing & Visitation", "Celebration of Life", "Green Burial", "Infant Funeral", "Veteran Service", "Repatriation"]
    RELIGIONS = ["Muslim", "Christian", "Jewish", "Hindu", "Buddhist", "Other", "None"]
    RELATIONSHIPS = ["Spouse", "Son", "Daughter", "Brother", "Sister", "Parent", "Friend", "Cousin", "Nephew", "Niece", "Grandson", "Granddaughter"]
    EMBALMING_OPTIONS = ["Embalmed", "Not Embalmed", "Refrigerated", "No Preparation"]
    CASKET_TYPES = ["Wood Casket", "Metal Casket", "Oversized Casket", "Eco-friendly Casket", "No Casket", "Wrap / Shroud"]
    STAFF_ROLES = ["Funeral Director", "Embalmer", "Mortician", "Funeral Assistant", "Arrangement Counselor", "Driver", "Grave Digger", "Florist"]
    INVOICE_STATUSES = ["draft", "issued", "sent", "partial", "paid", "paid", "overdue", "insurance_pending", "void"]
    ARRANGEMENT_STATUSES = ["inquiry", "planning", "confirmed", "confirmed", "in_progress", "completed", "completed", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    HOME_NAMES = ["Al Noor Funeral Services", "Mercy Funeral Home", "Eternal Rest Mortuary", "Peace Memorial Services", "Al Salam Funeral Home", "Garden of Peace", "Jannat Al Baqi Services", "Sunrise Funeral Chapel"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FuneralHomeDataGenerator.FIRST_NAMES)} {random.choice(FuneralHomeDataGenerator.LAST_NAMES)}"

    @keyword("Get Funeral Service Types")
    def get_funeral_service_types(self):
        """Returns supported funeral service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Funeral Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Funeral Home Staff Roles")
    def get_funeral_home_staff_roles(self):
        """Returns supported funeral home staff roles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Funeral Home Staff Roles |
        """
        return list(self.STAFF_ROLES)

    @keyword("Generate Funeral Home")
    def generate_funeral_home(self, name=None, city=None, status=None):
        """Generates a funeral home with facilities, services, staff, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``home_id``, ``home_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``hotline``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``facility_area_sqm``, ``chapels_count``, ``viewing_rooms_count``, ``chapel_capacity``, ``cold_storage_units``, ``embalming_suites``, ``crematorium``, ``casket_showroom``, ``florist``, ``hearse_fleet``, ``limousine_service``, ``services``, ``religions_served``, ``staff_count``, ``funeral_directors_count``, ``embalmers_count``, ``counselors_count``, ``arrangements_per_month``, ``traditional_funeral_price``, ``cremation_price``, ``burial_plot_price``, ``visitation_fee``, ``transfer_fee``, ``currency``, ``pre_need_plans``, ``online_obituaries``, ``24_7_service``, ``wheelchair_accessible``, ``parking_spaces``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Funeral Home |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.HOME_NAMES)} {city}"
        return {
            "home_id": f"fhm_{secrets.token_hex(4)}",
            "home_code": f"FH-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "hotline": f"800{random.randint(1000000, 9999999)}",
            "email": f"care_{secrets.token_hex(3)}@funeralhome.example.sa",
            "website": f"https://www.funeral_{secrets.token_hex(2)}.example.sa",
            "license_number": f"MH-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 1200))).isoformat(),
            "founded_year": random.randint(1985, 2022),
            "facility_area_sqm": round(random.uniform(200, 2500), 1),
            "chapels_count": random.randint(1, 4),
            "viewing_rooms_count": random.randint(1, 6),
            "chapel_capacity": random.randint(30, 400),
            "cold_storage_units": random.randint(1, 20),
            "embalming_suites": random.randint(0, 4),
            "crematorium": random.choice([False, False, True]),
            "casket_showroom": random.choice([True, True, False]),
            "florist": random.choice([True, False]),
            "hearse_fleet": random.randint(1, 8),
            "limousine_service": random.choice([True, False]),
            "services": random.sample(self.SERVICE_TYPES, k=random.randint(5, 10)),
            "religions_served": random.sample(self.RELIGIONS, k=random.randint(2, 5)),
            "staff_count": random.randint(3, 40),
            "funeral_directors_count": random.randint(1, 10),
            "embalmers_count": random.randint(1, 8),
            "counselors_count": random.randint(1, 6),
            "arrangements_per_month": random.randint(5, 120),
            "traditional_funeral_price": round(random.uniform(3000, 18000), 2),
            "cremation_price": round(random.uniform(1500, 8000), 2) if random.choice([False, True]) else None,
            "burial_plot_price": round(random.uniform(2000, 15000), 2),
            "visitation_fee": round(random.uniform(0, 1200), 2),
            "transfer_fee": round(random.uniform(100, 1500), 2),
            "currency": "SAR",
            "pre_need_plans": random.choice([True, True, False]),
            "online_obituaries": random.choice([True, True, False]),
            "24_7_service": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(10, 180),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(10, 1200),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Fast response team", "Imam available", "Multilingual staff", "New viewing rooms", "Pre-need plan specialist"]),
        }

    @keyword("Generate Funeral Staff")
    def generate_funeral_staff(self, home=None, name=None, role=None, status=None):
        """Generates funeral home staff with role, license, certifications, shifts and status.

        Arguments:
        - ``home`` (default ``None``): Optional home value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``staff_id``, ``staff_code``, ``name``, ``gender``, ``home_id``, ``home_name``, ``city``, ``role``, ``title``, ``phone``, ``email``, ``license_number``, ``license_expiry``, ``license_active``, ``experience_years``, ``certifications``, ``languages``, ``availability``, ``on_call``, ``cases_handled``, ``rating``, ``reviews_count``, ``hire_date``, ``shift``, ``vehicle_assigned``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Funeral Staff |
        """
        home = home or self.generate_funeral_home()
        name = name or self._person()
        role = role or random.choice(self.STAFF_ROLES)
        if role not in self.STAFF_ROLES:
            role = "Funeral Director"
        return {
            "staff_id": f"fhst_{secrets.token_hex(4)}",
            "staff_code": f"FS-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "city": home.get("city"),
            "role": role,
            "title": f"Senior {role}" if random.choice([False, True]) else role,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"staff_{secrets.token_hex(3)}@funeralhome.example.sa",
            "license_number": f"FD-{random.randint(10000, 99999)}" if role in ("Funeral Director", "Embalmer", "Mortician") else None,
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 900))).isoformat() if role in ("Funeral Director", "Embalmer", "Mortician") else None,
            "license_active": random.choice([True, True, True, False]) if role in ("Funeral Director", "Embalmer", "Mortician") else None,
            "experience_years": random.randint(1, 30),
            "certifications": random.sample(["Certified Funeral Director", "Embalmer License", "Grief Counseling", "CPR & First Aid", "HAZMAT Handling", "Cremation Operator", "Mortuary Science Degree", "Driver License"], k=random.randint(1, 4)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 2)),
            "availability": random.choice(["available", "available", "available", "on_call", "on_call", "off_duty", "on_leave"]),
            "on_call": random.choice([True, True, False]),
            "cases_handled": random.randint(10, 2500),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 300),
            "hire_date": (date.today() - timedelta(days=random.randint(30, 5000))).isoformat(),
            "shift": random.choice(["Day", "Night", "On-call", "Rotating", "Full-time"]),
            "vehicle_assigned": f"HR-{random.randint(1000, 9999)}" if "Driver" in role or random.choice([False, True]) else None,
            "status": status or random.choice(["active", "active", "active", "active", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Experienced embalmer", "Speaks English and Arabic", "Handles repatriation", "Great with families", "Night shift lead"]),
        }

    @keyword("Generate Deceased Record")
    def generate_deceased_record(self, name=None, religion=None, death_date=None, city=None):
        """Generates a deceased person record with personal details, death cause, religion and preferences.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``religion`` (default ``None``): Optional religion value; the default or a generated value is used when omitted.
        - ``death_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``deceased_id``, ``case_number``, ``full_name``, ``gender``, ``age``, ``date_of_birth``, ``death_date``, ``death_time``, ``death_city``, ``death_place``, ``nationality``, ``national_id``, ``religion``, ``cause_of_death``, ``cause_of_death_certified``, ``death_certificate_number``, ``death_certificate_available``, ``hospital_name``, ``doctor_name``, ``burial_permit_required``, ``burial_permit_issued``, ``embalming_required``, ``autopsy_required``, ``repatriation_required``, ``destination_country``, ``organs_donated``, ``next_of_kin_name``, ``next_of_kin_relation``, ``next_of_kin_phone``, ``preferred_service``, ``preferred_casket``, ``preferred_burial_city``, ``pre_need_policy_number``, ``is_veteran``, ``organ_harvest_consent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Deceased Record |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        death = date.fromisoformat(str(death_date)[:10]) if death_date else date.today() - timedelta(days=random.randint(0, 10))
        age = random.randint(0, 98)
        gender = random.choice(["male", "male", "female"])
        return {
            "deceased_id": f"fdec_{secrets.token_hex(5)}",
            "case_number": f"DEC-{death.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "full_name": name,
            "gender": gender,
            "age": age,
            "date_of_birth": (death - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "death_date": death.isoformat(),
            "death_time": f"{random.randint(0, 23):02d}:{random.choice(['00', '15', '30', '45'])}",
            "death_city": city,
            "death_place": random.choice(["Hospital", "Home", "Nursing home", "Car accident", "Workplace", "During travel", "Hospice"]),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Pakistani", "Indian", "Syrian", "Yemeni"]),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "religion": religion or random.choice(self.RELIGIONS),
            "cause_of_death": random.choice(["Natural causes", "Heart attack", "Stroke", "Cancer", "Respiratory failure", "Accident", "COVID-19 complications", "Unknown - pending report"]),
            "cause_of_death_certified": random.choice([True, True, False]),
            "death_certificate_number": f"DCR-{random.randint(100000, 999999)}",
            "death_certificate_available": random.choice([True, True, False]),
            "hospital_name": random.choice(["King Fahd Medical City", "Al Habib Hospital", "Dallah Hospital", "Saudi German Hospital", "Private Clinic", None]),
            "doctor_name": self._person(),
            "burial_permit_required": True,
            "burial_permit_issued": random.choice([True, True, False]),
            "embalming_required": random.choice([True, True, False]),
            "autopsy_required": random.choice([False, False, False, True]),
            "repatriation_required": random.choice([False, False, False, True]),
            "destination_country": random.choice([None, None, None, "Egypt", "Pakistan", "India", "Syria", "Yemen", "Philippines"]),
            "organs_donated": random.choice([False, False, False, True]),
            "next_of_kin_name": self._person(),
            "next_of_kin_relation": random.choice(self.RELATIONSHIPS),
            "next_of_kin_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "preferred_service": random.choice(self.SERVICE_TYPES),
            "preferred_casket": random.choice(self.CASKET_TYPES),
            "preferred_burial_city": random.choice(self.CITIES),
            "pre_need_policy_number": f"PN-{random.randint(100000, 999999)}" if random.choice([False, False, True]) else None,
            "is_veteran": random.choice([False, False, False, True]),
            "organ_harvest_consent": random.choice([False, False, True]),
            "status": random.choice(["pending_pickup", "in_care", "in_preparation", "ready_for_service", "buried", "cremated", "repatriated"]),
            "notes": random.choice(["", "Family requested Islamic burial", "Repatriation documents in progress", "Viewing requested", "Cremation pre-arranged", "No embalming"]),
        }

    @keyword("Generate Funeral Service Package")
    def generate_funeral_service_package(self, home=None, service_type=None, status=None):
        """Generates a funeral service package with inclusions, pricing, exclusions and status.

        Arguments:
        - ``home`` (default ``None``): Optional home value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``name``, ``home_id``, ``home_name``, ``city``, ``service_type``, ``description``, ``base_price``, ``currency``, ``includes_casket``, ``casket_options``, ``includes_transfer``, ``transfer_miles_included``, ``includes_embalming``, ``includes_viewing``, ``visitation_hours``, ``chapel_included``, ``graveside_service``, ``cremation_included``, ``urn_included``, ``death_certificates_included``, ``newspaper_notice``, ``online_obituary``, ``register_book``, ``memorial_cards``, ``flowers_allowed``, ``limo_included``, ``hearse_included``, ``pallbearers_required``, ``clergy_included``, ``duration_hours``, ``payment_terms``, ``pre_need_eligible``, ``customizable``, ``includes_aftercare``, ``grief_support_sessions``, ``extra_charge_per_mile``, ``additional_visit_fee``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Funeral Service Package |
        """
        home = home or self.generate_funeral_home()
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        if service_type not in self.SERVICE_TYPES:
            service_type = "Traditional Funeral"
        base = float(home.get("traditional_funeral_price", 6000))
        if service_type in ("Cremation", "Direct Cremation"):
            base = float(home.get("cremation_price") or base * 0.5)
        price = round(base * random.uniform(0.85, 1.25), 2)
        return {
            "package_id": f"fpkg_{secrets.token_hex(4)}",
            "package_code": f"PKG-{random.randint(100, 999)}",
            "name": f"{service_type} Package",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "city": home.get("city"),
            "service_type": service_type,
            "description": f"Complete {service_type.lower()} package with professional care and coordination.",
            "base_price": price,
            "currency": "SAR",
            "includes_casket": "No Casket" not in (random.choice(self.CASKET_TYPES),) or random.choice([False, True]),
            "casket_options": random.sample(self.CASKET_TYPES, k=random.randint(1, 3)),
            "includes_transfer": random.choice([True, True, False]),
            "transfer_miles_included": random.randint(0, 100),
            "includes_embalming": service_type not in ("Direct Cremation", "Green Burial") and random.choice([True, True, False]),
            "includes_viewing": service_type in ("Traditional Funeral", "Memorial Service", "Viewing & Visitation") or random.choice([False, True]),
            "visitation_hours": random.choice([0, 2, 4, 6, 8]),
            "chapel_included": random.choice([True, True, False]),
            "graveside_service": service_type in ("Graveside Service", "Islamic Burial") or random.choice([False, True]),
            "cremation_included": service_type in ("Cremation", "Direct Cremation"),
            "urn_included": service_type in ("Cremation",) and random.choice([True, False]),
            "death_certificates_included": random.choice([1, 3, 5, 10]),
            "newspaper_notice": random.choice([True, False]),
            "online_obituary": random.choice([True, True, False]),
            "register_book": random.choice([True, True, False]),
            "memorial_cards": random.randint(0, 200),
            "flowers_allowed": True,
            "limo_included": random.choice([False, False, True]),
            "hearse_included": True,
            "pallbearers_required": random.choice([0, 4, 6, 8]),
            "clergy_included": random.choice([True, True, False]),
            "duration_hours": random.choice([1, 2, 3, 4, 6]),
            "payment_terms": random.choice(["Full payment before service", "50% deposit", "Insurance assignment", "Net 15", "Net 30"]),
            "pre_need_eligible": random.choice([True, True, False]),
            "customizable": random.choice([True, True, False]),
            "includes_aftercare": random.choice([False, False, True]),
            "grief_support_sessions": random.randint(0, 4),
            "extra_charge_per_mile": round(random.uniform(2, 10), 2),
            "additional_visit_fee": round(random.uniform(50, 300), 2),
            "status": status or random.choice(["active", "active", "active", "seasonal", "hidden", "retired"]),
            "notes": random.choice(["", "Most popular package", "Family favorite", "Includes full coordination", "Islamic burial compliant", "Eco-friendly options"]),
        }

    @keyword("Generate Funeral Arrangement")
    def generate_funeral_arrangement(self, home=None, deceased=None, service_type=None, days_from_now=None, status=None):
        """Generates a funeral arrangement with service schedule, venue, attendees, costs, payment and status.

        Arguments:
        - ``home`` (default ``None``): Optional home value; the default or a generated value is used when omitted.
        - ``deceased`` (default ``None``): Optional deceased value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``arrangement_id``, ``arrangement_number``, ``home_id``, ``home_name``, ``city``, ``deceased_id``, ``deceased_name``, ``deceased_age``, ``deceased_religion``, ``service_type``, ``service_date``, ``start_time``, ``duration_hours``, ``venue``, ``address``, ``burial_date``, ``burial_time``, ``cemetery``, ``grave_number``, ``casket_type``, ``embalming``, ``clergy_name``, ``celebrant``, ``musicians``, ``music_type``, ``pallbearers``, ``expected_attendees``, ``livestream``, ``livestream_url``, ``visitation_date``, ``visitation_hours``, ``estimated_cost``, ``casket_cost``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``insurance_claim``, ``pre_need_used``, ``repatriation``, ``special_requests``, ``status``, ``free_of_charge``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Funeral Arrangement |
        """
        home = home or self.generate_funeral_home()
        deceased = deceased or self.generate_deceased_record(city=home.get("city"))
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        if service_type not in self.SERVICE_TYPES:
            service_type = "Traditional Funeral"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18])
        casket = random.choice(self.CASKET_TYPES)
        service_cost = round(random.uniform(3000, 18000), 2)
        casket_cost = 0.0 if casket in ("No Casket", "Wrap / Shroud") else round(random.uniform(800, 12000), 2)
        extras = []
        for desc, cost in random.sample([("Hearse transfer", 600), ("Limousine", 900), ("Flowers", 450), ("Obituary notice", 300), ("Extra death certificates", 150), ("Grave liner", 800), ("Memorial cards", 200), ("Catering", 1500), ("Live stream", 500), ("Visitation evening", 400)], k=random.randint(0, 4)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(service_cost + casket_cost + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        return {
            "arrangement_id": f"farr_{secrets.token_hex(5)}",
            "arrangement_number": f"ARR-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "city": home.get("city"),
            "deceased_id": deceased.get("deceased_id"),
            "deceased_name": deceased.get("full_name"),
            "deceased_age": deceased.get("age"),
            "deceased_religion": deceased.get("religion"),
            "service_type": service_type,
            "service_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_hours": random.choice([1, 2, 3, 4, 6]),
            "venue": random.choice(["Main Chapel", "Viewing Room 1", "Viewing Room 2", "Mosque", "Graveside", "Cemetery Chapel", "Family Home"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {home.get('city')}",
            "burial_date": day.isoformat(),
            "burial_time": f"{hour + 1:02d}:{random.choice(['00', '30'])}",
            "cemetery": random.choice(["Al Baqi Cemetery", "North Cemetery", "Al Rimal Cemetery", "City Cemetery", "Family Cemetery"]),
            "grave_number": f"G-{random.randint(1, 500)}",
            "casket_type": casket,
            "embalming": random.choice(["embalmed", "not_embalmed", "refrigerated", "not_required"]),
            "clergy_name": self._person(),
            "celebrant": self._person(),
            "musicians": random.choice([False, False, True]),
            "music_type": random.choice([None, "None", "Quran recitation", "Hymns", "Instrumental", "Favorite songs"]),
            "pallbearers": random.randint(0, 8),
            "expected_attendees": random.randint(10, 400),
            "livestream": random.choice([False, False, True]),
            "livestream_url": f"https://stream.funeralhome.example.sa/{secrets.token_hex(4)}" if random.choice([False, False, True]) else None,
            "visitation_date": (day - timedelta(days=random.randint(0, 1))).isoformat() if random.choice([False, True]) else None,
            "visitation_hours": random.choice([0, 1, 2, 3, 4]),
            "estimated_cost": service_cost,
            "casket_cost": casket_cost,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Mada", "Credit Card", "Cash", "Insurance Assignment", "Pre-need Policy"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "insurance_claim": random.choice([False, False, True]),
            "pre_need_used": random.choice([False, False, True]),
            "repatriation": bool(deceased.get("repatriation_required")),
            "special_requests": random.choice(["", "Family will provide flowers", "No music", "Private service", "Open to community", "Short ceremony", "Release doves"]),
            "status": status or random.choice(self.ARRANGEMENT_STATUSES),
            "free_of_charge": random.choice([False, False, False, True]),
            "notes": random.choice(["", "Family coordinating", "Cemetery plot confirmed", "Imam confirmed", "Transport required from hospital"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate Visitation Record")
    def generate_visitation_record(self, arrangement=None, visitor_name=None, relationship=None):
        """Generates a visitation guestbook record with guest details, relationship, donations and tribute.

        Arguments:
        - ``arrangement`` (default ``None``): Optional arrangement value; the default or a generated value is used when omitted.
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``relationship`` (default ``None``): Optional relationship value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitation_id``, ``visitation_number``, ``arrangement_id``, ``arrangement_number``, ``deceased_name``, ``home_name``, ``visitor_name``, ``visitor_phone``, ``visitor_email``, ``relationship``, ``visiting_date``, ``arrival_time``, ``duration_minutes``, ``group_size``, ``from_city``, ``from_country``, ``brought_flowers``, ``flowers_description``, ``donation_amount``, ``donation_organization``, ``signed_guestbook``, ``left_tribute``, ``tribute_text``, ``spoke_at_service``, ``arrived_late``, ``near_capacity``, ``staff_assisted``, ``follow_up_thank_you_sent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Visitation Record |
        """
        arrangement = arrangement or self.generate_funeral_arrangement()
        visitor_name = visitor_name or self._person()
        return {
            "visitation_id": f"fvis_{secrets.token_hex(4)}",
            "visitation_number": f"VIS-{random.randint(100000, 999999)}",
            "arrangement_id": arrangement.get("arrangement_id"),
            "arrangement_number": arrangement.get("arrangement_number"),
            "deceased_name": arrangement.get("deceased_name"),
            "home_name": arrangement.get("home_name"),
            "visitor_name": visitor_name,
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "visitor_email": f"visitor_{secrets.token_hex(3)}@example.sa",
            "relationship": relationship or random.choice(self.RELATIONSHIPS),
            "visiting_date": arrangement.get("service_date"),
            "arrival_time": f"{random.randint(8, 19):02d}:{random.choice(['00', '15', '30', '45'])}",
            "duration_minutes": random.randint(5, 90),
            "group_size": random.randint(1, 8),
            "from_city": random.choice(self.CITIES),
            "from_country": random.choice(["Saudi Arabia", "Saudi Arabia", "Egypt", "UAE", "Jordan", "Pakistan", "India"]),
            "brought_flowers": random.choice([True, True, False]),
            "flowers_description": random.choice([None, None, "White roses", "Peace lilies", "Mixed bouquet", "Date palm arrangement"]),
            "donation_amount": round(random.uniform(0, 2000), 2) if random.choice([False, False, True]) else 0.0,
            "donation_organization": random.choice([None, None, "Charity Commission", "Cancer Society", "Orphan Fund", "Mosque Fund"]),
            "signed_guestbook": random.choice([True, True, False]),
            "left_tribute": random.choice([True, True, False]),
            "tribute_text": random.choice([None, None, "Deepest condolences to the family.", "Rest in peace.", "A kind and generous person.", "May Allah grant him peace."]),
            "spoke_at_service": random.choice([False, False, True]),
            "arrived_late": random.choice([False, False, True]),
            "near_capacity": random.choice([False, False, True]),
            "staff_assisted": random.choice([True, True, False]),
            "follow_up_thank_you_sent": random.choice([False, False, True]),
            "status": random.choice(["registered", "registered", "registered", "attended", "no_show"]),
            "notes": random.choice(["", "Family friend from Jeddah", "Colleague from work", "Donation received", "Representing company"]),
        }

    @keyword("Generate Obituary")
    def generate_obituary(self, deceased=None, arrangement=None):
        """Generates an obituary with biography, survivor information, service details, tribute and publication status.

        Arguments:
        - ``deceased`` (default ``None``): Optional deceased value; the default or a generated value is used when omitted.
        - ``arrangement`` (default ``None``): Optional arrangement value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``obituary_id``, ``obituary_number``, ``deceased_id``, ``full_name``, ``age``, ``city``, ``birth_place``, ``birth_year``, ``death_date``, ``biography``, ``occupation``, ``education``, ``hobbies``, ``survived_by``, ``survivors_count``, ``predeceased_by``, ``service_date``, ``service_time``, ``venue``, ``cemetery``, ``charity_request``, ``photo_url``, ``special_sentence``, ``language``, ``newspaper_published``, ``newspaper_name``, ``online_published``, ``views_count``, ``tributes_enabled``, ``tributes_count``, ``published_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Obituary |
        """
        deceased = deceased or self.generate_deceased_record()
        arrangement = arrangement or self.generate_funeral_arrangement(deceased=deceased)
        survivors = []
        for _ in range(random.randint(2, 8)):
            relation = random.choice(self.RELATIONSHIPS)
            if relation in ("Son", "Daughter", "Grandson", "Granddaughter", "Nephew", "Niece"):
                survivors.append(f"{self._person()} ({relation})")
            elif relation in ("Spouse", "Brother", "Sister"):
                survivors.append(f"{self._person()} ({relation})")
        return {
            "obituary_id": f"fobi_{secrets.token_hex(4)}",
            "obituary_number": f"OB-{random.randint(100000, 999999)}",
            "deceased_id": deceased.get("deceased_id"),
            "full_name": deceased.get("full_name"),
            "age": deceased.get("age"),
            "city": deceased.get("death_city"),
            "birth_place": random.choice(self.CITIES + ["Cairo, Egypt", "Karachi, Pakistan", "Damascus, Syria", "Sana'a, Yemen"]),
            "birth_year": (date.today().year - int(deceased.get("age", 60))),
            "death_date": deceased.get("death_date"),
            "biography": f"{deceased.get('full_name')} passed away peacefully at the age of {deceased.get('age')}. Beloved by family and friends, will be remembered for kindness and generosity.",
            "occupation": random.choice(["Retired teacher", "Engineer", "Business owner", "Government employee", "Doctor", "Homemaker", "Army veteran", "Retired professor"]),
            "education": random.choice(["High school", "Bachelor's degree", "Master's degree", "Doctorate", "Technical diploma"]),
            "hobbies": random.sample(["Reading", "Gardening", "Fishing", "Travel", "Cooking", "Football", "Calligraphy", "Coffee with friends", "Volunteering", "Walking"], k=random.randint(1, 4)),
            "survived_by": survivors,
            "survivors_count": len(survivors),
            "predeceased_by": random.choice(["", "Predeceased by parents", "Predeceased by spouse", "Predeceased by brother"]),
            "service_date": arrangement.get("service_date"),
            "service_time": arrangement.get("start_time"),
            "venue": arrangement.get("venue"),
            "cemetery": arrangement.get("cemetery"),
            "charity_request": random.choice(["", "Donations to charity in lieu of flowers", "Donations to cancer society", "Donations to orphan fund"]),
            "photo_url": f"https://cdn.funeralhome.example.sa/obituaries/{secrets.token_hex(3)}.jpg",
            "special_sentence": random.choice(["He will be deeply missed.", "She will be deeply missed.", "May his soul rest in peace.", "Loved by all who knew him."]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "newspaper_published": random.choice([False, False, True]),
            "newspaper_name": random.choice([None, None, "Al Riyadh", "Okaz", "Arab News", "Local Gazette"]),
            "online_published": random.choice([True, True, False]),
            "views_count": random.randint(10, 5000),
            "tributes_enabled": random.choice([True, True, False]),
            "tributes_count": random.randint(0, 300),
            "published_by": self._person(),
            "status": random.choice(["draft", "review", "published", "published", "published", "archived"]),
            "notes": random.choice(["", "Family approved text", "Awaiting photo", "Correction requested", "Include service details"]),
        }

    @keyword("Generate Casket Inventory")
    def generate_casket_inventory(self, home=None, casket_type=None, status=None):
        """Generates a casket inventory item with material, size, finish, stock, cost, price and status.

        Arguments:
        - ``home`` (default ``None``): Optional home value; the default or a generated value is used when omitted.
        - ``casket_type`` (default ``None``): Optional casket type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``item_id``, ``sku``, ``name``, ``casket_type``, ``home_id``, ``home_name``, ``city``, ``material``, ``color``, ``finish``, ``interior_fabric``, ``handles``, ``size_category``, ``internal_length_cm``, ``max_weight_kg``, ``weight_kg``, ``stock_quantity``, ``reserved_quantity``, ``available_quantity``, ``reorder_level``, ``cost_price``, ``selling_price``, ``currency``, ``supplier``, ``lead_time_days``, ``warranty_months``, ``water_resistant``, ``biodegradable``, ``islamic_compliant``, ``delivery_available``, ``last_restocked_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Casket Inventory |
        """
        home = home or self.generate_funeral_home()
        casket_type = casket_type or random.choice(self.CASKET_TYPES)
        if casket_type not in self.CASKET_TYPES:
            casket_type = "Wood Casket"
        stock = random.randint(0, 25)
        cost = round(random.uniform(400, 8000), 2)
        price = round(cost * random.uniform(1.5, 2.2), 2)
        return {
            "item_id": f"fcsk_{secrets.token_hex(4)}",
            "sku": f"CASK-{random.randint(1000, 9999)}",
            "name": random.choice(["Classic Oak", "Cherished Memory", "Eternal Peace", "Serenity", "Heritage", "Eco Willow", "Royal Bronze", "Ivory Shroud"]),
            "casket_type": casket_type,
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "city": home.get("city"),
            "material": random.choice(["Oak", "Pine", "Mahogany", "Cherry", "Steel", "Bronze", "Copper", "Cardboard", "Bamboo", "Willow", "Shroud"]),
            "color": random.choice(["Brown", "Dark Brown", "White", "Ivory", "Grey", "Black", "Natural", "Blue"]),
            "finish": random.choice(["Matte", "Gloss", "Satin", "Natural", "Varnished"]),
            "interior_fabric": random.choice(["Cream velvet", "White satin", "Blue satin", "Floral", "Muslim shroud", "None"]),
            "handles": random.choice(["Wood handles", "Metal handles", "Swing handles", "Rope handles", "No handles"]),
            "size_category": random.choice(["Standard", "Oversized", "Small", "Child", "Infant", "Custom"]),
            "internal_length_cm": random.choice([180, 190, 200, 210, 220, 230]),
            "max_weight_kg": random.choice([120, 150, 200, 250, 300]),
            "weight_kg": round(random.uniform(15, 90), 1),
            "stock_quantity": stock,
            "reserved_quantity": random.randint(0, stock),
            "available_quantity": stock,
            "reorder_level": random.randint(1, 5),
            "cost_price": cost,
            "selling_price": price,
            "currency": "SAR",
            "supplier": random.choice(["Gulf Casket Supplies", "Atlas Woodworks", "National Mortuary Supply", "EcoCoffin Co.", "Local Workshop"]),
            "lead_time_days": random.randint(1, 45),
            "warranty_months": random.choice([12, 24, 36, 60]),
            "water_resistant": random.choice([True, True, False]),
            "biodegradable": casket_type in ("Eco-friendly Casket", "No Casket", "Wrap / Shroud") or random.choice([False, True]),
            "islamic_compliant": random.choice([True, True, False]),
            "delivery_available": random.choice([True, True, False]),
            "last_restocked_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "discontinued", "reserved"]),
            "notes": random.choice(["", "Best seller", "Eco option", "Local handmade", "Add padded interior", "Sales rep recommended"]),
        }

    @keyword("Generate Funeral Invoice")
    def generate_funeral_invoice(self, arrangement=None, home=None, discount_percent=None, status=None):
        """Generates a funeral invoice with service lines, extras, discount, VAT, insurance and status.

        Arguments:
        - ``arrangement`` (default ``None``): Optional arrangement value; the default or a generated value is used when omitted.
        - ``home`` (default ``None``): Optional home value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``arrangement_id``, ``arrangement_number``, ``home_id``, ``home_name``, ``city``, ``deceased_name``, ``family_contact``, ``family_phone``, ``bill_to_name``, ``bill_to_address``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``insurance_company``, ``insurance_claim_number``, ``insurance_covered_amount``, ``pre_need_policy``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Funeral Invoice |
        """
        arrangement = arrangement or self.generate_funeral_arrangement()
        home = home or {"home_id": arrangement.get("home_id"), "name": arrangement.get("home_name"), "city": arrangement.get("city")}
        lines = [
            {"description": f"{arrangement.get('service_type', 'Funeral')} service", "quantity": 1, "unit_price": float(arrangement.get("estimated_cost", 5000)), "line_total": float(arrangement.get("estimated_cost", 5000))},
        ]
        if float(arrangement.get("casket_cost", 0) or 0) > 0:
            lines.append({"description": f"{arrangement.get('casket_type', 'Casket')}", "quantity": 1, "unit_price": float(arrangement.get("casket_cost", 0)), "line_total": float(arrangement.get("casket_cost", 0))})
        for extra in arrangement.get("extras", []) or []:
            lines.append({"description": extra.get("description", "Extra"), "quantity": 1, "unit_price": float(extra.get("price", 0)), "line_total": float(extra.get("price", 0))})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = float(arrangement.get("deposit_paid", 0) or 0)
        today = date.today()
        return {
            "invoice_id": f"finv_{secrets.token_hex(5)}",
            "invoice_number": f"FINV-{today.year}-{random.randint(100000, 999999)}",
            "arrangement_id": arrangement.get("arrangement_id"),
            "arrangement_number": arrangement.get("arrangement_number"),
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "city": home.get("city"),
            "deceased_name": arrangement.get("deceased_name"),
            "family_contact": self._person(),
            "family_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "bill_to_name": self._person(),
            "bill_to_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {home.get('city')}",
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([7, 15, 30]))).isoformat(),
            "service_date": arrangement.get("service_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Mada", "Credit Card", "Cash", "Insurance Assignment", "Pre-need Policy"]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending", "insurance_pending"])),
            "insurance_company": random.choice([None, None, "Tawuniya", "Bupa", "MedGulf", "Al Rajhi Insurance"]) if random.choice([False, True]) else None,
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "insurance_covered_amount": round(total * random.uniform(0.5, 1.0), 2) if random.choice([False, True]) else 0.0,
            "pre_need_policy": random.choice([False, False, True]),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(self.INVOICE_STATUSES),
            "notes": random.choice(["", "Insurance claim in progress", "Family requested itemized copy", "Paid in full - thank you", "Payment plan agreed", "Pre-need policy applied"]),
        }
