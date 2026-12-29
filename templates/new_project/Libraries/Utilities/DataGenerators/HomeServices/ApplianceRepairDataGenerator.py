import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ApplianceRepairDataGenerator:
    """
    Robot Framework library for appliance-repair test data: companies, technicians,
    customers, appliances, service calls, repair jobs, maintenance plans, part
    orders, warranty claims and invoices.

    Generators are dynamic, derive warranty status, repair totals and visit
    schedules from linked records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Appliance Repair Company | city=Riyadh |
    | ${appliance}= | Generate Appliance | appliance_type=Refrigerator |
    | ${service}= | Generate Appliance Service Call | hours=1.5 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    APPLIANCE_TYPES = ["Refrigerator", "Washing Machine", "Dryer", "Oven", "Dishwasher", "Microwave", "Air Conditioner", "Freezer", "Water Heater", "Vacuum", "Coffee Machine", "Cooker Hood"]
    SERVICE_TYPES = ["Diagnosis", "Repair", "Installation", "Maintenance", "Emergency Call", "Warranty Repair", "Part Replacement", "Inspection"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["FixIt Home Services", "Appliance Pros", "Rapid Repair", "Home Tech Care", "Quick Fix", "Desert Service", "Elite Repair", "City Appliances"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ApplianceRepairDataGenerator.FIRST_NAMES)} {random.choice(ApplianceRepairDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Appliance Repair Types")
    def get_appliance_repair_types(self):
        """Returns supported household appliance types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Appliance Repair Types |
        """
        return list(self.APPLIANCE_TYPES)

    @keyword("Get Appliance Service Types")
    def get_appliance_service_types(self):
        """Returns supported appliance service call types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Appliance Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Generate Appliance Repair Company")
    def generate_appliance_repair_company(self, name=None, city=None, status=None, overrides=None):
        """Generates an appliance-repair company with technicians, vans, brands, coverage and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``service_types``, ``appliance_types_serviced``, ``brands_serviced``, ``technicians_count``, ``vans_count``, ``emergency_service``, ``same_day_service``, ``parts_warehouse``, ``warranty_on_repairs``, ``authorized_agent``, ``license_number``, ``license_expiry``, ``insured``, ``diagnostic_fee``, ``callout_fee``, ``hourly_rate``, ``emergency_fee``, ``service_radius_km``, ``working_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Repair Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        vans = random.randint(1, 20)
        record = {
            "company_id": f"arc_{secrets.token_hex(4)}",
            "company_code": f"ARC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Exit Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@appliancerepair.example.sa",
            "website": f"https://www.appliancerepair_{secrets.token_hex(2)}.example.sa",
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(5, 8)),
            "appliance_types_serviced": random.sample(self.APPLIANCE_TYPES, k=random.randint(5, 10)),
            "brands_serviced": random.sample(["Samsung", "LG", "Bosch", "Whirlpool", "Electrolux", "Miele", "Daikin", "Gree", "Toshiba", "Panasonic"], k=random.randint(3, 7)),
            "technicians_count": random.randint(2, 50),
            "vans_count": vans,
            "emergency_service": random.choice([True, True, False]),
            "same_day_service": random.choice([True, True, False]),
            "parts_warehouse": random.choice([True, True, False]),
            "warranty_on_repairs": 90,
            "authorized_agent": random.choice([True, False]),
            "license_number": f"MUN-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True,
            "diagnostic_fee": round(random.uniform(80, 250), 2),
            "callout_fee": round(random.uniform(50, 180), 2),
            "hourly_rate": round(random.uniform(100, 320), 2),
            "emergency_fee": round(random.uniform(120, 400), 2),
            "service_radius_km": random.randint(10, 120),
            "working_hours": random.choice(["08:00-20:00", "07:00-22:00", "09:00-18:00", "24/7"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(20, 3000),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "Same-day service", "Authorized service center", "Original spare parts", "90-day repair warranty"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Repair Technician")
    def generate_appliance_repair_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates an appliance repair technician with certifications, specialty, shift and experience.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``phone``, ``email``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``van_number``, ``service_calls_completed``, ``first_time_fix_rate_percent``, ``languages``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Repair Technician |
        """
        company = company or self.generate_appliance_repair_company()
        name = name or self._person()
        record = {
            "technician_id": f"art_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@technician.example.sa",
            "specialty": specialty or random.choice(["Refrigeration", "Laundry", "Cooking Appliances", "Air Conditioning", "Small Appliances", "Electrical", "Electronics", "Water Heaters"]),
            "certifications": random.sample(["HVAC Technician", "Electrical Safety", "Refrigeration Handling", "Appliance Repair Certificate", "First Aid", "Gas Safety", "Customer Service"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 28),
            "shift": random.choice(["Day", "Morning", "Evening", "Rotating", "On-call"]),
            "van_number": f"VAN-{random.randint(1, 40):02d}",
            "service_calls_completed": random.randint(20, 5000),
            "first_time_fix_rate_percent": round(random.uniform(65, 98), 1),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_call", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Senior technician", "Refrigeration expert", "Electrical certified", "Night shift"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Customer")
    def generate_appliance_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates an appliance-service customer with property type, address, contact and service plan.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``appliances_count``, ``preferred_brands``, ``service_plan``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Customer |
        """
        company = company or self.generate_appliance_repair_company()
        name = name or self._person()
        record = {
            "customer_id": f"arcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(["Villa", "Apartment", "Townhouse", "Restaurant", "Cafe", "Office", "Hotel", "School"]),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "appliances_count": random.randint(2, 20),
            "preferred_brands": random.sample(["Samsung", "LG", "Bosch", "Whirlpool", "Miele", "Daikin", "Gree"], k=random.randint(1, 4)),
            "service_plan": random.choice(["None", "Basic", "Standard", "Premium", "Commercial"]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Back entrance"]),
            "loyalty_points": random.randint(0, 1000),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Prefers WhatsApp", "VIP customer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance")
    def generate_appliance(self, company=None, customer=None, appliance_type=None, brand=None, purchase_date=None, status=None, overrides=None):
        """Generates an appliance record with brand, model, purchase age, warranty status and condition.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``appliance_type`` (default ``None``): Optional appliance type override; a realistic value is chosen when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``purchase_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``appliance_id``, ``appliance_code``, ``company_id``, ``customer_id``, ``customer_name``, ``appliance_type``, ``brand``, ``model``, ``serial_number``, ``purchase_date``, ``age_months``, ``warranty_months``, ``warranty_expiry``, ``warranty_active``, ``purchase_price``, ``energy_rating``, ``capacity``, ``location``, ``condition``, ``last_service_date``, ``service_history_count``, ``company``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance |
        """
        company = company or self.generate_appliance_repair_company()
        customer = customer or self.generate_appliance_customer(company=company)
        appliance_type = appliance_type or random.choice(company.get("appliance_types_serviced", self.APPLIANCE_TYPES))
        brand = brand or random.choice(company.get("brands_serviced", ["Samsung", "LG", "Bosch"]))
        bought = date.fromisoformat(str(purchase_date)) if purchase_date else self._now().date() - timedelta(days=random.randint(60, 2600))
        warranty_months = random.choice([12, 24, 36, 60])
        expiry = bought + timedelta(days=int(warranty_months * 30.44))
        record = {
            "appliance_id": f"arcp_{secrets.token_hex(4)}",
            "appliance_code": f"APP-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "appliance_type": appliance_type,
            "brand": brand,
            "model": f"{brand[:3].upper()}-{random.randint(100, 999)}",
            "serial_number": f"SN-{secrets.token_hex(5).upper()}",
            "purchase_date": bought.isoformat(),
            "age_months": max(0, int((self._now().date() - bought).days / 30.4)),
            "warranty_months": warranty_months,
            "warranty_expiry": expiry.isoformat(),
            "warranty_active": expiry >= self._now().date(),
            "purchase_price": round(random.uniform(800, 12000), 2),
            "energy_rating": random.choice(["A", "A+", "A++", "B", "C"]),
            "capacity": random.choice(["Small", "Medium", "Large", "Family", "Commercial"]),
            "location": random.choice(["Kitchen", "Laundry Room", "Living Room", "Bathroom", "Restaurant Kitchen", "Utility Room"]),
            "condition": random.choice(["Excellent", "Good", "Good", "Fair", "Needs repair"]),
            "last_service_date": self._date_from_days(-random.randint(30, 600)).isoformat(),
            "service_history_count": random.randint(0, 12),
            "company": company,
            "customer": customer,
            "status": status or random.choice(["active", "active", "active", "under_repair", "replaced", "retired"]),
            "notes": random.choice(["", "Under warranty", "Extended warranty", "Noisy operation", "Recently serviced"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Service Call")
    def generate_appliance_service_call(self, company=None, customer=None, appliance=None, technician=None, service_type=None, service_date=None, hours=None, status=None, overrides=None):
        """Generates a service call with schedule, hours, callout fee, labor, parts, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``appliance`` (default ``None``): Optional existing appliance record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``service_call_id``, ``service_call_code``, ``company_id``, ``company_name``, ``customer_id``, ``customer_name``, ``appliance_id``, ``appliance_type``, ``brand``, ``technician_id``, ``technician_name``, ``service_type``, ``date``, ``arrival_window``, ``hours``, ``labor_rate``, ``labor_cost``, ``callout_fee``, ``parts_cost``, ``subtotal``, ``vat_amount``, ``total``, ``under_warranty``, ``diagnosis``, ``repair_completed``, ``follow_up_required``, ``company``, ``customer``, ``appliance``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Service Call |
        """
        company = company or self.generate_appliance_repair_company()
        customer = customer or self.generate_appliance_customer(company=company)
        appliance = appliance or self.generate_appliance(company=company, customer=customer)
        technician = technician or self.generate_appliance_repair_technician(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([0.5, 1.0, 1.5, 2.0, 3.0, 4.0])
        labor_rate = float(company.get("hourly_rate", 180.0))
        callout = float(company.get("emergency_fee", 250.0)) if service_type == "Emergency Call" else float(company.get("callout_fee", 100.0))
        parts = round(random.uniform(0, 1400), 2)
        labor = round(duration * labor_rate, 2)
        subtotal = round(labor + callout + parts, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "service_call_id": f"arcs_{secrets.token_hex(4)}",
            "service_call_code": f"CALL-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "appliance_id": appliance.get("appliance_id"),
            "appliance_type": appliance.get("appliance_type"),
            "brand": appliance.get("brand"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "service_type": service_type,
            "date": day.isoformat(),
            "arrival_window": random.choice(["08:00-10:00", "10:00-12:00", "13:00-15:00", "15:00-17:00", "18:00-20:00"]),
            "hours": duration,
            "labor_rate": labor_rate,
            "labor_cost": labor,
            "callout_fee": callout,
            "parts_cost": parts,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "under_warranty": bool(appliance.get("warranty_active")),
            "diagnosis": random.choice(["Faulty thermostat", "Blocked filter", "Worn belt", "Compressor issue", "Control board fault", "Drain pump failure", "No fault found", "Gas leak"]),
            "repair_completed": random.choice([True, True, False]),
            "follow_up_required": random.choice([False, False, True]),
            "company": company,
            "customer": customer,
            "appliance": appliance,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "dispatched", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Customer on site", "Parking available", "Part ordered", "Fixed on first visit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Repair Job")
    def generate_appliance_repair_job(self, company=None, service_call=None, technician=None, repair_type=None, start_date=None, status=None, overrides=None):
        """Generates a repair job with parts, labor, cost, VAT, total and warranty period.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``service_call`` (default ``None``): Optional service call value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``repair_type`` (default ``None``): Optional repair type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``repair_job_id``, ``repair_code``, ``company_id``, ``service_call_id``, ``customer_id``, ``appliance_id``, ``technician_id``, ``repair_type``, ``date``, ``parts_replaced``, ``parts_cost``, ``labor_cost``, ``subtotal``, ``vat_amount``, ``total``, ``repair_hours``, ``warranty_days``, ``warranty_expiry``, ``test_passed``, ``recommend_replace``, ``company``, ``service_call``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Repair Job |
        """
        company = company or self.generate_appliance_repair_company()
        service_call = service_call or self.generate_appliance_service_call(company=company)
        technician = technician or service_call.get("technician") or self.generate_appliance_repair_technician(company=company)
        repair_type = repair_type or random.choice(["Compressor replacement", "Thermostat replacement", "Belt replacement", "Control board repair", "Drain pump replacement", "Filter cleaning", "Gas refill", "Motor replacement", "Door seal replacement"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        parts = round(random.uniform(50, 2800), 2)
        labor = round(random.uniform(80, 900), 2)
        subtotal = round(parts + labor, 2)
        vat = round(subtotal * 0.15, 2)
        warranty_months = int(company.get("warranty_on_repairs", 90) or 90)
        record = {
            "repair_job_id": f"arcr_{secrets.token_hex(4)}",
            "repair_code": f"REP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "service_call_id": service_call.get("service_call_id"),
            "customer_id": service_call.get("customer_id"),
            "appliance_id": service_call.get("appliance_id"),
            "technician_id": technician.get("technician_id"),
            "repair_type": repair_type,
            "date": day.isoformat(),
            "parts_replaced": random.sample(["Compressor", "Thermostat", "Drive belt", "Control board", "Drain pump", "Door seal", "Fan motor", "Gas filter", "Filter"], k=random.randint(1, 4)),
            "parts_cost": parts,
            "labor_cost": labor,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "repair_hours": round(random.uniform(0.5, 6.0), 1),
            "warranty_days": warranty_months,
            "warranty_expiry": (day + timedelta(days=warranty_months)).isoformat(),
            "test_passed": random.choice([True, True, False]),
            "recommend_replace": random.choice([False, False, False, True]),
            "company": company,
            "service_call": service_call,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["quoted", "approved", "in_progress", "completed", "completed", "warranty", "cancelled"]),
            "notes": random.choice(["", "Original part used", "Customer approved quote", "Tested with load", "Warranty card issued"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Maintenance Plan")
    def generate_appliance_maintenance_plan(self, company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None):
        """Generates an appliance maintenance plan with visits, fee, VAT, total and validity.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``company_id``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``vat_amount``, ``total``, ``visits_included``, ``visits_used``, ``visits_remaining``, ``appliances_covered``, ``emergency_priority``, ``parts_discount_percent``, ``diagnostic_fee_waived``, ``auto_renew``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Maintenance Plan |
        """
        company = company or self.generate_appliance_repair_company()
        customer = customer or self.generate_appliance_customer(company=company)
        plan = plan or random.choice(["Basic", "Standard", "Premium", "Commercial"])
        duration = int(months) if months is not None else random.choice([6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        monthly = {"Basic": 99.0, "Standard": 199.0, "Premium": 349.0, "Commercial": 699.0}.get(plan, 150.0)
        subtotal = round(monthly * duration, 2)
        visits = {"Basic": 1, "Standard": 2, "Premium": 4, "Commercial": 12}.get(plan, 1)
        vat = round(subtotal * 0.15, 2)
        record = {
            "plan_id": f"arcm_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plan": plan,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "visits_included": visits,
            "visits_used": random.randint(0, visits),
            "visits_remaining": 0,
            "appliances_covered": random.choice([1, 2, 3, 5, 10]) if plan != "Commercial" else random.randint(10, 50),
            "emergency_priority": plan in ("Premium", "Commercial"),
            "parts_discount_percent": {"Basic": 5, "Standard": 10, "Premium": 15, "Commercial": 20}.get(plan, 5),
            "diagnostic_fee_waived": plan != "Basic",
            "auto_renew": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Auto-renew enabled", "Priority booking", "Parts discount included", "Annual plan"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Part Order")
    def generate_appliance_part_order(self, company=None, supplier_name=None, part_name=None, quantity=None, order_date=None, status=None, overrides=None):
        """Generates a spare-part order with supplier, quantity, unit cost, shipping, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``part_name`` (default ``None``): Optional part name override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``part_order_id``, ``order_code``, ``company_id``, ``supplier_name``, ``part_name``, ``part_number``, ``compatible_brands``, ``quantity``, ``unit_cost``, ``subtotal``, ``shipping_cost``, ``vat_amount``, ``total``, ``order_date``, ``expected_delivery_date``, ``express_shipping``, ``payment_terms``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Part Order |
        """
        company = company or self.generate_appliance_repair_company()
        supplier_name = supplier_name or random.choice(["Gulf Parts Co", "Saudi Spares", "Electro Supply", "Home Parts Center", "Original Parts", "Express Components"])
        part_name = part_name or random.choice(["Compressor", "Control board", "Thermostat", "Drive belt", "Drain pump", "Fan motor", "Door seal", "Heating element", "Gas filter"])
        qty = int(quantity) if quantity is not None else random.randint(1, 20)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit = round(random.uniform(30, 2200), 2)
        subtotal = round(unit * qty, 2)
        shipping = round(random.uniform(20, 400), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        record = {
            "part_order_id": f"arcpo_{secrets.token_hex(4)}",
            "order_code": f"PO-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "supplier_name": supplier_name,
            "part_name": part_name,
            "part_number": f"PN-{random.randint(10000, 99999)}",
            "compatible_brands": random.sample(["Samsung", "LG", "Bosch", "Whirlpool", "Miele", "Daikin", "Gree"], k=random.randint(1, 3)),
            "quantity": qty,
            "unit_cost": unit,
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "vat_amount": vat,
            "total": round(subtotal + shipping + vat, 2),
            "order_date": day.isoformat(),
            "expected_delivery_date": (day + timedelta(days=random.randint(1, 14))).isoformat(),
            "express_shipping": random.choice([True, False]),
            "payment_terms": random.choice(["Prepaid", "Net 15", "Net 30", "Cash on Delivery"]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "shipped", "in_transit", "received", "received", "backordered", "cancelled"]),
            "notes": random.choice(["", "Original part", "Compatible alternative available", "Urgent order", "Core return required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Warranty Claim")
    def generate_appliance_warranty_claim(self, company=None, customer=None, appliance=None, service_call=None, claim_date=None, status=None, overrides=None):
        """Generates a warranty claim with issue, approval status, amount and resolution.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``appliance`` (default ``None``): Optional existing appliance record to link or reuse.
        - ``service_call`` (default ``None``): Optional service call value; the default or a generated value is used when omitted.
        - ``claim_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``company_id``, ``customer_id``, ``appliance_id``, ``service_call_id``, ``claim_date``, ``issue``, ``claim_amount``, ``approved``, ``approved_amount``, ``deductible``, ``manufacturer_reference``, ``resolution``, ``company``, ``customer``, ``appliance``, ``service_call``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Warranty Claim |
        """
        company = company or self.generate_appliance_repair_company()
        customer = customer or self.generate_appliance_customer(company=company)
        appliance = appliance or self.generate_appliance(company=company, customer=customer)
        service_call = service_call or self.generate_appliance_service_call(company=company, customer=customer, appliance=appliance)
        day = date.fromisoformat(str(claim_date)) if claim_date else self._date_from_days(0)
        claim_amount = round(float(service_call.get("total", 500.0)) * random.uniform(0.5, 1.0), 2)
        approved = random.choice([True, True, False])
        record = {
            "claim_id": f"arcw_{secrets.token_hex(4)}",
            "claim_number": f"CLM-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "appliance_id": appliance.get("appliance_id"),
            "service_call_id": service_call.get("service_call_id"),
            "claim_date": day.isoformat(),
            "issue": random.choice(["Premature compressor failure", "Control board defect", "Drain pump leak", "Heating element failure", "Motor noise", "Door seal defect"]),
            "claim_amount": claim_amount,
            "approved": approved,
            "approved_amount": claim_amount if approved else 0.0,
            "deductible": round(claim_amount * random.uniform(0.0, 0.15), 2),
            "manufacturer_reference": f"MFG-{random.randint(100000, 999999)}",
            "resolution": random.choice(["Repaired under warranty", "Replacement approved", "Claim denied", "Pending inspection", "Partial refund"]),
            "company": company,
            "customer": customer,
            "appliance": appliance,
            "service_call": service_call,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["submitted", "under_review", "approved", "approved", "denied", "paid"]),
            "notes": random.choice(["", "Proof of purchase attached", "Manufacturer contacted", "Inspection scheduled", "Refund processed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Appliance Repair Invoice")
    def generate_appliance_repair_invoice(self, company=None, service_call=None, repair_job=None, maintenance_plan=None, part_order=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled appliance-repair invoice from service calls, repairs, plans and parts.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``service_call`` (default ``None``): Optional service call value; the default or a generated value is used when omitted.
        - ``repair_job`` (default ``None``): Optional repair job value; the default or a generated value is used when omitted.
        - ``maintenance_plan`` (default ``None``): Optional maintenance plan value; the default or a generated value is used when omitted.
        - ``part_order`` (default ``None``): Optional part order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``service_call``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Appliance Repair Invoice |
        """
        company = company or self.generate_appliance_repair_company()
        items = []
        if service_call:
            items.append({"description": f"{service_call.get('service_type', 'Service call')} ({service_call.get('hours', 1)} h)", "quantity": 1, "unit_price": float(service_call.get("subtotal", 0.0))})
        if repair_job:
            items.append({"description": f"{repair_job.get('repair_type', 'Repair')}", "quantity": 1, "unit_price": float(repair_job.get("subtotal", 0.0))})
        if maintenance_plan:
            items.append({"description": f"{maintenance_plan.get('plan', '')} maintenance plan ({maintenance_plan.get('months', 1)} months)", "quantity": 1, "unit_price": float(maintenance_plan.get("subtotal", 0.0))})
        if part_order:
            items.append({"description": f"Parts order {part_order.get('order_code', '')}", "quantity": 1, "unit_price": float(part_order.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Appliance diagnostic service", "quantity": 1, "unit_price": float(company.get("diagnostic_fee", 150.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"arci_{secrets.token_hex(4)}",
            "invoice_number": f"INV-ARC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Cash", "Bank Transfer", "Apple Pay", "Insurance"]),
            "company": company,
            "service_call": service_call,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Work completed", "Parts included", "Plan discount applied"]),
        }
        return self._merge_overrides(record, overrides)
