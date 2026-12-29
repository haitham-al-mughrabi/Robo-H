import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ChimneySweepDataGenerator:
    """
    Robot Framework library for chimney-sweep test data: companies, technicians,
    properties, inspections, sweep services, repairs, liner installations,
    subscriptions, safety certificates and invoices.

    Generators are dynamic, derive due dates, warranties and totals from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${company}= | Generate Chimney Sweep Company | city=Riyadh |
    | ${property}= | Generate Chimney Property | chimney_type=Brick |
    | ${service}= | Generate Chimney Sweep Service | hours=1.5 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CHIMNEY_TYPES = ["Brick", "Stone", "Metal", "Prefabricated", "Concrete Block", "Cement", "Stainless Steel", "Clay Lined"]
    SERVICE_TYPES = ["Standard Sweep", "Deep Clean", "Inspection", "Repair", "Liner Installation", "Bird Guard", "Waterproofing", "Cap Installation", "Creosote Removal", "Emergency Call"]
    LINER_TYPES = ["Stainless Steel Flexible", "Stainless Steel Rigid", "Clay Liner", "Cast-in-Place", "Aluminum", "Insulated Stainless"]
    SUBSCRIPTION_PLANS = {"Basic": 1, "Standard": 2, "Premium": 4}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "Taif", "Abha", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Old Town", "North District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Clean Sweep Co", "Chimney Care", "Flue Masters", "Desert Sweep", "Top Hat Chimney", "Safe Flue", "Home Hearth", "Soot Free"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ChimneySweepDataGenerator.FIRST_NAMES)} {random.choice(ChimneySweepDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Chimney Types")
    def get_chimney_types(self):
        """Returns supported chimney construction types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chimney Types |
        """
        return list(self.CHIMNEY_TYPES)

    @keyword("Get Chimney Sweep Service Types")
    def get_chimney_sweep_service_types(self):
        """Returns supported chimney sweep service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chimney Sweep Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Generate Chimney Sweep Company")
    def generate_chimney_sweep_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a chimney sweep company with crews, vans, services, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``service_types``, ``chimney_types_serviced``, ``technicians_count``, ``vans_count``, ``camera_inspection``, ``power_sweeping``, ``rotary_sweeping``, ``bird_guard_install``, ``waterproofing``, ``emergency_service``, ``license_number``, ``license_expiry``, ``insured``, ``standard_sweep_price``, ``deep_clean_price``, ``inspection_price``, ``emergency_fee``, ``service_radius_km``, ``working_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Sweep Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        vans = random.randint(1, 14)
        record = {
            "company_id": f"csc_{secrets.token_hex(4)}",
            "company_code": f"CHIM-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Old Town Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@chimneysweep.example.sa",
            "website": f"https://www.chimneysweep_{secrets.token_hex(2)}.example.sa",
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(5, 9)),
            "chimney_types_serviced": random.sample(self.CHIMNEY_TYPES, k=random.randint(4, 7)),
            "technicians_count": random.randint(2, 40),
            "vans_count": vans,
            "camera_inspection": random.choice([True, True, False]),
            "power_sweeping": random.choice([True, True, False]),
            "rotary_sweeping": random.choice([True, True, False]),
            "bird_guard_install": random.choice([True, True, False]),
            "waterproofing": random.choice([True, True, False]),
            "emergency_service": random.choice([True, True, False]),
            "license_number": f"MUN-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True,
            "standard_sweep_price": round(random.uniform(150, 450), 2),
            "deep_clean_price": round(random.uniform(280, 750), 2),
            "inspection_price": round(random.uniform(120, 380), 2),
            "emergency_fee": round(random.uniform(150, 500), 2),
            "service_radius_km": random.randint(10, 120),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "06:00-22:00", "24/7"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "Certified chimney sweeps", "Camera inspection available", "Same-day service", "Residential specialists"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Sweep Technician")
    def generate_chimney_sweep_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a chimney sweep technician with certifications, specialty, shift and experience.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``phone``, ``email``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``van_number``, ``sweeps_completed``, ``languages``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Sweep Technician |
        """
        company = company or self.generate_chimney_sweep_company()
        name = name or self._person()
        record = {
            "technician_id": f"cst_{secrets.token_hex(4)}",
            "technician_code": f"CST-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@sweep.example.sa",
            "specialty": specialty or random.choice(["Residential Sweeping", "Camera Inspection", "Liner Installation", "Brick Repair", "Bird Guard", "Waterproofing", "Emergency Calls"]),
            "certifications": random.sample(["Chimney Sweep Certification", "Confined Space", "Working at Height", "First Aid", "Gas Safety", "Fire Safety", "Rope Access"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "shift": random.choice(["Day", "Morning", "Evening", "Rotating", "On-call"]),
            "van_number": f"VAN-{random.randint(1, 30):02d}",
            "sweeps_completed": random.randint(20, 3500),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Senior technician", "Camera specialist", "Rope access", "Night emergency"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Property")
    def generate_chimney_property(self, company=None, owner_name=None, chimney_type=None, status=None, overrides=None):
        """Generates a property with chimney details, flue info, age, last sweep and next due date.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``chimney_type`` (default ``None``): Optional chimney type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``property_id``, ``property_code``, ``company_id``, ``owner_name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``chimney_type``, ``chimneys_count``, ``flue_material``, ``flue_diameter_cm``, ``chimney_height_m``, ``roof_type``, ``building_age_years``, ``has_cap``, ``has_bird_guard``, ``has_liner``, ``last_sweep_date``, ``sweep_interval_days``, ``next_sweep_due_date``, ``days_until_due``, ``smoke_issue``, ``water_leak``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Property |
        """
        company = company or self.generate_chimney_sweep_company()
        owner_name = owner_name or self._person()
        chimney_type = chimney_type or random.choice(company.get("chimney_types_serviced", self.CHIMNEY_TYPES))
        last_sweep = self._now().date() - timedelta(days=random.randint(60, 900))
        interval = random.choice([180, 365, 540])
        record = {
            "property_id": f"csp_{secrets.token_hex(4)}",
            "property_code": f"PROP-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "owner_name": owner_name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{owner_name.lower().replace(' ', '.')}_{random.randint(10, 99)}@property.example.sa",
            "property_type": random.choice(["Villa", "Townhouse", "Traditional House", "Restaurant", "Cafe", "Bakery", "Heritage Building", "Farmhouse"]),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Old Town Street', 'North Street'])}",
            "chimney_type": chimney_type,
            "chimneys_count": random.choice([1, 1, 1, 2, 3]),
            "flue_material": random.choice(["Stainless Steel", "Clay", "Concrete", "Cast Iron", "Brick", "Unknown"]),
            "flue_diameter_cm": random.choice([15, 18, 20, 25, 30, 35]),
            "chimney_height_m": round(random.uniform(3.0, 18.0), 1),
            "roof_type": random.choice(["Flat", "Pitched", "Tiled", "Metal", "Traditional"]),
            "building_age_years": random.randint(1, 80),
            "has_cap": random.choice([True, True, False]),
            "has_bird_guard": random.choice([True, False]),
            "has_liner": random.choice([True, False]),
            "last_sweep_date": last_sweep.isoformat(),
            "sweep_interval_days": interval,
            "next_sweep_due_date": (last_sweep + timedelta(days=interval)).isoformat(),
            "days_until_due": ((last_sweep + timedelta(days=interval)) - self._now().date()).days,
            "smoke_issue": random.choice([False, False, False, True]),
            "water_leak": random.choice([False, False, True]),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "due_soon", "overdue", "needs_repair", "inactive"]),
            "notes": random.choice(["", "Access via roof ladder", "Cap missing", "Needs liner check", "Repeat customer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Inspection")
    def generate_chimney_inspection(self, company=None, property=None, technician=None, inspection_date=None, status=None, overrides=None):
        """Generates a chimney inspection with score, findings, camera result, pass/fail and next due date.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``company_name``, ``property_id``, ``owner_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``camera_used``, ``findings_count``, ``findings``, ``creosote_level``, ``obstruction``, ``score``, ``result``, ``recommended_action``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``company``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Inspection |
        """
        company = company or self.generate_chimney_sweep_company()
        property = property or self.generate_chimney_property(company=company)
        technician = technician or self.generate_chimney_sweep_technician(company=company, specialty="Camera Inspection")
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        findings = random.randint(0, 5)
        score = max(0, 100 - findings * random.randint(6, 14))
        record = {
            "inspection_id": f"csi_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "property_id": property.get("property_id"),
            "owner_name": property.get("owner_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Real Estate Sale", "Post-repair", "Insurance", "Pre-season", "Complaint"]),
            "camera_used": random.choice([True, True, False]),
            "findings_count": findings,
            "findings": random.sample(["Soot buildup", "Creosote glaze", "Blocked flue", "Cracked flue tiles", "Missing cap", "Bird nest", "Water damage", "Mortar deterioration"], k=min(findings, 8)),
            "creosote_level": random.choice(["None", "Level 1", "Level 1", "Level 2", "Level 3"]),
            "obstruction": random.choice([False, False, False, True]),
            "score": score,
            "result": "pass" if score >= 80 else ("conditional" if score >= 60 else "fail"),
            "recommended_action": "Sweep and monitor" if score >= 80 else random.choice(["Deep clean", "Liner repair", "Rebuild crown", "Install cap", "Full relining"]),
            "photos_count": random.randint(2, 20),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365, 540]))).isoformat(),
            "company": company,
            "property": property,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Report emailed", "Camera video attached", "Recommend repair", "Safe for use"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Sweep Service")
    def generate_chimney_sweep_service(self, company=None, property=None, technician=None, service_type=None, service_date=None, hours=None, status=None, overrides=None):
        """Generates a sweep service visit with duration, labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``service_id``, ``service_code``, ``company_id``, ``company_name``, ``property_id``, ``owner_name``, ``technician_id``, ``technician_name``, ``service_type``, ``date``, ``arrival_window``, ``hours``, ``labor_rate``, ``labor_cost``, ``materials_cost``, ``call_fee``, ``subtotal``, ``vat_amount``, ``total``, ``soot_collected_kg``, ``creosote_level``, ``smoke_test_passed``, ``before_photos``, ``after_photos``, ``next_sweep_due_date``, ``company``, ``property``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Sweep Service |
        """
        company = company or self.generate_chimney_sweep_company()
        property = property or self.generate_chimney_property(company=company)
        technician = technician or self.generate_chimney_sweep_technician(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else round(random.uniform(1.0, 4.0), 1)
        labor_rate = round(random.uniform(120, 320), 2)
        materials = round(random.uniform(0, 350), 2)
        call_fee = float(company.get("emergency_fee", 250.0)) if service_type == "Emergency Call" else float(company.get("standard_sweep_price", 250.0)) if service_type == "Standard Sweep" else 0.0
        subtotal = round(duration * labor_rate + materials + call_fee, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "service_id": f"css_{secrets.token_hex(4)}",
            "service_code": f"SWEEP-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "property_id": property.get("property_id"),
            "owner_name": property.get("owner_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "service_type": service_type,
            "date": day.isoformat(),
            "arrival_window": random.choice(["08:00-10:00", "10:00-12:00", "13:00-15:00", "15:00-17:00", "18:00-20:00"]),
            "hours": duration,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "materials_cost": materials,
            "call_fee": call_fee,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "soot_collected_kg": round(random.uniform(0.5, 8.0), 2),
            "creosote_level": random.choice(["None", "Level 1", "Level 1", "Level 2", "Level 3"]),
            "smoke_test_passed": random.choice([True, True, False]),
            "before_photos": random.randint(1, 6),
            "after_photos": random.randint(1, 6),
            "next_sweep_due_date": (day + timedelta(days=int(property.get("sweep_interval_days", 365) or 365))).isoformat(),
            "company": company,
            "property": property,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "dispatched", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Hearth protected", "Customer satisfied", "Minor issue reported", "Reminder booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Repair")
    def generate_chimney_repair(self, company=None, property=None, technician=None, repair_type=None, start_date=None, status=None, overrides=None):
        """Generates a chimney repair job with materials, labor, cost, warranty and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``repair_type`` (default ``None``): Optional repair type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_code``, ``company_id``, ``property_id``, ``owner_name``, ``technician_id``, ``technician_name``, ``repair_type``, ``date``, ``duration_hours``, ``labor_cost``, ``materials_cost``, ``materials_used``, ``subtotal``, ``vat_amount``, ``total``, ``warranty_months``, ``warranty_expiry``, ``scaffolding_required``, ``permit_required``, ``photos_count``, ``company``, ``property``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Repair |
        """
        company = company or self.generate_chimney_sweep_company()
        property = property or self.generate_chimney_property(company=company)
        technician = technician or self.generate_chimney_sweep_technician(company=company, specialty="Brick Repair")
        repair_type = repair_type or random.choice(["Crown rebuild", "Flue tile repair", "Mortar repointing", "Cap replacement", "Bird guard installation", "Waterproof coating", "Chimney rebuild", "Lead flashing repair"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = round(random.uniform(2, 16), 1)
        labor = round(hours * random.uniform(140, 320), 2)
        materials = round(random.uniform(50, 2800), 2)
        subtotal = round(labor + materials, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "repair_id": f"csr_{secrets.token_hex(4)}",
            "repair_code": f"REP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "property_id": property.get("property_id"),
            "owner_name": property.get("owner_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "repair_type": repair_type,
            "date": day.isoformat(),
            "duration_hours": hours,
            "labor_cost": labor,
            "materials_cost": materials,
            "materials_used": random.sample(["Stainless cap", "Refractory mortar", "Flue tiles", "Waterproof sealant", "Bird guard mesh", "Lead flashing", "Crown mix"], k=random.randint(2, 5)),
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "warranty_months": random.choice([6, 12, 24, 36]),
            "warranty_expiry": (day + timedelta(days=30 * random.choice([6, 12, 24, 36]))).isoformat(),
            "scaffolding_required": random.choice([True, False]),
            "permit_required": repair_type in ("Chimney rebuild", "Chimney crown rebuild"),
            "photos_count": random.randint(1, 12),
            "company": company,
            "property": property,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["quoted", "scheduled", "in_progress", "completed", "completed", "warranty", "cancelled"]),
            "notes": random.choice(["", "Weatherproofed", "Customer approved quote", "Warranty issued", "Follow-up inspection advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Liner Installation")
    def generate_chimney_liner_installation(self, company=None, property=None, technician=None, liner_type=None, length_m=None, start_date=None, status=None, overrides=None):
        """Generates a chimney liner installation with type, length, materials, cost and warranty.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``liner_type`` (default ``None``): Optional liner type override; a realistic value is chosen when omitted.
        - ``length_m`` (default ``None``): Optional length m value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``liner_id``, ``installation_code``, ``company_id``, ``property_id``, ``owner_name``, ``technician_id``, ``technician_name``, ``liner_type``, ``length_m``, ``diameter_cm``, ``insulated``, ``material_per_m``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_amount``, ``total``, ``date``, ``installation_hours``, ``warranty_years``, ``warranty_expiry``, ``certificate_issued``, ``smoke_test_passed``, ``company``, ``property``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Liner Installation |
        """
        company = company or self.generate_chimney_sweep_company()
        property = property or self.generate_chimney_property(company=company)
        technician = technician or self.generate_chimney_sweep_technician(company=company, specialty="Liner Installation")
        liner_type = liner_type or random.choice(self.LINER_TYPES)
        length = float(length_m) if length_m is not None else round(random.uniform(4.0, 18.0), 1)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        material_per_m = round(random.uniform(80, 350), 2)
        material_cost = round(length * material_per_m, 2)
        labor = round(random.uniform(600, 4500), 2)
        subtotal = round(material_cost + labor, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "liner_id": f"csl_{secrets.token_hex(4)}",
            "installation_code": f"LINER-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "property_id": property.get("property_id"),
            "owner_name": property.get("owner_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "liner_type": liner_type,
            "length_m": length,
            "diameter_cm": random.choice([15, 18, 20, 25, 30]),
            "insulated": liner_type == "Insulated Stainless",
            "material_per_m": material_per_m,
            "material_cost": material_cost,
            "labor_cost": labor,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "date": day.isoformat(),
            "installation_hours": round(random.uniform(3, 14), 1),
            "warranty_years": random.choice([5, 10, 15, 20]),
            "warranty_expiry": (day + timedelta(days=365 * random.choice([5, 10, 15, 20]))).isoformat(),
            "certificate_issued": True,
            "smoke_test_passed": random.choice([True, True, False]),
            "company": company,
            "property": property,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["quoted", "scheduled", "in_progress", "completed", "completed", "certified", "cancelled"]),
            "notes": random.choice(["", "Liner certificate issued", "Old flue removed", "Smoke tested", "Warranty registered"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Sweep Subscription")
    def generate_chimney_sweep_subscription(self, company=None, property=None, plan=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a chimney maintenance subscription with plan, visits, fees, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_code``, ``company_id``, ``property_id``, ``owner_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``visits_included``, ``visits_used``, ``visits_remaining``, ``monthly_fee``, ``subtotal``, ``vat_amount``, ``total``, ``discount_percent``, ``priority_booking``, ``free_inspection``, ``emergency_discount``, ``company``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Sweep Subscription |
        """
        company = company or self.generate_chimney_sweep_company()
        property = property or self.generate_chimney_property(company=company)
        plan = plan if plan in self.SUBSCRIPTION_PLANS else random.choice(list(self.SUBSCRIPTION_PLANS.keys()))
        duration = int(months) if months is not None else random.choice([6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        visits_per_year = self.SUBSCRIPTION_PLANS[plan]
        monthly = {"Basic": 79.0, "Standard": 129.0, "Premium": 199.0}.get(plan, 99.0)
        subtotal = round(monthly * duration, 2)
        visits = max(1, int(visits_per_year * duration / 12.0))
        vat = round(subtotal * 0.15, 2)
        record = {
            "subscription_id": f"csm_{secrets.token_hex(4)}",
            "subscription_code": f"SUB-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "property_id": property.get("property_id"),
            "owner_name": property.get("owner_name"),
            "plan": plan,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "visits_included": visits,
            "visits_used": random.randint(0, visits),
            "visits_remaining": 0,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "discount_percent": {"Basic": 5, "Standard": 10, "Premium": 15}.get(plan, 5),
            "priority_booking": plan == "Premium",
            "free_inspection": plan != "Basic",
            "emergency_discount": plan == "Premium",
            "company": company,
            "property": property,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Auto-renew enabled", "Priority customer", "Annual plan", "Inspection included"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Safety Certificate")
    def generate_chimney_safety_certificate(self, company=None, property=None, inspection=None, issue_date=None, status=None, overrides=None):
        """Generates a chimney safety certificate with result, validity dates and certificate number.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``company_id``, ``company_name``, ``property_id``, ``owner_name``, ``inspection_id``, ``issue_date``, ``expiry_date``, ``duration_days``, ``passed``, ``result``, ``defects_count``, ``requires_follow_up``, ``certificate_fee``, ``issued_by``, ``qr_code``, ``company``, ``property``, ``inspection``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Safety Certificate |
        """
        company = company or self.generate_chimney_sweep_company()
        property = property or self.generate_chimney_property(company=company)
        inspection = inspection or self.generate_chimney_inspection(company=company, property=property)
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([180, 365])
        passed = inspection.get("result") in ("pass", "conditional") and random.choice([True, True, True, False])
        record = {
            "certificate_id": f"cscert_{secrets.token_hex(4)}",
            "certificate_number": f"SAFE-CS-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "property_id": property.get("property_id"),
            "owner_name": property.get("owner_name"),
            "inspection_id": inspection.get("inspection_id"),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "passed": passed,
            "result": "safe" if passed else "unsafe",
            "defects_count": max(0, int(inspection.get("findings_count", 0) or 0)),
            "requires_follow_up": not passed,
            "certificate_fee": round(random.uniform(80, 250), 2),
            "issued_by": self._person(),
            "qr_code": f"CSAFE-{secrets.token_hex(6).upper()}",
            "company": company,
            "property": property,
            "inspection": inspection,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "issued", "issued", "active", "expired", "revoked"]),
            "notes": random.choice(["", "Safe for use", "Repairs required before issue", "Copy sent to owner", "Digital certificate available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Chimney Sweep Invoice")
    def generate_chimney_sweep_invoice(self, company=None, service=None, repair=None, liner=None, subscription=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled chimney-sweep invoice from services, repairs, liners and subscriptions.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``repair`` (default ``None``): Optional repair value; the default or a generated value is used when omitted.
        - ``liner`` (default ``None``): Optional liner value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``service``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chimney Sweep Invoice |
        """
        company = company or self.generate_chimney_sweep_company()
        items = []
        if service:
            items.append({"description": f"{service.get('service_type', 'Sweep service')}", "quantity": 1, "unit_price": float(service.get("subtotal", 0.0))})
        if repair:
            items.append({"description": f"{repair.get('repair_type', 'Chimney repair')}", "quantity": 1, "unit_price": float(repair.get("subtotal", 0.0))})
        if liner:
            items.append({"description": f"{liner.get('liner_type', 'Liner')} liner installation", "quantity": 1, "unit_price": float(liner.get("subtotal", 0.0))})
        if subscription:
            items.append({"description": f"{subscription.get('plan', '')} maintenance plan ({subscription.get('months', 1)} months)", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Standard chimney sweep", "quantity": 1, "unit_price": float(company.get("standard_sweep_price", 250.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"csci_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CSS-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Work completed", "Warranty registered", "Plan discount applied"]),
        }
        return self._merge_overrides(record, overrides)
