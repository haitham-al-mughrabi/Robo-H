import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PlumberDataGenerator:
    """
    Robot Framework library for plumbing-service test data: companies, plumbers,
    customers, job requests, quotes, jobs, inspections, maintenance plans,
    plumbing parts and invoices.

    Generators are dynamic, derive quote and job costs, inspection scores,
    maintenance-plan totals, part stock values and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${company}= | Generate Plumbing Company | city=Riyadh |
    | ${job}= | Generate Plumbing Job | hours=3 |
    | ${plan}= | Generate Plumbing Maintenance Plan | months=12 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Leak Repair", "Drain Cleaning", "Pipe Replacement", "Water Heater", "Toilet Repair", "Faucet Installation", "Bathroom Remodel", "Sewer Inspection", "Boiler Repair", "Emergency Callout", "Water Tank Cleaning", "Kitchen Plumbing"]
    PIPE_MATERIALS = ["Copper", "PEX", "PVC", "CPVC", "Galvanized Steel", "Brass", "Cast Iron", "HDPE"]
    PARTS = ["Pipe 1/2 inch 3m", "Pipe 3/4 inch 3m", "Elbow 90", "Tee Connector", "Ball Valve", "Mixer Faucet", "Toilet Flush Valve", "Water Heater Thermostat", "Drain Pump", "Silicone Sealant"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["FlowFix Plumbing", "Pro Pipe", "Al Noor Plumbing", "Clear Drain", "Gulf Plumbing", "AquaFix", "Speedy Plumber", "King Pipe"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PlumberDataGenerator.FIRST_NAMES)} {random.choice(PlumberDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Plumber Service Types")
    def get_plumber_service_types(self):
        """Returns supported plumbing service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Plumber Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Plumber Pipe Materials")
    def get_plumber_pipe_materials(self):
        """Returns supported plumbing pipe materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Plumber Pipe Materials |
        """
        return list(self.PIPE_MATERIALS)

    @keyword("Generate Plumbing Company")
    def generate_plumbing_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a plumbing company with technicians, services, licenses, emergency cover and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``plumbers_count``, ``crews_count``, ``service_types``, ``pipe_materials``, ``licensed``, ``license_number``, ``license_expiry``, ``insured``, ``insurance_limit_sar``, ``emergency_service``, ``same_day_service``, ``water_heater_service``, ``sewer_camera``, ``leak_detection``, ``bathroom_renovation``, ``water_tank_cleaning``, ``free_quote``, ``maintenance_plans``, ``workmanship_warranty_months``, ``service_radius_km``, ``callout_fee``, ``hourly_rate``, ``emergency_fee``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"plc_{secrets.token_hex(4)}",
            "company_code": f"PLB-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@plumbing.example.sa",
            "website": f"https://www.plumbing_{secrets.token_hex(2)}.example.sa",
            "plumbers_count": random.randint(2, 60),
            "crews_count": random.randint(1, 18),
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(5, 10)),
            "pipe_materials": random.sample(self.PIPE_MATERIALS, k=random.randint(3, 6)),
            "licensed": True,
            "license_number": f"MUN-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True,
            "insurance_limit_sar": random.choice([1000000, 2000000, 5000000]),
            "emergency_service": random.choice([True, True, True, False]),
            "same_day_service": random.choice([True, True, False]),
            "water_heater_service": random.choice([True, True, False]),
            "sewer_camera": random.choice([True, True, False]),
            "leak_detection": random.choice([True, True, False]),
            "bathroom_renovation": random.choice([True, True, False]),
            "water_tank_cleaning": random.choice([True, False]),
            "free_quote": random.choice([True, True, False]),
            "maintenance_plans": random.choice([True, True, False]),
            "workmanship_warranty_months": random.choice([3, 6, 12, 24]),
            "service_radius_km": random.randint(10, 120),
            "callout_fee": round(random.uniform(80, 250), 2),
            "hourly_rate": round(random.uniform(90, 280), 2),
            "emergency_fee": round(random.uniform(150, 500), 2),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "07:00-22:00", "24/7"]),
            "staff_count": random.randint(5, 120),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "24/7 emergency", "Leak detection equipment", "Same-day service", "12-month warranty"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumber")
    def generate_plumber(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a plumber with specialty, licenses, certifications, experience and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plumber_id``, ``plumber_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``emergency_on_call``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumber |
        """
        company = company or self.generate_plumbing_company()
        name = name or self._person()
        record = {
            "plumber_id": f"pltech_{secrets.token_hex(4)}",
            "plumber_code": f"PLB-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@plumber.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Leak Detection", "Drain Cleaning", "Water Heaters", "Pipe Replacement", "Bathroom Fitting", "Sewer Inspection", "Emergency Repairs", "Boiler Systems", "Water Tanks"]),
            "license_number": f"PLB-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Plumbing Level 1", "Plumbing Level 2", "Gas Safety", "Water Heater Certification", "Confined Space", "First Aid", "Welding"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "vehicle": random.choice(["Service Van", "Pickup", "Truck", "Motorbike"]),
            "tools": random.sample(["Pipe wrench", "Drain snake", "Leak detector", "Camera inspection", "Press tool", "Soldering kit", "Hydro jetter"], k=random.randint(2, 5)),
            "jobs_completed": random.randint(30, 2500),
            "hourly_rate": round(random.uniform(80, 260), 2),
            "emergency_on_call": random.choice([True, True, False]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_job", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Leak detection specialist", "Water heater expert", "Emergency team", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Customer")
    def generate_plumbing_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a plumbing customer with property type, address, contact and service preferences.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``bathrooms_count``, ``water_tanks_count``, ``pipe_material``, ``preferred_time``, ``access_instructions``, ``maintenance_plan_active``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Customer |
        """
        company = company or self.generate_plumbing_company()
        name = name or self._person()
        record = {
            "customer_id": f"plcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(["Villa", "Apartment", "Apartment Building", "Office", "Warehouse", "School", "Hospital", "Mosque", "Factory", "Restaurant"]),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "buildings_count": random.randint(1, 4),
            "bathrooms_count": random.randint(1, 8),
            "water_tanks_count": random.randint(1, 4),
            "pipe_material": random.choice(self.PIPE_MATERIALS),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Parking available"]),
            "maintenance_plan_active": random.choice([True, False]),
            "loyalty_points": random.randint(0, 900),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Needs annual reminder", "Commercial contract"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Job Request")
    def generate_plumbing_job_request(self, company=None, customer=None, service_type=None, request_date=None, status=None, overrides=None):
        """Generates a job request with service type, priority, description, estimated hours and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``request_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_code``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``service_type``, ``priority``, ``description``, ``location``, ``estimated_hours``, ``access_required``, ``photos_attached``, ``preferred_visit_date``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Job Request |
        """
        company = company or self.generate_plumbing_company()
        customer = customer or self.generate_plumbing_customer(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(request_date)) if request_date else self._date_from_days(0)
        priority = random.choice(["Low", "Medium", "High", "Emergency"])
        est_hours = random.choice([0.5, 1, 1.5, 2, 3, 4, 6]) if priority != "Emergency" else random.choice([0.5, 1, 1.5, 2])
        record = {
            "request_id": f"plr_{secrets.token_hex(4)}",
            "request_code": f"REQ-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "date": day.isoformat(),
            "service_type": service_type,
            "priority": priority,
            "description": random.choice(["Water leaking under kitchen sink", "Bathroom drain blocked", "No hot water", "Toilet running continuously", "Low water pressure", "Burst pipe in wall", "Faucet dripping", "Sewer smell in yard"]),
            "location": random.choice(["Kitchen", "Main Bathroom", "Guest Bathroom", "Laundry", "Roof", "Yard", "Water Tank Room", "Basement"]),
            "estimated_hours": est_hours,
            "access_required": random.choice(["Tenant present", "Key with security", "Call before arrival", "Gate code"]),
            "photos_attached": random.choice([True, True, False]),
            "preferred_visit_date": (day + timedelta(days=random.choice([0, 1, 1, 2]))).isoformat(),
            "company": company,
            "customer": customer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["new", "new", "scheduled", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Customer reports leak", "Urgent visit requested", "Photos attached", "Call before arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Quote")
    def generate_plumbing_quote(self, company=None, customer=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a plumbing quote with materials, labor, callout, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``estimated_hours``, ``materials_cost``, ``labor_rate``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``emergency``, ``parts_included``, ``warranty_months``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Quote |
        """
        company = company or self.generate_plumbing_company()
        customer = customer or self.generate_plumbing_customer(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        hours = random.choice([1, 1.5, 2, 3, 4, 6, 8])
        materials = round(random.uniform(80, 1800), 2)
        labor = round(float(company.get("hourly_rate", 160.0)) * hours, 2)
        callout = float(company.get("callout_fee", 120.0))
        subtotal = round(materials + labor + callout, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "quote_id": f"plq_{secrets.token_hex(4)}",
            "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "date": day.isoformat(),
            "valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "service_type": service_type,
            "estimated_hours": hours,
            "materials_cost": materials,
            "labor_rate": float(company.get("hourly_rate", 160.0)),
            "labor_cost": labor,
            "callout_fee": callout,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "emergency": service_type == "Emergency Callout",
            "parts_included": random.choice([True, True, False]),
            "warranty_months": int(company.get("workmanship_warranty_months", 12) or 12),
            "approved": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Includes materials", "Warranty included", "Valid for 14 days", "Emergency callout fee included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Job")
    def generate_plumbing_job(self, company=None, quote=None, plumber=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a plumbing job with plumber, schedule, material and labor costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``plumber`` (default ``None``): Optional plumber value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``plumber_id``, ``plumber_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``material_cost``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``parts_used``, ``old_parts_removed``, ``water_pressure_tested``, ``leak_fixed``, ``area_cleaned``, ``customer_signoff``, ``warranty_expiry``, ``photos_count``, ``company``, ``quote``, ``plumber``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Job |
        """
        company = company or self.generate_plumbing_company()
        quote = quote or self.generate_plumbing_quote(company=company)
        plumber = plumber or self.generate_plumber(company=company)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else float(quote.get("estimated_hours", 2) or 2)
        material_cost = round(float(quote.get("materials_cost", 200.0)), 2)
        labor_cost = round(float(plumber.get("hourly_rate", 160.0)) * duration, 2)
        callout = float(quote.get("callout_fee", 120.0))
        subtotal = round(material_cost + labor_cost + callout, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "job_id": f"plj_{secrets.token_hex(4)}",
            "job_code": f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": quote.get("customer_id"),
            "customer_name": quote.get("customer_name"),
            "quote_id": quote.get("quote_id"),
            "plumber_id": plumber.get("plumber_id"),
            "plumber_name": plumber.get("name"),
            "service_type": quote.get("service_type"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "13:00", "15:00"]),
            "duration_hours": duration,
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "callout_fee": callout,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "parts_used": random.sample(self.PARTS, k=random.randint(1, 3)),
            "old_parts_removed": random.choice([True, True, False]),
            "water_pressure_tested": random.choice([True, True, True, False]),
            "leak_fixed": random.choice([True, True, True, False]),
            "area_cleaned": random.choice([True, True, False]),
            "customer_signoff": random.choice([True, True, False]),
            "warranty_expiry": (day + timedelta(days=30 * int(company.get("workmanship_warranty_months", 12) or 12))).isoformat(),
            "photos_count": random.randint(0, 10),
            "company": company,
            "quote": quote,
            "plumber": plumber,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Leak fixed", "Customer satisfied", "Parts replaced", "Follow-up advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Inspection")
    def generate_plumbing_inspection(self, company=None, customer=None, plumber=None, inspection_date=None, status=None, overrides=None):
        """Generates a plumbing inspection with pressure test, findings, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plumber`` (default ``None``): Optional plumber value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``plumber_id``, ``plumber_name``, ``date``, ``inspection_type``, ``pressure_test_bar``, ``pressure_test_passed``, ``leak_detected``, ``findings_count``, ``findings``, ``score``, ``grade``, ``repair_estimate``, ``recommended_action``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``plumber``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Inspection |
        """
        company = company or self.generate_plumbing_company()
        customer = customer or self.generate_plumbing_customer(company=company)
        plumber = plumber or self.generate_plumber(company=company)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        findings = random.randint(0, 5)
        score = max(0, 100 - findings * random.randint(8, 15))
        grade = "A" if score >= 90 else ("B" if score >= 80 else ("C" if score >= 65 else "D"))
        fee = float(company.get("inspection_price", 250.0)) if company.get("inspection_price") else round(random.uniform(150, 400), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "inspection_id": f"pli_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plumber_id": plumber.get("plumber_id"),
            "plumber_name": plumber.get("name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Pre-purchase", "Post-repair", "Leak Detection", "Sewer Camera", "Water Tank", "Emergency"]),
            "pressure_test_bar": round(random.uniform(1.5, 6.0), 1),
            "pressure_test_passed": random.choice([True, True, True, False]),
            "leak_detected": random.choice([False, False, True]),
            "findings_count": findings,
            "findings": random.sample(["Small leak", "Corroded pipe", "Blocked drain", "Low pressure", "Worn washer", "Tank sediment", "Failed valve"], k=min(findings, 7)),
            "score": score,
            "grade": grade,
            "repair_estimate": round(random.uniform(150, 2200), 2) if findings else 0.0,
            "recommended_action": "No action" if score >= 90 else random.choice(["Replace pipe", "Clear drain", "Replace valve", "Service water heater", "Clean tank"]),
            "photos_count": random.randint(0, 12),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "fee": fee,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "company": company,
            "customer": customer,
            "plumber": plumber,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Report emailed", "Repair quote recommended", "System in good condition", "Photos attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Maintenance Plan")
    def generate_plumbing_maintenance_plan(self, company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a maintenance plan with visits, fees, discount, VAT, total and remaining visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``company_id``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``price_per_visit``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``emergency_callout_discount_percent``, ``parts_discount_percent``, ``priority_response``, ``annual_water_tank_cleaning``, ``auto_renew``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Maintenance Plan |
        """
        company = company or self.generate_plumbing_company()
        customer = customer or self.generate_plumbing_customer(company=company)
        plan = plan or random.choice(["Essential", "Home Care", "Family Plus", "Commercial", "Landlord Plan", "Annual Service"])
        duration = int(months) if months is not None else random.choice([6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        visits_per_year = {"Essential": 1, "Home Care": 2, "Family Plus": 3, "Commercial": 4, "Landlord Plan": 2, "Annual Service": 1}.get(plan, 2)
        visits = max(1, int(duration / 12.0 * visits_per_year + 0.5))
        per_visit = round(random.uniform(180, 450), 2)
        subtotal = round(per_visit * visits, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"plmp_{secrets.token_hex(4)}",
            "plan_number": f"PLAN-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plan": plan,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "visits_included": visits,
            "visits_completed": random.randint(0, visits),
            "visits_remaining": 0,
            "price_per_visit": per_visit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "emergency_callout_discount_percent": random.choice([10, 15, 20, 25]),
            "parts_discount_percent": random.choice([5, 10, 15]),
            "priority_response": random.choice([True, True, False]),
            "annual_water_tank_cleaning": random.choice([True, False]),
            "auto_renew": random.choice([True, False]),
            "company": company,
            "customer": customer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Priority booking included", "Parts discount included", "Auto-renew enabled", "Annual tank cleaning included"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_completed"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Part")
    def generate_plumbing_part(self, company=None, name=None, material=None, size=None, unit_price=None, stock_count=None, status=None, overrides=None):
        """Generates a plumbing part with material, size, unit price, stock, stock value and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``stock_count`` (default ``None``): Optional number of stock items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``part_id``, ``sku``, ``company_id``, ``name``, ``material``, ``size``, ``brand``, ``unit_price``, ``stock_count``, ``stock_value``, ``reorder_level``, ``needs_reorder``, ``supplier_name``, ``warehouse``, ``warranty_months``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Part |
        """
        company = company or self.generate_plumbing_company()
        name = name or random.choice(self.PARTS)
        material = material or random.choice(company.get("pipe_materials", self.PIPE_MATERIALS))
        size = size or random.choice(["1/2 inch", "3/4 inch", "1 inch", "1.5 inch", "2 inch", "Standard"])
        price = float(unit_price) if unit_price is not None else round(random.uniform(8, 350), 2)
        stock = int(stock_count) if stock_count is not None else random.randint(0, 250)
        record = {
            "part_id": f"plpt_{secrets.token_hex(4)}",
            "sku": f"PLB-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "material": material,
            "size": size,
            "brand": random.choice(["Grohe", "Hansgrohe", "Geberit", "Viega", "Uponor", "Local", "Generic"]),
            "unit_price": price,
            "stock_count": stock,
            "stock_value": round(price * stock, 2),
            "reorder_level": random.randint(5, 40),
            "needs_reorder": stock <= random.randint(5, 40),
            "supplier_name": random.choice(["Gulf Plumbing Supply", "Saudi Pipes Co", "Al Noor Hardware", "Aqua Parts", "Pro Plumbing Supply"]),
            "warehouse": random.choice(["Main Store", "Van Stock", "Branch Store", "Warehouse A"]),
            "warranty_months": random.choice([6, 12, 24, 36]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "discontinued"]),
            "notes": random.choice(["", "Fast moving item", "Replacement part", "Genuine brand", "New stock"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Plumbing Invoice")
    def generate_plumbing_invoice(self, company=None, quote=None, job=None, inspection=None, maintenance_plan=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled plumbing invoice from quotes, jobs, inspections and maintenance plans.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``maintenance_plan`` (default ``None``): Optional maintenance plan value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plumbing Invoice |
        """
        company = company or self.generate_plumbing_company()
        items = []
        if job:
            items.append({"description": f"{job.get('service_type', 'Plumbing job')}", "quantity": 1, "unit_price": float(job.get("subtotal", 0.0))})
        elif quote:
            items.append({"description": f"{quote.get('service_type', 'Plumbing quote')}", "quantity": 1, "unit_price": float(quote.get("subtotal", 0.0))})
        if inspection:
            items.append({"description": f"Plumbing inspection: {inspection.get('inspection_type', '')}", "quantity": 1, "unit_price": float(inspection.get("fee", 0.0))})
        if maintenance_plan:
            items.append({"description": f"Maintenance plan: {maintenance_plan.get('plan', '')} ({maintenance_plan.get('months', 1)} months)", "quantity": 1, "unit_price": float(maintenance_plan.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Plumbing service callout", "quantity": 1, "unit_price": float(company.get("callout_fee", 120.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"pli2_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PLB-{random.randint(100000, 999999)}",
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
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Job completed", "Inspection included", "Maintenance plan included"]),
        }
        return self._merge_overrides(record, overrides)
