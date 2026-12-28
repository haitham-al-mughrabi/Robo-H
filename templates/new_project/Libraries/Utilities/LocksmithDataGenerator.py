import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LocksmithDataGenerator:
    """
    Robot Framework library for locksmith/security-service test data: companies,
    technicians, customers, lock types, service calls, key copies, installations,
    lockouts and invoices.

    Examples:
    | ${company}= | Generate Locksmith Company | city=Riyadh |
    | ${customer}= | Generate Locksmith Customer | city=Riyadh |
    | ${call}= | Generate Locksmith Service Call | customer=${customer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LOCK_TYPES = ["Cylinder Mortise Lock", "Euro Profile Cylinder", "Deadbolt", "Knob Lock", "Lever Handle Lock", "Smart Lock", "Keypad Deadbolt", "Padlock", "Cam Lock", "Cabinet Lock", "Gate Lock", "Car Lock", "Safe Lock", "Lever Lock", "Rim Lock", "Mortise Lock"]
    LOCK_BRANDS = ["SARGENT", "ASSA ABLOY", "Yale", "Schlage", "Kwikset", "Mul-T-Lock", "Abus", "Dormakaba", "Samsung", "August", "Local Brand", "Master Lock"]
    SERVICE_TYPES = ["Lockout Assistance", "Key Duplication", "Lock Replacement", "Lock Installation", "Rekeying", "Smart Lock Setup", "Safe Opening", "Car Key Programming", "Lock Repair", "Emergency Board-Up", "Key Extraction", "Master Key System"]
    URGENCY_LEVELS = ["standard", "standard", "same_day", "urgent", "emergency"]
    TECHNICIAN_STATUSES = ["available", "available", "on_call", "on_job", "busy", "off_duty", "training"]
    SERVICE_CALL_STATUSES = ["received", "assigned", "en_route", "on_site", "in_progress", "completed", "completed", "completed", "cancelled", "unable_to_access"]
    PROPERTY_TYPES = ["Villa", "Apartment", "Office", "Retail Shop", "Warehouse", "Hotel", "School", "Car", "Safe", "Gate"]
    SECURITY_LEVELS = ["basic", "standard", "high_security", "certified_commercial", "insurance_grade"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Insurance"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Al Noor Locksmith", "Riyadh Lock & Key", "Gulf Locksmiths", "SafeKey Services", "24H Locksmith KSA", "Master Lock Services", "City Lock & Safe", "SecureKey Locksmith"]
    KEY_TYPES = ["Standard Key", "Security Key", "Dimple Key", "Laser Cut Key", "Transponder Chip Key", "Smart Key Fob", "Master Key", "Sub-master Key"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(LocksmithDataGenerator.FIRST_NAMES)} {random.choice(LocksmithDataGenerator.LAST_NAMES)}"

    @keyword("Get Locksmith Service Types")
    def get_locksmith_service_types(self):
        """Returns supported locksmith service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Locksmith Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Lock Types")
    def get_lock_types(self):
        """Returns supported lock types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Lock Types |
        """
        return list(self.LOCK_TYPES)

    @keyword("Generate Locksmith Company")
    def generate_locksmith_company(self, name=None, city=None, status=None):
        """Generates a locksmith company with coverage, fleet, licenses, service types and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``service_areas``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``founded_year``, ``license_number``, ``license_expiry``, ``services``, ``brands_serviced``, ``technicians_count``, ``service_vans``, ``service_area_radius_km``, ``operating_hours``, ``emergency_service``, ``average_response_minutes``, ``mobile_key_duplication``, ``smart_lock_installer``, ``safe_technician``, ``automotive_locksmith``, ``background_checked_techs``, ``insurance_valid``, ``warranty_days``, ``callout_fee``, ``night_surcharge``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Locksmith Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        return {
            "company_id": f"lsco_{secrets.token_hex(4)}",
            "company_code": f"LS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "service_areas": random.sample(self.CITIES, k=random.randint(1, 4)),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@locksmith.example.sa",
            "founded_year": random.randint(2000, 2023),
            "license_number": f"LSM-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-20, 700))).isoformat(),
            "services": random.sample(self.SERVICE_TYPES, k=random.randint(5, 10)),
            "brands_serviced": random.sample(self.LOCK_BRANDS, k=random.randint(4, 9)),
            "technicians_count": random.randint(2, 20),
            "service_vans": random.randint(1, 12),
            "service_area_radius_km": random.randint(10, 80),
            "operating_hours": random.choice(["24/7", "07:00-23:00", "08:00-22:00", "24/7 Emergency", "09:00-21:00"]),
            "emergency_service": random.choice([True, True, False]),
            "average_response_minutes": random.randint(15, 90),
            "mobile_key_duplication": random.choice([True, True, False]),
            "smart_lock_installer": random.choice([True, True, False]),
            "safe_technician": random.choice([False, False, True]),
            "automotive_locksmith": random.choice([True, False]),
            "background_checked_techs": random.choice([True, True, False]),
            "insurance_valid": random.choice([True, True, False]),
            "warranty_days": random.choice([30, 90, 180, 365]),
            "callout_fee": round(random.uniform(500, 1500), 2),
            "night_surcharge": round(random.uniform(300, 800), 2),
            "currency": "SAR",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1800),
            "status": status or random.choice(["active", "active", "active", "busy", "limited_service", "inactive"]),
            "notes": random.choice(["", "24/7 emergency service", "Authorized smart lock dealer", "Automotive specialist", "Safe opening available", "Fast response time"]),
        }

    @keyword("Generate Locksmith Technician")
    def generate_locksmith_technician(self, company=None, name=None, specialty=None, status=None):
        """Generates a locksmith technician with specialty, certifications, van, schedule, rates and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``name``, ``company_id``, ``company_name``, ``city``, ``phone``, ``specialty``, ``skills``, ``certifications``, ``experience_years``, ``languages``, ``assigned_van``, ``tools_inventory``, ``background_check_valid``, ``security_clearance``, ``hourly_rate``, ``emergency_rate``, ``commission_percent``, ``shift``, ``work_days``, ``jobs_completed``, ``average_response_minutes``, ``customer_rating``, ``reviews_count``, ``smart_lock_certified``, ``automotive_qualified``, ``safe_qualified``, ``available``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Locksmith Technician |
        """
        company = company or self.generate_locksmith_company()
        name = name or self._person()
        specialty = specialty or random.choice(self.SERVICE_TYPES)
        if specialty not in self.SERVICE_TYPES:
            specialty = "Lockout Assistance"
        return {
            "technician_id": f"lst_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(1000, 9999)}",
            "name": name,
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty,
            "skills": random.sample(self.SERVICE_TYPES, k=random.randint(3, 6)),
            "certifications": random.sample(["Licensed Locksmith", "Safe Technician", "Certified Automotive Locksmith", "Smart Lock Installer", "Key Programming Certificate", "First Aid & CPR", "Security Assessment"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Filipino"], k=random.randint(1, 2)),
            "assigned_van": random.choice(["Van 1", "Van 2", "Van 3", "Truck 1", "Motorbike 1"]),
            "tools_inventory": random.sample(["Pick set", "Lock pick gun", "Key cutting machine", "Code scanner", "Drill", "Plug extractor", "Tension wrench", "Key programmer", "Safe scope", "Air wedge"], k=random.randint(4, 8)),
            "background_check_valid": random.choice([True, True, False]),
            "security_clearance": random.choice(["standard", "standard", "high", "restricted"]),
            "hourly_rate": round(random.uniform(80, 250), 2),
            "emergency_rate": round(random.uniform(200, 600), 2),
            "commission_percent": random.choice([20, 25, 30, 35, 40]),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Night", "On Call", "24/7 On Call"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 7)),
            "jobs_completed": random.randint(20, 6000),
            "average_response_minutes": random.randint(15, 90),
            "customer_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 600),
            "smart_lock_certified": random.choice([True, False]),
            "automotive_qualified": random.choice([True, False]),
            "safe_qualified": random.choice([True, False]),
            "available": company.get("emergency_service", True) and random.choice([True, False]),
            "status": status or random.choice(self.TECHNICIAN_STATUSES),
            "notes": random.choice(["", "Great with smart locks", "Automotive specialist", "Safe opening expert", "Fast responder", "Bilingual"]),
        }

    @keyword("Generate Locksmith Customer")
    def generate_locksmith_customer(self, name=None, city=None, property_type=None, status=None):
        """Generates a locksmith customer with contact, address, property, locks and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``customer_type``, ``company_name``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``property_type``, ``property_units``, ``locks_count``, ``existing_lock_types``, ``existing_brands``, ``security_level``, ``has_smart_lock``, ``has_safe``, ``has_alarm_system``, ``previous_locksmith``, ``is_tenant``, ``landlord_approval_required``, ``emergency_contact``, ``emergency_phone``, ``payment_method``, ``service_calls_count``, ``lifetime_spend``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Locksmith Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            property_type = "Villa"
        return {
            "customer_id": f"lscu_{secrets.token_hex(4)}",
            "customer_number": f"LC-{random.randint(100000, 999999)}",
            "name": name,
            "customer_type": random.choice(["Residential", "Commercial", "Automotive", "Property Manager", "Insurance", "Landlord"]),
            "company_name": random.choice(["Al Noor Trading", "Gulf Properties", "City Rentals", "Private Owner"]) if random.choice([True, False]) else None,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "property_type": property_type,
            "property_units": random.randint(1, 50) if property_type in ("Apartment", "Office", "Warehouse", "Hotel", "School") else 1,
            "locks_count": random.randint(1, 30),
            "existing_lock_types": random.sample(self.LOCK_TYPES, k=random.randint(1, 4)),
            "existing_brands": random.sample(self.LOCK_BRANDS, k=random.randint(1, 3)),
            "security_level": random.choice(self.SECURITY_LEVELS),
            "has_smart_lock": random.choice([False, False, True]),
            "has_safe": random.choice([False, False, True]),
            "has_alarm_system": random.choice([False, True]),
            "previous_locksmith": random.choice(["None", "Competitor", "Friend recommendation", "Building maintenance"]),
            "is_tenant": random.choice([False, False, True]),
            "landlord_approval_required": random.choice([False, False, True]) if random.choice([True, False]) else False,
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "service_calls_count": random.randint(0, 30),
            "lifetime_spend": round(random.uniform(0, 25000), 2),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
            "status": status or random.choice(["active", "active", "active", "new", "inactive", "blacklisted"]),
            "notes": random.choice(["", "Prefers WhatsApp", "Has 2 doors needing smart locks", "Commercial account", "Needs emergency response", "Rental property manager"]),
        }

    @keyword("Generate Locksmith Service Call")
    def generate_locksmith_service_call(self, customer=None, company=None, service_type=None, urgency=None, status=None):
        """Generates a locksmith service call with location, diagnosis, technician, ETA, pricing and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``urgency`` (default ``None``): Optional transfusion urgency override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``service_call_id``, ``call_number``, ``company_id``, ``company_name``, ``customer_id``, ``customer_name``, ``customer_phone``, ``property_type``, ``address``, ``city``, ``service_type``, ``urgency``, ``emergency``, ``received_at``, ``channel``, ``call_reason``, ``lock_type``, ``lock_brand``, ``lock_location``, ``assigned_technician_id``, ``assigned_technician``, ``technician_van``, ``dispatched_at``, ``eta_minutes``, ``on_site_at``, ``response_minutes``, ``duration_minutes``, ``completed_at``, ``diagnosis``, ``work_performed``, ``resolved``, ``parts_used``, ``callout_fee``, ``labor_cost``, ``parts_cost``, ``night_surcharge``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``warranty_days``, ``customer_satisfaction``, ``photos_count``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Locksmith Service Call |
        """
        customer = customer or self.generate_locksmith_customer()
        company = company or self.generate_locksmith_company(city=customer.get("city"))
        technician = self.generate_locksmith_technician(company=company)
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        if service_type not in self.SERVICE_TYPES:
            service_type = "Lockout Assistance"
        urgency = urgency or random.choice(self.URGENCY_LEVELS)
        if urgency not in self.URGENCY_LEVELS:
            urgency = "standard"
        received = self._now() - timedelta(hours=random.randint(0, 48))
        response = random.randint(10, 90)
        on_site = received + timedelta(minutes=response)
        duration = random.randint(15, 150)
        completed = on_site + timedelta(minutes=duration)
        callout = float(company.get("callout_fee", 500))
        labor = round((duration / 60.0) * float(technician.get("hourly_rate", 120)), 2)
        parts = round(random.uniform(0, 900), 2)
        night_fee = float(company.get("night_surcharge", 400)) if random.choice([False, False, True]) else 0.0
        subtotal = round(callout + labor + parts + night_fee, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        resolved = random.choice([True, True, True, False])
        return {
            "service_call_id": f"lscall_{secrets.token_hex(5)}",
            "call_number": f"SC-{received.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "property_type": customer.get("property_type"),
            "address": customer.get("address"),
            "city": customer.get("city"),
            "service_type": service_type,
            "urgency": urgency,
            "emergency": urgency == "emergency",
            "received_at": self._iso(received),
            "channel": random.choice(["Phone", "WhatsApp", "Website", "App", "Property Manager", "Insurance"]),
            "call_reason": random.choice(["Locked out of home", "Lost keys", "Broken key in lock", "Door lock jammed", "Need rekey after moving", "Install smart lock", "Safe won't open", "Car key not starting", "Break-in damage", "Key snapped in mailbox"]),
            "lock_type": random.choice(self.LOCK_TYPES),
            "lock_brand": random.choice(self.LOCK_BRANDS),
            "lock_location": random.choice(["Main entrance", "Back door", "Bedroom door", "Office door", "Gate", "Car", "Safe", "Cabinet", "Mailbox"]),
            "assigned_technician_id": technician.get("technician_id"),
            "assigned_technician": technician.get("name"),
            "technician_van": technician.get("assigned_van"),
            "dispatched_at": self._iso(received + timedelta(minutes=random.randint(1, 10))),
            "eta_minutes": response,
            "on_site_at": self._iso(on_site),
            "response_minutes": response,
            "duration_minutes": duration,
            "completed_at": self._iso(completed),
            "diagnosis": random.choice(["Missing key", "Cylinder worn out", "Key broken inside", "Latch misaligned", "Smart lock battery dead", "Rekey needed", "Lock damaged", "Safe mechanism jammed"]),
            "work_performed": random.choice(["Opened door without damage", "Extracted broken key", "Replaced cylinder", "Rekeyed existing lock", "Installed new lock", "Programmed new key", "Opened safe", "Temporary repair"]),
            "resolved": resolved,
            "parts_used": random.sample(["New cylinder", "Key blank", "Deadbolt", "Smart lock", "Latches", "Screws", "Strike plate", "Battery pack", "Lock lubricant"], k=random.randint(0, 2)),
            "callout_fee": callout,
            "labor_cost": labor,
            "parts_cost": parts,
            "night_surcharge": night_fee,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "insurance_pending"]),
            "warranty_days": company.get("warranty_days", 90),
            "customer_satisfaction": random.choice([None, None, 4, 5, 5]),
            "photos_count": random.randint(0, 8),
            "status": status or random.choice(self.SERVICE_CALL_STATUSES),
            "notes": random.choice(["", "Customer requested ID check", "Gate code provided", "Technician parked on street", "Building manager escorted technician", "Follow-up recommended"]),
            "created_at": self._iso(received),
        }

    @keyword("Generate Key Copy Order")
    def generate_key_copy_order(self, customer=None, company=None, key_type=None, quantity=None, status=None):
        """Generates a key duplication order with key type, quantities, pricing, pickup and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``key_type`` (default ``None``): Optional key type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``key_order_id``, ``order_number``, ``company_id``, ``company_name``, ``customer_id``, ``customer_name``, ``customer_phone``, ``city``, ``key_type``, ``lock_brand``, ``lock_type``, ``original_key_verified``, ``quantity``, ``unit_price``, ``subtotal``, ``vat``, ``total``, ``currency``, ``duplication_method``, ``key_code``, ``electronic_key``, ``programming_required``, ``programming_fee``, ``key_blanks_used``, ``order_date``, ``ready_date``, ``pickup_method``, ``payment_method``, ``payment_status``, ``tested_on_lock``, ``warranty_days``, ``replacement_requested``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Key Copy Order |
        """
        customer = customer or self.generate_locksmith_customer()
        company = company or self.generate_locksmith_company(city=customer.get("city"))
        key_type = key_type or random.choice(self.KEY_TYPES)
        if key_type not in self.KEY_TYPES:
            key_type = "Standard Key"
        quantity = int(quantity) if quantity is not None else random.randint(1, 10)
        price_map = {"Standard Key": 15, "Security Key": 35, "Dimple Key": 60, "Laser Cut Key": 90, "Transponder Chip Key": 180, "Smart Key Fob": 450, "Master Key": 120, "Sub-master Key": 80}
        unit_price = round(float(price_map.get(key_type, 25)) * random.uniform(0.9, 1.3), 2)
        subtotal = round(unit_price * quantity, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        order_day = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "key_order_id": f"lsko_{secrets.token_hex(4)}",
            "order_number": f"KEY-{order_day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("company_name") or company.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "city": customer.get("city"),
            "key_type": key_type,
            "lock_brand": random.choice(self.LOCK_BRANDS),
            "lock_type": random.choice(self.LOCK_TYPES),
            "original_key_verified": random.choice([True, True, True, False]),
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "duplication_method": random.choice(["Mechanical cutter", "Laser cutter", "Code cutting", "Factory code", "Mobile van cutter", "Hand file"]),
            "key_code": f"KC-{random.randint(100000, 999999)}",
            "electronic_key": key_type in ("Transponder Chip Key", "Smart Key Fob"),
            "programming_required": key_type in ("Transponder Chip Key", "Smart Key Fob"),
            "programming_fee": round(random.uniform(50, 250), 2) if key_type in ("Transponder Chip Key", "Smart Key Fob") else 0.0,
            "key_blanks_used": quantity,
            "order_date": order_day.isoformat(),
            "ready_date": (order_day + timedelta(days=random.choice([0, 0, 1, 2, 3]))).isoformat(),
            "pickup_method": random.choice(["Walk-in pickup", "Shop pickup", "Delivery", "Mobile van service"]),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "tested_on_lock": random.choice([True, True, False]),
            "warranty_days": random.choice([0, 7, 30, 90]),
            "replacement_requested": random.choice([False, False, False, True]),
            "notes": random.choice(["", "Customer will collect", "Copy of original key", "No key code kept", "Backup copies for family", "Needs spare car key"]),
            "status": status or random.choice(["quoted", "confirmed", "queued", "cut", "programming", "ready", "completed", "completed", "collected", "cancelled"]),
        }

    @keyword("Generate Lock Installation Job")
    def generate_lock_installation_job(self, customer=None, company=None, lock_type=None, days_from_now=None, status=None):
        """Generates a lock installation/replacement job with work details, door specs, technician, cost and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``lock_type`` (default ``None``): Optional lock type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``installation_id``, ``job_number``, ``company_id``, ``company_name``, ``customer_id``, ``customer_name``, ``customer_phone``, ``property_type``, ``address``, ``city``, ``job_type``, ``lock_type``, ``lock_brand``, ``locks_count``, ``finish``, ``door_material``, ``door_thickness_mm``, ``backset_mm``, ``smart_lock``, ``app_setup_required``, ``keys_provided``, ``old_lock_removed``, ``scheduled_date``, ``scheduled_time``, ``technician_id``, ``technician_name``, ``labor_hours``, ``labor_rate``, ``materials_cost``, ``labor_cost``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``warranty_days``, ``workmanship_guarantee``, ``keys_tested``, ``operation_tested``, ``training_provided``, ``old_parts_removed``, ``site_condition``, ``customer_approved_quote``, ``completion_photos_count``, ``completion_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Lock Installation Job |
        """
        customer = customer or self.generate_locksmith_customer()
        company = company or self.generate_locksmith_company(city=customer.get("city"))
        technician = self.generate_locksmith_technician(company=company)
        lock_type = lock_type or random.choice(self.LOCK_TYPES)
        if lock_type not in self.LOCK_TYPES:
            lock_type = "Deadbolt"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7]))
        locks_count = random.randint(1, 6)
        lock_brand = random.choice(self.LOCK_BRANDS)
        unit_cost = round(random.uniform(120, 1800), 2)
        materials = round(unit_cost * locks_count, 2)
        labor_hours = round(random.uniform(0.5, 5.0), 1)
        labor_rate = float(technician.get("hourly_rate", 150))
        labor_cost = round(labor_hours * labor_rate, 2)
        subtotal = round(materials + labor_cost, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "installation_id": f"lsins_{secrets.token_hex(5)}",
            "job_number": f"INS-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "property_type": customer.get("property_type"),
            "address": customer.get("address"),
            "city": customer.get("city"),
            "job_type": random.choice(["New Lock Installation", "Lock Replacement", "Lock Upgrade", "Rekeying", "Master Key System", "Smart Lock Fit", "Door Hardware Repair"]),
            "lock_type": lock_type,
            "lock_brand": lock_brand,
            "locks_count": locks_count,
            "finish": random.choice(["Satin Nickel", "Matte Black", "Polished Brass", "Antique Brass", "Chrome", "Bronze", "White"]),
            "door_material": random.choice(["Wood", "Metal", "Glass", "Aluminum", "Wood & Glass"]),
            "door_thickness_mm": random.choice([35, 40, 45, 50, 55, 60]),
            "backset_mm": random.choice([50, 60, 70, 80, 100]),
            "smart_lock": "Smart" in lock_type or "Keypad" in lock_type,
            "app_setup_required": random.choice([True, False]) if "Smart" in lock_type or "Keypad" in lock_type else False,
            "keys_provided": random.randint(2, 8) * locks_count,
            "old_lock_removed": random.choice([True, True, False]),
            "scheduled_date": day.isoformat(),
            "scheduled_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "15:00", "16:00", "17:00"]),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "labor_hours": labor_hours,
            "labor_rate": labor_rate,
            "materials_cost": materials,
            "labor_cost": labor_cost,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "warranty_days": company.get("warranty_days", 90),
            "workmanship_guarantee": random.choice([True, True, False]),
            "keys_tested": random.choice([True, True, False]),
            "operation_tested": random.choice([True, True, False]),
            "training_provided": random.choice([True, False]),
            "old_parts_removed": random.choice([True, True, False]),
            "site_condition": random.choice(["ready", "ready", "door_needs_repair", "frame_damaged", "requires_new_door"]),
            "customer_approved_quote": random.choice([True, True, False]),
            "completion_photos_count": random.randint(0, 10),
            "completion_date": (day + timedelta(days=random.randint(0, 2))).isoformat() if day <= date.today() else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "dispatched", "in_progress", "completed", "completed", "awaiting_parts", "requires_second_visit", "cancelled"]),
            "notes": random.choice(["", "Customer needs extra keys", "Door frame slightly warped", "Smart lock app setup after install", "Rekey to match existing keys", "Parking available"]),
        }

    @keyword("Generate Lockout Job")
    def generate_lockout_job(self, customer=None, company=None, property_type=None, urgency=None, status=None):
        """Generates a lockout assistance job with arrival, verification, opening method, damage, cost and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``urgency`` (default ``None``): Optional transfusion urgency override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lockout_id``, ``job_number``, ``company_id``, ``company_name``, ``customer_id``, ``customer_name``, ``customer_phone``, ``property_type``, ``address``, ``city``, ``lockout_type``, ``door_type``, ``urgency``, ``emergency``, ``called_at``, ``dispatched_at``, ``eta_minutes``, ``arrived_at``, ``response_minutes``, ``technician_id``, ``technician_name``, ``technician_van``, ``identity_verified``, ``verification_method``, ``opening_method``, ``lock_damaged``, ``door_damaged``, ``opened_successfully``, ``on_site_minutes``, ``new_lock_needed``, ``spare_key_provided``, ``callout_fee``, ``labor_cost``, ``damage_repair_cost``, ``night_surcharge``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``customer_satisfaction``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Lockout Job |
        """
        customer = customer or self.generate_locksmith_customer()
        company = company or self.generate_locksmith_company(city=customer.get("city"))
        technician = self.generate_locksmith_technician(company=company)
        property_type = property_type or customer.get("property_type") or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            property_type = "Villa"
        urgency = urgency or random.choice(["standard", "same_day", "urgent", "emergency"])
        if urgency not in self.URGENCY_LEVELS:
            urgency = "urgent"
        called = self._now() - timedelta(hours=random.randint(0, 24))
        response = random.randint(10, 75)
        arrival = called + timedelta(minutes=response)
        on_site_minutes = random.randint(5, 60)
        callout = float(company.get("callout_fee", 500))
        labor = round(random.uniform(80, 450), 2)
        damage = round(random.uniform(0, 350), 2) if random.choice([False, False, False, True]) else 0.0
        night = float(company.get("night_surcharge", 400)) if random.choice([False, False, True]) else 0.0
        subtotal = round(callout + labor + damage + night, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        opened = random.choice([True, True, True, True, False])
        return {
            "lockout_id": f"lslk_{secrets.token_hex(5)}",
            "job_number": f"LK-{called.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "property_type": property_type,
            "address": customer.get("address"),
            "city": customer.get("city"),
            "lockout_type": random.choice(["House Lockout", "Car Lockout", "Office Lockout", "Warehouse Lockout", "Safe Lockout", "Mailbox Lockout", "Key Broken in Lock", "Ignition Lockout"]),
            "door_type": random.choice(["Wooden Door", "Metal Door", "Glass Door", "Car Door", "Garage Door", "Safe Door", "Window", "Gate"]),
            "urgency": urgency,
            "emergency": urgency == "emergency",
            "called_at": self._iso(called),
            "dispatched_at": self._iso(called + timedelta(minutes=random.randint(1, 8))),
            "eta_minutes": response,
            "arrived_at": self._iso(arrival),
            "response_minutes": response,
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "technician_van": technician.get("assigned_van"),
            "identity_verified": random.choice([True, True, True, False]),
            "verification_method": random.choice(["National ID", "Iqama", "Driver license", "Lease contract", "Car registration", "Utility bill", "None"]),
            "opening_method": random.choice(["Pick set", "Lock pick gun", "Bypass tool", "Air wedge + wire", "Drill lock", "Key duplication", "Car remote programmer", "Window entry", "Safe manipulation"]),
            "lock_damaged": damage > 0,
            "door_damaged": random.choice([False, False, False, True]),
            "opened_successfully": opened,
            "on_site_minutes": on_site_minutes,
            "new_lock_needed": random.choice([False, False, True]),
            "spare_key_provided": random.choice([False, False, True]),
            "callout_fee": callout,
            "labor_cost": labor,
            "damage_repair_cost": damage,
            "night_surcharge": night,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid", "invoiced"]),
            "customer_satisfaction": random.choice([None, 3, 4, 5, 5]),
            "photos_count": random.randint(0, 6),
            "status": status or random.choice(["received", "assigned", "en_route", "on_site", "in_progress", "completed", "completed", "completed", "cancelled", "unable_to_access", "failed"]),
            "notes": random.choice(["", "Customer locked out with child inside", "Keys lost on beach", "Car engine running", "ID verified at site", "No damage opening", "Customer referred to lock replacement"]),
        }

    @keyword("Generate Locksmith Invoice")
    def generate_locksmith_invoice(self, service_call=None, job=None, discount_percent=None, status=None):
        """Generates a locksmith invoice with callout, labor, parts, surcharge, VAT and payment.

        Arguments:
        - ``service_call`` (default ``None``): Optional service call value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``service_call_id``, ``call_number``, ``installation_id``, ``job_number``, ``lockout_id``, ``customer_id``, ``customer_name``, ``customer_phone``, ``company_name``, ``city``, ``service_type``, ``technician_name``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``warranty_days``, ``warranty_expires``, ``tax_invoice``, ``vat_number``, ``dispatcher``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Locksmith Invoice |
        """
        source = service_call or job or self.generate_locksmith_service_call()
        customer_name = source.get("customer_name") or self._person()
        customer_phone = source.get("customer_phone")
        company_name = source.get("company_name")
        city = source.get("city")
        callout = float(source.get("callout_fee", 0) or 0)
        labor = float(source.get("labor_cost", source.get("labor_cost", 0)) or 0)
        parts = float(source.get("parts_cost", source.get("materials_cost", 0)) or 0)
        surcharge = float(source.get("night_surcharge", source.get("night_surcharge", 0)) or 0)
        lines = []
        if callout:
            lines.append({"description": "Callout fee", "quantity": 1, "unit_price": callout, "line_total": callout})
        if labor:
            lines.append({"description": "Technician labor", "quantity": 1, "unit_price": labor, "line_total": labor})
        if parts:
            lines.append({"description": "Parts and materials", "quantity": 1, "unit_price": parts, "line_total": parts})
        if surcharge:
            lines.append({"description": "Night/emergency surcharge", "quantity": 1, "unit_price": surcharge, "line_total": surcharge})
        if not lines:
            lines.append({"description": "Locksmith service", "quantity": 1, "unit_price": round(random.uniform(200, 1200), 2), "line_total": 0.0})
            lines[0]["line_total"] = lines[0]["unit_price"]
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"lsinv_{secrets.token_hex(5)}",
            "invoice_number": f"LSI-{today.year}-{random.randint(10000, 99999)}",
            "service_call_id": (service_call or {}).get("service_call_id"),
            "call_number": (service_call or {}).get("call_number"),
            "installation_id": source.get("installation_id"),
            "job_number": source.get("job_number"),
            "lockout_id": source.get("lockout_id"),
            "customer_id": source.get("customer_id"),
            "customer_name": customer_name,
            "customer_phone": customer_phone,
            "company_name": company_name,
            "city": city,
            "service_type": source.get("service_type", "Lock Installation"),
            "technician_name": source.get("assigned_technician") or source.get("technician_name"),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": today.isoformat(),
            "payment_method": source.get("payment_method", random.choice(self.PAYMENT_METHODS)),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "overdue", "insurance_pending"]),
            "warranty_days": source.get("warranty_days", 90),
            "warranty_expires": (today + timedelta(days=int(source.get("warranty_days", 90)))).isoformat(),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "dispatcher": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Warranty valid on parts and labor", "Thank you for choosing us", "Payment due on completion", "Insurance claim submitted", "Extra key copies available"]),
        }
