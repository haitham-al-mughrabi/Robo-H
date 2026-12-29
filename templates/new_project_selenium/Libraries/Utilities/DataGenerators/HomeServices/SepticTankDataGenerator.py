import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SepticTankDataGenerator:
    """
    Robot Framework library for septic-system test data: service companies,
    technicians, customers, tanks, drain fields, service calls, inspections,
    pump-outs, permits and invoices.

    Generators are dynamic, derive due dates and totals from linked records and
    accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Septic Service Company | city=Riyadh |
    | ${tank}= | Generate Septic Tank | capacity_gallons=1500 |
    | ${pump}= | Generate Septic Pump Out | tank=${tank} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TANK_TYPES = ["Concrete", "Plastic", "Fiberglass", "Aerobic", "Cesspool", "Grease Trap", "Holding Tank", "Septic Pod"]
    SERVICE_TYPES = ["Pump-Out", "Inspection", "Repair", "Installation", "Emergency Backup", "Drain Field Service", "Cleaning", "Camera Inspection"]
    DRAIN_FIELD_TYPES = ["Gravel Trench", "Chamber System", "Plastic Leaching", "Drip Irrigation", "Mound System", "Evapotranspiration"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "Taif", "Abha", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Old Town", "North District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Clean Tank Co", "Septic Pro Services", "Drain Masters", "Desert Septic", "EcoTank Solutions", "Rapid Pump", "Green Waste Services", "Home Septic Care"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SepticTankDataGenerator.FIRST_NAMES)} {random.choice(SepticTankDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Septic Tank Types")
    def get_septic_tank_types(self):
        """Returns supported septic tank types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Septic Tank Types |
        """
        return list(self.TANK_TYPES)

    @keyword("Get Septic Service Types")
    def get_septic_service_types(self):
        """Returns supported septic service call types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Septic Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Generate Septic Service Company")
    def generate_septic_service_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a septic service company with trucks, crews, services, licenses and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``service_types``, ``tank_types_serviced``, ``trucks_count``, ``vacuum_capacity_gallons``, ``technicians_count``, ``emergency_service``, ``camera_inspection``, ``drain_field_service``, ``waste_disposal_site``, ``license_number``, ``license_expiry``, ``municipal_permit``, ``pump_out_price``, ``inspection_price``, ``emergency_fee``, ``disposal_fee_per_1000_gal``, ``service_radius_km``, ``working_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Service Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        trucks = random.randint(2, 25)
        record = {
            "company_id": f"ssc_{secrets.token_hex(4)}",
            "company_code": f"SEP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Industrial Road', 'King Fahd Road', 'Olaya Street', 'Truck Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"service_{secrets.token_hex(3)}@septic.example.sa",
            "website": f"https://www.septic_{secrets.token_hex(2)}.example.sa",
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(4, 7)),
            "tank_types_serviced": random.sample(self.TANK_TYPES, k=random.randint(3, 6)),
            "trucks_count": trucks,
            "vacuum_capacity_gallons": random.choice([1500, 2000, 2500, 3000, 4000]),
            "technicians_count": random.randint(trucks, trucks * 4),
            "emergency_service": random.choice([True, True, False]),
            "camera_inspection": random.choice([True, True, False]),
            "drain_field_service": random.choice([True, True, False]),
            "waste_disposal_site": random.choice(["Municipal Treatment Plant", "Approved Lagoon", "Recycling Facility", "Private Disposal Site"]),
            "license_number": f"ENV-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "municipal_permit": random.choice([True, True, False]),
            "pump_out_price": round(random.uniform(200, 600), 2),
            "inspection_price": round(random.uniform(150, 450), 2),
            "emergency_fee": round(random.uniform(150, 500), 2),
            "disposal_fee_per_1000_gal": round(random.uniform(40, 120), 2),
            "service_radius_km": random.randint(15, 150),
            "working_hours": random.choice(["24/7", "07:00-19:00", "08:00-18:00", "06:00-22:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1600),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "24/7 emergency service", "Eco-friendly disposal", "Camera equipment available", "Residential and commercial"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Technician")
    def generate_septic_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a septic technician profile with certifications, truck assignment and experience.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``phone``, ``email``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``truck_number``, ``service_calls_completed``, ``languages``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Technician |
        """
        company = company or self.generate_septic_service_company()
        name = name or self._person()
        record = {
            "technician_id": f"sst_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@septictech.example.sa",
            "specialty": specialty or random.choice(["Pump-Out", "Inspection", "Drain Field", "Repair", "Camera Inspection", "Installation", "Hazmat Handling"]),
            "certifications": random.sample(["Confined Space Entry", "Hazmat Handling", "CDL License", "First Aid", "Camera Operator", "Septic Installation"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "shift": random.choice(["Day", "Evening", "Night", "Rotating", "On-call"]),
            "truck_number": f"TRK-{random.randint(10, 99)}",
            "service_calls_completed": random.randint(20, 4000),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Senior technician", "Camera specialist", "Night shift", "Licensed truck driver"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Customer")
    def generate_septic_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a septic customer profile with property type, address, contact and service plan.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``tanks_count``, ``residents_count``, ``service_plan``, ``emergency_contact``, ``preferred_time``, ``whatsapp_opt_in``, ``loyalty_points``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Customer |
        """
        company = company or self.generate_septic_service_company()
        name = name or self._person()
        record = {
            "customer_id": f"sec_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(["Villa", "Apartment Building", "Farm", "Restaurant", "Hotel", "School", "Mosque", "Commercial"]),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Farm Road', 'North Street'])}",
            "tanks_count": random.choice([1, 1, 1, 2, 3]),
            "residents_count": random.randint(2, 40),
            "service_plan": random.choice(["Annual", "Every 6 months", "Every 2 years", "On-call", "Commercial Contract"]),
            "emergency_contact": self._person(),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "whatsapp_opt_in": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 800),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Large property", "Needs annual reminder", "Farm access via gate", "VIP customer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Tank")
    def generate_septic_tank(self, company=None, customer=None, tank_type=None, capacity_gallons=None, status=None, overrides=None):
        """Generates a septic tank with type, capacity, install date, last pump-out and next due date.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tank_type`` (default ``None``): Optional septic tank type override.
        - ``capacity_gallons`` (default ``None``): Optional capacity gallons value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tank_id``, ``tank_code``, ``company_id``, ``customer_id``, ``customer_name``, ``property_type``, ``tank_type``, ``capacity_gallons``, ``capacity_liters``, ``install_date``, ``age_years``, ``last_pumped_date``, ``pump_interval_days``, ``next_pump_due_date``, ``days_until_due``, ``condition``, ``sludge_level_percent``, ``effluent_level_percent``, ``riser_lids``, ``inlet_baffle``, ``outlet_baffle``, ``waterproof``, ``location``, ``company``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Tank |
        """
        company = company or self.generate_septic_service_company()
        customer = customer or self.generate_septic_customer(company=company)
        tank_type = tank_type or random.choice(company.get("tank_types_serviced", self.TANK_TYPES))
        capacity = int(capacity_gallons) if capacity_gallons is not None else random.choice([500, 750, 1000, 1250, 1500, 2000, 3000, 5000])
        installed = self._now().date() - timedelta(days=random.randint(300, 9000))
        last_pumped = self._now().date() - timedelta(days=random.randint(60, 1500))
        interval_days = random.choice([365, 730, 1095])
        record = {
            "tank_id": f"set_{secrets.token_hex(4)}",
            "tank_code": f"TNK-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "property_type": customer.get("property_type"),
            "tank_type": tank_type,
            "capacity_gallons": capacity,
            "capacity_liters": round(capacity * 3.78541, 1),
            "install_date": installed.isoformat(),
            "age_years": round((self._now().date() - installed).days / 365.0, 1),
            "last_pumped_date": last_pumped.isoformat(),
            "pump_interval_days": interval_days,
            "next_pump_due_date": (last_pumped + timedelta(days=interval_days)).isoformat(),
            "days_until_due": ((last_pumped + timedelta(days=interval_days)) - self._now().date()).days,
            "condition": random.choice(["Good", "Good", "Fair", "Needs inspection", "Worn"]),
            "sludge_level_percent": random.randint(10, 85),
            "effluent_level_percent": random.randint(20, 90),
            "riser_lids": random.choice([True, True, False]),
            "inlet_baffle": random.choice([True, True, False]),
            "outlet_baffle": random.choice([True, True, False]),
            "waterproof": random.choice([True, True, False]),
            "location": random.choice(["Front yard", "Back yard", "Side yard", "Under driveway", "Farm area"]),
            "company": company,
            "customer": customer,
            "status": status or random.choice(["normal", "normal", "normal", "due_soon", "overdue", "problem", "inactive"]),
            "notes": random.choice(["", "Riser installed", "Heavy use property", "Last service timely", "Needs riser extension"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Drain Field")
    def generate_septic_drain_field(self, company=None, tank=None, field_type=None, status=None, overrides=None):
        """Generates a drain field with type, area, lines, age, condition and last inspection.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``tank`` (default ``None``): Optional tank value; the default or a generated value is used when omitted.
        - ``field_type`` (default ``None``): Optional field type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``drain_field_id``, ``drain_field_code``, ``company_id``, ``tank_id``, ``tank_code``, ``customer_id``, ``field_type``, ``area_sqm``, ``lines_count``, ``line_length_m``, ``pipe_material``, ``install_date``, ``age_years``, ``soil_type``, ``slope_percent``, ``condition``, ``capacity_gallons_per_day``, ``last_inspection_date``, ``next_inspection_date``, ``odour_reported``, ``backup_reported``, ``company``, ``tank``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Drain Field |
        """
        company = company or self.generate_septic_service_company()
        tank = tank or self.generate_septic_tank(company=company)
        field_type = field_type or random.choice(self.DRAIN_FIELD_TYPES)
        area = round(random.uniform(50, 600), 1)
        lines = random.randint(2, 12)
        last_inspection = self._now().date() - timedelta(days=random.randint(30, 800))
        record = {
            "drain_field_id": f"sed_{secrets.token_hex(4)}",
            "drain_field_code": f"DF-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "customer_id": tank.get("customer_id"),
            "field_type": field_type,
            "area_sqm": area,
            "lines_count": lines,
            "line_length_m": round(area / max(1, lines), 1),
            "pipe_material": random.choice(["PVC", "Perforated PVC", "Corrugated Plastic", "Chambers", "Porous Concrete"]),
            "install_date": tank.get("install_date"),
            "age_years": tank.get("age_years"),
            "soil_type": random.choice(["Sandy", "Loam", "Clay", "Rocky", "Mixed"]),
            "slope_percent": round(random.uniform(0.5, 8.0), 1),
            "condition": random.choice(["Good", "Good", "Fair", "Saturated", "Clogged", "Failed"]),
            "capacity_gallons_per_day": random.randint(300, 2500),
            "last_inspection_date": last_inspection.isoformat(),
            "next_inspection_date": (last_inspection + timedelta(days=random.choice([365, 730]))).isoformat(),
            "odour_reported": random.choice([False, False, True]),
            "backup_reported": random.choice([False, False, True]),
            "company": company,
            "tank": tank,
            "status": status or random.choice(["active", "active", "active", "monitoring", "needs_repair", "failed"]),
            "notes": random.choice(["", "Gravity-fed", "Pump-assisted", "New lines installed", "Tree roots nearby"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Service Call")
    def generate_septic_service_call(self, company=None, technician=None, tank=None, service_type=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a service call with schedule, duration, labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``tank`` (default ``None``): Optional tank value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``service_call_id``, ``service_call_code``, ``company_id``, ``company_name``, ``technician_id``, ``technician_name``, ``customer_id``, ``tank_id``, ``tank_code``, ``service_type``, ``date``, ``arrival_window``, ``hours``, ``labor_rate``, ``labor_cost``, ``materials_cost``, ``emergency_fee``, ``subtotal``, ``vat_amount``, ``total``, ``issue_found``, ``follow_up_required``, ``company``, ``technician``, ``tank``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Service Call |
        """
        company = company or self.generate_septic_service_company()
        technician = technician or self.generate_septic_technician(company=company)
        tank = tank or self.generate_septic_tank(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else round(random.uniform(0.5, 5.0), 1)
        labor_rate = round(random.uniform(120, 320), 2)
        materials = round(random.uniform(0, 650), 2)
        emergency = service_type == "Emergency Backup"
        fee = float(company.get("emergency_fee", 250.0)) if emergency else 0.0
        subtotal = round(duration * labor_rate + materials + fee, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "service_call_id": f"ses_{secrets.token_hex(4)}",
            "service_call_code": f"CALL-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "customer_id": tank.get("customer_id"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "service_type": service_type,
            "date": day.isoformat(),
            "arrival_window": random.choice(["08:00-10:00", "10:00-12:00", "13:00-15:00", "15:00-17:00", "18:00-20:00"]),
            "hours": duration,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "materials_cost": materials,
            "emergency_fee": fee,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "issue_found": random.choice(["None", "Full tank", "Blocked outlet", "Broken lid", "High sludge", "Root intrusion", "Pump failure"]),
            "follow_up_required": random.choice([True, False]),
            "company": company,
            "technician": technician,
            "tank": tank,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "dispatched", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Customer on site", "Gate code provided", "Pump truck access good", "Follow-up quote sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Inspection")
    def generate_septic_inspection(self, company=None, tank=None, drain_field=None, inspector=None, start_date=None, status=None, overrides=None):
        """Generates a septic inspection with score, findings, pass/fail result and next due date.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``tank`` (default ``None``): Optional tank value; the default or a generated value is used when omitted.
        - ``drain_field`` (default ``None``): Optional drain field value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``company_name``, ``tank_id``, ``tank_code``, ``drain_field_id``, ``inspector_id``, ``inspector_name``, ``date``, ``inspection_type``, ``findings_count``, ``findings``, ``score``, ``result``, ``recommended_action``, ``camera_used``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``company``, ``tank``, ``drain_field``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Inspection |
        """
        company = company or self.generate_septic_service_company()
        tank = tank or self.generate_septic_tank(company=company)
        drain_field = drain_field or self.generate_septic_drain_field(company=company, tank=tank)
        inspector = inspector or self.generate_septic_technician(company=company, specialty="Inspection")
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        findings_count = random.randint(0, 5)
        score = max(0, 100 - findings_count * random.randint(6, 14))
        record = {
            "inspection_id": f"sei_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "drain_field_id": drain_field.get("drain_field_id"),
            "inspector_id": inspector.get("technician_id"),
            "inspector_name": inspector.get("name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Real Estate Sale", "Pre-purchase", "Post-repair", "Complaint", "Permit"]),
            "findings_count": findings_count,
            "findings": random.sample(["High sludge", "Cracked lid", "Blocked inlet", "Full drain field", "Missing baffle", "Overflow risk", "Odour", "Lid below grade"], k=min(findings_count, 8)),
            "score": score,
            "result": "pass" if score >= 80 else ("conditional" if score >= 60 else "fail"),
            "recommended_action": "No action required" if score >= 80 else random.choice(["Pump tank", "Repair drain field", "Install riser", "Replace baffle", "Full replacement"]),
            "camera_used": random.choice([True, True, False]),
            "photos_count": random.randint(2, 20),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365, 730]))).isoformat(),
            "company": company,
            "tank": tank,
            "drain_field": drain_field,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Report emailed", "Treatment recommended", "Re-inspection in 30 days", "Real estate inspection"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Pump Out")
    def generate_septic_pump_out(self, company=None, tank=None, technician=None, gallons=None, start_date=None, status=None, overrides=None):
        """Generates a pump-out with gallons pumped, disposal fee, labor, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``tank`` (default ``None``): Optional tank value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``gallons`` (default ``None``): Optional gallons value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pump_out_id``, ``pump_out_code``, ``company_id``, ``company_name``, ``tank_id``, ``tank_code``, ``customer_id``, ``technician_id``, ``technician_name``, ``date``, ``truck_number``, ``gallons_pumped``, ``capacity_gallons``, ``fill_level_percent``, ``base_price``, ``disposal_fee``, ``subtotal``, ``vat_amount``, ``total``, ``disposal_site``, ``manhole_located``, ``riser_installed``, ``hose_length_ft``, ``post_pump_condition``, ``next_pump_due_date``, ``company``, ``tank``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Pump Out |
        """
        company = company or self.generate_septic_service_company()
        tank = tank or self.generate_septic_tank(company=company)
        technician = technician or self.generate_septic_technician(company=company, specialty="Pump-Out")
        capacity = int(tank.get("capacity_gallons", 1000) or 1000)
        pumped = int(gallons) if gallons is not None else random.randint(int(capacity * 0.6), capacity)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        base = float(company.get("pump_out_price", 350.0))
        disposal_rate = float(company.get("disposal_fee_per_1000_gal", 70.0))
        disposal = round((pumped / 1000.0) * disposal_rate, 2)
        subtotal = round(base + disposal, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "pump_out_id": f"sep_{secrets.token_hex(4)}",
            "pump_out_code": f"PUMP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "customer_id": tank.get("customer_id"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "truck_number": technician.get("truck_number"),
            "gallons_pumped": pumped,
            "capacity_gallons": capacity,
            "fill_level_percent": round(pumped / max(1, capacity) * 100.0, 1),
            "base_price": base,
            "disposal_fee": disposal,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "disposal_site": company.get("waste_disposal_site"),
            "manhole_located": random.choice([True, True, False]),
            "riser_installed": random.choice([True, False]),
            "hose_length_ft": random.randint(50, 250),
            "post_pump_condition": random.choice(["Good", "Good", "Fair", "Inspection recommended"]),
            "next_pump_due_date": (day + timedelta(days=int(tank.get("pump_interval_days", 730) or 730))).isoformat(),
            "company": company,
            "tank": tank,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Tank cleaned", "Filter washed", "Minor repair advised", "Riser added"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Permit")
    def generate_septic_permit(self, company=None, tank=None, permit_type=None, issue_date=None, status=None, overrides=None):
        """Generates a septic permit with type, authority, fees, VAT, issue and expiry dates.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``tank`` (default ``None``): Optional tank value; the default or a generated value is used when omitted.
        - ``permit_type`` (default ``None``): Optional permit type override.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``company_id``, ``tank_id``, ``customer_id``, ``permit_type``, ``issuing_authority``, ``issue_date``, ``expiry_date``, ``duration_days``, ``permit_fee``, ``vat_amount``, ``total``, ``inspection_required``, ``inspection_passed``, ``documents_submitted``, ``company``, ``tank``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Permit |
        """
        company = company or self.generate_septic_service_company()
        tank = tank or self.generate_septic_tank(company=company)
        permit_type = permit_type or random.choice(["Installation Permit", "Pump-Out Permit", "Repair Permit", "Drain Field Permit", "Operating Permit", "Real Estate Inspection Permit"])
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([365, 730, 1825])
        fee = round(random.uniform(150, 1200), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "permit_id": f"sepm_{secrets.token_hex(4)}",
            "permit_number": f"PERMIT-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "tank_id": tank.get("tank_id"),
            "customer_id": tank.get("customer_id"),
            "permit_type": permit_type,
            "issuing_authority": random.choice(["Municipality", "Ministry of Environment", "Water Authority", "Building Department"]),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "permit_fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "inspection_required": random.choice([True, True, False]),
            "inspection_passed": random.choice([True, True, False]),
            "documents_submitted": random.sample(["Property deed", "Site plan", "Tank specs", "Contractor license", "Inspection report", "Owner ID"], k=random.randint(2, 5)),
            "company": company,
            "tank": tank,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["applied", "under_review", "approved", "active", "expired", "rejected"]),
            "notes": random.choice(["", "Awaiting inspection", "Permit card issued", "Renewal reminder sent", "Site plan attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Septic Invoice")
    def generate_septic_invoice(self, company=None, service_call=None, pump_out=None, inspection=None, permit=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled septic invoice from service calls, pump-outs, inspections and permits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``service_call`` (default ``None``): Optional service call value; the default or a generated value is used when omitted.
        - ``pump_out`` (default ``None``): Optional pump out value; the default or a generated value is used when omitted.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``permit`` (default ``None``): Optional permit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``service_call``, ``pump_out``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Septic Invoice |
        """
        company = company or self.generate_septic_service_company()
        items = []
        if service_call:
            items.append({"description": f"{service_call.get('service_type', 'Service call')} ({service_call.get('hours', 0)} h)", "quantity": 1, "unit_price": float(service_call.get("subtotal", 0.0))})
        if pump_out:
            items.append({"description": f"Pump-out ({pump_out.get('gallons_pumped', 0)} gal)", "quantity": 1, "unit_price": float(pump_out.get("subtotal", 0.0))})
        if inspection:
            items.append({"description": f"{inspection.get('inspection_type', 'Septic')} inspection", "quantity": 1, "unit_price": float(company.get("inspection_price", 250.0))})
        if permit:
            items.append({"description": f"{permit.get('permit_type', 'Permit')}", "quantity": 1, "unit_price": float(permit.get("permit_fee", 0.0))})
        if not items:
            items.append({"description": "Septic pump-out service", "quantity": 1, "unit_price": float(company.get("pump_out_price", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sepi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SEP-{random.randint(100000, 999999)}",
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
            "payment_method": random.choice(["Card", "Cash", "Bank Transfer", "Apple Pay"]),
            "company": company,
            "service_call": service_call,
            "pump_out": pump_out,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Service completed", "Disposal fee included", "Plan discount applied"]),
        }
        return self._merge_overrides(record, overrides)
