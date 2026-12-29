import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ElectricianDataGenerator:
    """
    Robot Framework library for electrical-service test data: companies,
    electricians, customers, job requests, quotes, jobs, safety inspections,
    maintenance plans, electrical parts and invoices.

    Generators are dynamic, derive quote and job costs, inspection scores,
    maintenance totals, part stock values and invoice totals from linked records
    and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Electrical Company | city=Riyadh |
    | ${job}= | Generate Electrical Job | hours=3 |
    | ${inspection}= | Generate Electrical Safety Inspection |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Wiring", "Light Installation", "Circuit Breaker", "Panel Upgrade", "Outlet Repair", "Smart Home", "Generator", "AC Electrical", "Emergency Repair", "Inspection", "Rewiring", "EV Charger", "CCTV Power", "Earthing"]
    MATERIALS = ["Copper Wire", "PVC Conduit", "Circuit Breaker", "Switch", "Socket", "LED Light", "Distribution Board", "Cable Tray", "Insulation Tape", "Earthing Rod", "Junction Box", "Contactor"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["PowerFix Electric", "Volt Pros", "Al Noor Electrical", "Bright Current", "Gulf Electric", "SafeWire", "Spark Electric", "Prime Power"]

    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self, dt): return dt.isoformat().replace("+00:00", "Z")
    @staticmethod
    def _person(): return f"{random.choice(ElectricianDataGenerator.FIRST_NAMES)} {random.choice(ElectricianDataGenerator.LAST_NAMES)}"
    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self, days_from_now):
        return self._now().date() + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Electrician Service Types")
    def get_electrician_service_types(self):
        """Returns supported electrical service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Electrician Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Electrician Materials")
    def get_electrician_materials(self):
        """Returns supported electrical materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Electrician Materials |
        """
        return list(self.MATERIALS)

    @keyword("Generate Electrical Company")
    def generate_electrical_company(self, name=None, city=None, status=None, overrides=None):
        """Generates an electrical company with electricians, licenses, services, emergency cover and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``electricians_count``, ``crews_count``, ``service_types``, ``materials_offered``, ``licensed``, ``license_number``, ``license_expiry``, ``insured``, ``insurance_limit_sar``, ``emergency_service``, ``same_day_service``, ``panel_upgrade``, ``smart_home``, ``ev_charger``, ``solar_electrical``, ``generator_service``, ``cctv_service``, ``free_quote``, ``maintenance_plans``, ``workmanship_warranty_months``, ``service_radius_km``, ``callout_fee``, ``hourly_rate``, ``emergency_fee``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"elc_{secrets.token_hex(4)}", "company_code": f"ELC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name, "owner_name": self._person(), "operations_manager": self._person(), "city": city,
            "district": random.choice(self.DISTRICTS), "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}", "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@electric.example.sa", "website": f"https://www.electric_{secrets.token_hex(2)}.example.sa",
            "electricians_count": random.randint(2, 80), "crews_count": random.randint(1, 18),
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(6, 11)), "materials_offered": random.sample(self.MATERIALS, k=random.randint(4, 8)),
            "licensed": True, "license_number": f"SEC-{random.randint(10000, 99999)}", "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True, "insurance_limit_sar": random.choice([1000000, 2000000, 5000000, 10000000]),
            "emergency_service": random.choice([True, True, True, False]), "same_day_service": random.choice([True, True, False]),
            "panel_upgrade": random.choice([True, True, False]), "smart_home": random.choice([True, True, False]),
            "ev_charger": random.choice([True, True, False]), "solar_electrical": random.choice([True, True, False]),
            "generator_service": random.choice([True, True, False]), "cctv_service": random.choice([True, False]),
            "free_quote": random.choice([True, True, False]), "maintenance_plans": random.choice([True, True, False]),
            "workmanship_warranty_months": random.choice([3, 6, 12, 24]), "service_radius_km": random.randint(10, 140),
            "callout_fee": round(random.uniform(80, 250), 2), "hourly_rate": round(random.uniform(100, 320), 2),
            "emergency_fee": round(random.uniform(150, 550), 2), "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "07:00-22:00", "24/7"]),
            "staff_count": random.randint(5, 120), "rating": round(random.uniform(4.0, 4.9), 1), "reviews_count": random.randint(10, 1300),
            "currency": "SAR", "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "24/7 emergency", "Panel upgrades", "Smart home certified", "EV charger installer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrician")
    def generate_electrician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates an electrician with specialty, license, certifications, experience and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``electrician_id``, ``electrician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``emergency_on_call``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrician |
        """
        company = company or self.generate_electrical_company()
        name = name or self._person()
        record = {
            "electrician_id": f"eltech_{secrets.token_hex(4)}", "electrician_code": f"ELC-T-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"), "company_name": company.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@electrician.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Wiring", "Circuit Breakers", "Panel Upgrades", "Lighting", "Smart Home", "EV Chargers", "Generators", "Emergency Repairs", "CCTV Power", "Industrial Electrical", "Solar Electrical"]),
            "license_number": f"ELC-{random.randint(10000, 99999)}",
            "certifications": random.sample(["Electrical Safety Level 1", "Electrical Safety Level 2", "SEC License", "First Aid", "Working at Height", "Smart Home Certification", "EV Charger Certification"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28), "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "vehicle": random.choice(["Service Van", "Pickup", "Truck", "Motorbike"]),
            "tools": random.sample(["Multimeter", "Clamp meter", "Cable tester", "Drill", "Fish tape", "Thermal camera", "Insulation tester", "Wire stripper"], k=random.randint(2, 5)),
            "jobs_completed": random.randint(30, 2500), "hourly_rate": round(random.uniform(90, 280), 2),
            "emergency_on_call": random.choice([True, True, False]), "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_job", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Panel specialist", "Smart home expert", "EV charger certified", "Emergency team"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Customer")
    def generate_electrical_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates an electrical customer with property type, address, supply details and preferences.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``floors_count``, ``rooms_count``, ``main_breaker_amps``, ``voltage``, ``phase``, ``panel_brand``, ``preferred_time``, ``access_instructions``, ``maintenance_plan_active``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Customer |
        """
        company = company or self.generate_electrical_company()
        name = name or self._person()
        record = {
            "customer_id": f"elcu_{secrets.token_hex(4)}", "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(["Villa", "Apartment", "Apartment Building", "Office", "Warehouse", "School", "Hospital", "Mosque", "Factory", "Restaurant", "Construction Site"]),
            "city": company.get("city", random.choice(self.CITIES)), "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "buildings_count": random.randint(1, 4), "floors_count": random.randint(1, 12), "rooms_count": random.randint(2, 60),
            "main_breaker_amps": random.choice([30, 40, 60, 100, 150, 200, 400]),
            "voltage": random.choice([220, 230, 380, 400, 415]), "phase": random.choice(["Single Phase", "Three Phase"]),
            "panel_brand": random.choice(["Schneider", "ABB", "Siemens", "Legrand", "Hager", "Local"]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]), "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Parking available"]),
            "maintenance_plan_active": random.choice([True, False]), "loyalty_points": random.randint(0, 900),
            "company": company, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Needs annual inspection", "Commercial contract"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Job Request")
    def generate_electrical_job_request(self, company=None, customer=None, service_type=None, request_date=None, status=None, overrides=None):
        """Generates a job request with service type, priority, location, estimated hours and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``request_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_code``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``service_type``, ``priority``, ``description``, ``location``, ``estimated_hours``, ``power_isolated``, ``photos_attached``, ``preferred_visit_date``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Job Request |
        """
        company = company or self.generate_electrical_company()
        customer = customer or self.generate_electrical_customer(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(request_date)) if request_date else self._date_from_days(0)
        priority = random.choice(["Low", "Medium", "High", "Emergency"])
        est = random.choice([0.5, 1, 1.5, 2, 3, 4, 6]) if priority != "Emergency" else random.choice([0.5, 1, 1.5, 2])
        record = {
            "request_id": f"elr_{secrets.token_hex(4)}", "request_code": f"REQ-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"), "customer_id": customer.get("customer_id"), "customer_name": customer.get("name"),
            "date": day.isoformat(), "service_type": service_type, "priority": priority,
            "description": random.choice(["Living room sockets not working", "Breaker trips repeatedly", "Install ceiling lights", "Upgrade distribution board", "Add EV charger", "Emergency power outage", "Install smart switches", "Generator not starting"]),
            "location": random.choice(["Kitchen", "Living Room", "Main Panel", "Garage", "Yard", "Roof", "Office", "Warehouse"]),
            "estimated_hours": est, "power_isolated": random.choice([True, False]), "photos_attached": random.choice([True, True, False]),
            "preferred_visit_date": (day + timedelta(days=random.choice([0, 1, 1, 2]))).isoformat(),
            "company": company, "customer": customer, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["new", "new", "scheduled", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Customer reports outage", "Urgent visit requested", "Photos attached", "Call before arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Quote")
    def generate_electrical_quote(self, company=None, customer=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates an electrical quote with materials, labor, callout, discount, VAT and total.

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
        | ${result}= | Generate Electrical Quote |
        """
        company = company or self.generate_electrical_company()
        customer = customer or self.generate_electrical_customer(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        hours = random.choice([1, 1.5, 2, 3, 4, 6, 8, 12])
        materials = round(random.uniform(100, 3200), 2)
        labor = round(float(company.get("hourly_rate", 160.0)) * hours, 2)
        callout = float(company.get("callout_fee", 120.0))
        subtotal = round(materials + labor + callout, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "quote_id": f"elq_{secrets.token_hex(4)}", "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "customer_id": customer.get("customer_id"), "customer_name": customer.get("name"),
            "date": day.isoformat(), "valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "service_type": service_type, "estimated_hours": hours, "materials_cost": materials,
            "labor_rate": float(company.get("hourly_rate", 160.0)), "labor_cost": labor, "callout_fee": callout,
            "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "emergency": service_type == "Emergency Repair", "parts_included": random.choice([True, True, False]),
            "warranty_months": int(company.get("workmanship_warranty_months", 12) or 12), "approved": random.choice([True, True, False]),
            "company": company, "customer": customer, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Includes materials", "Warranty included", "Valid for 14 days", "Emergency callout fee included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Job")
    def generate_electrical_job(self, company=None, quote=None, electrician=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates an electrical job with electrician, schedule, material and labor costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``electrician`` (default ``None``): Optional electrician value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``electrician_id``, ``electrician_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``material_cost``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``parts_used``, ``power_restored``, ``safety_test_passed``, ``circuit_labeled``, ``old_parts_removed``, ``customer_signoff``, ``warranty_expiry``, ``photos_count``, ``company``, ``quote``, ``electrician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Job |
        """
        company = company or self.generate_electrical_company()
        quote = quote or self.generate_electrical_quote(company=company)
        electrician = electrician or self.generate_electrician(company=company)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else float(quote.get("estimated_hours", 2) or 2)
        material_cost = round(float(quote.get("materials_cost", 200.0)), 2)
        labor_cost = round(float(electrician.get("hourly_rate", 160.0)) * duration, 2)
        callout = float(quote.get("callout_fee", 120.0))
        subtotal = round(material_cost + labor_cost + callout, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "job_id": f"elj_{secrets.token_hex(4)}", "job_code": f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"), "customer_id": quote.get("customer_id"), "customer_name": quote.get("customer_name"),
            "quote_id": quote.get("quote_id"), "electrician_id": electrician.get("electrician_id"), "electrician_name": electrician.get("name"),
            "service_type": quote.get("service_type"), "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "13:00", "15:00"]), "duration_hours": duration,
            "material_cost": material_cost, "labor_cost": labor_cost, "callout_fee": callout,
            "subtotal": subtotal, "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal + vat, 2),
            "parts_used": random.sample(self.MATERIALS, k=random.randint(1, 3)), "power_restored": random.choice([True, True, True, False]),
            "safety_test_passed": random.choice([True, True, True, False]), "circuit_labeled": random.choice([True, True, False]),
            "old_parts_removed": random.choice([True, True, False]), "customer_signoff": random.choice([True, True, False]),
            "warranty_expiry": (day + timedelta(days=30 * int(company.get("workmanship_warranty_months", 12) or 12))).isoformat(),
            "photos_count": random.randint(0, 10), "company": company, "quote": quote, "electrician": electrician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Power restored", "Breaker replaced", "Customer satisfied", "Follow-up advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Safety Inspection")
    def generate_electrical_safety_inspection(self, company=None, customer=None, electrician=None, inspection_date=None, status=None, overrides=None):
        """Generates an electrical safety inspection with test readings, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``electrician`` (default ``None``): Optional electrician value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``electrician_id``, ``electrician_name``, ``date``, ``inspection_type``, ``voltage_v``, ``insulation_resistance_mohm``, ``earth_continuity_ohm``, ``earth_ok``, ``rcd_test_passed``, ``breaker_test_passed``, ``load_percent``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``electrician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Safety Inspection |
        """
        company = company or self.generate_electrical_company()
        customer = customer or self.generate_electrical_customer(company=company)
        electrician = electrician or self.generate_electrician(company=company)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        issues = random.randint(0, 5)
        score = max(0, 100 - issues * random.randint(8, 15))
        grade = "A" if score >= 90 else ("B" if score >= 80 else ("C" if score >= 65 else "D"))
        fee = round(random.uniform(200, 600), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "inspection_id": f"eli_{secrets.token_hex(4)}", "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"), "customer_id": customer.get("customer_id"), "customer_name": customer.get("name"),
            "electrician_id": electrician.get("electrician_id"), "electrician_name": electrician.get("name"), "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Pre-purchase", "Post-repair", "Panel Safety", "Load Check", "Earthing Test", "Emergency"]),
            "voltage_v": random.choice([220, 228, 230, 235, 240]), "insulation_resistance_mohm": round(random.uniform(0.2, 2.0), 2),
            "earth_continuity_ohm": round(random.uniform(0.05, 1.5), 2), "earth_ok": random.choice([True, True, True, False]),
            "rcd_test_passed": random.choice([True, True, True, False]), "breaker_test_passed": random.choice([True, True, False]),
            "load_percent": round(random.uniform(30, 105), 1), "issues_found": issues,
            "findings": random.sample(["Overloaded circuit", "Missing earthing", "Damaged socket", "Loose connection", "No RCD protection", "Old wiring", "Panel overload"], k=min(issues, 7)),
            "score": score, "grade": grade, "passed": score >= 80,
            "corrective_action": "None" if score >= 80 else random.choice(["Replace socket", "Add earthing", "Upgrade panel", "Install RCD", "Rewire circuit"]),
            "photos_count": random.randint(0, 12), "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "fee": fee, "vat_percent": 15.0, "vat_amount": vat, "total": round(fee + vat, 2),
            "company": company, "customer": customer, "electrician": electrician, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Report emailed", "Repair quote recommended", "System safe", "Photos attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Maintenance Plan")
    def generate_electrical_maintenance_plan(self, company=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None):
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
        Dictionary with keys: ``plan_id``, ``plan_number``, ``company_id``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``price_per_visit``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``emergency_callout_discount_percent``, ``parts_discount_percent``, ``priority_response``, ``thermal_scan_included``, ``rcd_testing_included``, ``auto_renew``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Maintenance Plan |
        """
        company = company or self.generate_electrical_company()
        customer = customer or self.generate_electrical_customer(company=company)
        plan = plan or random.choice(["Essential", "Home Care", "Family Plus", "Commercial", "Landlord Plan", "Annual Safety"])
        duration = int(months) if months is not None else random.choice([6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        visits_per_year = {"Essential": 1, "Home Care": 2, "Family Plus": 3, "Commercial": 4, "Landlord Plan": 2, "Annual Safety": 1}.get(plan, 2)
        visits = max(1, int(duration / 12.0 * visits_per_year + 0.5))
        per_visit = round(random.uniform(200, 550), 2)
        subtotal = round(per_visit * visits, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"elmp_{secrets.token_hex(4)}", "plan_number": f"PLAN-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "customer_id": customer.get("customer_id"), "customer_name": customer.get("name"),
            "plan": plan, "start_date": day.isoformat(), "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration, "visits_included": visits, "visits_completed": random.randint(0, visits), "visits_remaining": 0,
            "price_per_visit": per_visit, "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "emergency_callout_discount_percent": random.choice([10, 15, 20, 25]), "parts_discount_percent": random.choice([5, 10, 15]),
            "priority_response": random.choice([True, True, False]), "thermal_scan_included": random.choice([True, True, False]),
            "rcd_testing_included": random.choice([True, True, False]), "auto_renew": random.choice([True, False]),
            "company": company, "customer": customer, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Priority booking included", "Parts discount included", "Auto-renew enabled", "Thermal scan included"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_completed"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Part")
    def generate_electrical_part(self, company=None, name=None, material=None, rating=None, unit_price=None, stock_count=None, status=None, overrides=None):
        """Generates an electrical part with material, rating, unit price, stock, stock value and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``stock_count`` (default ``None``): Optional number of stock items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``part_id``, ``sku``, ``company_id``, ``name``, ``material``, ``rating``, ``brand``, ``unit_price``, ``stock_count``, ``stock_value``, ``reorder_level``, ``needs_reorder``, ``supplier_name``, ``warehouse``, ``warranty_months``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Electrical Part |
        """
        company = company or self.generate_electrical_company()
        name = name or random.choice(self.MATERIALS)
        material = material or random.choice(["Copper", "PVC", "Brass", "Steel", "Aluminum", "Plastic", "Ceramic"])
        rating = rating or random.choice(["10A", "16A", "32A", "40A", "63A", "100A", "230V", "400V"])
        price = float(unit_price) if unit_price is not None else round(random.uniform(5, 450), 2)
        stock = int(stock_count) if stock_count is not None else random.randint(0, 300)
        record = {
            "part_id": f"elpt_{secrets.token_hex(4)}", "sku": f"ELC-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"), "name": name, "material": material, "rating": rating,
            "brand": random.choice(["Schneider", "ABB", "Siemens", "Legrand", "Hager", "Philips", "Osram", "Local"]),
            "unit_price": price, "stock_count": stock, "stock_value": round(price * stock, 2),
            "reorder_level": random.randint(5, 40), "needs_reorder": stock <= random.randint(5, 40),
            "supplier_name": random.choice(["Gulf Electrical Supply", "Saudi Cables Co", "Al Noor Hardware", "Power Parts", "Pro Electric Supply"]),
            "warehouse": random.choice(["Main Store", "Van Stock", "Branch Store", "Warehouse A"]),
            "warranty_months": random.choice([6, 12, 24, 36]), "company": company, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "discontinued"]),
            "notes": random.choice(["", "Fast moving item", "Replacement part", "Genuine brand", "New stock"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Electrical Invoice")
    def generate_electrical_invoice(self, company=None, quote=None, job=None, inspection=None, maintenance_plan=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled electrical invoice from quotes, jobs, inspections and maintenance plans.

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
        | ${result}= | Generate Electrical Invoice |
        """
        company = company or self.generate_electrical_company()
        items = []
        if job:
            items.append({"description": f"{job.get('service_type', 'Electrical job')}", "quantity": 1, "unit_price": float(job.get("subtotal", 0.0))})
        elif quote:
            items.append({"description": f"{quote.get('service_type', 'Electrical quote')}", "quantity": 1, "unit_price": float(quote.get("subtotal", 0.0))})
        if inspection:
            items.append({"description": f"Electrical inspection: {inspection.get('inspection_type', '')}", "quantity": 1, "unit_price": float(inspection.get("fee", 0.0))})
        if maintenance_plan:
            items.append({"description": f"Maintenance plan: {maintenance_plan.get('plan', '')} ({maintenance_plan.get('months', 1)} months)", "quantity": 1, "unit_price": float(maintenance_plan.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Electrical service callout", "quantity": 1, "unit_price": float(company.get("callout_fee", 120.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"eli2_{secrets.token_hex(4)}", "invoice_number": f"INV-ELC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "company_name": company.get("name"), "line_items": items, "subtotal": subtotal,
            "discount_percent": extra_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2), "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()), "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Cash", "Bank Transfer", "Apple Pay"]), "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Job completed", "Inspection included", "Maintenance plan included"]),
        }
        return self._merge_overrides(record, overrides)
