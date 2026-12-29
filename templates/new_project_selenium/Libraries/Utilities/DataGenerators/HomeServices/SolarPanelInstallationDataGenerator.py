import math
import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SolarPanelInstallationDataGenerator:
    """
    Robot Framework library for solar-installation test data: companies,
    technicians, customers, site assessments, solar panels, quotes, installation
    projects, maintenance visits, warranties and invoices.

    Generators are dynamic, derive system sizes, panel counts, energy production,
    savings, payback periods, project totals and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${company}= | Generate Solar Installation Company | city=Riyadh |
    | ${assessment}= | Generate Solar Site Assessment | monthly_bill=1500 |
    | ${quote}= | Generate Solar Installation Quote | battery_count=1 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SYSTEM_TYPES = ["On-Grid", "Off-Grid", "Hybrid", "Residential Rooftop", "Commercial Rooftop", "Ground-Mount", "Carport", "Battery-Backed"]
    PANEL_TYPES = ["Monocrystalline", "Polycrystalline", "Thin Film", "Bifacial", "N-Type TOPCon", "HJT", "PERC", "Half-Cut"]
    ROOF_TYPES = ["Flat Concrete", "Pitched Tile", "Metal Sheet", "Shingle", "Carport", "Ground", "Sandwich Panel"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["SolarTech", "SunPower Arabia", "GreenRay", "Desert Sun Solar", "Bright Energy", "Al Noor Solar", "EcoVolt", "SkySolar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SolarPanelInstallationDataGenerator.FIRST_NAMES)} {random.choice(SolarPanelInstallationDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Solar Installation System Types")
    def get_solar_installation_system_types(self):
        """Returns supported solar-installation system types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Solar Installation System Types |
        """
        return list(self.SYSTEM_TYPES)

    @keyword("Get Solar Installation Panel Types")
    def get_solar_installation_panel_types(self):
        """Returns supported solar-panel types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Solar Installation Panel Types |
        """
        return list(self.PANEL_TYPES)

    @keyword("Generate Solar Installation Company")
    def generate_solar_installation_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a solar installation company with crews, certifications, services, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``technical_director``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``system_types``, ``panel_types``, ``panel_brands``, ``inverter_brands``, ``licensed``, ``license_number``, ``license_expiry``, ``insured``, ``insurance_limit_sar``, ``battery_installation``, ``commercial_projects``, ``carport_solutions``, ``ground_mount``, ``monitoring_app``, ``net_metering_support``, ``financing_available``, ``free_assessment``, ``workmanship_warranty_years``, ``panel_warranty_years``, ``inverter_warranty_years``, ``service_radius_km``, ``inspection_price``, ``price_per_kw_from``, ``price_per_kw_to``, ``hourly_rate``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Installation Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"solc_{secrets.token_hex(4)}",
            "company_code": f"SOL-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "technical_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@solar.example.sa",
            "website": f"https://www.solar_{secrets.token_hex(2)}.example.sa",
            "technicians_count": random.randint(4, 80),
            "crews_count": random.randint(1, 16),
            "system_types": random.sample(self.SYSTEM_TYPES, k=random.randint(4, 7)),
            "panel_types": random.sample(self.PANEL_TYPES, k=random.randint(3, 6)),
            "panel_brands": random.sample(["Jinko", "Longi", "Canadian Solar", "Trina", "JA Solar", "REC", "SunPower", "First Solar"], k=random.randint(2, 5)),
            "inverter_brands": random.sample(["Huawei", "Sungrow", "Fronius", "SMA", "SolarEdge", "GoodWe", "Deye"], k=random.randint(2, 4)),
            "licensed": True,
            "license_number": f"SEC-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insured": True,
            "insurance_limit_sar": random.choice([1000000, 2000000, 5000000, 10000000]),
            "battery_installation": random.choice([True, True, False]),
            "commercial_projects": random.choice([True, True, False]),
            "carport_solutions": random.choice([True, False]),
            "ground_mount": random.choice([True, False]),
            "monitoring_app": random.choice([True, True, False]),
            "net_metering_support": random.choice([True, True, True]),
            "financing_available": random.choice([True, False]),
            "free_assessment": random.choice([True, True, False]),
            "workmanship_warranty_years": random.choice([1, 2, 5, 10]),
            "panel_warranty_years": random.choice([10, 12, 15, 25]),
            "inverter_warranty_years": random.choice([5, 7, 10, 12]),
            "service_radius_km": random.randint(20, 300),
            "inspection_price": round(random.uniform(150, 500), 2),
            "price_per_kw_from": round(random.uniform(1600, 2400), 2),
            "price_per_kw_to": round(random.uniform(2500, 4200), 2),
            "hourly_rate": round(random.uniform(100, 320), 2),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "07:00-22:00", "24/7"]),
            "staff_count": random.randint(8, 120),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "Net metering support", "Battery certified", "Commercial projects", "25-year panel warranty"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Technician")
    def generate_solar_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a solar technician with specialty, certifications, experience, vehicle and rating.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``equipment``, ``projects_completed``, ``hourly_rate``, ``rating``, ``on_call``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Technician |
        """
        company = company or self.generate_solar_installation_company()
        name = name or self._person()
        record = {
            "technician_id": f"soltech_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@technician.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Rooftop Installation", "Electrical Wiring", "Inverter Setup", "Battery Installation", "Commissioning", "Maintenance", "Troubleshooting", "Structural Mounting", "Net Metering"]),
            "certifications": random.sample(["Electrical Safety", "Working at Height", "Solar PV Installation", "Battery Certification", "First Aid", "SCADA / Monitoring", "Crane Signal"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 3)),
            "vehicle": random.choice(["Service Van", "Pickup", "Truck", "2 Service Vans"]),
            "equipment": random.sample(["MC4 crimpers", "Multimeter", "Thermal camera", "Safety harness", "Ladder", "Inverter toolkit", "Drone survey kit"], k=random.randint(2, 5)),
            "projects_completed": random.randint(10, 1200),
            "hourly_rate": round(random.uniform(80, 280), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "on_call": random.choice([True, True, False]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_job", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Battery certified", "High-rise specialist", "Electrical expert", "Commissioning lead"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Customer")
    def generate_solar_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a solar customer with property type, address, monthly bill and preferred service times.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``electricity_bill_monthly_sar``, ``roof_area_sqm``, ``preferred_time``, ``access_instructions``, ``decision_maker``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Customer |
        """
        company = company or self.generate_solar_installation_company()
        name = name or self._person()
        record = {
            "customer_id": f"solcu_{secrets.token_hex(4)}",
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
            "electricity_bill_monthly_sar": round(random.uniform(300, 25000), 2),
            "roof_area_sqm": round(random.uniform(80, 2500), 1),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Parking available"]),
            "decision_maker": random.choice([True, True, False]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["lead", "active", "active", "contracted", "installed", "inactive"]),
            "notes": random.choice(["", "High electricity bill", "Wants battery", "Commercial site", "Net metering enquiry"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Site Assessment")
    def generate_solar_site_assessment(self, company=None, customer=None, roof_type=None, monthly_bill=None, roof_area_sqm=None, assessment_date=None, status=None, overrides=None):
        """Generates a site assessment that derives system size, annual production, savings and payback.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``roof_type`` (default ``None``): Optional roof type override; a realistic value is chosen when omitted.
        - ``monthly_bill`` (default ``None``): Optional monthly bill value; the default or a generated value is used when omitted.
        - ``roof_area_sqm`` (default ``None``): Optional roof area sqm value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``assessor_name``, ``roof_type``, ``building_height_floors``, ``roof_area_sqm``, ``usable_area_sqm``, ``roof_orientation``, ``roof_tilt_degrees``, ``shading_level``, ``structural_condition``, ``monthly_bill_sar``, ``system_size_kw``, ``annual_production_kwh``, ``monthly_savings_sar``, ``estimated_system_cost``, ``payback_years``, ``co2_offset_tons_yearly``, ``recommended_system_type``, ``recommended_panel_type``, ``battery_recommended``, ``net_metering_required``, ``permits_required``, ``drone_survey_done``, ``photos_count``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Site Assessment |
        """
        company = company or self.generate_solar_installation_company()
        customer = customer or self.generate_solar_customer(company=company)
        roof_type = roof_type or random.choice(self.ROOF_TYPES)
        bill = float(monthly_bill) if monthly_bill is not None else float(customer.get("electricity_bill_monthly_sar", 1200.0))
        area = float(roof_area_sqm) if roof_area_sqm is not None else float(customer.get("roof_area_sqm", 200.0))
        day = date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0)
        # Rough sizing: ~1 kW per 6 sqm, capped by monthly usage (bill / 0.18 SAR/kWh / 1600 kWh per kW-year).
        by_area = max(1.0, area / 6.0)
        by_bill = max(1.0, bill / 0.18 / 1450.0)
        size_kw = round(min(by_area, by_bill), 2)
        annual_kwh = round(size_kw * 1650.0, 1)
        monthly_savings = round(min(bill * 0.85, annual_kwh * 0.18 / 12.0), 2)
        system_cost = round(size_kw * random.uniform(1900, 3200), 2)
        payback_years = round(system_cost / max(1.0, monthly_savings * 12.0), 1)
        record = {
            "assessment_id": f"solsa_{secrets.token_hex(4)}",
            "assessment_code": f"ASM-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "date": day.isoformat(),
            "assessor_name": self._person(),
            "roof_type": roof_type,
            "building_height_floors": random.randint(1, 12),
            "roof_area_sqm": area,
            "usable_area_sqm": round(area * random.uniform(0.65, 0.9), 1),
            "roof_orientation": random.choice(["South", "South-East", "South-West", "East", "West", "Flat"]),
            "roof_tilt_degrees": random.choice([0, 5, 10, 15, 20, 25, 30]),
            "shading_level": random.choice(["None", "Low", "Moderate", "High"]),
            "structural_condition": random.choice(["Excellent", "Good", "Fair", "Needs reinforcement"]),
            "monthly_bill_sar": bill,
            "system_size_kw": size_kw,
            "annual_production_kwh": annual_kwh,
            "monthly_savings_sar": monthly_savings,
            "estimated_system_cost": system_cost,
            "payback_years": payback_years,
            "co2_offset_tons_yearly": round(annual_kwh * 0.55 / 1000.0, 2),
            "recommended_system_type": random.choice(company.get("system_types", self.SYSTEM_TYPES)),
            "recommended_panel_type": random.choice(company.get("panel_types", self.PANEL_TYPES)),
            "battery_recommended": bill >= 2500 or random.choice([True, False]),
            "net_metering_required": True,
            "permits_required": random.choice([True, True, False]),
            "drone_survey_done": random.choice([True, True, False]),
            "photos_count": random.randint(3, 24),
            "company": company,
            "customer": customer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Good solar exposure", "Shading from trees", "Structural check advised", "Battery recommended"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Panel Product")
    def generate_solar_panel_product(self, company=None, brand=None, wattage=None, panel_type=None, price=None, status=None, overrides=None):
        """Generates a solar panel with type, wattage, efficiency, dimensions, warranty, price and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``wattage`` (default ``None``): Optional panel wattage in watts.
        - ``panel_type`` (default ``None``): Optional panel type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``panel_id``, ``panel_code``, ``company_id``, ``brand``, ``model``, ``panel_type``, ``wattage``, ``efficiency_percent``, ``length_mm``, ``width_mm``, ``area_sqm``, ``weight_kg``, ``cell_count``, ``frame_material``, ``glass_type``, ``bifacial``, ``max_system_voltage``, ``temperature_coefficient``, ``warranty_years``, ``performance_warranty_years``, ``unit_price``, ``price_per_watt``, ``in_stock``, ``stock_count``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Panel Product |
        """
        company = company or self.generate_solar_installation_company()
        brand = brand or random.choice(company.get("panel_brands", ["Jinko", "Longi", "Canadian Solar", "Trina"]))
        panel_type = panel_type or random.choice(company.get("panel_types", self.PANEL_TYPES))
        watts = int(wattage) if wattage is not None else random.choice([400, 430, 450, 500, 550, 580, 600, 650, 700])
        efficiency = round(random.uniform(19.0, 23.5), 1)
        length = random.choice([1722, 1762, 1800, 2115, 2172, 2278])
        width = random.choice([1035, 1100, 1134, 1303])
        unit_price = float(price) if price is not None else round(watts * random.uniform(0.75, 1.15), 2)
        record = {
            "panel_id": f"solp_{secrets.token_hex(4)}",
            "panel_code": f"PNL-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "brand": brand,
            "model": f"{brand[:3].upper()}-{watts}W-{random.randint(100, 999)}",
            "panel_type": panel_type,
            "wattage": watts,
            "efficiency_percent": efficiency,
            "length_mm": length,
            "width_mm": width,
            "area_sqm": round(length * width / 1000000.0, 2),
            "weight_kg": round(random.uniform(19.0, 32.0), 1),
            "cell_count": random.choice([108, 120, 132, 144, 156]),
            "frame_material": random.choice(["Anodized Aluminum", "Black Aluminum", "Composite"]),
            "glass_type": random.choice(["Tempered", "Dual Glass", "Anti-Reflective", "Bifacial Glass"]),
            "bifacial": "Bifacial" in str(panel_type),
            "max_system_voltage": 1500,
            "temperature_coefficient": round(random.uniform(-0.35, -0.25), 2),
            "warranty_years": int(company.get("panel_warranty_years", 15) or 15),
            "performance_warranty_years": random.choice([25, 30, 35]),
            "unit_price": unit_price,
            "price_per_watt": round(unit_price / watts, 3),
            "in_stock": random.choice([True, True, True, False]),
            "stock_count": random.randint(0, 1200),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "low_stock", "discontinued"]),
            "notes": random.choice(["", "High efficiency", "Bifacial option", "Tier 1 brand", "Popular residential panel"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Installation Quote")
    def generate_solar_installation_quote(self, company=None, customer=None, assessment=None, panel=None, battery_count=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a quote with derived panel count, equipment, labor, battery, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``panel`` (default ``None``): Optional panel value; the default or a generated value is used when omitted.
        - ``battery_count`` (default ``None``): Optional number of battery items; randomized when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``assessment_id``, ``date``, ``valid_until``, ``system_size_kw``, ``panel_id``, ``panel_brand``, ``panel_wattage``, ``panels_count``, ``battery_count``, ``estimated_annual_kwh``, ``panel_cost``, ``inverter_cost``, ``mounting_cost``, ``battery_cost``, ``labor_cost``, ``permit_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_days``, ``estimated_payback_years``, ``workmanship_warranty_years``, ``approved``, ``company``, ``customer``, ``assessment``, ``panel``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Installation Quote |
        """
        company = company or self.generate_solar_installation_company()
        customer = customer or self.generate_solar_customer(company=company)
        assessment = assessment or self.generate_solar_site_assessment(company=company, customer=customer)
        panel = panel or self.generate_solar_panel_product(company=company)
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        batteries = int(battery_count) if battery_count is not None else random.choice([0, 0, 1, 2, 3])
        system_kw = float(assessment.get("system_size_kw", 5.0) or 5.0)
        wattage = int(panel.get("wattage", 550) or 550)
        panels_count = max(1, int(math.ceil(system_kw * 1000.0 / wattage)))
        panel_cost = round(panels_count * float(panel.get("unit_price", 450.0)), 2)
        inverter_cost = round(system_kw * random.uniform(350, 650), 2)
        mounting_cost = round(system_kw * random.uniform(250, 500), 2)
        battery_cost = round(batteries * random.uniform(6000, 12000), 2)
        labor_cost = round(system_kw * random.uniform(300, 700), 2)
        permit_cost = round(random.uniform(300, 1500), 2)
        subtotal = round(panel_cost + inverter_cost + mounting_cost + battery_cost + labor_cost + permit_cost, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "quote_id": f"solq_{secrets.token_hex(4)}",
            "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "assessment_id": assessment.get("assessment_id"),
            "date": day.isoformat(),
            "valid_until": (day + timedelta(days=random.choice([14, 21, 30]))).isoformat(),
            "system_size_kw": system_kw,
            "panel_id": panel.get("panel_id"),
            "panel_brand": panel.get("brand"),
            "panel_wattage": wattage,
            "panels_count": panels_count,
            "battery_count": batteries,
            "estimated_annual_kwh": assessment.get("annual_production_kwh"),
            "panel_cost": panel_cost,
            "inverter_cost": inverter_cost,
            "mounting_cost": mounting_cost,
            "battery_cost": battery_cost,
            "labor_cost": labor_cost,
            "permit_cost": permit_cost,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "estimated_days": random.choice([2, 3, 4, 5, 7, 10]),
            "estimated_payback_years": assessment.get("payback_years"),
            "workmanship_warranty_years": int(company.get("workmanship_warranty_years", 5) or 5),
            "approved": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "assessment": assessment,
            "panel": panel,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Battery included", "Net metering support", "Includes installation", "Valid for 30 days"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Installation Project")
    def generate_solar_installation_project(self, company=None, customer=None, quote=None, technician=None, start_date=None, days=None, status=None, overrides=None):
        """Generates an installation project with schedule, crew, materials, costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``system_size_kw``, ``panels_count``, ``battery_count``, ``start_date``, ``end_date``, ``duration_days``, ``crew_size``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``roof_work_done``, ``wiring_done``, ``inverter_installed``, ``battery_installed``, ``commissioning_done``, ``net_meter_application_submitted``, ``monitoring_configured``, ``safety_inspection_passed``, ``photos_count``, ``company``, ``customer``, ``quote``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Installation Project |
        """
        company = company or self.generate_solar_installation_company()
        customer = customer or self.generate_solar_customer(company=company)
        quote = quote or self.generate_solar_installation_quote(company=company, customer=customer)
        technician = technician or self.generate_solar_technician(company=company)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(days) if days is not None else random.choice([2, 3, 4, 5, 7, 10])
        material_cost = round(float(quote.get("panel_cost", 0.0)) + float(quote.get("inverter_cost", 0.0)) + float(quote.get("mounting_cost", 0.0)) + float(quote.get("battery_cost", 0.0)), 2)
        labor_cost = round(float(quote.get("labor_cost", 0.0)) * max(1.0, duration / max(1, int(quote.get("estimated_days", 4) or 4))), 2)
        subtotal = round(material_cost + labor_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "project_id": f"solpj_{secrets.token_hex(4)}",
            "project_code": f"PRJ-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "quote_id": quote.get("quote_id"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "system_size_kw": quote.get("system_size_kw"),
            "panels_count": quote.get("panels_count"),
            "battery_count": quote.get("battery_count"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "duration_days": duration,
            "crew_size": random.randint(2, 10),
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "roof_work_done": random.choice([True, True, False]),
            "wiring_done": random.choice([True, True, False]),
            "inverter_installed": random.choice([True, True, False]),
            "battery_installed": int(quote.get("battery_count", 0) or 0) > 0,
            "commissioning_done": random.choice([True, True, False]),
            "net_meter_application_submitted": random.choice([True, True, False]),
            "monitoring_configured": random.choice([True, True, False]),
            "safety_inspection_passed": random.choice([True, True, False]),
            "photos_count": random.randint(4, 30),
            "company": company,
            "customer": customer,
            "quote": quote,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "in_progress", "commissioning", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Crew assigned", "Inverter installed", "Commissioning tests passed", "Net meter application sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Maintenance Visit")
    def generate_solar_maintenance_visit(self, company=None, project=None, technician=None, visit_date=None, hours=None, status=None, overrides=None):
        """Generates a maintenance visit with tasks, hours, labor, parts, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``project_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``start_time``, ``duration_hours``, ``visit_type``, ``tasks``, ``panels_cleaned``, ``performance_before_kw``, ``performance_after_kw``, ``faults_found``, ``parts_replaced``, ``labor_cost``, ``parts_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``customer_signature``, ``company``, ``project``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Maintenance Visit |
        """
        company = company or self.generate_solar_installation_company()
        project = project or self.generate_solar_installation_project(company=company)
        technician = technician or self.generate_solar_technician(company=company)
        day = date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else random.choice([1, 1.5, 2, 3, 4])
        labor_cost = round(float(technician.get("hourly_rate", 160.0)) * duration, 2)
        parts_cost = round(random.choice([0, 0, 150, 350, 800, 1500]), 2)
        subtotal = round(labor_cost + parts_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "visit_id": f"solmv_{secrets.token_hex(4)}",
            "visit_code": f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "project_id": project.get("project_id"),
            "customer_id": project.get("customer_id"),
            "customer_name": project.get("customer_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "13:00", "15:00"]),
            "duration_hours": duration,
            "visit_type": random.choice(["Routine Inspection", "Panel Cleaning", "Inverter Check", "Performance Review", "Fault Diagnosis", "Battery Check", "Annual Service"]),
            "tasks": random.sample(["Clean panels", "Check connections", "Inspect inverter", "Thermal scan", "Update firmware", "Check battery", "Verify monitoring", "Tighten mounting"], k=random.randint(2, 5)),
            "panels_cleaned": random.randint(0, int(project.get("panels_count", 20) or 20)),
            "performance_before_kw": round(random.uniform(1.0, 10.0), 2),
            "performance_after_kw": round(random.uniform(1.0, 10.0), 2),
            "faults_found": random.randint(0, 3),
            "parts_replaced": random.sample(["None", "MC4 connector", "Fuse", "Surge protector", "Monitoring dongle", "Fan module"], k=random.randint(1, 2)),
            "labor_cost": labor_cost,
            "parts_cost": parts_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "customer_signature": random.choice([True, True, False]),
            "company": company,
            "project": project,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Panels cleaned", "Performance improved", "Fault fixed", "Next service in 6 months"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Warranty")
    def generate_solar_warranty(self, company=None, project=None, warranty_type=None, warranty_years=None, start_date=None, status=None, overrides=None):
        """Generates a warranty with coverage, exclusions, dates, claim state and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``warranty_type`` (default ``None``): Optional warranty type override; a realistic value is chosen when omitted.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``project_id``, ``customer_id``, ``customer_name``, ``warranty_type``, ``warranty_years``, ``start_date``, ``expiry_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_inspection_required``, ``claim_active``, ``claim_description``, ``company``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Warranty |
        """
        company = company or self.generate_solar_installation_company()
        project = project or self.generate_solar_installation_project(company=company)
        years = int(warranty_years) if warranty_years is not None else random.choice([5, 10, 12, 15, 20, 25])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record = {
            "warranty_id": f"solw_{secrets.token_hex(4)}",
            "warranty_number": f"WAR-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "project_id": project.get("project_id"),
            "customer_id": project.get("customer_id"),
            "customer_name": project.get("customer_name"),
            "warranty_type": warranty_type or random.choice(["Workmanship", "Panel Performance", "Inverter", "Battery", "Workmanship + Equipment"]),
            "warranty_years": years,
            "start_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=365 * years)).isoformat(),
            "coverage": random.sample(["Labor", "Panels", "Inverter", "Mounting", "Battery", "Monitoring", "Annual inspection"], k=random.randint(2, 4)),
            "exclusions": random.sample(["Acts of God", "Unauthorized modifications", "Grid outages", "Impact damage", "Lack of maintenance", "Theft"], k=random.randint(1, 3)),
            "transferable": random.choice([True, True, False]),
            "annual_inspection_required": random.choice([True, True, False]),
            "claim_active": random.choice([False, False, True]),
            "claim_description": random.choice(["None", "Inverter fault", "Panel underperformance", "Battery issue", None]),
            "company": company,
            "project": project,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "claim_open", "expired", "void"]),
            "notes": random.choice(["", "Register on portal", "Annual inspection advised", "Keep installation report", "Coverage transferable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Installation Invoice")
    def generate_solar_installation_invoice(self, company=None, quote=None, project=None, maintenance_visit=None, warranty=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled solar invoice from quotes, projects, maintenance visits and warranties.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``warranty`` (default ``None``): Optional warranty value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Installation Invoice |
        """
        company = company or self.generate_solar_installation_company()
        items = []
        if quote:
            items.append({"description": f"Solar system quote ({quote.get('system_size_kw', 0)} kW, {quote.get('panels_count', 0)} panels)", "quantity": 1, "unit_price": float(quote.get("subtotal", 0.0))})
        if project:
            items.append({"description": f"Installation project {project.get('project_code', '')}", "quantity": 1, "unit_price": float(project.get("material_cost", 0.0))})
            if float(project.get("labor_cost", 0.0) or 0.0) > 0:
                items.append({"description": "Installation labor", "quantity": 1, "unit_price": float(project.get("labor_cost", 0.0))})
        if maintenance_visit:
            items.append({"description": f"Maintenance visit: {maintenance_visit.get('visit_type', '')}", "quantity": 1, "unit_price": float(maintenance_visit.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Solar site assessment", "quantity": 1, "unit_price": float(company.get("inspection_price", 300.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"soli_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SOL-{random.randint(100000, 999999)}",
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
            "payment_method": random.choice(["Card", "Bank Transfer", "Cheque", "Apple Pay"]),
            "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Project included", "Warranty included", "Maintenance included"]),
        }
        return self._merge_overrides(record, overrides)
