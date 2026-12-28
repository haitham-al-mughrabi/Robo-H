import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class HomeInspectionDataGenerator:
    """
    Robot Framework library for home/property inspection test data: inspectors,
    inspected properties, inspection appointments, findings, reports, repair
    estimates and certifications.

    Examples:
    | ${inspector}= | Generate Home Inspector | city=Riyadh |
    | ${property}= | Generate Inspected Property | property_type=Villa |
    | ${inspection}= | Generate Home Inspection | property=${property} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    INSPECTION_TYPES = ["Full Home Inspection", "Pre-Purchase Inspection", "Pre-Listing Inspection", "New Construction Inspection", "Annual Maintenance Inspection", "Radon Inspection", "Mold Inspection", "Roof Certification", "Thermal Imaging", "Pool & Spa Inspection", "Foundation Inspection", "Insurance Inspection"]
    SYSTEMS = ["Roof", "Foundation", "Electrical", "Plumbing", "HVAC", "Exterior", "Interior", "Attic & Insulation", "Windows & Doors", "Garage", "Fire Safety", "Appliances"]
    SEVERITIES = ["informational", "minor", "moderate", "major", "safety_hazard"]
    FINDING_CATEGORIES = ["Water damage", "Structural", "Electrical safety", "Roof wear", "Plumbing leak", "HVAC performance", "Moisture", "Cracked tile", "Missing railing", "Faulty outlet", "Window seal", "Poor drainage", "Pest evidence", "Missing smoke detector"]
    PROPERTY_TYPES = ["Villa", "Apartment", "Townhouse", "Compound Unit", "Office", "Retail Unit", "Warehouse", "Mixed-use Building"]
    HOME_AGE_BANDS = ["0-5 years", "6-15 years", "16-30 years", "30+ years"]
    CERTIFICATION_LEVELS = ["Certified Home Inspector", "InterNACHI CPI", "ASHI Inspector", "Licensed Engineer", "Master Inspector"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Faisaliyah", "Al Muruj", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANIES = ["SafeHome Inspections", "Inspector Pro", "Riyadh Home Check", "Gulf Property Inspections", "Blueprint Inspect", "Homestead Inspect"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(HomeInspectionDataGenerator.FIRST_NAMES)} {random.choice(HomeInspectionDataGenerator.LAST_NAMES)}"

    @keyword("Get Inspection Systems")
    def get_inspection_systems(self):
        """Returns supported home systems that can be inspected.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Inspection Systems |
        """
        return list(self.SYSTEMS)

    @keyword("Get Finding Severities")
    def get_finding_severities(self):
        """Returns supported inspection finding severity levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Finding Severities |
        """
        return list(self.SEVERITIES)

    @keyword("Generate Home Inspector")
    def generate_home_inspector(self, name=None, license_type=None, city=None, status=None):
        """Generates a home inspector profile with license, certifications, coverage and ratings.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``license_type`` (default ``None``): Optional license type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspector_id``, ``inspector_code``, ``name``, ``company_name``, ``city``, ``service_areas``, ``phone``, ``email``, ``license_number``, ``license_type``, ``license_expiry``, ``license_valid``, ``certifications``, ``specialties``, ``systems_expertise``, ``experience_years``, ``inspections_completed``, ``languages``, ``average_report_hours``, ``base_fee``, ``per_sqm_fee``, ``currency``, ``rating``, ``reviews_count``, ``carrier_notifications``, ``service_days``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Home Inspector |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        license_type = license_type or random.choice(self.CERTIFICATION_LEVELS)
        if license_type not in self.CERTIFICATION_LEVELS:
            license_type = "Certified Home Inspector"
        years = random.randint(1, 25)
        expiry = date.today() + timedelta(days=random.randint(-20, 900))
        return {
            "inspector_id": f"hinsp_{secrets.token_hex(4)}",
            "inspector_code": f"HI-{random.randint(1000, 9999)}",
            "name": name,
            "company_name": random.choice(self.COMPANIES),
            "city": city,
            "service_areas": random.sample(self.CITIES, k=random.randint(1, 4)),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"inspector_{secrets.token_hex(3)}@example.sa",
            "license_number": f"LIC-{random.randint(100000, 999999)}",
            "license_type": license_type,
            "license_expiry": expiry.isoformat(),
            "license_valid": expiry >= date.today(),
            "certifications": random.sample(["InterNACHI CPI", "ASHI", "Radon Measurement", "Mold Assessment", "Thermal Imaging Level 1", "Roofing Certificate", "Pool Inspection", "First Aid"], k=random.randint(2, 5)),
            "specialties": random.sample(self.INSPECTION_TYPES, k=random.randint(2, 5)),
            "systems_expertise": random.sample(self.SYSTEMS, k=random.randint(4, 8)),
            "experience_years": years,
            "inspections_completed": random.randint(20, 3500),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi"], k=random.randint(1, 2)),
            "average_report_hours": random.choice([4, 12, 24, 48]),
            "base_fee": round(random.uniform(300, 1500), 2),
            "per_sqm_fee": round(random.uniform(1.5, 6.0), 2),
            "currency": "SAR",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 700),
            "carrier_notifications": random.choice([True, True, False]),
            "service_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Sat"], k=random.randint(3, 6)),
            "availability": random.choice(["available", "available", "busy", "on_leave", "inactive"]),
            "status": status or random.choice(["active", "active", "active", "pending_renewal", "suspended", "inactive"]),
            "notes": random.choice(["", "Specializes in older villas", "Offers thermal imaging", "Available weekends", "Prefers commercial buildings"]),
        }

    @keyword("Generate Inspected Property")
    def generate_inspected_property(self, property_type=None, city=None, district=None, year_built=None, status=None):
        """Generates an inspected property with type, size, rooms, age, occupancy and owner contact.

        Arguments:
        - ``property_type`` (default ``None``): Optional property type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.
        - ``year_built`` (default ``None``): Optional year built value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``property_id``, ``property_code``, ``property_type``, ``city``, ``district``, ``address``, ``street_width_m``, ``plot_area_sqm``, ``building_area_sqm``, ``floors``, ``bedrooms``, ``bathrooms``, ``parking_spaces``, ``year_built``, ``property_age_years``, ``age_band``, ``construction_type``, ``roof_type``, ``foundation_type``, ``seismic_zone``, ``has_basement``, ``has_pool``, ``has_solar``, ``has_water_tank``, ``air_conditioning``, ``heated``, ``furnished``, ``occupied``, ``owner_name``, ``owner_phone``, ``agent_name``, ``latitude``, ``longitude``, ``estimated_value``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Inspected Property |
        """
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            property_type = "Villa"
        city = city or random.choice(self.CITIES)
        district = district or random.choice(self.DISTRICTS)
        year_built = int(year_built) if year_built is not None else random.randint(1985, 2025)
        area = round(random.uniform(90, 1200) if property_type in ("Villa", "Warehouse", "Mixed-use Building") else random.uniform(60, 450), 1)
        age = max(0, date.today().year - year_built)
        band = "0-5 years" if age <= 5 else "6-15 years" if age <= 15 else "16-30 years" if age <= 30 else "30+ years"
        return {
            "property_id": f"hprp_{secrets.token_hex(4)}",
            "property_code": f"PRP-{city[:3].upper()}-{random.randint(10000, 99999)}",
            "property_type": property_type,
            "city": city,
            "district": district,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street', 'Corniche Road'])}, {district}, {city}",
            "street_width_m": round(random.uniform(6, 40), 1),
            "plot_area_sqm": round(area * random.uniform(1.1, 2.0), 1),
            "building_area_sqm": area,
            "floors": random.randint(1, 5) if property_type in ("Villa", "Apartment", "Townhouse", "Mixed-use Building") else random.choice([1, 2, 3]),
            "bedrooms": random.randint(1, 8) if property_type in ("Villa", "Apartment", "Townhouse", "Compound Unit") else random.choice([0, 1, 2, 3]),
            "bathrooms": random.randint(1, 6),
            "parking_spaces": random.randint(0, 8),
            "year_built": year_built,
            "property_age_years": age,
            "age_band": band,
            "construction_type": random.choice(["Concrete Frame", "Brick & Concrete", "Steel Frame", "Precast Concrete", "Reinforced Block", "Unknown"]),
            "roof_type": random.choice(["Flat Concrete", "Pitched Tile", "Metal", "Bitumen Membrane", "Green Roof"]),
            "foundation_type": random.choice(["Isolated Footing", "Raft Foundation", "Piles", "Strip Footing", "Unknown"]),
            "seismic_zone": random.choice(["Low", "Low", "Moderate", "High"]),
            "has_basement": random.choice([False, False, False, True]),
            "has_pool": random.choice([False, False, False, True]),
            "has_solar": random.choice([False, False, True]),
            "has_water_tank": random.choice([True, True, False]),
            "air_conditioning": random.choice(["Central", "Split Units", "Window Units", "None"]),
            "heated": random.choice([False, False, True]),
            "furnished": random.choice([False, False, True]),
            "occupied": random.choice([True, False]),
            "owner_name": self._person(),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "agent_name": self._person() if random.random() < 0.4 else None,
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "estimated_value": round(area * random.uniform(2500, 6500), 2),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "pending_inspection", "under_contract", "sold", "withdrawn"]),
            "notes": random.choice(["", "Recent kitchen renovation", "Owner reports old roof", "Vacant at inspection time", "Tenant occupied", "Close to main road"]),
        }

    @keyword("Generate Home Inspection")
    def generate_home_inspection(self, property=None, inspector=None, inspection_type=None, days_from_now=None, status=None):
        """Generates a home inspection with schedule, duration, systems inspected and summary.

        Arguments:
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_type`` (default ``None``): Optional inspection type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``inspection_type``, ``property_id``, ``property_code``, ``property_type``, ``property_address``, ``city``, ``inspector_id``, ``inspector_name``, ``inspector_company``, ``inspector_license``, ``customer_name``, ``customer_phone``, ``inspection_date``, ``start_time``, ``duration_minutes``, ``weather``, ``temperature_c``, ``systems_inspected``, ``systems_count``, ``attended_by``, ``access_method``, ``utility_status``, ``findings_count``, ``major_findings_count``, ``safety_hazards_count``, ``summary``, ``inspector_notes``, ``walkthrough_completed``, ``report_delivery_deadline``, ``report_delivered``, ``follow_up_recommended``, ``fee``, ``currency``, ``payment_method``, ``payment_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Home Inspection |
        """
        property = property or self.generate_inspected_property()
        inspector = inspector or self.generate_home_inspector(city=property.get("city"))
        inspection_type = inspection_type or random.choice(self.INSPECTION_TYPES)
        if inspection_type not in self.INSPECTION_TYPES:
            inspection_type = "Full Home Inspection"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -3, 0, 1, 2, 3, 5, 7]))
        duration = random.choice([60, 90, 120, 150, 180, 240, 300])
        start_hour = random.choice([8, 9, 10, 11, 12, 13, 14, 15, 16])
        systems = random.sample(self.SYSTEMS, k=random.randint(6, len(self.SYSTEMS)))
        fee = round(float(inspector.get("base_fee", 500)) + float(property.get("building_area_sqm", 200)) * float(inspector.get("per_sqm_fee", 2.5)), 2)
        return {
            "inspection_id": f"hins_{secrets.token_hex(5)}",
            "inspection_number": f"HI-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "inspection_type": inspection_type,
            "property_id": property.get("property_id"),
            "property_code": property.get("property_code"),
            "property_type": property.get("property_type"),
            "property_address": property.get("address"),
            "city": property.get("city"),
            "inspector_id": inspector.get("inspector_id"),
            "inspector_name": inspector.get("name"),
            "inspector_company": inspector.get("company_name"),
            "inspector_license": inspector.get("license_number"),
            "customer_name": property.get("owner_name"),
            "customer_phone": property.get("owner_phone"),
            "inspection_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "weather": random.choice(["clear", "clear", "partly_cloudy", "hot", "dusty", "rainy"]),
            "temperature_c": round(random.uniform(18, 46), 1),
            "systems_inspected": systems,
            "systems_count": len(systems),
            "attended_by": random.choice(["Client", "Client + Agent", "Agent", "Tenant", "Nobody"]),
            "access_method": random.choice(["Lockbox", "Key Pickup", "Occupied", "Building Management", "Vacant"]),
            "utility_status": random.choice(["All On", "Water Off", "Electricity Off", "Gas Off", "Water & Electric Off"]),
            "findings_count": random.randint(0, 18),
            "major_findings_count": random.randint(0, 4),
            "safety_hazards_count": random.randint(0, 3),
            "summary": random.choice(["Overall good condition", "Minor maintenance recommended", "Several moderate defects found", "Major roof and plumbing issues", "Well-maintained property", "Further specialist review advised"]),
            "inspector_notes": random.choice(["", "Roof nearing end of life", "Electrical panel needs review", "Minor moisture in basement", "Recommend HVAC servicing", "Property shown well by owner"]),
            "walkthrough_completed": random.choice([True, True, False]),
            "report_delivery_deadline": (day + timedelta(days=random.choice([1, 2, 3]))).isoformat(),
            "report_delivered": random.choice([True, True, False]),
            "follow_up_recommended": random.choice([False, False, True]),
            "fee": fee,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "pending", "refunded"]),
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "rescheduled", "no_access"])),
            "notes": random.choice(["", "Dog on property", "Gate code required", "Client asked about roof age", "Need to reschedule if rain", "Bring moisture meter"]),
        }

    @keyword("Generate Home Inspection Finding")
    def generate_home_inspection_finding(self, inspection=None, system=None, severity=None, status=None):
        """Generates an inspection finding with system, severity, location, recommendation and cost range.

        Arguments:
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``finding_id``, ``finding_number``, ``inspection_id``, ``inspection_number``, ``property_id``, ``property_address``, ``inspector_name``, ``system``, ``category``, ``severity``, ``title``, ``location``, ``description``, ``recommendation``, ``action_priority``, ``estimated_repair_low``, ``estimated_repair_high``, ``currency``, ``photos_count``, ``photos``, ``code_reference``, ``warranty_impact``, ``recommend_specialist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Home Inspection Finding |
        """
        inspection = inspection or self.generate_home_inspection()
        system = system or random.choice(self.SYSTEMS)
        if system not in self.SYSTEMS:
            system = random.choice(self.SYSTEMS)
        severity = severity or random.choice(self.SEVERITIES)
        if severity not in self.SEVERITIES:
            severity = "moderate"
        low = {"informational": 0, "minor": 100, "moderate": 500, "major": 2500, "safety_hazard": 800}.get(severity, 500)
        high = {"informational": 0, "minor": 500, "moderate": 3000, "major": 15000, "safety_hazard": 5000}.get(severity, 3000)
        return {
            "finding_id": f"hfnd_{secrets.token_hex(4)}",
            "finding_number": f"F-{random.randint(100, 999)}",
            "inspection_id": inspection.get("inspection_id"),
            "inspection_number": inspection.get("inspection_number"),
            "property_id": inspection.get("property_id"),
            "property_address": inspection.get("property_address"),
            "inspector_name": inspection.get("inspector_name"),
            "system": system,
            "category": random.choice(self.FINDING_CATEGORIES),
            "severity": severity,
            "title": random.choice(["Cracked wall surface", "Loose roof flashing", "Missing outlet cover", "Slow drain", "Damaged window seal", "Water stain on ceiling", "HVAC filter clogged", "Corroded pipe fitting", "Loose handrail", "Missing smoke alarm", "Old water heater", "Breaker panel labeling missing"]),
            "location": random.choice(["Main kitchen", "Master bedroom", "Guest bathroom", "Living room", "Roof south slope", "Garage", "Utility room", "External wall", "Attic", "Garden", "Basement", "Front entrance"]),
            "description": random.choice(["Observed during visual walkthrough.", "Visible damage noted and photographed.", "Component did not operate when tested.", "Age-related wear observed.", "Potential safety concern noted.", "Moisture reading elevated."]),
            "recommendation": random.choice(["Monitor annually", "Repair by qualified contractor", "Further evaluation by specialist", "Replace component", "Correct for safety", "Obtain permits before repair"]),
            "action_priority": random.choice(["low", "low", "medium", "high", "immediate"]) if severity == "safety_hazard" else random.choice(["low", "medium", "high"]),
            "estimated_repair_low": round(low * random.uniform(0.8, 1.1), 2),
            "estimated_repair_high": round(high * random.uniform(0.9, 1.3), 2),
            "currency": "SAR",
            "photos_count": random.randint(0, 5),
            "photos": [f"https://cdn.inspections.example.com/{secrets.token_hex(3)}.jpg" for _ in range(random.randint(0, 2))],
            "code_reference": random.choice([None, None, "SBC 201", "SBC 401", "SBC 501", "SBC 601", "SBC 801"]),
            "warranty_impact": random.choice([None, "May affect roof warranty", "May affect electrical warranty"]),
            "recommend_specialist": severity in ("major", "safety_hazard") or random.choice([False, True]),
            "status": status or random.choice(["open", "open", "open", "acknowledged", "repaired", "verified", "disputed"]),
            "notes": random.choice(["", "Client notified on site", "Photo attached to report", "Contractor recommendation requested", "Re-check after repair"]),
        }

    @keyword("Generate Home Inspection Report")
    def generate_home_inspection_report(self, inspection=None, findings_count=None, status=None):
        """Generates an inspection report with findings summary, delivery, score and attachments.

        Arguments:
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``findings_count`` (default ``None``): Optional number of findings items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``inspection_id``, ``inspection_number``, ``property_id``, ``property_address``, ``property_type``, ``city``, ``inspector_id``, ``inspector_name``, ``inspector_license``, ``customer_name``, ``inspection_date``, ``report_date``, ``findings``, ``findings_count``, ``severity_counts``, ``moderate_or_major_count``, ``condition_score``, ``overall_condition``, ``estimated_total_repair_low``, ``estimated_total_repair_high``, ``currency``, ``summary``, ``recommended_specialists``, ``photo_count``, ``attachments``, ``report_pages``, ``report_url``, ``client_signature``, ``digital_signature``, ``time_to_deliver_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Home Inspection Report |
        """
        inspection = inspection or self.generate_home_inspection()
        count = int(findings_count) if findings_count is not None else random.randint(1, 12)
        findings = [self.generate_home_inspection_finding(inspection=inspection) for _ in range(count)]
        severity_counts = {sev: sum(1 for f in findings if f["severity"] == sev) for sev in self.SEVERITIES}
        issue = sum(1 for f in findings if f["severity"] in ("moderate", "major", "safety_hazard"))
        condition_score = max(0, 100 - severity_counts["minor"] * 2 - severity_counts["moderate"] * 6 - severity_counts["major"] * 12 - severity_counts["safety_hazard"] * 18)
        condition = "excellent" if condition_score >= 90 else "good" if condition_score >= 75 else "fair" if condition_score >= 55 else "poor"
        issue_day = date.fromisoformat(str(inspection.get("inspection_date", date.today().isoformat()))[:10])
        return {
            "report_id": f"hrep_{secrets.token_hex(5)}",
            "report_number": f"REP-{issue_day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "inspection_id": inspection.get("inspection_id"),
            "inspection_number": inspection.get("inspection_number"),
            "property_id": inspection.get("property_id"),
            "property_address": inspection.get("property_address"),
            "property_type": inspection.get("property_type"),
            "city": inspection.get("city"),
            "inspector_id": inspection.get("inspector_id"),
            "inspector_name": inspection.get("inspector_name"),
            "inspector_license": inspection.get("inspector_license"),
            "customer_name": inspection.get("customer_name"),
            "inspection_date": inspection.get("inspection_date"),
            "report_date": (issue_day + timedelta(days=random.randint(0, 2))).isoformat(),
            "findings": findings,
            "findings_count": len(findings),
            "severity_counts": severity_counts,
            "moderate_or_major_count": issue,
            "condition_score": condition_score,
            "overall_condition": condition,
            "estimated_total_repair_low": round(sum(f["estimated_repair_low"] for f in findings), 2),
            "estimated_total_repair_high": round(sum(f["estimated_repair_high"] for f in findings), 2),
            "currency": "SAR",
            "summary": random.choice(["Property is in good overall condition with routine maintenance items.", "Multiple moderate issues require contractor attention.", "Safety hazards identified and reported for immediate action.", "Cosmetic issues only; systems function as expected.", "Roof and plumbing require further evaluation."]),
            "recommended_specialists": random.sample(["Roofing contractor", "Licensed electrician", "Plumber", "HVAC technician", "Structural engineer", "Pest control", "Pool technician"], k=random.randint(0, 3)),
            "photo_count": sum(f["photos_count"] for f in findings),
            "attachments": random.sample(["Thermal images", "Moisture readings", "Roof photos", "Electrical panel photos", "Floor plan", "Maintenance checklist"], k=random.randint(2, 5)),
            "report_pages": random.randint(8, 80),
            "report_url": f"https://inspections.example.sa/reports/{secrets.token_hex(4)}.pdf",
            "client_signature": random.choice([True, True, False]),
            "digital_signature": random.choice([True, True, True, False]),
            "time_to_deliver_hours": random.randint(2, 72),
            "status": status or random.choice(["draft", "draft", "review", "delivered", "delivered", "revision_requested"]),
            "notes": random.choice(["", "Sent to client and agent", "Client requested clarification on roof finding", "Report under peer review", "Awaiting final photos"]),
        }

    @keyword("Generate Home Repair Estimate")
    def generate_home_repair_estimate(self, finding=None, contractor_name=None, status=None):
        """Generates a repair estimate for an inspection finding with scope, materials, labor and total.

        Arguments:
        - ``finding`` (default ``None``): Optional finding value; the default or a generated value is used when omitted.
        - ``contractor_name`` (default ``None``): Optional contractor name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``estimate_id``, ``estimate_number``, ``finding_id``, ``inspection_number``, ``property_address``, ``system``, ``severity``, ``contractor_name``, ``contractor_license``, ``contractor_phone``, ``scope_of_work``, ``materials_cost``, ``labor_cost``, ``other_cost``, ``subtotal``, ``vat``, ``total``, ``currency``, ``warranty_months``, ``duration_days``, ``start_availability_days``, ``permit_required``, ``valid_until``, ``comparison_quotes_count``, ``selected``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Home Repair Estimate |
        """
        finding = finding or self.generate_home_inspection_finding()
        low = float(finding.get("estimated_repair_low", 500))
        high = float(finding.get("estimated_repair_high", 3000))
        total = round(random.uniform(max(50, low), max(low, high)), 2)
        materials = round(total * random.uniform(0.25, 0.55), 2)
        labor = round(total * random.uniform(0.35, 0.65), 2)
        other = round(max(0.0, total - materials - labor), 2)
        vat = round(total * 0.15, 2)
        return {
            "estimate_id": f"hest_{secrets.token_hex(4)}",
            "estimate_number": f"EST-{date.today().year}-{random.randint(10000, 99999)}",
            "finding_id": finding.get("finding_id"),
            "inspection_number": finding.get("inspection_number"),
            "property_address": finding.get("property_address"),
            "system": finding.get("system"),
            "severity": finding.get("severity"),
            "contractor_name": contractor_name or random.choice(["Riyadh FixIt", "Gulf Home Contracting", "Al Noor Maintenance", "ProTech Services", "Local Handyman", "Master Builders"]),
            "contractor_license": f"CON-{random.randint(10000, 99999)}",
            "contractor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "scope_of_work": random.choice(["Replace damaged section", "Full component replacement", "Repair and seal", "Recoat and weatherproof", "Electrical troubleshooting and repair", "Install new safety device", "Re-pipe affected area", "Clean and service unit"]),
            "materials_cost": materials,
            "labor_cost": labor,
            "other_cost": other,
            "subtotal": total,
            "vat": vat,
            "total": round(total + vat, 2),
            "currency": "SAR",
            "warranty_months": random.choice([0, 3, 6, 12, 24]),
            "duration_days": random.choice([1, 1, 2, 3, 5, 7, 10]),
            "start_availability_days": random.choice([1, 2, 3, 7, 14]),
            "permit_required": finding.get("system") in ("Roof", "Electrical", "Foundation") and random.choice([False, True]),
            "valid_until": (date.today() + timedelta(days=random.choice([14, 30, 45]))).isoformat(),
            "comparison_quotes_count": random.randint(0, 3),
            "selected": random.choice([False, False, True]),
            "status": status or random.choice(["requested", "requested", "received", "received", "approved", "rejected", "expired"]),
            "notes": random.choice(["", "Includes cleanup", "Warranty on parts and labor", "Price valid for 30 days", "Access required through roof hatch"]),
        }

    @keyword("Generate Home Inspection Appointment")
    def generate_home_inspection_appointment(self, inspector=None, property=None, days_from_now=None, status=None):
        """Generates a scheduled home-inspection appointment with slot, confirmation and reminders.

        Arguments:
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_number``, ``inspector_id``, ``inspector_name``, ``inspector_phone``, ``property_id``, ``property_address``, ``city``, ``customer_name``, ``customer_phone``, ``appointment_date``, ``start_time``, ``duration_minutes``, ``inspection_type``, ``slot_type``, ``confirmation_sent``, ``confirmation_channel``, ``reminder_sent``, ``reminder_hours_before``, ``customer_confirmed``, ``access_instructions``, ``reschedule_count``, ``cancellation_reason``, ``checked_in``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Home Inspection Appointment |
        """
        inspector = inspector or self.generate_home_inspector()
        property = property or self.generate_inspected_property(city=inspector.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14, 21]))
        hour = random.choice([8, 9, 10, 11, 12, 13, 14, 15, 16, 17])
        return {
            "appointment_id": f"happ_{secrets.token_hex(4)}",
            "appointment_number": f"APT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "inspector_id": inspector.get("inspector_id"),
            "inspector_name": inspector.get("name"),
            "inspector_phone": inspector.get("phone"),
            "property_id": property.get("property_id"),
            "property_address": property.get("address"),
            "city": property.get("city"),
            "customer_name": property.get("owner_name"),
            "customer_phone": property.get("owner_phone"),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": random.choice([60, 90, 120, 180, 240]),
            "inspection_type": random.choice(self.INSPECTION_TYPES),
            "slot_type": random.choice(["Standard", "Priority", "Weekend", "Rush"]),
            "confirmation_sent": random.choice([True, True, False]),
            "confirmation_channel": random.choice(["SMS", "WhatsApp", "Email", "Phone"]),
            "reminder_sent": random.choice([True, False]),
            "reminder_hours_before": random.choice([24, 48]),
            "customer_confirmed": random.choice([True, True, False]),
            "access_instructions": random.choice(["", "Key with guard", "Owner will open", "Lockbox code sent by SMS", "Call on arrival", "Tenant will attend"]),
            "reschedule_count": random.randint(0, 2),
            "cancellation_reason": random.choice(["", "", "Schedule conflict", "Property unavailable", "Weather"]) if random.random() < 0.1 else None,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "confirmed", "in_progress", "completed", "completed", "cancelled", "rescheduled", "no_access"]),
            "notes": random.choice(["", "Bring ladder", "Gate code required", "Large villa - allow extra time", "Client wants verbal debrief"]),
        }
