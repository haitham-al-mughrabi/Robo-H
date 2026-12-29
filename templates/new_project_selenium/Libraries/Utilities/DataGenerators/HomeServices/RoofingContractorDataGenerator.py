import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RoofingContractorDataGenerator:
    """
    Robot Framework library for roofing-contractor test data: companies, crews,
    customers, roofs, inspections, quotes, jobs, material orders, warranties and
    invoices.

    Generators are dynamic, derive quote and job totals from roof area and
    material pricing and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${company}= | Generate Roofing Company | city=Riyadh |
    | ${roof}= | Generate Roof | roof_type=Tiled |
    | ${quote}= | Generate Roofing Quote | roof=${roof} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ROOF_TYPES = ["Flat", "Pitched", "Tiled", "Metal", "Concrete", "Shingle", "Membrane", "Green Roof"]
    MATERIALS = ["Concrete Tiles", "Clay Tiles", "Metal Sheets", "Bitumen Membrane", "PVC Membrane", "TPO", "Asphalt Shingles", "Polyurethane Foam", "Insulation Board"]
    SERVICE_TYPES = ["Inspection", "Leak Repair", "New Roof Installation", "Re-Roofing", "Waterproofing", "Gutter Installation", "Insulation", "Emergency Repair"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Solid Roof Contracting", "Gulf Roofing", "Sky Shield", "Pro Roof", "Desert Roof Works", "Weatherproof Co", "Top Cover", "Elite Roofing"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RoofingContractorDataGenerator.FIRST_NAMES)} {random.choice(RoofingContractorDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Roofing Types")
    def get_roofing_types(self):
        """Returns supported roof types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Roofing Types |
        """
        return list(self.ROOF_TYPES)

    @keyword("Get Roofing Materials")
    def get_roofing_materials(self):
        """Returns supported roofing materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Roofing Materials |
        """
        return list(self.MATERIALS)

    @keyword("Generate Roofing Company")
    def generate_roofing_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a roofing company with crews, licenses, services, warranties, insurance and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``service_types``, ``roof_types``, ``materials_offered``, ``crews_count``, ``technicians_count``, ``licensed``, ``license_number``, ``license_expiry``, ``insured``, ``insurance_limit_sar``, ``workmanship_warranty_years``, ``manufacturer_certified``, ``emergency_service``, ``free_inspection``, ``scaffolding_available``, ``crane_access``, ``waterproofing_service``, ``material_supply``, ``inspection_price``, ``price_per_sqm_from``, ``price_per_sqm_to``, ``hourly_rate``, ``emergency_fee``, ``service_radius_km``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"roc_{secrets.token_hex(4)}",
            "company_code": f"ROC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@roofing.example.sa",
            "website": f"https://www.roofing_{secrets.token_hex(2)}.example.sa",
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(5, 8)),
            "roof_types": random.sample(self.ROOF_TYPES, k=random.randint(4, 7)),
            "materials_offered": random.sample(self.MATERIALS, k=random.randint(4, 7)),
            "crews_count": random.randint(2, 25),
            "technicians_count": random.randint(5, 120),
            "licensed": True,
            "license_number": f"MUN-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True,
            "insurance_limit_sar": random.choice([1000000, 2000000, 5000000, 10000000]),
            "workmanship_warranty_years": random.choice([2, 5, 10, 15]),
            "manufacturer_certified": random.choice([True, True, False]),
            "emergency_service": random.choice([True, True, False]),
            "free_inspection": random.choice([True, True, False]),
            "scaffolding_available": random.choice([True, True, False]),
            "crane_access": random.choice([True, False]),
            "waterproofing_service": random.choice([True, True, False]),
            "material_supply": random.choice([True, True, False]),
            "inspection_price": round(random.uniform(150, 450), 2),
            "price_per_sqm_from": round(random.uniform(45, 150), 2),
            "price_per_sqm_to": round(random.uniform(160, 380), 2),
            "hourly_rate": round(random.uniform(100, 320), 2),
            "emergency_fee": round(random.uniform(150, 600), 2),
            "service_radius_km": random.randint(10, 180),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "06:00-21:00", "24/7"]),
            "staff_count": random.randint(8, 150),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1400),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "10-year workmanship warranty", "Free roof inspection", "Emergency leak repair", "Manufacturer certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Crew")
    def generate_roofing_crew(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a roofing crew with foreman, workers, certifications, equipment and experience.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``foreman_name``, ``workers_count``, ``specialty``, ``certifications``, ``experience_years``, ``vehicle``, ``equipment``, ``jobs_completed``, ``languages``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Crew |
        """
        company = company or self.generate_roofing_company()
        name = name or f"Crew {random.choice('ABCDEFGH')}"
        record = {
            "crew_id": f"rocr_{secrets.token_hex(4)}",
            "crew_code": f"CREW-{random.randint(10, 99)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "foreman_name": self._person(),
            "workers_count": random.randint(2, 14),
            "specialty": specialty or random.choice(["Tiled Roofs", "Flat Roofs", "Metal Roofs", "Waterproofing", "Leak Repair", "Gutter Installation", "Emergency Repairs", "Insulation"]),
            "certifications": random.sample(["Working at Height", "Scaffolding", "Roof Safety", "First Aid", "Waterproofing Certified", "Crane Signal", "Welding"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "vehicle": random.choice(["Pickup", "Van", "Truck", "Trailer", "2 Pickups"]),
            "equipment": random.sample(["Scaffolding", "Safety harnesses", "Tile cutter", "Roof ladder", "Heat welder", "Air compressor", "Crane truck"], k=random.randint(2, 5)),
            "jobs_completed": random.randint(20, 1800),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_job", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "High-rise certified", "Emergency team", "Specializes in villas", "Fast crew"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Customer")
    def generate_roofing_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a roofing customer with property type, address, contact and preferred service times.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``roofs_count``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Customer |
        """
        company = company or self.generate_roofing_company()
        name = name or self._person()
        record = {
            "customer_id": f"rocu_{secrets.token_hex(4)}",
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
            "roofs_count": random.randint(1, 4),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Parking available"]),
            "loyalty_points": random.randint(0, 700),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Needs annual reminder", "Commercial contract"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roof")
    def generate_roof(self, company=None, customer=None, roof_type=None, material=None, area_sqm=None, status=None, overrides=None):
        """Generates a roof with type, material, area, slope, age, condition and last inspection.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``roof_type`` (default ``None``): Optional roof type override; a realistic value is chosen when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``roof_id``, ``roof_code``, ``company_id``, ``customer_id``, ``customer_name``, ``building_type``, ``roof_type``, ``material``, ``area_sqm``, ``floors``, ``slope_degrees``, ``layers_count``, ``build_year``, ``age_years``, ``waterproofing``, ``insulation``, ``drainage_system``, ``parapet_wall``, ``solar_panels``, ``solar_panels_count``, ``last_inspection_date``, ``condition``, ``leak_history``, ``company``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roof |
        """
        company = company or self.generate_roofing_company()
        customer = customer or self.generate_roofing_customer(company=company)
        roof_type = roof_type or random.choice(company.get("roof_types", self.ROOF_TYPES))
        material = material or random.choice(company.get("materials_offered", self.MATERIALS))
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(60, 1200), 1)
        built_year = self._now().year - random.randint(0, 35)
        last_insp = self._now().date() - timedelta(days=random.randint(30, 900))
        record = {
            "roof_id": f"rof_{secrets.token_hex(4)}",
            "roof_code": f"ROOF-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "building_type": customer.get("property_type"),
            "roof_type": roof_type,
            "material": material,
            "area_sqm": area,
            "floors": random.randint(1, 20),
            "slope_degrees": round(random.uniform(0, 35), 1),
            "layers_count": random.randint(1, 4),
            "build_year": built_year,
            "age_years": max(0, self._now().year - built_year),
            "waterproofing": random.choice([True, True, False]),
            "insulation": random.choice([True, True, False]),
            "drainage_system": random.choice(["Internal drains", "External gutters", "Scuppers", "French drain"]),
            "parapet_wall": random.choice([True, True, False]),
            "solar_panels": random.choice([False, False, True]),
            "solar_panels_count": random.randint(0, 80),
            "last_inspection_date": last_insp.isoformat(),
            "condition": random.choice(["Excellent", "Good", "Good", "Fair", "Poor", "Leaking"]),
            "leak_history": random.choice([False, False, True]),
            "company": company,
            "customer": customer,
            "status": status or random.choice(["active", "active", "active", "needs_inspection", "leaking", "under_repair", "replaced"]),
            "notes": random.choice(["", "Leak near parapet", "Old tiles", "New waterproofing", "Solar panels on roof"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roof Inspection")
    def generate_roof_inspection(self, company=None, roof=None, inspector=None, inspection_date=None, status=None, overrides=None):
        """Generates a roof inspection with score, findings, result, repair estimate and next inspection.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``roof`` (default ``None``): Optional roof value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``roof_id``, ``roof_code``, ``customer_id``, ``inspector_id``, ``inspector_name``, ``date``, ``inspection_type``, ``findings_count``, ``findings``, ``leak_detected``, ``score``, ``result``, ``repair_estimate``, ``recommended_action``, ``photos_count``, ``drone_used``, ``report_sent``, ``next_inspection_date``, ``company``, ``roof``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roof Inspection |
        """
        company = company or self.generate_roofing_company()
        roof = roof or self.generate_roof(company=company)
        inspector = inspector or self.generate_roofing_crew(company=company, specialty="Leak Repair")
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        findings = random.randint(0, 7)
        score = max(0, 100 - findings * random.randint(5, 12))
        estimate = round(float(roof.get("area_sqm", 200.0)) * random.uniform(15, 90), 2) if findings else 0.0
        record = {
            "inspection_id": f"roi_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "roof_id": roof.get("roof_id"),
            "roof_code": roof.get("roof_code"),
            "customer_id": roof.get("customer_id"),
            "inspector_id": inspector.get("crew_id"),
            "inspector_name": inspector.get("foreman_name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Routine", "Leak Investigation", "Pre-purchase", "Post-storm", "Warranty", "Annual"]),
            "findings_count": findings,
            "findings": random.sample(["Broken tiles", "Cracked flashing", "Ponding water", "Blocked drain", "Worn membrane", "Lifted shingles", "Damaged gutter", "Exposed insulation"], k=min(findings, 8)),
            "leak_detected": random.choice([False, False, True]),
            "score": score,
            "result": "pass" if score >= 80 else ("conditional" if score >= 60 else "fail"),
            "repair_estimate": estimate,
            "recommended_action": "No action" if score >= 85 else random.choice(["Replace tiles", "Seal flashing", "Clear drains", "Waterproof roof", "Full re-roof", "Gutter repair"]),
            "photos_count": random.randint(2, 20),
            "drone_used": random.choice([True, False]),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "company": company,
            "roof": roof,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Report emailed", "Repair quote recommended", "Roof in good condition", "Drone photos attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Quote")
    def generate_roofing_quote(self, company=None, customer=None, roof=None, service_type=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a roofing quote with material, labor, removal costs, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``roof`` (default ``None``): Optional roof value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``roof_id``, ``date``, ``valid_until``, ``service_type``, ``material``, ``area_sqm``, ``price_per_sqm``, ``material_cost``, ``labor_cost``, ``removal_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_days``, ``warranty_years``, ``approved``, ``company``, ``customer``, ``roof``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Quote |
        """
        company = company or self.generate_roofing_company()
        customer = customer or self.generate_roofing_customer(company=company)
        roof = roof or self.generate_roof(company=company, customer=customer)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        area = float(roof.get("area_sqm", 200.0) or 200.0)
        rate = round(random.uniform(float(company.get("price_per_sqm_from", 60.0)), float(company.get("price_per_sqm_to", 250.0))), 2)
        material_cost = round(area * rate, 2)
        labor_cost = round(area * random.uniform(25, 90), 2)
        removal_cost = round(area * random.uniform(5, 25), 2) if service_type in ("Re-Roofing", "New Roof Installation", "Emergency Repair") else 0.0
        subtotal = round(material_cost + labor_cost + removal_cost, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "quote_id": f"roq_{secrets.token_hex(4)}",
            "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "roof_id": roof.get("roof_id"),
            "date": day.isoformat(),
            "valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "service_type": service_type,
            "material": roof.get("material"),
            "area_sqm": area,
            "price_per_sqm": rate,
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "removal_cost": removal_cost,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "estimated_days": max(1, int(area / random.uniform(35, 100))),
            "warranty_years": int(company.get("workmanship_warranty_years", 5) or 5),
            "approved": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "roof": roof,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Includes 5-year warranty", "Scaffolding included", "Work starts after approval", "Valid for 14 days"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Job")
    def generate_roofing_job(self, company=None, roof=None, crew=None, service_type=None, service_date=None, days=None, status=None, overrides=None):
        """Generates a roofing job with crew, schedule, duration, material, labor, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``roof`` (default ``None``): Optional roof value; the default or a generated value is used when omitted.
        - ``crew`` (default ``None``): Optional crew value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``roof_id``, ``customer_id``, ``customer_name``, ``crew_id``, ``crew_name``, ``foreman_name``, ``service_type``, ``date``, ``start_time``, ``duration_days``, ``area_sqm``, ``material``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_amount``, ``total``, ``scaffolding_used``, ``crane_used``, ``safety_harnesses_used``, ``weather``, ``before_photos``, ``after_photos``, ``quality_check_passed``, ``warranty_expiry``, ``company``, ``roof``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Job |
        """
        company = company or self.generate_roofing_company()
        roof = roof or self.generate_roof(company=company)
        crew = crew or self.generate_roofing_crew(company=company)
        service_type = service_type or random.choice(company.get("service_types", self.SERVICE_TYPES))
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(0)
        duration = int(days) if days is not None else random.choice([1, 2, 3, 5, 7, 10])
        area = float(roof.get("area_sqm", 200.0) or 200.0)
        material_cost = round(area * random.uniform(45, 220), 2)
        labor_cost = round(area * random.uniform(20, 80) * max(1, duration / 3.0), 2)
        subtotal = round(material_cost + labor_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "job_id": f"roj_{secrets.token_hex(4)}",
            "job_code": f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "roof_id": roof.get("roof_id"),
            "customer_id": roof.get("customer_id"),
            "customer_name": roof.get("customer_name"),
            "crew_id": crew.get("crew_id"),
            "crew_name": crew.get("name"),
            "foreman_name": crew.get("foreman_name"),
            "service_type": service_type,
            "date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "09:00"]),
            "duration_days": duration,
            "area_sqm": area,
            "material": roof.get("material"),
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "scaffolding_used": random.choice([True, True, False]),
            "crane_used": random.choice([True, False]),
            "safety_harnesses_used": True,
            "weather": random.choice(["Clear", "Clear", "Hot", "Windy", "Cloudy"]),
            "before_photos": random.randint(1, 8),
            "after_photos": random.randint(1, 10),
            "quality_check_passed": random.choice([True, True, False]),
            "warranty_expiry": (day + timedelta(days=365 * int(company.get("workmanship_warranty_years", 5) or 5))).isoformat(),
            "company": company,
            "roof": roof,
            "crew": crew,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Work completed ahead of schedule", "Customer satisfied", "Warranty registered", "Final inspection passed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Materials Order")
    def generate_roofing_materials_order(self, company=None, supplier_name=None, material=None, quantity_sqm=None, order_date=None, status=None, overrides=None):
        """Generates a materials order with quantity, unit cost, delivery, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``quantity_sqm`` (default ``None``): Optional quantity sqm value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``material_order_id``, ``order_code``, ``company_id``, ``supplier_name``, ``material``, ``quantity_sqm``, ``unit_cost``, ``subtotal``, ``delivery_fee``, ``vat_amount``, ``total``, ``order_date``, ``expected_delivery_date``, ``delivery_method``, ``warehouse``, ``payment_terms``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Materials Order |
        """
        company = company or self.generate_roofing_company()
        supplier_name = supplier_name or random.choice(["Gulf Building Materials", "Saudi Roof Supply", "Al Noor Tiles", "Desert Hardware", "Pro Materials", "Weatherproof Supply"])
        material = material or random.choice(company.get("materials_offered", self.MATERIALS))
        qty = float(quantity_sqm) if quantity_sqm is not None else round(random.uniform(50, 1200), 1)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit_cost = round(random.uniform(20, 140), 2)
        subtotal = round(unit_cost * qty, 2)
        delivery = round(random.uniform(50, 600), 2)
        vat = round((subtotal + delivery) * 0.15, 2)
        record = {
            "material_order_id": f"romo_{secrets.token_hex(4)}",
            "order_code": f"PO-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "supplier_name": supplier_name,
            "material": material,
            "quantity_sqm": qty,
            "unit_cost": unit_cost,
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "vat_amount": vat,
            "total": round(subtotal + delivery + vat, 2),
            "order_date": day.isoformat(),
            "expected_delivery_date": (day + timedelta(days=random.randint(1, 10))).isoformat(),
            "delivery_method": random.choice(["Truck with crane", "Flatbed", "Pickup", "Supplier delivery"]),
            "warehouse": random.choice(["Main Yard", "Site Delivery", "Storage Unit"]),
            "payment_terms": random.choice(["Prepaid", "Net 15", "Net 30", "Cash on Delivery"]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "shipped", "in_transit", "delivered", "delivered", "backordered", "cancelled"]),
            "notes": random.choice(["", "Crane offload required", "Deliver to site", "Match existing tiles", "Urgent order"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Warranty")
    def generate_roofing_warranty(self, company=None, roof=None, job=None, warranty_years=None, start_date=None, status=None, overrides=None):
        """Generates a roofing warranty with coverage, exclusions, dates, claim status and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``roof`` (default ``None``): Optional roof value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``roof_id``, ``job_id``, ``customer_id``, ``customer_name``, ``material``, ``warranty_type``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``inspection_requires_annual``, ``claim_active``, ``claim_description``, ``company``, ``roof``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Warranty |
        """
        company = company or self.generate_roofing_company()
        roof = roof or self.generate_roof(company=company)
        job = job or self.generate_roofing_job(company=company, roof=roof)
        years = int(warranty_years) if warranty_years is not None else int(company.get("workmanship_warranty_years", 5) or 5)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record = {
            "warranty_id": f"row_{secrets.token_hex(4)}",
            "warranty_number": f"WAR-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "roof_id": roof.get("roof_id"),
            "job_id": job.get("job_id"),
            "customer_id": roof.get("customer_id"),
            "customer_name": roof.get("customer_name"),
            "material": roof.get("material"),
            "warranty_type": random.choice(["Workmanship", "Material", "Workmanship + Material", "Leak-Free"]),
            "warranty_years": years,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=365 * years)).isoformat(),
            "coverage": random.sample(["Labor", "Materials", "Leak repair", "Waterproofing", "Gutter repair", "Emergency response"], k=random.randint(2, 4)),
            "exclusions": random.sample(["Acts of God", "Unauthorized modifications", "Lack of maintenance", "Solar panel damage", "Storm damage above grade"], k=random.randint(1, 3)),
            "transferable": random.choice([True, True, False]),
            "inspection_requires_annual": random.choice([True, True, False]),
            "claim_active": random.choice([False, False, True]),
            "claim_description": random.choice(["None", "Leak after heavy rain", "Lifted tile", "Blocked gutter", None]),
            "company": company,
            "roof": roof,
            "job": job,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "claim_open", "expired", "void"]),
            "notes": random.choice(["", "Register on company portal", "Annual maintenance advised", "Coverage valid nationwide", "Keep receipt safe"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Roofing Invoice")
    def generate_roofing_invoice(self, company=None, job=None, materials_order=None, inspection_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled roofing invoice from jobs, material orders and inspection fees.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``materials_order`` (default ``None``): Optional materials order value; the default or a generated value is used when omitted.
        - ``inspection_fee`` (default ``None``): Optional inspection fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``job``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roofing Invoice |
        """
        company = company or self.generate_roofing_company()
        items = []
        if job:
            items.append({"description": f"{job.get('service_type', 'Roofing job')} ({job.get('area_sqm', 0)} sqm)", "quantity": 1, "unit_price": float(job.get("subtotal", 0.0))})
        if materials_order:
            items.append({"description": f"Materials: {materials_order.get('material', '')}", "quantity": 1, "unit_price": float(materials_order.get("subtotal", 0.0))})
            if float(materials_order.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Material delivery", "quantity": 1, "unit_price": float(materials_order.get("delivery_fee", 0.0))})
        if inspection_fee is not None:
            items.append({"description": "Roof inspection", "quantity": 1, "unit_price": float(inspection_fee)})
        if not items:
            items.append({"description": "Roofing service", "quantity": 1, "unit_price": float(company.get("inspection_price", 250.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"roi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-ROC-{random.randint(100000, 999999)}",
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
            "job": job,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Work completed", "Warranty included", "Materials included"]),
        }
        return self._merge_overrides(record, overrides)
