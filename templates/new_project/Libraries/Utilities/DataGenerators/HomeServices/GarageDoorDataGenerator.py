import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GarageDoorDataGenerator:
    """
    Robot Framework library for garage-door test data: companies, technicians,
    customers, garage door units, inspections, quotes, installation jobs,
    repair orders, warranties and invoices.

    Generators are dynamic, derive quote and job totals from door dimensions and
    material pricing, calculate warranty dates and accept optional explicit
    arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Garage Door Company | city=Riyadh |
    | ${door}= | Generate Garage Door Unit | door_type=Sectional |
    | ${quote}= | Generate Garage Door Quote | door=${door} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DOOR_TYPES = ["Sectional", "Roll-Up", "Tilt-Up", "Side-Hinged", "Sliding", "Swing", "Automatic", "Fire-Rated", "Industrial High-Speed"]
    MATERIALS = ["Steel", "Aluminum", "Wood", "Fiberglass", "Insulated Panel", "Glass", "Composite", "PVC"]
    OPENERS = ["Belt Drive", "Chain Drive", "Screw Drive", "Wall Mount", "Side Mount", "Jackshaft", "Manual"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["SafeDoor Garage", "AutoGate Solutions", "Gulf Garage Doors", "ProGate", "Al Noor Doors", "Swift Door Works", "Premier Garage", "Desert Gate"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GarageDoorDataGenerator.FIRST_NAMES)} {random.choice(GarageDoorDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Garage Door Types")
    def get_garage_door_types(self):
        """Returns supported garage door types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Garage Door Types |
        """
        return list(self.DOOR_TYPES)

    @keyword("Get Garage Door Materials")
    def get_garage_door_materials(self):
        """Returns supported garage door materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Garage Door Materials |
        """
        return list(self.MATERIALS)

    @keyword("Generate Garage Door Company")
    def generate_garage_door_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a garage-door company with technicians, services, door types, warranties and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``door_types``, ``materials_offered``, ``opener_brands``, ``technicians_count``, ``crews_count``, ``licensed``, ``license_number``, ``license_expiry``, ``insured``, ``insurance_limit_sar``, ``emergency_service``, ``same_day_service``, ``free_quote``, ``smart_opener``, ``custom_doors``, ``commercial_doors``, ``repair_service``, ``workmanship_warranty_years``, ``motor_warranty_years``, ``service_radius_km``, ``inspection_price``, ``callout_fee``, ``hourly_rate``, ``price_per_sqm_from``, ``price_per_sqm_to``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"gdco_{secrets.token_hex(4)}",
            "company_code": f"GDC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@garagedoor.example.sa",
            "website": f"https://www.garagedoor_{secrets.token_hex(2)}.example.sa",
            "door_types": random.sample(self.DOOR_TYPES, k=random.randint(4, 7)),
            "materials_offered": random.sample(self.MATERIALS, k=random.randint(4, 7)),
            "opener_brands": random.sample(["LiftMaster", "Chamberlain", "Craftsman", "Genie", "Sommer", "Marantec", "Hormann"], k=random.randint(2, 5)),
            "technicians_count": random.randint(2, 40),
            "crews_count": random.randint(1, 14),
            "licensed": True,
            "license_number": f"MUN-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True,
            "insurance_limit_sar": random.choice([1000000, 2000000, 5000000, 10000000]),
            "emergency_service": random.choice([True, True, False]),
            "same_day_service": random.choice([True, True, False]),
            "free_quote": random.choice([True, True, False]),
            "smart_opener": random.choice([True, True, False]),
            "custom_doors": random.choice([True, True, False]),
            "commercial_doors": random.choice([True, True, False]),
            "repair_service": True,
            "workmanship_warranty_years": random.choice([1, 2, 5, 10]),
            "motor_warranty_years": random.choice([2, 3, 5, 10]),
            "service_radius_km": random.randint(10, 160),
            "inspection_price": round(random.uniform(150, 450), 2),
            "callout_fee": round(random.uniform(80, 250), 2),
            "hourly_rate": round(random.uniform(100, 320), 2),
            "price_per_sqm_from": round(random.uniform(250, 600), 2),
            "price_per_sqm_to": round(random.uniform(650, 1400), 2),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "07:00-22:00", "24/7"]),
            "staff_count": random.randint(5, 100),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "Same-day service", "Smart openers available", "Commercial doors", "10-year warranty"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Technician")
    def generate_garage_door_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a garage-door technician with specialty, certifications, experience, vehicle and rating.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``equipment``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``on_call``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Technician |
        """
        company = company or self.generate_garage_door_company()
        name = name or self._person()
        record = {
            "technician_id": f"gdtech_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@technician.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Sectional Doors", "Roll-Up Doors", "Opener Repair", "Spring Replacement", "Panel Replacement", "Smart Automation", "Commercial Doors", "Emergency Repair"]),
            "certifications": random.sample(["Electrical Safety", "Working at Height", "Door Installation", "Automation Systems", "First Aid", "Welding", "Forklift Operation"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 3)),
            "vehicle": random.choice(["Service Van", "Pickup", "Truck", "2 Service Vans"]),
            "equipment": random.sample(["Power tools", "Spring winding bars", "Torsion springs", "Smart opener kit", "Ladder", "Welding kit"], k=random.randint(2, 5)),
            "jobs_completed": random.randint(20, 2000),
            "hourly_rate": round(random.uniform(80, 260), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "on_call": random.choice([True, True, False]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_job", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Emergency specialist", "Smart home expert", "Commercial certified", "Fast responder"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Customer")
    def generate_garage_door_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a garage-door customer with property type, address, contact and preferred service times.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``garage_doors_count``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Customer |
        """
        company = company or self.generate_garage_door_company()
        name = name or self._person()
        record = {
            "customer_id": f"gdcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(["Villa", "Apartment Building", "Office", "Warehouse", "School", "Hospital", "Mosque", "Factory", "Farmhouse"]),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "buildings_count": random.randint(1, 4),
            "garage_doors_count": random.randint(1, 8),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Parking available"]),
            "loyalty_points": random.randint(0, 900),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Needs annual reminder", "Commercial contract"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Unit")
    def generate_garage_door_unit(self, company=None, customer=None, door_type=None, material=None, width_m=None, height_m=None, status=None, overrides=None):
        """Generates a garage door unit with type, material, dimensions, opener, age and condition.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``door_type`` (default ``None``): Optional door type override; a realistic value is chosen when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``width_m`` (default ``None``): Optional width m value; the default or a generated value is used when omitted.
        - ``height_m`` (default ``None``): Optional height m value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``door_id``, ``door_code``, ``company_id``, ``customer_id``, ``customer_name``, ``building_type``, ``door_type``, ``material``, ``width_m``, ``height_m``, ``area_sqm``, ``color``, ``panel_design``, ``insulated``, ``opener_type``, ``opener_motor``, ``smart_control``, ``remote_controls``, ``safety_sensors``, ``windows_count``, ``installed_year``, ``age_years``, ``last_service_date``, ``condition``, ``noise_level``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Unit |
        """
        company = company or self.generate_garage_door_company()
        customer = customer or self.generate_garage_door_customer(company=company)
        door_type = door_type or random.choice(company.get("door_types", self.DOOR_TYPES))
        material = material or random.choice(company.get("materials_offered", self.MATERIALS))
        width = float(width_m) if width_m is not None else round(random.uniform(2.4, 6.0), 2)
        height = float(height_m) if height_m is not None else round(random.uniform(2.0, 4.0), 2)
        area = round(width * height, 2)
        installed_year = self._now().year - random.randint(0, 20)
        record = {
            "door_id": f"gdu_{secrets.token_hex(4)}",
            "door_code": f"DOOR-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "building_type": customer.get("property_type"),
            "door_type": door_type,
            "material": material,
            "width_m": width,
            "height_m": height,
            "area_sqm": area,
            "color": random.choice(["White", "Charcoal", "Bronze", "Wood Grain", "Silver", "Black", "Cream", "RAL Custom"]),
            "panel_design": random.choice(["Flush", "Raised Panel", "Carriage", "Glass Vision", "Ribbed", "Full View", "Custom"]),
            "insulated": random.choice([True, True, False]),
            "opener_type": random.choice(company.get("opener_brands", ["LiftMaster", "Chamberlain"])),
            "opener_motor": random.choice(["Belt Drive", "Chain Drive", "Screw Drive", "Wall Mount", "Manual"]),
            "smart_control": random.choice([True, True, False]),
            "remote_controls": random.randint(1, 4),
            "safety_sensors": random.choice([True, True, True, False]),
            "windows_count": random.randint(0, 8),
            "installed_year": installed_year,
            "age_years": max(0, self._now().year - installed_year),
            "last_service_date": self._date_from_days(-random.randint(30, 700)).isoformat(),
            "condition": random.choice(["Excellent", "Good", "Good", "Fair", "Poor", "Damaged"]),
            "noise_level": random.choice(["Quiet", "Normal", "Noisy"]),
            "company": company,
            "customer": customer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["working", "working", "working", "needs_service", "jammed", "damaged", "replaced"]),
            "notes": random.choice(["", "Annual service due", "Remote battery low", "Smart opener installed", "Noisy rollers"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Inspection")
    def generate_garage_door_inspection(self, company=None, door=None, technician=None, inspection_date=None, status=None, overrides=None):
        """Generates an inspection with safety checks, score, findings, result, repair estimate and next date.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``door`` (default ``None``): Optional door value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``door_id``, ``door_code``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``findings_count``, ``findings``, ``safety_sensors_ok``, ``balance_test_passed``, ``auto_reverse_passed``, ``score``, ``result``, ``repair_estimate``, ``recommended_action``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``company``, ``door``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Inspection |
        """
        company = company or self.generate_garage_door_company()
        door = door or self.generate_garage_door_unit(company=company)
        technician = technician or self.generate_garage_door_technician(company=company)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        findings = random.randint(0, 6)
        score = max(0, 100 - findings * random.randint(5, 12))
        estimate = round(random.uniform(150, 1800), 2) if findings else 0.0
        record = {
            "inspection_id": f"gdinsp_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "door_id": door.get("door_id"),
            "door_code": door.get("door_code"),
            "customer_id": door.get("customer_id"),
            "customer_name": door.get("customer_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Routine", "Pre-purchase", "Safety Check", "Post-repair", "Warranty", "Annual"]),
            "findings_count": findings,
            "findings": random.sample(["Worn rollers", "Loose spring", "Damaged seal", "Misaligned track", "Weak opener", "Broken sensor", "Dented panel", "Noisy chain"], k=min(findings, 8)),
            "safety_sensors_ok": random.choice([True, True, False]),
            "balance_test_passed": random.choice([True, True, False]),
            "auto_reverse_passed": random.choice([True, True, True, False]),
            "score": score,
            "result": "pass" if score >= 80 else ("conditional" if score >= 60 else "fail"),
            "repair_estimate": estimate,
            "recommended_action": "No action" if score >= 85 else random.choice(["Replace rollers", "Tighten spring", "Align track", "Replace seal", "Service opener", "Replace door"]),
            "photos_count": random.randint(2, 12),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "company": company,
            "door": door,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Report emailed", "Customer advised repair", "Door in good condition", "Photos attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Quote")
    def generate_garage_door_quote(self, company=None, customer=None, door=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a quote with door area, material, labor, removal, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``door`` (default ``None``): Optional door value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``door_id``, ``date``, ``valid_until``, ``service_type``, ``door_type``, ``material``, ``area_sqm``, ``price_per_sqm``, ``material_cost``, ``labor_cost``, ``opener_cost``, ``removal_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_days``, ``warranty_years``, ``approved``, ``company``, ``customer``, ``door``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Quote |
        """
        company = company or self.generate_garage_door_company()
        customer = customer or self.generate_garage_door_customer(company=company)
        door = door or self.generate_garage_door_unit(company=company, customer=customer)
        service_type = service_type or random.choice(["New Door Installation", "Door Replacement", "Opener Installation", "Repair", "Service", "Commercial Door"])
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        area = float(door.get("area_sqm", 10.0) or 10.0)
        rate = round(random.uniform(float(company.get("price_per_sqm_from", 250.0)), float(company.get("price_per_sqm_to", 1000.0))), 2)
        material_cost = round(area * rate, 2)
        labor_cost = round(random.uniform(350, 1800), 2)
        opener_cost = round(random.uniform(600, 2800), 2) if service_type in ("New Door Installation", "Door Replacement", "Opener Installation") else 0.0
        removal_cost = round(random.uniform(200, 800), 2) if service_type in ("New Door Installation", "Door Replacement") else 0.0
        subtotal = round(material_cost + labor_cost + opener_cost + removal_cost, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "quote_id": f"gdq_{secrets.token_hex(4)}",
            "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "door_id": door.get("door_id"),
            "date": day.isoformat(),
            "valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "service_type": service_type,
            "door_type": door.get("door_type"),
            "material": door.get("material"),
            "area_sqm": area,
            "price_per_sqm": rate,
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "opener_cost": opener_cost,
            "removal_cost": removal_cost,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "estimated_days": random.choice([1, 2, 3, 5, 7]),
            "warranty_years": int(company.get("workmanship_warranty_years", 5) or 5),
            "approved": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "door": door,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Includes warranty", "Opener included", "Work starts after approval", "Valid for 14 days"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Installation Job")
    def generate_garage_door_installation_job(self, company=None, door=None, technician=None, service_date=None, days=None, status=None, overrides=None):
        """Generates an installation job with technician, schedule, duration, costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``door`` (default ``None``): Optional door value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``door_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``job_type``, ``date``, ``start_time``, ``duration_days``, ``door_type``, ``material``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``old_door_removed``, ``safety_test_done``, ``smart_opener_configured``, ``remotes_programmed``, ``photos_before``, ``photos_after``, ``quality_check_passed``, ``warranty_expiry``, ``company``, ``door``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Installation Job |
        """
        company = company or self.generate_garage_door_company()
        door = door or self.generate_garage_door_unit(company=company)
        technician = technician or self.generate_garage_door_technician(company=company)
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(0)
        duration = int(days) if days is not None else random.choice([1, 1, 2, 3])
        material_cost = round(random.uniform(2500, 9000), 2)
        labor_cost = round(float(technician.get("hourly_rate", 160.0)) * 8 * duration, 2)
        subtotal = round(material_cost + labor_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "job_id": f"gdjob_{secrets.token_hex(4)}",
            "job_code": f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "door_id": door.get("door_id"),
            "customer_id": door.get("customer_id"),
            "customer_name": door.get("customer_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "job_type": random.choice(["New Installation", "Door Replacement", "Opener Installation", "Panel Replacement"]),
            "date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "13:00"]),
            "duration_days": duration,
            "door_type": door.get("door_type"),
            "material": door.get("material"),
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "old_door_removed": random.choice([True, True, False]),
            "safety_test_done": True,
            "smart_opener_configured": random.choice([True, True, False]),
            "remotes_programmed": random.randint(1, 4),
            "photos_before": random.randint(1, 6),
            "photos_after": random.randint(1, 6),
            "quality_check_passed": random.choice([True, True, False]),
            "warranty_expiry": (day + timedelta(days=365 * int(company.get("workmanship_warranty_years", 5) or 5))).isoformat(),
            "company": company,
            "door": door,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Work completed ahead of schedule", "Customer satisfied", "Warranty registered", "Final inspection passed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Repair Order")
    def generate_garage_door_repair_order(self, company=None, door=None, technician=None, repair_date=None, issue=None, hours=None, status=None, overrides=None):
        """Generates a repair order with issue, parts, labor, callout, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``door`` (default ``None``): Optional door value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``repair_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_code``, ``company_id``, ``door_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``issue``, ``emergency``, ``parts_cost``, ``labor_cost``, ``callout_fee``, ``duration_hours``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``parts_used``, ``door_working_after``, ``follow_up_needed``, ``company``, ``door``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Repair Order |
        """
        company = company or self.generate_garage_door_company()
        door = door or self.generate_garage_door_unit(company=company)
        technician = technician or self.generate_garage_door_technician(company=company)
        day = date.fromisoformat(str(repair_date)) if repair_date else self._date_from_days(0)
        issue = issue or random.choice(["Broken spring", "Door off track", "Opener not working", "Remote not responding", "Broken roller", "Dented panel", "Sensor fault", "Loud noise"])
        duration = float(hours) if hours is not None else random.choice([1, 1.5, 2, 3, 4])
        parts_cost = round(random.uniform(80, 1600), 2)
        labor_cost = round(float(technician.get("hourly_rate", 160.0)) * duration, 2)
        callout = float(company.get("callout_fee", 120.0))
        subtotal = round(parts_cost + labor_cost + callout, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "repair_id": f"gdrep_{secrets.token_hex(4)}",
            "repair_code": f"REP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "door_id": door.get("door_id"),
            "customer_id": door.get("customer_id"),
            "customer_name": door.get("customer_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "issue": issue,
            "emergency": random.choice([True, False]),
            "parts_cost": parts_cost,
            "labor_cost": labor_cost,
            "callout_fee": callout,
            "duration_hours": duration,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "parts_used": random.sample(["Torsion spring", "Extension spring", "Roller set", "Bottom seal", "Safety sensor", "Remote control", "Gear kit", "Track bracket"], k=random.randint(1, 3)),
            "door_working_after": random.choice([True, True, True, False]),
            "follow_up_needed": random.choice([False, False, False, True]),
            "company": company,
            "door": door,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["requested", "scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Part replaced", "Door tested", "Customer advised service", "Emergency visit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Warranty")
    def generate_garage_door_warranty(self, company=None, door=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None):
        """Generates a warranty with coverage, exclusions, dates, claim state and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``door`` (default ``None``): Optional door value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``door_id``, ``job_id``, ``customer_id``, ``customer_name``, ``door_type``, ``material``, ``warranty_type``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_service_required``, ``claim_active``, ``claim_description``, ``company``, ``door``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Warranty |
        """
        company = company or self.generate_garage_door_company()
        door = door or self.generate_garage_door_unit(company=company)
        job = job or self.generate_garage_door_installation_job(company=company, door=door)
        years = int(warranty_years) if warranty_years is not None else int(company.get("workmanship_warranty_years", 5) or 5)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record = {
            "warranty_id": f"gdw_{secrets.token_hex(4)}",
            "warranty_number": f"WAR-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "door_id": door.get("door_id"),
            "job_id": job.get("job_id"),
            "customer_id": door.get("customer_id"),
            "customer_name": door.get("customer_name"),
            "door_type": door.get("door_type"),
            "material": door.get("material"),
            "warranty_type": random.choice(["Workmanship", "Manufacturer", "Opener Motor", "Workmanship + Motor"]),
            "warranty_years": years,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=365 * years)).isoformat(),
            "coverage": random.sample(["Labor", "Material", "Springs", "Rollers", "Opener motor", "Tracks", "Remote controls", "Emergency response"], k=random.randint(2, 4)),
            "exclusions": random.sample(["Acts of God", "Unauthorized modifications", "Lack of maintenance", "Impact damage", "Storm damage"], k=random.randint(1, 3)),
            "transferable": random.choice([True, True, False]),
            "annual_service_required": random.choice([True, True, False]),
            "claim_active": random.choice([False, False, True]),
            "claim_description": random.choice(["None", "Opener failed", "Spring broke", "Remote not working", None]),
            "company": company,
            "door": door,
            "job": job,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "claim_open", "expired", "void"]),
            "notes": random.choice(["", "Register on company portal", "Annual maintenance advised", "Coverage valid nationwide", "Keep receipt safe"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Garage Door Invoice")
    def generate_garage_door_invoice(self, company=None, quote=None, job=None, repair_order=None, inspection_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled garage-door invoice from quotes, jobs, repairs and inspection fees.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``repair_order`` (default ``None``): Optional repair order value; the default or a generated value is used when omitted.
        - ``inspection_fee`` (default ``None``): Optional inspection fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garage Door Invoice |
        """
        company = company or self.generate_garage_door_company()
        items = []
        if quote:
            items.append({"description": f"{quote.get('service_type', 'Garage door service')} ({quote.get('area_sqm', 0)} sqm)", "quantity": 1, "unit_price": float(quote.get("subtotal", 0.0))})
        if job:
            items.append({"description": f"Installation job {job.get('job_code', '')}", "quantity": 1, "unit_price": float(job.get("subtotal", 0.0))})
        if repair_order:
            items.append({"description": f"Repair: {repair_order.get('issue', '')}", "quantity": 1, "unit_price": float(repair_order.get("subtotal", 0.0))})
        if inspection_fee is not None:
            items.append({"description": "Garage door inspection", "quantity": 1, "unit_price": float(inspection_fee)})
        if not items:
            items.append({"description": "Garage door service", "quantity": 1, "unit_price": float(company.get("inspection_price", 250.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"gdi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-GDC-{random.randint(100000, 999999)}",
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
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Cash", "Bank Transfer", "Apple Pay"]),
            "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Work completed", "Warranty included", "Parts included"]),
        }
        return self._merge_overrides(record, overrides)
