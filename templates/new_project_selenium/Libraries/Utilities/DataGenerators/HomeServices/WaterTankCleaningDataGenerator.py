import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WaterTankCleaningDataGenerator:
    """
    Robot Framework library for water-tank cleaning test data: companies,
    technicians, customers, tanks, inspections, cleaning services,
    disinfections, water test reports, maintenance plans and invoices.

    Generators are dynamic, derive cleaning intervals, test results and totals
    from tank records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Water Tank Cleaning Company | city=Riyadh |
    | ${tank}= | Generate Water Tank | capacity_liters=5000 |
    | ${service}= | Generate Water Tank Cleaning Service | hours=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TANK_TYPES = ["Underground Concrete", "Roof Fiberglass", "Stainless Steel", "Plastic", "Elevated Concrete", "Water Well Tank", "Commercial Reserve", "Fire Water Tank"]
    SERVICE_TYPES = ["Inspection", "Drain and Clean", "Disinfection", "Repair", "Leak Sealing", "Pump Service", "Full Maintenance", "Emergency Cleaning"]
    TEST_TYPES = ["Bacteriological", "Chemical", "Physical", "Full Water Quality", "Chlorine Residual", "Post-Disinfection"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Old Town"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Clean Water Tanks", "Pure Tank Services", "Aqua Clean", "Desert Water Care", "Safe Water Co", "Tank Masters", "Blue Tank", "Fresh Water Services"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WaterTankCleaningDataGenerator.FIRST_NAMES)} {random.choice(WaterTankCleaningDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Water Tank Types")
    def get_water_tank_types(self):
        """Returns supported water tank types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Tank Types |
        """
        return list(self.TANK_TYPES)

    @keyword("Get Water Tank Service Types")
    def get_water_tank_service_types(self):
        """Returns supported water tank service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Tank Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Generate Water Tank Cleaning Company")
    def generate_water_tank_cleaning_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a water-tank cleaning company with crews, vans, services, licenses and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``service_types``, ``tank_types_serviced``, ``technicians_count``, ``vans_count``, ``water_truck_liters``, ``vacuum_pump``, ``steam_cleaning``, ``disinfection_service``, ``water_testing``, ``emergency_service``, ``license_number``, ``license_expiry``, ``municipal_permit``, ``cleaning_price_from``, ``inspection_price``, ``disinfection_price_per_1000l``, ``water_test_price``, ``emergency_fee``, ``service_radius_km``, ``working_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Cleaning Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"wtc_{secrets.token_hex(4)}",
            "company_code": f"WTC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Old Town Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@watertank.example.sa",
            "website": f"https://www.watertank_{secrets.token_hex(2)}.example.sa",
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(5, 8)),
            "tank_types_serviced": random.sample(self.TANK_TYPES, k=random.randint(5, 8)),
            "technicians_count": random.randint(2, 40),
            "vans_count": random.randint(1, 15),
            "water_truck_liters": random.choice([5000, 10000, 15000, 20000, 30000]),
            "vacuum_pump": random.choice([True, True, False]),
            "steam_cleaning": random.choice([True, True, False]),
            "disinfection_service": True,
            "water_testing": random.choice([True, True, False]),
            "emergency_service": random.choice([True, True, False]),
            "license_number": f"ENV-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "municipal_permit": random.choice([True, True, False]),
            "cleaning_price_from": round(random.uniform(200, 600), 2),
            "inspection_price": round(random.uniform(120, 350), 2),
            "disinfection_price_per_1000l": round(random.uniform(10, 35), 2),
            "water_test_price": round(random.uniform(100, 450), 2),
            "emergency_fee": round(random.uniform(100, 400), 2),
            "service_radius_km": random.randint(10, 120),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "06:00-21:00", "24/7"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1600),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "Certified technicians", "Water testing available", "Same-day service", "Residential and commercial"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Technician")
    def generate_water_tank_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a water-tank technician with certifications, specialty, shift and experience.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``phone``, ``email``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``van_number``, ``services_completed``, ``languages``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Technician |
        """
        company = company or self.generate_water_tank_cleaning_company()
        name = name or self._person()
        record = {
            "technician_id": f"wtt_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@wttank.example.sa",
            "specialty": specialty or random.choice(["Tank Cleaning", "Disinfection", "Confined Space", "Pump Service", "Leak Detection", "Water Testing", "Inspection"]),
            "certifications": random.sample(["Confined Space Entry", "Water Safety", "Disinfection Technician", "First Aid", "Pump Maintenance", "Electrical Safety", "Hazmat"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "shift": random.choice(["Day", "Morning", "Evening", "Rotating", "On-call"]),
            "van_number": f"VAN-{random.randint(1, 30):02d}",
            "services_completed": random.randint(20, 3500),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Confined space certified", "Senior technician", "Night emergency", "Water testing trained"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Customer")
    def generate_water_tank_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a water-tank customer with property type, address, contact and service plan.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``tanks_count``, ``residents_count``, ``service_plan``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Customer |
        """
        company = company or self.generate_water_tank_cleaning_company()
        name = name or self._person()
        record = {
            "customer_id": f"wtcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(["Villa", "Apartment Building", "Farm", "Restaurant", "Hotel", "School", "Mosque", "Commercial", "Factory"]),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Farm Road', 'North Street'])}",
            "tanks_count": random.choice([1, 1, 1, 2, 3, 4]),
            "residents_count": random.randint(2, 200),
            "service_plan": random.choice(["None", "Annual", "Every 6 months", "Quarterly", "Commercial Contract"]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Roof access via stair", "Gate code provided", "Call on arrival", "Security desk"]),
            "loyalty_points": random.randint(0, 800),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Needs annual reminder", "Commercial contract"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank")
    def generate_water_tank(self, company=None, customer=None, tank_type=None, capacity_liters=None, status=None, overrides=None):
        """Generates a water tank with type, capacity, install age, cleaning dates, condition and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tank_type`` (default ``None``): Optional tank type override; a realistic value is chosen when omitted.
        - ``capacity_liters`` (default ``None``): Optional bin capacity in litres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tank_id``, ``tank_code``, ``company_id``, ``customer_id``, ``customer_name``, ``property_type``, ``tank_type``, ``capacity_liters``, ``capacity_m3``, ``install_date``, ``age_years``, ``location``, ``material``, ``has_cover``, ``has_overflow``, ``has_inlet_filter``, ``has_level_indicator``, ``last_cleaned_date``, ``cleaning_interval_days``, ``next_cleaning_due_date``, ``days_until_due``, ``last_inspection_date``, ``condition``, ``sediment_level_percent``, ``water_clarity``, ``company``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank |
        """
        company = company or self.generate_water_tank_cleaning_company()
        customer = customer or self.generate_water_tank_customer(company=company)
        tank_type = tank_type or random.choice(company.get("tank_types_serviced", self.TANK_TYPES))
        capacity = int(capacity_liters) if capacity_liters is not None else random.choice([500, 1000, 2000, 5000, 10000, 20000, 50000, 100000])
        installed = self._now().date() - timedelta(days=random.randint(180, 7000))
        last_cleaned = self._now().date() - timedelta(days=random.randint(30, 500))
        interval = random.choice([180, 365])
        record = {
            "tank_id": f"wttank_{secrets.token_hex(4)}",
            "tank_code": f"TNK-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "property_type": customer.get("property_type"),
            "tank_type": tank_type,
            "capacity_liters": capacity,
            "capacity_m3": round(capacity / 1000.0, 2),
            "install_date": installed.isoformat(),
            "age_years": round((self._now().date() - installed).days / 365.0, 1),
            "location": random.choice(["Roof", "Underground", "Ground level", "Basement", "Yard", "Tower"]),
            "material": tank_type,
            "has_cover": random.choice([True, True, False]),
            "has_overflow": random.choice([True, True, False]),
            "has_inlet_filter": random.choice([True, False]),
            "has_level_indicator": random.choice([True, False]),
            "last_cleaned_date": last_cleaned.isoformat(),
            "cleaning_interval_days": interval,
            "next_cleaning_due_date": (last_cleaned + timedelta(days=interval)).isoformat(),
            "days_until_due": ((last_cleaned + timedelta(days=interval)) - self._now().date()).days,
            "last_inspection_date": (last_cleaned + timedelta(days=random.randint(0, 30))).isoformat(),
            "condition": random.choice(["Good", "Good", "Fair", "Needs cleaning", "Damaged"]),
            "sediment_level_percent": random.randint(5, 60),
            "water_clarity": random.choice(["Clear", "Clear", "Slightly cloudy", "Cloudy"]),
            "company": company,
            "customer": customer,
            "status": status or random.choice(["active", "active", "active", "due_soon", "overdue", "needs_cleaning", "inactive"]),
            "notes": random.choice(["", "Roof access needed", "Cover missing", "Recent installation", "Commercial usage"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Inspection")
    def generate_water_tank_inspection(self, company=None, tank=None, technician=None, inspection_date=None, status=None, overrides=None):
        """Generates a tank inspection with score, findings, contamination level, result and next due date.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``tank`` (default ``None``): Optional existing water tank record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``tank_id``, ``tank_code``, ``customer_id``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``findings_count``, ``findings``, ``contamination_level``, ``cover_secure``, ``screens_intact``, ``leaks_detected``, ``score``, ``result``, ``recommended_action``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``company``, ``tank``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Inspection |
        """
        company = company or self.generate_water_tank_cleaning_company()
        tank = tank or self.generate_water_tank(company=company)
        technician = technician or self.generate_water_tank_technician(company=company, specialty="Inspection")
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        findings = random.randint(0, 6)
        score = max(0, 100 - findings * random.randint(5, 12))
        record = {
            "inspection_id": f"wti_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "customer_id": tank.get("customer_id"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Routine", "Pre-cleaning", "Post-cleaning", "Annual", "Complaint", "Real Estate"]),
            "findings_count": findings,
            "findings": random.sample(["Sediment buildup", "Missing cover", "Cracked wall", "Rust", "Algae growth", "Loose inlet pipe", "Overflow issue", "Insects", "Odour"], k=min(findings, 8)),
            "contamination_level": random.choice(["None", "Low", "Low", "Medium", "High"]),
            "cover_secure": random.choice([True, True, False]),
            "screens_intact": random.choice([True, True, False]),
            "leaks_detected": random.choice([False, False, False, True]),
            "score": score,
            "result": "pass" if score >= 80 else ("conditional" if score >= 60 else "fail"),
            "recommended_action": "No action" if score >= 85 else random.choice(["Clean tank", "Repair crack", "Replace cover", "Disinfect tank", "Pump service"]),
            "photos_count": random.randint(2, 18),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "company": company,
            "tank": tank,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Cleaning recommended", "Report emailed", "Tank in good condition", "Re-inspection advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Cleaning Service")
    def generate_water_tank_cleaning_service(self, company=None, tank=None, technician=None, service_type=None, service_date=None, hours=None, status=None, overrides=None):
        """Generates a cleaning service with duration, water use, labor, disinfectant, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``tank`` (default ``None``): Optional existing water tank record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``service_id``, ``service_code``, ``company_id``, ``tank_id``, ``tank_code``, ``customer_id``, ``technician_id``, ``technician_name``, ``service_type``, ``date``, ``arrival_window``, ``hours``, ``base_price``, ``labor_rate``, ``labor_cost``, ``disinfectant_cost``, ``emergency_fee``, ``water_used_liters``, ``sediment_removed_kg``, ``scrubbed_walls``, ``vacuumed_sludge``, ``disinfected``, ``post_clean_photos``, ``next_clean_due_date``, ``subtotal``, ``vat_amount``, ``total``, ``company``, ``tank``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Cleaning Service |
        """
        company = company or self.generate_water_tank_cleaning_company()
        tank = tank or self.generate_water_tank(company=company)
        technician = technician or self.generate_water_tank_technician(company=company, specialty="Tank Cleaning")
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else round(random.uniform(1.0, 6.0), 1)
        base = float(company.get("cleaning_price_from", 350.0))
        emergency = service_type == "Emergency Cleaning"
        callout = float(company.get("emergency_fee", 250.0)) if emergency else 0.0
        labor_rate = round(random.uniform(100, 280), 2)
        disinfectant_cost = round(random.uniform(30, 350), 2)
        water_liters = random.randint(500, max(500, int(tank.get("capacity_liters", 5000) or 5000) * 2))
        subtotal = round(base + duration * labor_rate + disinfectant_cost + callout, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "service_id": f"wts_{secrets.token_hex(4)}",
            "service_code": f"CLEAN-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "customer_id": tank.get("customer_id"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "service_type": service_type,
            "date": day.isoformat(),
            "arrival_window": random.choice(["08:00-10:00", "10:00-12:00", "13:00-15:00", "15:00-17:00", "18:00-20:00"]),
            "hours": duration,
            "base_price": base,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "disinfectant_cost": disinfectant_cost,
            "emergency_fee": callout,
            "water_used_liters": water_liters,
            "sediment_removed_kg": round(random.uniform(1, 60), 1),
            "scrubbed_walls": True,
            "vacuumed_sludge": random.choice([True, True, False]),
            "disinfected": random.choice([False, False, True]),
            "post_clean_photos": random.randint(2, 12),
            "next_clean_due_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "company": company,
            "tank": tank,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "dispatched", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Tank drained and scrubbed", "Customer satisfied", "Cover resealed", "Follow-up disinfection advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Disinfection")
    def generate_water_tank_disinfection(self, company=None, tank=None, technician=None, disinfection_date=None, status=None, overrides=None):
        """Generates a tank disinfection with chlorine dose, contact time, flush volume, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``tank`` (default ``None``): Optional existing water tank record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``disinfection_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``disinfection_id``, ``disinfection_code``, ``company_id``, ``tank_id``, ``tank_code``, ``customer_id``, ``technician_id``, ``technician_name``, ``date``, ``method``, ``chlorine_ppm``, ``chlorine_dose_liters``, ``contact_time_hours``, ``flush_water_liters``, ``ph_after``, ``residual_chlorine_ppm``, ``test_strip_used``, ``tank_rinsed``, ``water_test_required``, ``next_disinfection_date``, ``labor_cost``, ``material_cost``, ``subtotal``, ``vat_amount``, ``total``, ``company``, ``tank``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Disinfection |
        """
        company = company or self.generate_water_tank_cleaning_company()
        tank = tank or self.generate_water_tank(company=company)
        technician = technician or self.generate_water_tank_technician(company=company, specialty="Disinfection")
        day = date.fromisoformat(str(disinfection_date)) if disinfection_date else self._date_from_days(0)
        capacity = int(tank.get("capacity_liters", 5000) or 5000)
        chlorine = random.choice([0.5, 1.0, 1.5, 2.0, 5.0])
        contact = random.choice([1, 2, 4, 6, 12, 24])
        disinfectant_liters = round(capacity / 1000.0 * chlorine * 0.1, 2)
        labor = round(random.uniform(100, 350), 2)
        material = round(float(company.get("disinfection_price_per_1000l", 20.0)) * capacity / 1000.0, 2)
        subtotal = round(labor + material, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "disinfection_id": f"wtd_{secrets.token_hex(4)}",
            "disinfection_code": f"DIS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "customer_id": tank.get("customer_id"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "method": random.choice(["Chlorination", "UV", "Ozone", "Hydrogen Peroxide", "Thermal"]),
            "chlorine_ppm": chlorine,
            "chlorine_dose_liters": disinfectant_liters,
            "contact_time_hours": contact,
            "flush_water_liters": random.randint(capacity, capacity * 3),
            "ph_after": round(random.uniform(6.8, 7.8), 2),
            "residual_chlorine_ppm": round(random.uniform(0.2, 1.2), 2),
            "test_strip_used": True,
            "tank_rinsed": True,
            "water_test_required": random.choice([True, True, False]),
            "next_disinfection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "labor_cost": labor,
            "material_cost": material,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "company": company,
            "tank": tank,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Contact time completed", "Tank flushed", "Water test booked", "Safe for use"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Test Report")
    def generate_water_tank_test_report(self, company=None, tank=None, sample_date=None, test_type=None, status=None, overrides=None):
        """Generates a water test report with chemical, physical and bacteriological results and pass/fail.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``tank`` (default ``None``): Optional existing water tank record to link or reuse.
        - ``sample_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``test_type`` (default ``None``): Optional driving test type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``company_id``, ``tank_id``, ``tank_code``, ``customer_id``, ``date``, ``test_type``, ``sample_point``, ``sampled_by``, ``ph``, ``tds_mg_l``, ``turbidity_ntu``, ``chlorine_ppm``, ``hardness_mg_l``, ``nitrate_mg_l``, ``bacteria_count_cfu``, ``ecoli_detected``, ``color``, ``odour``, ``passed``, ``result``, ``recommended_action``, ``retest_date``, ``lab_name``, ``company``, ``tank``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Test Report |
        """
        company = company or self.generate_water_tank_cleaning_company()
        tank = tank or self.generate_water_tank(company=company)
        day = date.fromisoformat(str(sample_date)) if sample_date else self._date_from_days(0)
        test_type = test_type or random.choice(self.TEST_TYPES)
        ph = round(random.uniform(6.5, 8.5), 2)
        tds = random.randint(80, 900)
        turbidity = round(random.uniform(0.1, 6.0), 2)
        bacteria = random.randint(0, 50)
        chlorine = round(random.uniform(0.05, 0.8), 2)
        passed = 6.5 <= ph <= 8.5 and tds <= 500 and turbidity <= 5.0 and bacteria == 0 and chlorine >= 0.2
        record = {
            "report_id": f"wtr_{secrets.token_hex(4)}",
            "report_code": f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
            "customer_id": tank.get("customer_id"),
            "date": day.isoformat(),
            "test_type": test_type,
            "sample_point": random.choice(["Tank outlet", "Kitchen tap", "Roof tap", "Main supply", "Tank inlet"]),
            "sampled_by": self._person(),
            "ph": ph,
            "tds_mg_l": tds,
            "turbidity_ntu": turbidity,
            "chlorine_ppm": chlorine,
            "hardness_mg_l": random.randint(40, 400),
            "nitrate_mg_l": round(random.uniform(0.5, 45), 1),
            "bacteria_count_cfu": bacteria,
            "ecoli_detected": bacteria > 0 and random.choice([True, False]),
            "color": random.choice(["Clear", "Clear", "Slight yellow", "Cloudy"]),
            "odour": random.choice(["None", "None", "Chlorine", "Earthy"]),
            "passed": passed,
            "result": "pass" if passed else "fail",
            "recommended_action": "No action" if passed else random.choice(["Clean and disinfect", "Replace filter", "Adjust chlorination", "Retest water"]),
            "retest_date": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat() if not passed else None,
            "lab_name": random.choice(["Water Lab", "Saudi Env Lab", "Aqua Test", "Municipal Lab", "In-house Lab"]),
            "company": company,
            "tank": tank,
            "status": status or random.choice(["sampled", "in_analysis", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Within limits", "Retest required", "Lab certificate attached", "Disinfection recommended"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Maintenance Plan")
    def generate_water_tank_maintenance_plan(self, company=None, customer=None, tank=None, plan=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a tank maintenance plan with visits, fee, VAT, total, validity and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tank`` (default ``None``): Optional existing water tank record to link or reuse.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``company_id``, ``customer_id``, ``customer_name``, ``tank_id``, ``tank_code``, ``plan``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``vat_amount``, ``total``, ``visits_included``, ``visits_used``, ``visits_remaining``, ``draining_included``, ``disinfection_included``, ``water_test_included``, ``priority_service``, ``discount_percent``, ``auto_renew``, ``company``, ``customer``, ``tank``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Maintenance Plan |
        """
        company = company or self.generate_water_tank_cleaning_company()
        customer = customer or self.generate_water_tank_customer(company=company)
        tank = tank or self.generate_water_tank(company=company, customer=customer)
        plan = plan or random.choice(["Basic", "Standard", "Premium", "Commercial"])
        duration = int(months) if months is not None else random.choice([6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        monthly = {"Basic": 79.0, "Standard": 149.0, "Premium": 249.0, "Commercial": 599.0}.get(plan, 120.0)
        subtotal = round(monthly * duration, 2)
        visits = {"Basic": 1, "Standard": 2, "Premium": 4, "Commercial": 12}.get(plan, 1)
        vat = round(subtotal * 0.15, 2)
        record = {
            "plan_id": f"wtm_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "tank_id": tank.get("tank_id"),
            "tank_code": tank.get("tank_code"),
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
            "draining_included": plan != "Basic",
            "disinfection_included": plan in ("Standard", "Premium", "Commercial"),
            "water_test_included": plan in ("Premium", "Commercial"),
            "priority_service": plan in ("Premium", "Commercial"),
            "discount_percent": {"Basic": 5, "Standard": 10, "Premium": 15, "Commercial": 20}.get(plan, 5),
            "auto_renew": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "tank": tank,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Auto-renew enabled", "Priority customer", "Annual plan", "Includes water test"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Water Tank Cleaning Invoice")
    def generate_water_tank_cleaning_invoice(self, company=None, service=None, disinfection=None, maintenance_plan=None, test_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled water-tank invoice from cleaning, disinfection, plans and testing fees.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``disinfection`` (default ``None``): Optional disinfection value; the default or a generated value is used when omitted.
        - ``maintenance_plan`` (default ``None``): Optional maintenance plan value; the default or a generated value is used when omitted.
        - ``test_fee`` (default ``None``): Optional test fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``service``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Tank Cleaning Invoice |
        """
        company = company or self.generate_water_tank_cleaning_company()
        items = []
        if service:
            items.append({"description": f"{service.get('service_type', 'Tank cleaning')} ({service.get('hours', 1)} h)", "quantity": 1, "unit_price": float(service.get("base_price", 0.0)) + float(service.get("labor_cost", 0.0)) + float(service.get("disinfectant_cost", 0.0)) + float(service.get("emergency_fee", 0.0))})
        if disinfection:
            items.append({"description": f"Tank disinfection ({disinfection.get('method', 'Chlorination')})", "quantity": 1, "unit_price": float(disinfection.get("subtotal", 0.0))})
        if maintenance_plan:
            items.append({"description": f"{maintenance_plan.get('plan', '')} maintenance plan ({maintenance_plan.get('months', 1)} months)", "quantity": 1, "unit_price": float(maintenance_plan.get("subtotal", 0.0))})
        if test_fee is not None:
            items.append({"description": "Water quality lab test", "quantity": 1, "unit_price": float(test_fee)})
        if not items:
            items.append({"description": "Water tank cleaning service", "quantity": 1, "unit_price": float(company.get("cleaning_price_from", 350.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"wti_{secrets.token_hex(4)}",
            "invoice_number": f"INV-WTC-{random.randint(100000, 999999)}",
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
            "service": service,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Service completed", "Disinfection included", "Plan discount applied"]),
        }
        return self._merge_overrides(record, overrides)
