import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WindowCleaningDataGenerator:
    """
    Robot Framework library for window-cleaning test data: companies,
    technicians, customers, properties, quotes, jobs, inspections, solar panel
    cleaning, maintenance plans and invoices.

    Generators are dynamic, derive quote pricing, visit schedules and job totals
    from property and plan records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Window Cleaning Company | city=Riyadh |
    | ${property}= | Generate Window Cleaning Property | window_count=40 |
    | ${quote}= | Generate Window Cleaning Quote | property=${property} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Interior & Exterior Windows", "High-Rise Windows", "Storefront Windows", "Skylights", "Solar Panel Cleaning", "Gutter Cleaning", "Pressure Washing", "Post-Construction Cleaning", "Emergency Cleaning"]
    PROPERTY_TYPES = ["Villa", "Apartment", "Office", "Retail Store", "Restaurant", "Hotel", "School", "Hospital", "Warehouse", "Tower"]
    FREQUENCIES = ["Weekly", "Every 2 weeks", "Monthly", "Quarterly", "Every 6 months", "Annual", "One-time"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Diplomatic Quarter"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Crystal Clear Windows", "Sparkle Glass", "Sky View Cleaning", "Shine Pros", "Clear Day Services", "Gulf Window Care", "Pure Glass", "Rapid Clean"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WindowCleaningDataGenerator.FIRST_NAMES)} {random.choice(WindowCleaningDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Window Cleaning Service Types")
    def get_window_cleaning_service_types(self):
        """Returns supported window cleaning service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Window Cleaning Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Window Cleaning Property Types")
    def get_window_cleaning_property_types(self):
        """Returns supported property types for window cleaning.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Window Cleaning Property Types |
        """
        return list(self.PROPERTY_TYPES)

    @keyword("Generate Window Cleaning Company")
    def generate_window_cleaning_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a window-cleaning company with crews, vans, equipment, services, safety and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``service_types``, ``property_types``, ``technicians_count``, ``vans_count``, ``water_fed_poles``, ``pure_water_system``, ``reverse_osmosis``, ``rope_access``, ``scissor_lifts``, ``safety_certified``, ``insured``, ``eco_friendly_products``, ``gutter_vacuum``, ``solar_panel_service``, ``license_number``, ``license_expiry``, ``base_callout_fee``, ``price_per_window``, ``price_per_sqm``, ``hourly_rate``, ``high_rise_fee``, ``service_radius_km``, ``working_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        vans = random.randint(1, 18)
        record = {
            "company_id": f"wcc_{secrets.token_hex(4)}",
            "company_code": f"WCC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"service_{secrets.token_hex(3)}@windowcleaning.example.sa",
            "website": f"https://www.windowcleaning_{secrets.token_hex(2)}.example.sa",
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(5, 8)),
            "property_types": random.sample(self.PROPERTY_TYPES, k=random.randint(5, 9)),
            "technicians_count": random.randint(2, 50),
            "vans_count": vans,
            "water_fed_poles": random.randint(vans, vans * 4),
            "pure_water_system": random.choice([True, True, False]),
            "reverse_osmosis": random.choice([True, True, False]),
            "rope_access": random.choice([True, False]),
            "scissor_lifts": random.randint(0, 4),
            "safety_certified": True,
            "insured": True,
            "eco_friendly_products": random.choice([True, True, False]),
            "gutter_vacuum": random.choice([True, True, False]),
            "solar_panel_service": random.choice([True, True, False]),
            "license_number": f"MUN-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "base_callout_fee": round(random.uniform(50, 180), 2),
            "price_per_window": round(random.uniform(8, 28), 2),
            "price_per_sqm": round(random.uniform(3, 14), 2),
            "hourly_rate": round(random.uniform(100, 320), 2),
            "high_rise_fee": round(random.uniform(150, 600), 2),
            "service_radius_km": random.randint(10, 150),
            "working_hours": random.choice(["07:00-19:00", "08:00-18:00", "06:00-21:00", "24/7"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1800),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "Pure water system", "High-rise certified", "Eco-friendly products", "Same-day service"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Technician")
    def generate_window_cleaning_technician(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a window-cleaning technician with certifications, specialty, equipment and experience.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``phone``, ``email``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``van_number``, ``jobs_completed``, ``languages``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Technician |
        """
        company = company or self.generate_window_cleaning_company()
        name = name or self._person()
        record = {
            "technician_id": f"wct_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@wc-tech.example.sa",
            "specialty": specialty or random.choice(["Residential Windows", "High-Rise", "Storefront", "Solar Panels", "Gutter Cleaning", "Pressure Washing", "Post-Construction", "Skylights"]),
            "certifications": random.sample(["Working at Height", "Rope Access Level 1", "Rope Access Level 2", "Scissor Lift Operator", "First Aid", "Safety Harness", "Water Fed Pole Certified"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "shift": random.choice(["Day", "Morning", "Evening", "Rotating", "On-call"]),
            "van_number": f"VAN-{random.randint(1, 30):02d}",
            "jobs_completed": random.randint(20, 3500),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_job", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "High-rise specialist", "Rope access certified", "Solar panel trained", "Night emergency"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Customer")
    def generate_window_cleaning_customer(self, company=None, name=None, property_type=None, status=None, overrides=None):
        """Generates a window-cleaning customer with property type, address, contact and service frequency.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``properties_count``, ``service_frequency``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Customer |
        """
        company = company or self.generate_window_cleaning_company()
        name = name or self._person()
        record = {
            "customer_id": f"wccu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "property_type": property_type or random.choice(company.get("property_types", self.PROPERTY_TYPES)),
            "city": company.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "properties_count": random.randint(1, 6),
            "service_frequency": random.choice(self.FREQUENCIES),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Any"]),
            "access_instructions": random.choice(["", "Gate code provided", "Call on arrival", "Security desk", "Parking available"]),
            "loyalty_points": random.randint(0, 800),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "new", "overdue", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Large property", "Needs annual reminder", "Commercial contract"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Property")
    def generate_window_cleaning_property(self, company=None, customer=None, property_type=None, floors=None, window_count=None, status=None, overrides=None):
        """Generates a property with floors, windows, glass area, last cleaning, frequency and next due date.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``floors`` (default ``None``): Optional floors value; the default or a generated value is used when omitted.
        - ``window_count`` (default ``None``): Optional number of window items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``property_id``, ``property_code``, ``company_id``, ``customer_id``, ``customer_name``, ``property_type``, ``name``, ``city``, ``district``, ``address``, ``floors``, ``high_rise``, ``window_count``, ``glass_area_sqm``, ``glass_type``, ``frame_type``, ``has_balconies``, ``has_skylights``, ``has_solar_panels``, ``solar_panels_count``, ``last_cleaned_date``, ``cleaning_frequency``, ``interval_days``, ``next_cleaning_due_date``, ``days_until_due``, ``condition``, ``company``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Property |
        """
        company = company or self.generate_window_cleaning_company()
        customer = customer or self.generate_window_cleaning_customer(company=company)
        property_type = property_type or customer.get("property_type", random.choice(self.PROPERTY_TYPES))
        floors = int(floors) if floors is not None else random.randint(1, 40)
        windows = int(window_count) if window_count is not None else random.randint(10, 400)
        last_clean = self._now().date() - timedelta(days=random.randint(10, 240))
        interval = random.choice([14, 30, 90, 180, 365])
        record = {
            "property_id": f"wcp_{secrets.token_hex(4)}",
            "property_code": f"PROP-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "property_type": property_type,
            "name": f"{customer.get('name', 'Customer')} {property_type}",
            "city": customer.get("city", company.get("city")),
            "district": customer.get("district", random.choice(self.DISTRICTS)),
            "address": random.choice(["King Fahd Road", "Olaya Street", "Tahlia Street", "Corniche Road"]),
            "floors": floors,
            "high_rise": floors >= 5,
            "window_count": windows,
            "glass_area_sqm": round(windows * random.uniform(1.2, 4.5), 1),
            "glass_type": random.choice(["Tinted", "Clear", "Reflective", "Double glazed", "Tempered"]),
            "frame_type": random.choice(["Aluminum", "UPVC", "Wood", "Steel"]),
            "has_balconies": random.choice([True, True, False]),
            "has_skylights": random.choice([False, False, True]),
            "has_solar_panels": random.choice([False, False, True]),
            "solar_panels_count": random.randint(0, 80),
            "last_cleaned_date": last_clean.isoformat(),
            "cleaning_frequency": customer.get("service_frequency", random.choice(self.FREQUENCIES)),
            "interval_days": interval,
            "next_cleaning_due_date": (last_clean + timedelta(days=interval)).isoformat(),
            "days_until_due": ((last_clean + timedelta(days=interval)) - self._now().date()).days,
            "condition": random.choice(["Good", "Good", "Fair", "Dirty", "Very dirty"]),
            "company": company,
            "customer": customer,
            "status": status or random.choice(["active", "active", "active", "due_soon", "overdue", "needs_cleaning", "inactive"]),
            "notes": random.choice(["", "High access needed", "Skylights included", "Solar panels need cleaning", "Storefront schedule"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Quote")
    def generate_window_cleaning_quote(self, company=None, customer=None, property=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a window-cleaning quote with window pricing, fees, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``property_id``, ``date``, ``valid_until``, ``service_type``, ``windows_count``, ``interior_included``, ``exterior_included``, ``price_per_window``, ``window_total``, ``callout_fee``, ``high_rise_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``crew_size``, ``approved``, ``company``, ``customer``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Quote |
        """
        company = company or self.generate_window_cleaning_company()
        customer = customer or self.generate_window_cleaning_customer(company=company)
        property = property or self.generate_window_cleaning_property(company=company, customer=customer)
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        windows = int(property.get("window_count", 40) or 40)
        price_per_window = float(company.get("price_per_window", 15.0))
        interior_exterior = random.choice([True, True, False])
        window_total = round(windows * price_per_window * (1.6 if interior_exterior else 1.0), 2)
        callout = float(company.get("base_callout_fee", 100.0))
        high_rise = float(company.get("high_rise_fee", 300.0)) if property.get("high_rise") else 0.0
        subtotal = round(window_total + callout + high_rise, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "quote_id": f"wcq_{secrets.token_hex(4)}",
            "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "property_id": property.get("property_id"),
            "date": day.isoformat(),
            "valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "service_type": random.choice(company.get("service_types", self.SERVICE_TYPES)),
            "windows_count": windows,
            "interior_included": interior_exterior,
            "exterior_included": True,
            "price_per_window": price_per_window,
            "window_total": window_total,
            "callout_fee": callout,
            "high_rise_fee": high_rise,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "estimated_hours": round(windows * random.uniform(0.08, 0.25) + (1.5 if property.get("high_rise") else 0.5), 1),
            "crew_size": random.randint(1, 6),
            "approved": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "property": property,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Includes frames", "Skylights quoted separately", "High-rise equipment included", "Valid for 14 days"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Job")
    def generate_window_cleaning_job(self, company=None, property=None, technician=None, service_date=None, hours=None, status=None, overrides=None):
        """Generates a cleaning job with crew, hours, windows cleaned, labor, supplies, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``property_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``service_type``, ``date``, ``arrival_window``, ``hours``, ``crew_size``, ``windows_cleaned``, ``interior_cleaned``, ``exterior_cleaned``, ``skylights_cleaned``, ``solar_panels_cleaned``, ``water_used_liters``, ``pure_water_used``, ``labor_cost``, ``supplies_cost``, ``high_rise_fee``, ``subtotal``, ``vat_amount``, ``total``, ``before_photos``, ``after_photos``, ``quality_check_passed``, ``next_due_date``, ``company``, ``property``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Job |
        """
        company = company or self.generate_window_cleaning_company()
        property = property or self.generate_window_cleaning_property(company=company)
        technician = technician or self.generate_window_cleaning_technician(company=company)
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else round(random.uniform(1.0, 6.0), 1)
        windows = int(property.get("window_count", 40) or 40)
        hourly = float(company.get("hourly_rate", 180.0))
        labor = round(duration * hourly, 2)
        supplies = round(random.uniform(10, 180), 2)
        high_rise = float(company.get("high_rise_fee", 300.0)) if property.get("high_rise") else 0.0
        subtotal = round(labor + supplies + high_rise, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "job_id": f"wcj_{secrets.token_hex(4)}",
            "job_code": f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "property_id": property.get("property_id"),
            "customer_id": property.get("customer_id"),
            "customer_name": property.get("customer_name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "service_type": random.choice(company.get("service_types", self.SERVICE_TYPES)),
            "date": day.isoformat(),
            "arrival_window": random.choice(["07:00-09:00", "09:00-11:00", "11:00-13:00", "13:00-15:00", "15:00-17:00"]),
            "hours": duration,
            "crew_size": random.randint(1, 5),
            "windows_cleaned": windows,
            "interior_cleaned": random.choice([True, True, False]),
            "exterior_cleaned": True,
            "skylights_cleaned": random.choice([True, False]) if property.get("has_skylights") else False,
            "solar_panels_cleaned": 0,
            "water_used_liters": random.randint(50, 900),
            "pure_water_used": random.choice([True, True, False]),
            "labor_cost": labor,
            "supplies_cost": supplies,
            "high_rise_fee": high_rise,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "before_photos": random.randint(1, 6),
            "after_photos": random.randint(1, 8),
            "quality_check_passed": random.choice([True, True, False]),
            "next_due_date": (day + timedelta(days=int(property.get("interval_days", 30) or 30))).isoformat(),
            "company": company,
            "property": property,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "dispatched", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Customer satisfied", "Streak-free finish", "Extra frames cleaned", "Reminder scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Inspection")
    def generate_window_cleaning_inspection(self, company=None, property=None, inspector=None, inspection_date=None, status=None, overrides=None):
        """Generates a quality inspection with windows checked, streak count, score, pass/fail and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``property_id``, ``customer_id``, ``inspector_id``, ``inspector_name``, ``date``, ``inspection_type``, ``windows_checked``, ``streaks_count``, ``smudges_count``, ``hard_water_spots``, ``frames_checked``, ``score``, ``result``, ``reclean_required``, ``photos_count``, ``report_sent``, ``next_inspection_date``, ``company``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Inspection |
        """
        company = company or self.generate_window_cleaning_company()
        property = property or self.generate_window_cleaning_property(company=company)
        inspector = inspector or self.generate_window_cleaning_technician(company=company, specialty="Residential Windows")
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        checked = random.randint(10, int(property.get("window_count", 50) or 50) + 1)
        streaks = random.randint(0, max(1, checked // 10))
        smudges = random.randint(0, max(1, checked // 20))
        score = max(0, 100 - streaks * 6 - smudges * 3)
        passed = score >= 85
        record = {
            "inspection_id": f"wci_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "property_id": property.get("property_id"),
            "customer_id": property.get("customer_id"),
            "inspector_id": inspector.get("technician_id"),
            "inspector_name": inspector.get("name"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Post-job", "Routine", "Complaint", "Quality Audit", "Pre-handover"]),
            "windows_checked": checked,
            "streaks_count": streaks,
            "smudges_count": smudges,
            "hard_water_spots": random.randint(0, 5),
            "frames_checked": random.choice([True, True, False]),
            "score": score,
            "result": "pass" if passed else "fail",
            "reclean_required": not passed,
            "photos_count": random.randint(2, 14),
            "report_sent": random.choice([True, True, False]),
            "next_inspection_date": (day + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "company": company,
            "property": property,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Streak-free finish", "Reclean requested", "Customer satisfied", "Report emailed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Solar Panel Cleaning")
    def generate_solar_panel_cleaning(self, company=None, customer=None, property=None, service_date=None, panel_count=None, status=None, overrides=None):
        """Generates a solar panel cleaning with panel count, hours, water use, cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``panel_count`` (default ``None``): Optional number of panel items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cleaning_id``, ``cleaning_code``, ``company_id``, ``customer_id``, ``customer_name``, ``property_id``, ``date``, ``panel_count``, ``roof_type``, ``hours``, ``water_used_liters``, ``deionized_water``, ``panel_condition_before``, ``panel_condition_after``, ``performance_gain_percent``, ``price_per_panel``, ``subtotal``, ``vat_amount``, ``total``, ``company``, ``customer``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Panel Cleaning |
        """
        company = company or self.generate_window_cleaning_company()
        customer = customer or self.generate_window_cleaning_customer(company=company, property_type="Villa")
        property = property or self.generate_window_cleaning_property(company=company, customer=customer)
        day = date.fromisoformat(str(service_date)) if service_date else self._date_from_days(0)
        panels = int(panel_count) if panel_count is not None else random.randint(8, 160)
        hours = round(panels / random.uniform(12, 30), 1)
        per_panel = round(random.uniform(6, 18), 2)
        subtotal = round(panels * per_panel, 2)
        water = panels * random.randint(2, 6)
        vat = round(subtotal * 0.15, 2)
        record = {
            "cleaning_id": f"wcsp_{secrets.token_hex(4)}",
            "cleaning_code": f"SOLAR-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "property_id": property.get("property_id"),
            "date": day.isoformat(),
            "panel_count": panels,
            "roof_type": random.choice(["Flat", "Pitched", "Tiled", "Metal", "Ground mount"]),
            "hours": hours,
            "water_used_liters": water,
            "deionized_water": random.choice([True, True, False]),
            "panel_condition_before": random.choice(["Dusty", "Dusty", "Bird droppings", "Sandy", "Light dust"]),
            "panel_condition_after": "Clean",
            "performance_gain_percent": round(random.uniform(2, 18), 1),
            "price_per_panel": per_panel,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "company": company,
            "customer": customer,
            "property": property,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Deionized water used", "Improved output", "Annual service", "Bird-proofing advised"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Plan")
    def generate_window_cleaning_plan(self, company=None, customer=None, property=None, frequency=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a recurring cleaning plan with visits, per-visit price, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``property`` (default ``None``): Optional existing property record to link or reuse.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``company_id``, ``customer_id``, ``customer_name``, ``property_id``, ``frequency``, ``start_date``, ``end_date``, ``months``, ``visits_included``, ``visits_used``, ``visits_remaining``, ``price_per_visit``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``priority_booking``, ``same_technician``, ``interior_included``, ``reminder_days_before``, ``auto_renew``, ``company``, ``customer``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Plan |
        """
        company = company or self.generate_window_cleaning_company()
        customer = customer or self.generate_window_cleaning_customer(company=company)
        property = property or self.generate_window_cleaning_property(company=company, customer=customer)
        frequency = frequency or random.choice(self.FREQUENCIES)
        duration = int(months) if months is not None else random.choice([6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        visits_per_month = {"Weekly": 4.0, "Every 2 weeks": 2.0, "Monthly": 1.0, "Quarterly": 0.33, "Every 6 months": 0.17, "Annual": 0.08, "One-time": 0.05}.get(frequency, 1.0)
        visits = max(1, int(round(visits_per_month * duration)))
        price_per_visit = round(float(property.get("window_count", 40) or 40) * float(company.get("price_per_window", 15.0)) * random.uniform(0.9, 1.3), 2)
        subtotal = round(price_per_visit * visits, 2)
        discount_pct = {"Weekly": 20, "Every 2 weeks": 15, "Monthly": 10, "Quarterly": 5}.get(frequency, 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "plan_id": f"wcplan_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "property_id": property.get("property_id"),
            "frequency": frequency,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "visits_included": visits,
            "visits_used": random.randint(0, visits),
            "visits_remaining": 0,
            "price_per_visit": price_per_visit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "priority_booking": discount_pct >= 15,
            "same_technician": random.choice([True, True, False]),
            "interior_included": random.choice([True, True, False]),
            "reminder_days_before": random.choice([1, 2, 3, 7]),
            "auto_renew": random.choice([True, True, False]),
            "company": company,
            "customer": customer,
            "property": property,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Auto-renew enabled", "Priority schedule", "Same technician requested", "Annual plan"]),
        }
        record["visits_remaining"] = max(0, visits - int(record["visits_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Window Cleaning Invoice")
    def generate_window_cleaning_invoice(self, company=None, job=None, solar_cleaning=None, maintenance_plan=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled window-cleaning invoice from jobs, solar cleaning and plans.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``solar_cleaning`` (default ``None``): Optional solar cleaning value; the default or a generated value is used when omitted.
        - ``maintenance_plan`` (default ``None``): Optional maintenance plan value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``job``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Window Cleaning Invoice |
        """
        company = company or self.generate_window_cleaning_company()
        items = []
        if job:
            items.append({"description": f"{job.get('service_type', 'Window cleaning')} ({job.get('windows_cleaned', 0)} windows)", "quantity": 1, "unit_price": float(job.get("subtotal", 0.0))})
        if solar_cleaning:
            items.append({"description": f"Solar panel cleaning ({solar_cleaning.get('panel_count', 0)} panels)", "quantity": 1, "unit_price": float(solar_cleaning.get("subtotal", 0.0))})
        if maintenance_plan:
            items.append({"description": f"{maintenance_plan.get('frequency', '')} cleaning plan ({maintenance_plan.get('months', 1)} months)", "quantity": 1, "unit_price": float(maintenance_plan.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Window cleaning service", "quantity": 1, "unit_price": float(company.get("base_callout_fee", 100.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"wci_{secrets.token_hex(4)}",
            "invoice_number": f"INV-WCC-{random.randint(100000, 999999)}",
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
            "job": job,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Work completed", "Solar cleaning included", "Plan discount applied"]),
        }
        return self._merge_overrides(record, overrides)
